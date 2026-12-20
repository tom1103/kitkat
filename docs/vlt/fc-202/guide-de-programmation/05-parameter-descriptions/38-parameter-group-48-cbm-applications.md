# 5.38 Parameter Group 48- CBM Applications

## 5.38.1 48-0* Cavitation Control

### 48-00 Function

|**Default value:**|[0] Disabled|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Use cavitation control to lower the pump speed if a cavitation warning appears. For standalone operation, set the parameter manually. For remote operation, set the parameter via fieldbus.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Disabled|This selection disables cavitation control.|
|[1]|Enabled|This selection enables cavitation control.|

![](../_img/p0694-11.png){width=362px}

### 48-01 Status

|**Default value:**|[0] Disabled - local|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|

This parameter shows the status of the cavitation controller.

**Table 85: Parameter Index**

|**ID**|**Status value**|**Description**|
|---|---|---|
|[0]|Disabled - local|The cavitation control is disabled by a local command via the LCP<br>or MCT 10.|
|[1]|Disabled - remote|The cavitation control is disabled by a remote command via field-<br>bus.|
|[2]|Enabled - local ref.|The cavitation control is enabled. The drive in hand-on mode and<br>follows the local speed reference as there is no cavitation detected<br>yet.|
|[3]|Enabled - remote ref.|The cavitation control is enabled. The drive is in auto-on mode<br>and follows the remote speed reference as there is no cavitation<br>detected yet.|
|[5]|Standby - drive coasted|The cavitation control is on standby as the drive is coasted. The al-<br>gorithm re-enables itself automatically when the drive is back in<br>normal operation.|

![](../_img/p0694-17.png){width=702px}

<span id="page-695"></span>

|**ID**|**Status value**|**Description**|
|---|---|---|
|[6]|Standby - drive standby|The cavitation control is on standby as the drive is in standby<br>state. The algorithm re-enables itself automatically when the drive<br>is back in normal operation.|
|[7]|Standby - drive off|The cavitation control is on standby as the drive is in off state. The<br>algorithm re-enables itself automatically when the drive is back in<br>normal operation.|
|[8]|Standby - drive alarm|The cavitation control is on standby due to various alarms. The al-<br>gorithm re-enables itself automatically when the drive is back in<br>normal operation.|
|[9]|Standby - BL running|The cavitation control is disabled for the entire duration of the<br>baseline. Allow baseline to finish correctly and perform a proper<br>threshold generation for cavitation. The cavitation control re-en-<br>ables itself automatically when the drive is back in normal opera-<br>tion.|
|[10]|Standby - not in cavit ctrl range|The actual speed is outside the range allowed for cavitation con-<br>trol, which puts the cavitation control in standby.<br>Resolution: The algorithm re-enables itself automatically when the<br>actual speed returns to its baseline range.<br>Alternatively, check if the limits in the following parameters are set<br>correctly:<br>l<br>Parameter48-05 Minimum Speed [RPM]/parameter48-06<br>Minimum Speed [Hz].<br>l<br>Parameter4-11 Motor Speed Low Limit [RPM]/parameter4-12<br>Motor Speed Low Limit [Hz].<br>l<br>Parameter3-02 Minimum Reference.<br>l<br>Parameter45-26 CBM Baseline Min Speed.|
|[11]|Standby - not in BL speed range|The actual speed is outside of the baseline speed range, which<br>puts cavitation control on standby due to lack of cavitation data.<br>Resolution: The algorithm re-enables itself automatically when the<br>actual speed returns into its baseline range.<br>Alternatively, check if the limits in the following parameters are set<br>correctly:<br>l<br>Parameter48-05 Minimum Speed [RPM]/parameter48-06<br>Minimum Speed [Hz].<br>l<br>Parameter4-11 Motor Speed Low Limit [RPM]/parameter4-12<br>Motor Speed Low Limit [Hz].<br>l<br>Parameter3-02 Minimum Reference.<br>l<br>Parameter45-26 CBM Baseline Min Speed.|
|[12]|Standby - other priority task|The application is under an operating condition which requires<br>another function of a higher priority to take control of the pump,<br>for example, jogging, deragging, and dry run. This forces the cavi-<br>tation control into standby mode. The algorithm re-enables itself<br>automatically when the drive returns to normal operation.|

<span id="page-696"></span>

|**ID**|**Status value**|**Description**|
|---|---|---|
|[13]|Ramp down - cavit. detected|Cavitation control lowers the speed because of detecting cavi-<br>tation. The speed decreases according to parameter48-02 Step<br>Change in Speed. The LCP indicates that the speed reference is<br>controlled by cavitation control.<br>Resolution: Verify the reasons for cavitation warnings.|
|[14]|Ramp up - no cavit.|Cavitation control sets the speed towards the actual speed refer-<br>ence since cavitation is no longer present. The actual speed refer-<br>ence can be local or remote. The speed increases according to pa-<br>rameter48-02 Step Change in Speed. The LCP indicates that the<br>speed reference is still controlled by cavitation control.<br>Resolution: Allow sufficient time for cavitation control to reach its<br>actual speed reference.|
|[15]|At min speed - cavit. detected|Cavitation control reached its minimum allowed speed while cav-<br>itation is still present. The cavitation remains at this value for the<br>time that cavitation persists. The LCP indicates that the speed ref-<br>erence is controlled by cavitation control.<br>Resolution: Verify the reasons for cavitation warnings. Alterna-<br>tively, check if the speed limit is set correctly.|
|[16]|At no return speed|Cavitation control avoided cavitation by lowering the speed and<br>stays at the actual speed because parameter48-04 Return to<br>Referenceis set to[0] No. The LCP indicates that the speed refer-<br>ence is controlled by cavitation control.<br>Resolution: Verify the reasons for cavitation warnings. Alterna-<br>tively, check if the parameter is set correctly.|

### 48-02 Step Change in Speed

|**Default value:**|3%|**Parameter type:**|Range, 0.1 - 20%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Uint8|**Change during operation:**|True|

Set the value of the speed change which the cavitation control performs at each step time. The value is defined in percent of the motor nominal speed set in parameter 1-25 Motor Nominal Speed.

### 48-03 Step Time

|**Default value:**|15 s|**Parameter type:**|Range,|1 - 600 s|
|---|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0||
|**Data type:**|Uint16|**Change during operation:**|True||

Set the discrete periodical control time of the cavitation control. The value must be equal to or greater than any of the timers defined in parameter 46-12.6 Warning S1 Time or parameter 46-11.6 Warning S2 Time.

### 48-04 Return to Reference

|**Default value:**|[1] Yes|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|

![](../_img/p0696-11.png){width=701px}

<span id="page-697"></span>

|**Data type:**|Uint8|**Change during operation:**|True|
|---|---|---|---|
|elect if the cavitati<br>ctual speed refere<br>**Option**|on control should remain at the l<br>nce while continuously checking<br>**Name**|ast speed reference that avoided the cavitation,<br>that the cavitation has disappeared.<br>**Description**|or if it should gradually return to th|
|[0]|No|With this selection, cavitation c<br>speed reference, but remains a<br>avoided the cavitation.|ontrol does not return to the actual<br>t the last speed reference that|
|[1]*<br>**8-05 Minimum**|Yes<br>**Speed [RPM]**|This selection, the cavitation co<br>actual speed reference.|ntrol gradually returns to the|
|**Default value:**|Size related|**Parameter type:**|Range, par. 4-11 - par. 4-13 RPM|
|**Setup:**|All setups|**Conversion index:**|67|
|**Data type:**|Uint16|**Change during operation:**|True|

Select if the cavitation control should remain at the last speed reference that avoided the cavitation, or if it should gradually return to the actual speed reference while continuously checking that the cavitation has disappeared.

### 48-05 Minimum Speed [RPM]

Specify the minimum RPM limit for cavitation control to regulate the speed reference. This value must not be lower than any of the following:

- Parameter 4-11 Motor Speed Low Limit [RPM]

- Parameter 3-02 Minimum Reference

- Parameter 45-26 CBM Baseline Min Speed

### 48-06 Minimum Speed [Hz]

|**Default value:**|Size related|**Parameter type:**|Range, Par. 4-12 - par. 4-14|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Uint16|**Change during operation:**|True|

Specify the minimum Hz limit for cavitation control to regulate the speed reference. This value must not be lower than any of the following:

- Parameter 4-12 Motor Speed Low Limit [Hz]

- Parameter 3-02 Minimum Reference

- Parameter 45-26 CBM Baseline Min Speed
