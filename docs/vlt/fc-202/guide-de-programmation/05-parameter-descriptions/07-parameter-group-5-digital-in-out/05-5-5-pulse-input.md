# 5.7.5 5-5* Pulse Input

The pulse input parameters are used to define an appropriate window for the impulse reference area by configuring the scaling and filter settings for the pulse inputs. Input terminal 29 or 33 acts as frequency reference inputs. Set terminal 29 (parameter 5-13 Terminal 29 Digital Input) or terminal 33 (parameter 5-15 Terminal 33 Digital Input) to [32] Pulse input. If terminal 29 is used as an input, set parameter 5-02 Terminal 29 Mode to [0] Input.

## 5-50 Term. 29 Low Frequency

|**Default value:**|100 Hz|**Parameter type:**|Range, 0 – 110000 Hz|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

Enter the low frequency limit corresponding to the low motor shaft speed (that is low reference value) in parameter _5-52 Term. 29 Low Ref./Feedb. Value_ . Refer to the illustration below.

![](../../_img/p0177-10.png){width=682px}

**Figure 60: Pulse Input**

## 5-51 Term. 29 High Frequency

|**Default value:**|100 Hz|**Parameter type:**|Range, 0 – 110000 Hz|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|

<span id="page-178"></span>

### Data type: Uint32 Change during operation: True

Enter the high frequency limit corresponding to the high motor shaft speed (that is high reference value) in parameter 5-53 Term. 29 High Ref./Feedb. Value.

## 5-52 Term. 29 Low Ref./Feedb. Value

|**Default value:**|0 ReferenceFeedbackUnit|**Parameter type:**|Range, -999999.999 -|
|---|---|---|---|
||||999999.999 Reference-|
||||FeedbackUnit|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Int32|**Change during operation:**|True|

Enter the low reference value limit for the motor shaft speed [RPM]. This is also the lowest feedback value, see also parameter 5-57 Term. 33 Low Ref./Feedb. Value. Set terminal 29 to digital input (parameter 5-02 Terminal 29 Mode = [0] Input (default) and parameter 5-13 Terminal 29 Digital Input = applicable value).

## 5-53 Term. 29 High Ref./Feedb. Value

|**Default value:**|100 ReferenceFeedbackUnit|**Parameter type:**|Range, -999999.999|
|---|---|---|---|
||||- 999999.999|
||||ReferenceFeedbackUnit|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Int32|**Change during operation:**|True|

Enter the high reference value [RPM] for the motor shaft speed and the high feedback value, see also parameter 5-58 Term. 33 High Ref./ Feedb. Value. Select terminal 29 as a digital input (parameter 5-02 Terminal 29 Mode = [0] Input (default) and parameter 5-13 Terminal 29 Digital Input = applicable value).

## 5-54 Pulse Filter Time Constant #29

|**Default value:**|100 ms|**Parameter type:**|Range, 5 - 1000 ms|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Uint16|**Change during operation:**|False|

Enter the pulse filter time constant. The pulse filter dampens oscillations of the feedback signal. If there is much noise in the system this is an advantage. A high time constant value results in better dampening but also increases the time delay through the filter.

## 5-55 Term. 33 Low Frequency

|**Default value:**|100 Hz|**Parameter type:**|Range, 0 - 110000 Hz|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

Enter the low frequency corresponding to the low motor shaft speed (that is low reference value) in parameter 5-57 Term. 33 Low Ref./ Feedb. Value.

## 5-56 Term. 33 High Frequency

|**Default value:**|100 Hz|**Parameter type:**|Range, 0 - 110000 Hz|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

<span id="page-179"></span>

Enter the high frequency corresponding to the high motor shaft speed (that is high reference value) in parameter 5-58 Term. 33 High Ref./Feedb. Value.

## 5-57 Term. 33 Low Ref./Feedb. Value

|**Default value:**|0 ReferenceFeedbackUnit|**Parameter type:**|Range, -999999.999|
|---|---|---|---|
||||- 999999.999|
||||ReferenceFeedbackUnit|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Int32|**Change during operation:**|True|

Enter the low reference value [RPM] for the motor shaft speed. This is also the low feedback value, see also parameter 5-52 Term. 29 Low Ref./Feedb. Value.

## 5-58 Term. 33 High Ref./Feedb. Value

|**Default value:**|100 ReferenceFeedbackUnit|**Parameter type:**|Range, -999999.999|
|---|---|---|---|
||||- 999999.999|
||||ReferenceFeedbackUnit|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Int32|**Change during operation:**|True|

Enter the high reference value [RPM] for the motor shaft speed. See also parameter 5-53 Term. 29 High Ref./Feedb. Value.

## 5-59 Pulse Filter Time Constant #33

|**Default value:**|100 ms|**Parameter type:**|Range, 5 - 1000 ms|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Uint16|**Change during operation:**|False|

**NOTE:** This parameter cannot be adjusted while the motor is running.

Enter the pulse filter time constant. The low-pass filter reduces the influence and dampens oscillations on the feedback signal from the control. This is an advantage if there is a lot of noise in the system.
