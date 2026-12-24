# 6.5.10 3-9* Digital Pot.Meter

The digital potentiometer enables increase or decrease of the actual reference by adjusting the setup of the digital inputs using the functions increase, decrease, or clear. To activate the function, set at least 1 digital input to increase or decrease.

![](../../_img/p0174-07.png){width=682px}

*Figure 59: Increase Actual Reference*

**Figure 60: Increase/Decrease Actual Reference**

## 3-90 Step Size

|**Default value:**|0.10%|**Parameter type:**|Range, 0.01 - 200%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|True|

Enter the increment size required for increase/decrease as a percentage of the synchronous motor speed, ns. If increase/decrease is activated, the resulting reference is increased or decreased by the value set in this parameter.

## 3-91 Ramp Time

|**Default value:**|1 s|**Parameter type:**|Range, 0 - 3600 s|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint32|**Change during operation:**|True|

![](../../_img/p0174-14.png){width=701px}

<span id="page-175"></span>

Enter the ramp time, that is the time for adjustment of the reference 0–100% of the specified digital potentiometer function (increase, decrease, or clear). If increase/decrease is activated for longer than the ramp delay period specified in parameter 3-95 Ramp Delay, the actual reference is ramped up/down according to this ramp time. The ramp time is defined as the time used to adjust the reference by the step size specified in parameter 3-90 Step Size.

## 3-92 Power Restore

|**Default value:**|[0] Off|**Parameter type:**<br>Option|
|---|---|---|
|**Setup:**|All setups|**Conversion index:**<br>–|
|**Data type:**|Uint8|**Change during operation:**<br>True|
|**Option**|**Name**|**Description**|
|[0]*|Off|Resets the digital potentiometer reference to 0% after power-up.|
|[1]|On|Restores the most recent digital potentiometer reference at<br>power-up.|

## 3-93 Maximum Limit

|**Default value:**|100%|**Parameter type:**|Range, -200 - 200%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int16|**Change during operation:**|True|

Set the maximum allowed value for the resulting reference. This is recommended if the digital potentiometer is used for fine-tuning of the resulting reference.

## 3-94 Minimum Limit

|**Default value:**|-100%|**Parameter type:**|Range, -200 - 200%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int16|**Change during operation:**|True|

Set the minimum allowed value for the resulting reference. This is recommended if the digital potentiometer is used for fine-tuning of the resulting reference.

## 3-95 Ramp Delay

|**Default value:**|Size related|**Parameter type:**|Range, 0 - 0|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|TimD|**Change during operation:**|True|

Enter the delay required from activation of the digital potentiometer function until the drive starts to ramp the reference. With a delay of 0 ms, the reference starts to ramp when increase/decrease is activated. See also parameter 3-91 Ramp Time.

<span id="page-176"></span>
