# 8.7.9 Group 5.8 Speed Control

## 8.7.9.1 Speed Control Overview

Parameter group 5.8 Speed Controlcontains the settings and the readout values related to the speed controller.

The gray background of a parameter in the illustration denotes a read-only parameter.

<span id="page-226"></span>

![](../../_img/p0226-01.png){width=682px}

**Figure 123: Reference Handling for Speed Control**

## 8.7.9.2 Group 5.8.1 Speed Control Status

## P 5.8.1.2 Motor Speed

Shows the actual motor speed.

|**Default Value:**|NA|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|9011|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read Only|

## P 5.8.1.3 Output Frequency

Shows the output frequency.

|**Default Value:**|NA|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|9015|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read Only|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

## P 5.8.1.4 Feedback Speed

Shows the feedback speed.

<span id="page-227"></span>

|**Default Value:**|NA|**Parameter Type:**|Range (-10000 — 10000)|
|---|---|---|---|
|**Parameter Number:**|9007|**Unit:**|rpm|
|**Data Type:**|REAL|**Access Type:**|Read Only|

## P 5.8.1.5 Feedback Electrical Angle

Shows the feedback device angle in the electrical domain. Its value is needed for manually tuning the feedback angle offset.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — 360)|
|---|---|---|---|
|**Parameter Number:**|9016|**Unit:**|°|
|**Data Type:**|REAL|**Access Type:**|Read Only|

## P 5.8.1.6 Speed Error

Shows the difference between speed reference after ramp and motor speed.

|**Default Value:**|NA|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|4023|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read Only|

## P 5.8.1.7 Speed Reference

Shows the speed reference.

|**Default Value:**|NA|**Parameter Type:**|Range (-2000 — 2000)|
|---|---|---|---|
|**Parameter Number:**|1718|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## P 5.8.1.8 Speed Reference Before Ramp

Shows the value of speed reference before the ramp generator.

|**Default Value:**|NA|**Parameter Type:**|Range (-2000 — 2000)|
|---|---|---|---|
|**Parameter Number:**|6049|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read Only|

## P 5.8.1.9 Speed Reference After Ramp

Shows the value of the speed reference after the ramp generator.

|**Default Value:**|NA|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|6150|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read Only|

## P 5.8.1.10 Final Speed Reference

Shows the value of the speed reference before feeding it to the speed controller.

|**Default Value:**|NA|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|6151|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read Only|

![](../../_img/p0227-20.png){width=720px}

<span id="page-228"></span>

## P 5.8.1.11 Control Panel Speed Reference

Shows the value of the speed reference given from the control panel.

|**Default Value:**|NA|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|6153|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## P 5.8.1.12 Absolute Output Frequency Output

Select an output terminal for the output frequency scaled between 0 Hz and positive speed limits in Hz.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2300|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

NOTE: Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list.

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

## P 5.8.1.13 Absolute Speed Reference Output

Select an output terminal for the absolute speed reference, scaled between 0 and positive speed limit.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>2304|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

NOTE: Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list.

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see

### <u>8.2.5 I/O Addressing.</u>

## P 5.8.1.14 Output Frequency Output

Select an output terminal for the output frequency scaled between minimum speed limit and positive speed limits in Hz.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2308|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

NOTE: Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list.

<span id="page-229"></span>

## P 5.8.1.16 Load Drooping Speed

Shows the load drooping speed.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — 2000)|
|---|---|---|---|
|**Parameter Number:**|674|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read Only|

## P 5.8.1.17 Logic Speed Reference

Shows Logic speed reference.

|**Default Value:**|NA|**Parameter Type:**|Range (-1000 — 1000)|
|---|---|---|---|
|**Parameter Number:**|21110|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## 8.7.9.3 Group 5.8.2 Speed Controller

### 8.7.9.3.1 Group 5.8.2.1 Basic Settings

## P 5.8.2.1.1 Speed Controller Type

Select the speed controller type.

|**Default Value:**|1 (PI-Controller)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|5005|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Conditional Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|P-Controller|Select P-controller (proportional control).|
|1|PI-Controller|Select PI-controller (proportional and integration control).|

## P 5.8.2.1.2 Speed Controller Kp FVC+

Set the proportional gain of the speed controller.

|**Default Value:**|15|**Parameter Type:**|Range (0 — 1000)|
|---|---|---|---|
|**Parameter Number:**|4020|**Unit:**|PercentPerHertz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## P 5.8.2.1.3 Speed Controller Ti FVC+

Set the integration time of the speed controller.

|**Default Value:**|0.1|**Parameter Type:**|Range (0 — 100)|
|---|---|---|---|
|**Parameter Number:**|4021|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

![](../../_img/p0229-21.png){width=720px}

<span id="page-230"></span>

## P 5.8.2.1.4 Acceleration Feedforward Gain

Set the acceleration feedforward gain. It bypasses the speed controller by adding torque reference based on requested acceleration and system inertia. Improves tracking of speed reference changes.

|**Default Value:**|–|**Parameter Type:**|Range (0 — 10000)|
|---|---|---|---|
|**Parameter Number:**|4022|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## P 5.8.2.1.5 Acceleration Feedforward Filter Tc

Set the acceleration feedforward filter time constant.

|**Default Value:**|–|**Parameter Type:**|Range (0.00 — 1000000.00)|
|---|---|---|---|
|**Parameter Number:**|4039|**Unit:**|ms|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## P 5.8.2.1.7 Speed Controller Kp VVC+

Set the proportional gain of the speed controller.

|**Default Value:**|0.015|**Parameter Type:**|Range (0 — 1)|
|---|---|---|---|
|**Parameter Number:**|4080|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## P 5.8.2.1.8 Speed Controller Ti VVC+

Set the integration time of the speed controller.

|**Default Value:**|0.008|**Parameter Type:**|Range (0.001 — 20)|
|---|---|---|---|
|**Parameter Number:**|4081|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### 8.7.9.3.2 Group 5.8.2.2 Advanced Settings

## P 5.8.2.2.1 Virtual Friction Gain

Set the virtual friction gain, adding friction to the speed control loop to increase damping and stability. It is automatically adjusted when the system inertia is changed and parameter "5.8.11.1 Speed Controller Auto Tuning" is enabled.

|**Default Value:**|–|**Parameter Type:**|Range (0 — 10000)|
|---|---|---|---|
|**Parameter Number:**|4549|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## P 5.8.2.2.2 Low-speed Controller

Enables the low-speed controller. It should be enabled if fast torque reaction at low speed references is needed.

|**Default Value:**|0 (Disabled)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|4070|**Unit:**|–|
|**Data Type:**|BOOL|**Access Type:**|Read/Write|

<span id="page-231"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Disabled|Disables the function.|
|1|Enabled|Enables the function.|

## P 5.8.2.2.3 Low-speed Controller Gain

Set the proportional part of the low-speed controller. A higher value leads to higher dynamics.

|**Default Value:**|50|**Parameter Type:**|Range (\* — 1000)|
|---|---|---|---|
|**Parameter Number:**|4071|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## P 5.8.2.2.4 Kp Ratio at Low Speed

Set the gain ratio for the proportional part of the speed controller at frequencies below the value set in "5.8.2.2.5 Kp Adaptation Low Speed".

|**Default Value:**|100|**Parameter Type:**|Range (1 — 1000)|
|---|---|---|---|
|**Parameter Number:**|4072|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## P 5.8.2.2.5 Kp Adaptation Low Speed

Set the speed below which the speed controller proportional gain is fully using the value set in "5.8.2.2.4 Kp Ratio at Low Speed".

|**Default Value:**<br>–|**Parameter Type:**|Range (0 — 10000)|
|---|---|---|
|**Parameter Number:**<br>4073|**Unit:**|Hz|
|**Data Type:**<br>REAL|**Access Type:**|Read/Write|

## P 5.8.2.2.6 Kp Adaptation High Speed

Set the speed above which the speed controller proportional gain is fully using the value set in "5.8.2.1.2 Speed Controller Kp FVC+".

|**Default Value:**<br>–|**Parameter Type:**|Range (0 — 10000)|
|---|---|---|
|**Parameter Number:**<br>4074|**Unit:**|Hz|
|**Data Type:**<br>REAL|**Access Type:**|Read/Write|

## P 5.8.2.2.7 Kp Ratio at Low Torque

Set the gain ratio for the proportional part of the speed controller at a torque level below the lower torque limit.

|**Default Value:**|100|**Parameter Type:**|Range (1 — 1000)|
|---|---|---|---|
|**Parameter Number:**|4075|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## P 5.8.2.2.8 Kp Adaptation Low Torque

Set the torque level below which the speed controller proportional gain is fully using the value set in "5.8.2.2.7 Kp Ratio at Low Torque".

|**Default Value:**<br>–|**Parameter Type:**|Range (0 — 1000)|
|---|---|---|
|**Parameter Number:**<br>4077|**Unit:**|%|

![](../../_img/p0231-20.png){width=720px}

<span id="page-232"></span>

|**Data Type:**<br>REAL<br>**Access Type:**|Read/Write|
|---|---|

## P 5.8.2.2.9 Kp Adaptation High Torque

Set the torque level above which the speed controller proportional gain is fully using the value set in "5.8.2.1.2 Speed Controller Kp FVC +".

|**Default Value:**<br>–|**Parameter Type:**|Range (0 — 1000)|
|---|---|---|
|**Parameter Number:**<br>4078|**Unit:**|%|
|**Data Type:**<br>REAL|**Access Type:**|Read/Write|

## P 5.8.2.2.10 Kp Adaptation Min at Low Flux

Set the gain ratio for the proportional part, if flux is reduced by field weakening or Automatic Energy Optimization (AEO).

|**Default Value:**|40|**Parameter Type:**|Range (0 — 100)|
|---|---|---|---|
|**Parameter Number:**|4079|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## P 5.8.2.2.11 Zero-speed Damping Gain

Set the zero-speed damping gain. It dampens speed fluctuations when the speed reference is 0.

|**Default Value:**|100|**Parameter Type:**|Range (0 — 1000)|
|---|---|---|---|
|**Parameter Number:**|5434|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## P 5.8.2.2.12 Additional Torque Feedforward

Enables additional torque feedforward using the torque reference chain. An extra torque can be added to the speed controller output by using the normal torque reference.

|**Default Value:**|False|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|5020|**Unit:**|–|
|**Data Type:**|BOOL|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Disabled|Disables the function.|
|1|Enabled|Enables the function.|

## 8.7.9.4 Group 5.8.3 Speed Limits and Monitor

## P 5.8.3.1 Positive Speed Limit

Set the speed limit for positive direction.

|**Default Value:**|50|**Parameter Type:**|Range (0 — \*)|
|---|---|---|---|
|**Parameter Number:**|1729|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

<span id="page-233"></span>

## P 5.8.3.2 Negative Speed Limit

Set the speed limit for negative direction.

|**Default Value:**|-50|**Parameter Type:**|Range (\* — 0)|
|---|---|---|---|
|**Parameter Number:**|1728|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## P 5.8.3.3 Minimum Speed Limit

Set the minimum speed for positive and negative direction.

|**Default Value:**<br>–|**Parameter Type:**|Range (\* — \*)|
|---|---|---|
|**Parameter Number:**<br>1722|**Unit:**|Hz|
|**Data Type:**<br>REAL|**Access Type:**|Read/Write|

## P 5.8.3.4 High Speed Warning

Set the speed value which activates the high speed warning. Activated after 1 s.

|**Default Value:**|1100|**Parameter Type:**|Range (0 — 1100)|
|---|---|---|---|
|**Parameter Number:**|1200|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## P 5.8.3.5 High Speed Fault

Set the speed value which activates the high speed fault after a delay.

|**Default Value:**|1100|**Parameter Type:**|Range (0 — 1100)|
|---|---|---|---|
|**Parameter Number:**|1201|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## P 5.8.3.6 High Speed Fault Delay

Set the delay time after which a fault is issued if the speed set for high speed fault is exceeded.

|**Default Value:**|10|**Parameter Type:**|Range (0 — 360)|
|---|---|---|---|
|**Parameter Number:**|1202|**Unit:**|s|
|**Data Type:**|UDINT|**Access Type:**|Read/Write|

## P 5.8.3.7 Start Speed Fault

Set the speed which must be reached within the delay time after start. Otherwise a fault is issued.

|**Default Value:**|0|**Parameter Type:**|Range (0 — 1100)|
|---|---|---|---|
|**Parameter Number:**|1203|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## P 5.8.3.8 Start Speed Fault Delay

Set the time after which a fault is the issued if start speed fault value is not reached.

|**Default Value:**<br>20|**Parameter Type:**|Range (0 — 360)|
|---|---|---|

<span id="page-234"></span>

|**Parameter Number:**|1204|**Unit:**|s|
|---|---|---|---|
|**Data Type:**|UDINT|**Access Type:**|Read/Write|

## P 5.8.3.9 Low Speed Monitor Limit

Set the speed value which activates the low speed fault after a delay.

|**Default Value:**|0|**Parameter Type:**|Range (0 — 1100)|
|---|---|---|---|
|**Parameter Number:**|1205|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## P 5.8.3.10 Low Speed Fault Delay

Set the delay after which a fault is issued if speed drops below the level set for low speed monitor limit.

|**Default Value:**|20|**Parameter Type:**|Range (0 — 360)|
|---|---|---|---|
|**Parameter Number:**|1206|**Unit:**|s|
|**Data Type:**|UDINT|**Access Type:**|Read/Write|

## 8.7.9.5 Group 5.8.4 Speed Reference

## P 5.8.4.1 Speed Reference 1 Input

Select the input terminal or a predefined fixed value for the speed reference.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|501|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

## P 5.8.4.2 Speed Reference 2 Input

Select the input terminal or a predefined fixed value for the speed reference.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>502|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

## P 5.8.4.3 Speed Reference 1 Max.

Set the maximum value of the reference. It defines the upper point for the scaling of the reference input.

|**Default Value:**|100|**Parameter Type:**|Range (-1000 — 1000)|
|---|---|---|---|
|**Parameter Number:**|1724|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

<span id="page-235"></span>

## P 5.8.4.4 Speed Reference 1 Min.

Set the minimum value of the reference. It defines the lower point for the scaling of the reference input.

|**Default Value:**|–|**Parameter Type:**|Range (-1000 — 1000)|
|---|---|---|---|
|**Parameter Number:**|1725|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## P 5.8.4.5 Speed Reference 2 Max.

Set the maximum value of the reference. It defines the upper point for the scaling of the reference input.

|**Default Value:**|100|**Parameter Type:**|Range (-1000 — 1000)|
|---|---|---|---|
|**Parameter Number:**|1726|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## P 5.8.4.6 Speed Reference 2 Min.

Set the minimum value of the reference. It defines the lower point for the scaling of the reference input.

|**Default Value:**|–|**Parameter Type:**|Range (-1000 — 1000)|
|---|---|---|---|
|**Parameter Number:**|1727|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## P 5.8.4.7 Preset Speed Reference Selector

Select the preset reference. The preset reference can be selected as a fixed value or by 3 digital inputs.

|**Default Value:**|1 (Preset 1)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|702|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Bit Selection|Use digital inputs to select the preset reference number.|
|1|Preset 1|Use preset 1.|
|2|Preset 2|Use preset 2.|
|3|Preset 3|Use preset 3.|
|4|Preset 4|Use preset 4.|
|5|Preset 5|Use preset 5.|
|6|Preset 6|Use preset 6.|
|7|Preset 7|Use preset 7.|
|8|Preset 8|Use preset 8.|

## P 5.8.4.8 Preset Speed 1

Set the value of the preset reference.

|**Default Value:**<br>0|**Parameter Type:**|Range (-1000 — 1000)|
|---|---|---|

<span id="page-236"></span>

|**Parameter Number:**<br>703|**Unit:**|Hz|
|---|---|---|
|**Data Type:**<br>REAL<br>5.8.4.9 Preset Speed 2<br>et the value of the preset reference.|**Access Type:**|Read/Write|
|**Default Value:**<br>20|**Parameter Type:**|Range (-1000 — 1000)|
|**Parameter Number:**<br>704|**Unit:**|Hz|
|**Data Type:**<br>REAL|**Access Type:**|Read/Write|

## P 5.8.4.9 Preset Speed 2

Set the value of the preset reference.

## P 5.8.4.10 Preset Speed 3

Set the value of the preset reference.

|**Default Value:**|30|**Parameter Type:**|Range (-1000 — 1000)|
|---|---|---|---|
|**Parameter Number:**|705|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## P 5.8.4.11 Preset Speed 4

Set the value of the preset reference.

|**Default Value:**|40|**Parameter Type:**|Range (-1000 — 1000)|
|---|---|---|---|
|**Parameter Number:**|706|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## P 5.8.4.12 Preset Speed 5

Set the value of the preset reference.

|**Default Value:**|50|**Parameter Type:**|Range (-1000 — 1000)|
|---|---|---|---|
|**Parameter Number:**|707|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## P 5.8.4.13 Preset Speed 6

Set the value of the preset reference.

|**Default Value:**|60|**Parameter Type:**|Range (-1000 — 1000)|
|---|---|---|---|
|**Parameter Number:**|708|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## P 5.8.4.14 Preset Speed 7

Set the value of the preset reference.

|**Default Value:**|70|**Parameter Type:**|Range (-1000 — 1000)|
|---|---|---|---|
|**Parameter Number:**|709|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## P 5.8.4.15 Preset Speed 8

<span id="page-237"></span>

Set the value of the preset reference.

|**Default Value:**|80|**Parameter Type:**|Range (-1000 — 1000)|
|---|---|---|---|
|**Parameter Number:**|710|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## P 5.8.4.16 Preset Speed Reference Bit 0 Input

Select the digital input used as bit 0 addressing the preset reference.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>711|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

## P 5.8.4.17 Preset Speed Reference Bit 1 Input

Select the digital input used as bit 1 for addressing the preset reference.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>712|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

## P 5.8.4.18 Preset Speed Reference Bit 2 Input

Select the digital input used as bit 2 for addressing the preset reference.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>713|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

## P 5.8.4.19 Fieldbus Speed Reference Scale

Set the fieldbus reference scale equal to 100% reference.

|**Default Value:**|50|**Parameter Type:**|Range (0 — 1000)|
|---|---|---|---|
|**Parameter Number:**|1723|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## P 5.8.4.21 Speed Ref. Filter Tc

Set the time constant of the reference filter. Set to 0 disables the filter.

<span id="page-238"></span>

|**Default Value:**<br>–|**Parameter Type:**|Range (0 — 1000)|
|---|---|---|
|**Parameter Number:**<br>1719|**Unit:**|s|
|**Data Type:**<br>REAL|**Access Type:**|Read/Write|

## 8.7.9.6 Group 5.8.5 Reference Freeze

This feature makes it possible to freeze the active reference by a digital input to the actual output speed and to increase/decrease the reference by using 2 other digital inputs. Additionally, independent ramp times, delays, and speed steps can be configured.

When enabling the freeze reference feature, the reference is frozen to the actual output. If this reference is out of the allowed speed range, the frozen reference is set to the closest speed limit. After starting up or after cycling the power of the drive, the reference for the freeze feature is set to either the last freeze reference or to the minimum speed of the drive. See parameter 5.8.5.7 Freeze Initialization.

When reaching the upper speed limit or the lower speed limit of the drive, the freeze reference is not further increased or decreased in the limited direction. If the drive is configured for both rotation directions and a minimum speed has been defined, the reference bypasses the area between the positive and the negative minimum speed while Freeze Up or Freeze Down are used.

![](../../_img/p0238-06.png){width=682px}

**Figure 124: Reference Freeze Example**

- 1 Freeze Up/Down Ramp Time 2 Freeze Up/Down Ramp Delay

- 3 Freeze Up/Down Step Delta

## P 5.8.5.1 Freeze Input

Select the digital input for freezing the reference. Freezing is used to control the speed reference with 2 digital inputs, 1 increasing the reference and the other decreasing the reference.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>1000|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

## P 5.8.5.2 Freeze Up Input

<span id="page-239"></span>

Select the digital input for increasing the reference while reference freezing is activated.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>1001|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

## P 5.8.5.3 Freeze Down Input

Select the digital input for decreasing the reference while reference freezing is activated.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>1002|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

## P 5.8.5.4 Freeze Ramp Time

Set the ramp time for increasing/decreasing the reference while reference freeze is active.

|**Default Value:**|10|**Parameter Type:**|Range (0 — 1000)|
|---|---|---|---|
|**Parameter Number:**|1003|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## P 5.8.5.5 Freeze Ramp Delay

Set the delay before ramping the reference while reference freeze is active.

|**Default Value:**|4|**Parameter Type:**|Range (0 — 3600)|
|---|---|---|---|
|**Parameter Number:**|1004|**Unit:**|s|
|**Data Type:**|UDINT|**Access Type:**|Read/Write|

## P 5.8.5.6 Freeze Step Delta

Set the reference step for increasing/decreasing the reference while reference freeze is active.

|**Default Value:**|1|**Parameter Type:**|Range (0 — 1000)|
|---|---|---|---|
|**Parameter Number:**|1005|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## P 5.8.5.7 Freeze Initialization

Enable freeze initialization. If enabled, freeze reference is initialized to the minimum speed after start-up or a start signal is applied. If disabled, the latest value is used.

|**Default Value:**<br>False|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>1006|**Unit:**|–|

![](../../_img/p0239-20.png){width=720px}

<span id="page-240"></span>

|**Data Type:**<br>he following are the|BOOL<br>selections for the parameter.|**Access Type:**|Read/Write|
|---|---|---|---|
|**Selection Number**|**Selection Name**|**Selection Description**||
|0|Disabled|Disables the function.||
|1|Enabled|Enables the function.||

The following are the selections for the parameter.

## P 5.8.5.8 Freeze Ramp/Step Mode

Select how to increase or decrease the reference while reference freeze is active.

|**Default Value:**|0 (Step and Ramp)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|1007|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Step and Ramp|Step increment and ramp thereafter.|
|1|Ramp|Ramp increment.|
|2|Step|Step increment.|

## 8.7.9.7 Group 5.8.6 Speed Ramps

### 8.7.9.7.1 Speed Ramps Overview

Ramps are used for reaching the desired speed reference in a controlled manner. The parameters in the Speed Ramps parameter group is used to select the ramp type and to adjust their shapes.

Ramps 1–4 can be configured as linear or S-ramps. A linear ramp provides the motor a constant acceleration. The S-ramp allows the drive to compensate for jerk in the application and/or to reduce sway.

Anti-sway is a ramp type selection for cranes with a hanging load.

The following diagram illustrates how the ramp parameters are used for adjusting the ramp profiles.

![](../../_img/p0240-14.png){width=682px}

**Figure 125: Speed Ramps**

<span id="page-241"></span>

|1|Ramp acceleration time|2<br>Ramp deceleration time|
|---|---|---|
|3|Ramp acceleration increase time for S-ramps|4<br>Ramp acceleration decrease time for S-ramps|
|5|Ramp deceleration increase time for S-ramps|6<br>Ramp deceleration decrease time for S-ramps|

Furthermore, the drive supports a variable ramp profile, which allows the changing of the acceleration and deceleration time dynamically with analog inputs.

## Anti-sway

The anti-sway ramp enables smooth starting and stopping without causing the load to swing excessively. Anti-sway is only meant to be used on the drive that moves the load horizontally.

Anti-sway can only be used with a linear ramp. If anti-sway is enabled when an S-ramp is selected, a linear ramp is applied instead of the S-ramp.

When anti-sway is enabled, the ramp time calculated in the anti-sway module is used during acceleration and deceleration from the actual speed to the set speed reference.

Anti-sway is enabled with parameter 5.8.6.1.7 Enable Anti-Sway, and configured with the parameters in parameter group 5.8.6.8 AntiSway.

### 8.7.9.7.2 Group 5.8.6.1 Speed Ramp Settings

## P 5.8.6.1.1 Ramp Selector

Select the speed ramp.

|**Default Value:**|0 (Ramp 1)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|1100|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|4|Bit Selection|Use digital inputs to select ramp.|
|0|Ramp 1|Use ramp 1.|
|1|Ramp 2|Use ramp 2.|
|2|Ramp 3|Use ramp 3.|
|3|Ramp 4|Use ramp 4.|
|5|Variable Ramp.||

## P 5.8.6.1.2 Ramp Selection Bit 0 Input

Select the digital input used as bit 0 addressing the speed ramp.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>1130|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

<span id="page-242"></span>

## P 5.8.6.1.3 Ramp Selection Bit 1 Input

Select the digital input used as bit 1 addressing the speed ramp.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>1131|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

## P 5.8.6.1.7 Enable Anti-Sway

Enable the anti-sway functionality.

|**Default Value:**|0 (Disabled)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|1144|**Unit:**|–|
|**Data Type:**|BOOL|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Disabled|Disables the function.|
|1|Enabled|Enables the function.|

### 8.7.9.7.3 Group 5.8.6.2 Ramp 1

## P 5.8.6.2.1 Ramp 1 Type

Select the ramp type.

|**Default Value:**|0 (Linear Ramp)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|1125|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Linear Ramp|Use linear ramp.|
|1|S-Ramp|Use S-ramp ramp reducing torque changes.|

## P 5.8.6.2.2 Ramp 1 Accel. Time

Set the acceleration time from 0 to nominal motor speed.

|**Default Value:**|5|**Parameter Type:**|Range (0 — 10000)|
|---|---|---|---|
|**Parameter Number:**|1101|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## P 5.8.6.2.3 Ramp 1 Decel. Time

Set the deceleration time from nominal motor speed to 0.

<span id="page-243"></span>

|**Default Value:**|5|**Parameter Type:**|Range (0 — 10000)|
|---|---|---|---|
|**Parameter Number:**|1105|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## P 5.8.6.2.4 S-Ramp 1 Accel. Increase Time

Set the ramp acceleration increase time for S-ramp.

|**Default Value:**|1|**Parameter Type:**|Range (0 — 10000)|
|---|---|---|---|
|**Parameter Number:**|1109|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## P 5.8.6.2.5 S-Ramp 1 Accel. Decrease Time

Set the ramp acceleration decrease time for S-ramp.

|**Default Value:**|1|**Parameter Type:**|Range (0 — 10000)|
|---|---|---|---|
|**Parameter Number:**|1113|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## P 5.8.6.2.6 S-Ramp 1 Decel. Increase Time

Set the ramp deceleration increase time for S-ramp.

|**Default Value:**|1|**Parameter Type:**|Range (0 — 10000)|
|---|---|---|---|
|**Parameter Number:**|1117|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## P 5.8.6.2.7 S-Ramp 1 Decel. Decrease Time

Set the ramp deceleration decrease time for S-ramp.

|**Default Value:**|1|**Parameter Type:**|Range (0 — 10000)|
|---|---|---|---|
|**Parameter Number:**|1121|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### 8.7.9.7.4 Group 5.8.6.3 Ramp 2

## P 5.8.6.3.1 Ramp 2 Type

Select the ramp type.

|**Default Value:**|0 (Linear Ramp)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|1126|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Linear Ramp|Use linear ramp.|
|1|S-Ramp|Use S-ramp ramp reducing torque changes.|

![](../../_img/p0243-20.png){width=720px}

<span id="page-244"></span>

## P 5.8.6.3.2 Ramp 2 Accel. Time

Set the acceleration time from 0 to nominal motor speed.

|**Default Value:**|5|**Parameter Type:**|Range (0 — 10000)|
|---|---|---|---|
|**Parameter Number:**|1106|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## P 5.8.6.3.3 Ramp 2 Decel. Time

Set the deceleration time from nominal motor speed to 0.

|**Default Value:**|5|**Parameter Type:**|Range (0 — 10000)|
|---|---|---|---|
|**Parameter Number:**|1102|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## P 5.8.6.3.4 S-Ramp 2 Accel. Increase Time

Set the ramp acceleration increase time for S-ramp.

|**Default Value:**|1|**Parameter Type:**|Range (0 — 10000)|
|---|---|---|---|
|**Parameter Number:**|1110|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## P 5.8.6.3.5 S-Ramp 2 Accel. Decrease Time

Set the ramp acceleration decrease time for S-ramp.

|**Default Value:**<br>1|**Parameter Type:**|Range (0 — 10000)|
|---|---|---|
|**Parameter Number:**<br>1114|**Unit:**|s|
|**Data Type:**<br>REAL|**Access Type:**|Read/Write|

## P 5.8.6.3.6 S-Ramp 2 Decel. Increase Time

Set the ramp deceleration increase time for S-ramp.

|**Default Value:**|1|**Parameter Type:**|Range (0 — 10000)|
|---|---|---|---|
|**Parameter Number:**|1118|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## P 5.8.6.3.7 S-Ramp 2 Decel. Decrease Time

Set the ramp deceleration decrease time for S-ramp.

|**Default Value:**|1|**Parameter Type:**|Range (0 — 10000)|
|---|---|---|---|
|**Parameter Number:**|1122|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### 8.7.9.7.5 Group 5.8.6.4 Ramp 3

P 5.8.6.4.1 Ramp 3 Type

Select the ramp type.

<span id="page-245"></span>

|**Default Value:**|0 (Linear Ramp)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|1127|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Linear Ramp|Use linear ramp.|
|1|S-Ramp|Use S-ramp ramp reducing torque changes.|

## P 5.8.6.4.2 Ramp 3 Accel. Time

Set the acceleration time from 0 to nominal motor speed.

|**Default Value:**|5|**Parameter Type:**|Range (0 — 10000)|
|---|---|---|---|
|**Parameter Number:**|1103|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## P 5.8.6.4.3 Ramp 3 Decel. Time

Set the deceleration time from nominal motor speed to 0.

|**Default Value:**|5|**Parameter Type:**|Range (0 — 10000)|
|---|---|---|---|
|**Parameter Number:**|1107|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## P 5.8.6.4.4 S-Ramp 3 Accel. Increase Time

Set the ramp acceleration increase time for S-ramp.

|**Default Value:**<br>1|**Parameter Type:**|Range (0 — 10000)|
|---|---|---|
|**Parameter Number:**<br>1111|**Unit:**|s|
|**Data Type:**<br>REAL|**Access Type:**|Read/Write|

## P 5.8.6.4.5 S-Ramp 3 Accel. Decrease Time

Set the ramp acceleration decrease time for S-ramp.

|**Default Value:**|1|**Parameter Type:**|Range (0 — 10000)|
|---|---|---|---|
|**Parameter Number:**|1115|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## P 5.8.6.4.6 S-Ramp 3 Decel. Increase Time

Set the ramp deceleration increase time for S-ramp.

|**Default Value:**|1|**Parameter Type:**|Range (0 — 10000)|
|---|---|---|---|
|**Parameter Number:**|1119|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

P 5.8.6.4.7 S-Ramp 3 Decel. Decrease Time

<span id="page-246"></span>

Set the ramp deceleration decrease time for S-ramp.

|**Default Value:**|1|**Parameter Type:**|Range (0 — 10000)|
|---|---|---|---|
|**Parameter Number:**|1123|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### 8.7.9.7.6 Group 5.8.6.5 Ramp 4

## P 5.8.6.5.1 Ramp 4 Type

Select the ramp type.

|**Default Value:**|0 (Linear Ramp)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|1128|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Linear Ramp|Use linear ramp.|
|1|S-Ramp|Use S-ramp ramp reducing torque changes.|

## P 5.8.6.5.2 Ramp 4 Accel. Time

Set the acceleration time from 0 to nominal motor speed.

|**Default Value:**|5|**Parameter Type:**|Range (0 — 10000)|
|---|---|---|---|
|**Parameter Number:**|1104|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## P 5.8.6.5.3 Ramp 4 Decel. Time

Set the deceleration time from nominal motor speed to 0.

|**Default Value:**|5|**Parameter Type:**|Range (0 — 10000)|
|---|---|---|---|
|**Parameter Number:**|1108|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## P 5.8.6.5.4 S-Ramp 4 Accel. Increase Time

Set the ramp acceleration increase time for S-ramp.

|**Default Value:**|1|**Parameter Type:**|Range (0 — 10000)|
|---|---|---|---|
|**Parameter Number:**|1112|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## P 5.8.6.5.5 S-Ramp 4 Accel. Decrease Time

Set the ramp acceleration decrease time for S-ramp.

|**Default Value:**<br>1|**Parameter Type:**|Range (0 — 10000)|
|---|---|---|
|**Parameter Number:**<br>1116|**Unit:**|s|

![](../../_img/p0246-21.png){width=701px}

<span id="page-247"></span>

|**Data Type:**<br>REAL<br>5.8.6.5.6 S-Ramp 4 Decel. Increase Time<br>et the ramp deceleration increase time for S-ramp.|**Access Type:**|Read/Write|
|---|---|---|
|**Default Value:**<br>1|**Parameter Type:**|Range (0 — 10000)|
|**Parameter Number:**<br>1120|**Unit:**|s|
|**Data Type:**<br>REAL|**Access Type:**|Read/Write|

## P 5.8.6.5.6 S-Ramp 4 Decel. Increase Time

Set the ramp deceleration increase time for S-ramp.

## P 5.8.6.5.7 S-Ramp 4 Decel. Decrease Time

Set the ramp deceleration decrease time for S-ramp.

|**Default Value:**|1|**Parameter Type:**|Range (0 — 10000)|
|---|---|---|---|
|**Parameter Number:**|1124|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### 8.7.9.7.7 Group 5.8.6.6 Variable Ramp

## P 5.8.6.6.1 Accel. Time Input

Select the input or a fixed value for adjusting the variable ramp acceleration time.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>1132|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

## P 5.8.6.6.2 Accel. Time Maximum

Set the maximum of the acceleration time for the variable ramp.

|**Default Value:**|120|**Parameter Type:**|Range (0 — 10000)|
|---|---|---|---|
|**Parameter Number:**|1134|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## P 5.8.6.6.3 Accel. Time Minimum

Set the minimum of the acceleration time for the variable ramp.

|**Default Value:**<br>–|**Parameter Type:**|Range (0 — 10000)|
|---|---|---|
|**Parameter Number:**<br>1135|**Unit:**|s|
|**Data Type:**<br>REAL|**Access Type:**|Read/Write|

## P 5.8.6.6.4 Decel. Time Input

Select the input or a fixed value for adjusting the variable ramp deceleration time.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|

<span id="page-248"></span>

|**Parameter Number:**|1133|**Unit:**|–|
|---|---|---|---|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

## P 5.8.6.6.5 Decel. Time Maximum

Set the maximum of the deceleration time for the variable ramp.

|**Default Value:**|120|**Parameter Type:**|Range (0 — 10000)|
|---|---|---|---|
|**Parameter Number:**|1136|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## P 5.8.6.6.6 Decel. Time Minimum

Set the minimum of the deceleration time for the variable ramp.

|**Default Value:**<br>–|**Parameter Type:**|Range (0 — 10000)|
|---|---|---|
|**Parameter Number:**<br>1137|**Unit:**|s|
|**Data Type:**<br>REAL|**Access Type:**|Read/Write|

### 8.7.9.7.8 Group 5.8.6.8 Anti-sway

## P 5.8.6.8.1 Rope Length

Length of the cable. Used in the calculation of ramps in the anti-sway functionality.

|**Default Value:**|1.49|**Parameter Type:**|Range (0.50 — 24.91)|
|---|---|---|---|
|**Parameter Number:**|1140|**Unit:**|LengthInMeters|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## P 5.8.6.8.2 Swing Period

Swing period. Used in the calculation of ramps in the anti-sway functionality.

|**Default Value:**|3|**Parameter Type:**|Range (1 — 50)|
|---|---|---|---|
|**Parameter Number:**|1141|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## P 5.8.6.8.3 Reference Change Limit

Limit of speed reference change for using the ramps calculated in the anti-sway functionality.

|**Default Value:**|2|**Parameter Type:**|Range (1 — 50)|
|---|---|---|---|
|**Parameter Number:**|1142|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## P 5.8.6.8.4 Actual Ramp Time

Actual ramp time calculated in the anti-sway functionality.

<span id="page-249"></span>

iC7 Series Motion > Application Guide > Parameters

|**Default Value:**|NA|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|1143|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read Only|

## 8.7.9.8 Group 5.8.7 Speed Feedback

## P 5.8.7.1 Speed Feedback Filter Tc

Set the speed feedback filter time constant (when the speed is controlled with speed sensor).

|**Default Value:**|5.00|**Parameter Type:**|Range (0.00 — 1000.00)|
|---|---|---|---|
|**Parameter Number:**|4544|**Unit:**|ms|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## P 5.8.7.2 Estimated Speed Filter Tc

Set the filter time constant for the estimated speed (when the speed is controlled without speed sensor).

|**Default Value:**|10.00|**Parameter Type:**|Range (5.00 — 100000.00)|
|---|---|---|---|
|**Parameter Number:**|4545|**Unit:**|ms|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## P 5.8.7.3 Feedback Angle Offset

Set the offset between permanent magnet (direct axis) angle and absolute feedback angle in the electrical domain. The offset value is summed with the feedback angle to attain the permanent magnet angle used in the control. Its correct setting is important when running FVC+ with synchronous motors in closed loop.

|**Default Value:**|–|**Parameter Type:**|Range (0 — 360)|
|---|---|---|---|
|**Parameter Number:**|9017|**Unit:**|°|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

The feedback angle offset can be identified by running AMA. After it has been identified, it can be fine-tuned.

The offset cannot be identified when a sine-filter is connected. Identify the value before connecting the sine-wave filter.

## 8.7.9.9 Group 5.8.8 Speed Bypass

Some systems call for some output frequencies to be avoided due to, for example, mechanical resonance problems. With the parameters of this group, a definition of the bandwidth around each of these parameters can be provided.

These parameters allow the setting of up to 4 speed bands that are avoided.

## P 5.8.8.1 Band 1, Low Limit

Set the bypass hysteresis speed band, low limit.

|**Default Value:**|–|**Parameter Type:**|Range (0 — 100)|
|---|---|---|---|
|**Parameter Number:**|4520|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## P 5.8.8.2 Band 1, High Limit

Set the bypass hysteresis speed band, high limit.

<span id="page-250"></span>

|**Default Value:**|–|**Parameter Type:**|Range (0 — 100)|
|---|---|---|---|
|**Parameter Number:**|4521|**Unit:**|Hz|
|**Data Type:**<br>5.8.8.3 Band 2, Low|REAL<br>Limit|**Access Type:**|Read/Write|
|et the bypass hystere<br>**Default Value:**|sis speed band, low limit.<br>–|**Parameter Type:**|Range (0 — 100)|
|**Parameter Number:**|4522|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## P 5.8.8.3 Band 2, Low Limit

Set the bypass hysteresis speed band, low limit.

## P 5.8.8.4 Band 2, High Limit

Set the bypass hysteresis speed band, high limit.

|**Default Value:**|–|**Parameter Type:**|Range (0 — 100)|
|---|---|---|---|
|**Parameter Number:**|4523|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## P 5.8.8.5 Band 3, Low Limit

Set the bypass hysteresis speed band, low limit.

|**Default Value:**|–|**Parameter Type:**|Range (0 — 100)|
|---|---|---|---|
|**Parameter Number:**|4524|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## P 5.8.8.6 Band 3, High Limit

Set the bypass hysteresis speed band, high limit.

|**Default Value:**|–|**Parameter Type:**|Range (0 — 100)|
|---|---|---|---|
|**Parameter Number:**|4525|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## P 5.8.8.7 Band 4, Low Limit

Set the bypass hysteresis speed band, low limit.

|**Default Value:**|–|**Parameter Type:**|Range (0 — 100)|
|---|---|---|---|
|**Parameter Number:**|4526|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## P 5.8.8.8 Band 4, High Limit

Set the bypass hysteresis speed band, high limit.

|**Default Value:**|–|**Parameter Type:**|Range (0 — 100)|
|---|---|---|---|
|**Parameter Number:**|4527|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

![](../../_img/p0250-19.png){width=701px}

<span id="page-251"></span>

## 8.7.9.10 Group 5.8.9 Load Drooping

### P 5.8.9.1 Load Drooping Mode

Select the load drooping mode - Only available in FVC+ mode.

|**Default Value:**|0 (Static)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|670|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Static|Simple and robust drooping, but will result in a speed error<br>depending on load.|
|1|Dynamic|This will run at correct speed independent of load, but requires<br>syncroniced start stop to avoid torque deviation between drives.|
|2|Combined|This will run a mix of static and dynamic drooping at low speed,<br>otherwise identical with dynamic.|

### P 5.8.9.2 Load Drooping %

Set the load drooping amount in % of nominal motor speed at nominal load conditions.

|**Default Value:**<br>–|**Parameter Type:**|Range (0 — 1000)|
|---|---|---|
|**Parameter Number:**<br>671|**Unit:**|%|
|**Data Type:**<br>REAL|**Access Type:**|Read/Write|

### P 5.8.9.3 Load Drooping LP Tc

Set the load drooping low pass filter time constant.

|**Default Value:**|5.00|**Parameter Type:**|Range (0.00 — 1000.00)|
|---|---|---|---|
|**Parameter Number:**|672|**Unit:**|ms|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.8.9.4 Load Drooping HP Tc

Set the load drooping high pass filter time constant. Only active in dynamic drooping mode.

|**Default Value:**|1000.00|**Parameter Type:**|Range (0.00 — 100000.00)|
|---|---|---|---|
|**Parameter Number:**|673|**Unit:**|ms|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.8.9.5 Drooping Removal Mode

Select the drooping removal mode.

|**Default Value:**|0 (Constant droop)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|4581|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

<span id="page-252"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Constant droop|If Constant Droop is selected drooping removal functionality<br>is disabled. Speed could be even reduced to opposite speed<br>direction.|
|1|Below removal frequency|Drooping gain is reduced from removal frequency to zero. This<br>mode protects from running opposite speed direction.|
|2|Linear below nom. speed|Drooping gain is reduced linear from nominal motor frequency to<br>zero.|

### P 5.8.9.6 Drooping Removal Transition Speed

Set the drooping removal transition speed.

|**Default Value:**|1|**Parameter Type:**|Range (0.001 — 1000)|
|---|---|---|---|
|**Parameter Number:**|4582|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.8.9.15 Enhanced Static Part

Set the % of static drooping at speeds lower than the value set in "5.8.9.16 Enhanced Lower Transition Speed". 0% means dynamic drooping only and 100% static drooping only.

|**Default Value:**|1.5|**Parameter Type:**|Range (0 — 100)|
|---|---|---|---|
|**Parameter Number:**|675|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.8.9.16 Enhanced Lower Transition Speed

Set the speed at which transition from combined static and dynamic drooping to dynamic drooping only starts.

|**Default Value:**|589.999|**Parameter Type:**|Range (0 — \*)|
|---|---|---|---|
|**Parameter Number:**|676|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.8.9.17 Enhanced Higher Transition Speed

Set the speed at which the transition from combined static and dynamic drooping to dynamic drooping only is complete.

|**Default Value:**|590|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|677|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## 8.7.9.11 Group 5.8.11 Auto Tuning

### P 5.8.11.1 Speed Controller Auto Tuning

Enables the auto tuning of the speed controller. Auto tuning is started when the value of the parameter "5.3.2.4 System Inertia" is changed and unequal to "0".

|**Default Value:**|False|**Parameter Type:**|Selection|
|---|---|---|---|

<span id="page-253"></span>

|**Parameter Number:**|4546|**Unit:**|–|
|---|---|---|---|
|**Data Type:**|BOOL|**Access Type:**|Read/Conditional Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Disabled|Disables the function.|
|1|Enabled|Enables the function.|

### P 5.8.11.2 Auto Tuning Bandwidth

Set the auto tuning bandwidth. A higher value leads to a faster response to speed or reference changes.

|**Default Value:**|100|**Parameter Type:**|Range (0 — 1000)|
|---|---|---|---|
|**Parameter Number:**|4547|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.8.11.3 System Friction

Set the total system friction in % of the nominal motor torque at nominal motor speed.

|**Default Value:**|–|**Parameter Type:**|Range (0 — 100)|
|---|---|---|---|
|**Parameter Number:**|4548|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

<span id="page-254"></span>
