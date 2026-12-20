# 5.31 Parameter Group 35- Sensor Input Option

## 5.31.1 35-0* Temp. Input Mode (MCB 114)

### 35-00 Term. X48/4 Temperature Unit

|**Default value:**|[60] °C|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the unit to be used with temperature input X48/4 settings and readouts.

|**Option**|**Name**|**Description**|
|---|---|---|
|[60]*|°C||
|[160]|°F||

![](../_img/p0598-17.png){width=362px}

### 35-01 Term. X48/4 Input Type

|**Default value:**|[0] Not connected|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

<span id="page-599"></span>

View the temperature sensor type detected at input X48/4.

|**Index**|**Name**|
|---|---|
|[0]*|Not connected|
|[1]|PT100 2-wire|
|[3]|PT1000 2-wire|
|[5]|PT100 3-wire|
|[7]|PT1000 3-wire|

### 35-02 Term. X48/7 Temperature Unit

|**Default value:**|[60] °C|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**<br>elect the unit to be|Uint8<br>used with temperature input X48/7|**Change during operation:**<br>settings and readouts.|True|
|**Option**|**Name**|**Description**||
|[60]*|°C|||
|[160]|°F|||
|**5-03 Term. X48/**<br>**Default value:**|**7 Input Type**<br>[0] Not connected|**Parameter type:**|Readout|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the unit to be used with temperature input X48/7 settings and readouts.

### 35-03 Term. X48/7 Input Type

View the temperature sensor type detected at input X48/7.

|**Option**|**Name**|
|---|---|
|[0]*|Not connected|
|[1]|PT100 2-wire|
|[3]|PT1000 2-wire|
|[5]|PT100 3-wire|
|[7]|PT1000 3-wire|

### 35-04 Term. X48/10 Temperature Unit

|**Default value:**|[60] °C|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the unit to be used with temperature input X48/10 settings and readouts.

|**Option**|**Name**|**Description**|
|---|---|---|
|[60]*|°C||
|[160]|°F||

![](../_img/p0599-13.png){width=701px}

<span id="page-600"></span>

### 35-05 Term. X48/10 Input Type

|**Default value:**|[0] Not connected|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

View the temperature sensor type detected at input X48/10.

|**Option**|**Name**|
|---|---|
|[0]*|Not connected|
|[1]|PT100 2-wire|
|[3]|PT1000 2-wire|
|[5]|PT100 3-wire|
|[7]|PT1000 3-wire|

### 35-06 Temperature Sensor Alarm Function

|**Default value:**|[5] Stop and trip|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

![](../_img/p0600-07.png){width=362px}

Set the alarm function.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Off||
|[2]|Stop||
|[5]*|Stop and trip||
|[27]|Forced stop and trip||

## 5.31.2 35-1* Temp. Input X48/4 (MCB 114)

### 35-14 Term. X48/4 Filter Time Constant

|**Default value:**|0.005 s|**Parameter type:**|Range, 0.005 - 10 s|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

Enter the filter time constant. This is a first-order digital low-pass filter time constant for suppressing electrical noise in terminal X48/4. A high time constant value improves dampening but also increases the time delay through the filter.

### 35-15 Term. X48/4 Temp. Monitor

|**Default value:**|[0] Disabled|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

This parameter facilitates the possibility of enabling or disabling the temperature monitor for terminal X48/4. Set the temperature limits in parameter 35-16 Term. X48/4 Low Temp. Limit and parameter 35-17 Term. X48/4 High Temp. Limit.

<span id="page-601"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Disabled||
|[1]|Enabled||

## 35-16 Term. X48/4 Low Temp. Limit

|**Default value:**|Size related|**Parameter type:**|Range, -50 - par. 35-17|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int16|**Change during operation:**|True|

Enter the minimum temperature reading that is expected for normal operation of the temperature sensor at terminal X48/4.

## 35-17 Term. X48/4 High Temp. Limit

|**Default value:**|Size related|**Parameter type:**|Range, par. 35-16 - 204|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int16|**Change during operation:**|True|

Enter the maximum temperature reading that is expected for normal operation of the temperature sensor at terminal X48/4.

## 5.31.3 35-2* Temp. Input X48/7 (MCB 114)

## 35-24 Term. X48/7 Filter Time Constant

|**Default value:**|0.005 s|**Parameter type:**|Range, 0.005 - 10 s|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

Enter the filter time constant. This is a first-order digital low-pass filter time constant for suppressing electrical noise in terminal X48/7. A high time constant value improves dampening but also increases the time delay through the filter.

## 35-25 Term. X48/7 Temp. Monitor

|**Default value:**|[0] Disabled|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

This parameter facilitates the possibility of enabling or disabling the temperature monitor for terminal X48/4. Set the temperature limits in parameter 35-26 Term. X48/7 Low Temp. Limit and parameter 35-27 Term. X48/7 High Temp. Limit.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Disabled||
|[1]|Enabled||

## 35-26 Term. X48/7 Low Temp. Limit

|**Default value:**|Size related|**Parameter type:**|Range, -50 - par. 35-27|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int16|**Change during operation:**|True|

<span id="page-602"></span>

Enter the minimum temperature reading that is expected for normal operation of the temperature sensor at terminal X48/7.

## 35-27 Term. X48/7 High Temp. Limit

|**Default value:**|Size related|**Parameter type:**|Range, Par. 35-26 - 204|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int16|**Change during operation:**|True|

Enter the maximum temperature reading that is expected for normal operation of the temperature sensor at terminal X48/7.

## 5.31.4 35-3* Temp. Input X48/10 (MCB 114)

## 35-34 Term. X48/10 Filter Time Constant

|**Default value:**|0.005 s|**Parameter type:**|Range, 0.005 - 10 s|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

Enter the filter time constant. This is a first-order digital low-pass filter time constant for suppressing electrical noise in terminal X48/10. A high time constant value improves dampening but also increases the time delay through the filter.

## 35-35 Term. X48/10 Temp. Monitor

|**Default value:**|[0] Disabled|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

This parameter facilitates the possibility of enabling or disabling the temperature monitor for terminal X48/4. Set the temperature limits in parameter 35-36 Term. X48/10 Low Temp. Limit and parameter 35-37 Term. X48/10 High Temp. Limit.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Disabled||
|[1]|Enabled||

## 35-36 Term. X48/10 Low Temp. Limit

|**Default value:**|Size related|**Parameter type:**|Range, -50 - par. 35-37|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int16|**Change during operation:**|True|

Enter the minimum temperature reading that is expected for normal operation of the temperature sensor at terminal X48/10.

## 35-37 Term. X48/10 High Temp. Limit

|**Default value:**|Size related|**Parameter type:**|Range, par. 35-36 - 204|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int16|**Change during operation:**|True|

Enter the maximum temperature reading that is expected for normal operation of the temperature sensor at terminal X48/10.

<span id="page-603"></span>

## 5.31.5 35-4* Analog Input X48/2 (MCB 114)

## 35-42 Term. X48/2 Low Current

|**Default value:**|4 mA|**Parameter type:**|Range, 0 - 20 mA|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Int32|**Change during operation:**|True|

Enter the current (mA) that corresponds to the low reference value set in parameter 35-44 Term. X48/2 Low Ref./Feedb. Value. The value must be more than 2 mA to activate the live zero timeout function in parameter 6-01 Live Zero Timeout Function.

## 35-43 Term. X48/2 High Current

|**Default value:**|20 mA|**Parameter type:**|Range, 0 - 20 mA|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Int16|**Change during operation:**|True|

Enter the current (mA) that corresponds to the high reference value set in parameter 35-45 Term. X48/2 High Ref./Feedb. Value.

## 35-44 Term. 48/2 Low Ref./Feedb. Value

|**Default value:**|0 ReferenceFeedbackUnit|**Parameter type:**|Range, -999999.999|
|---|---|---|---|
||||- 999999.999|
||||ReferenceFeedbackUnit|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int32|**Change during operation:**|True|

Enter the reference or feedback value (in RPM, Hz, bar, and so on) that corresponds to the voltage or current set in parameter 35-42 Term. X48/2 Low Current.

## 35-45 Term. 48/2 High Ref./Feedb. Value

|**Default value:**|100 ReferenceFeedbackUnit|**Parameter type:**|Range, -999999.999|
|---|---|---|---|
||||- 999999.999|
||||ReferenceFeedbackUnit|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int32|**Change during operation:**|True|

Enter the reference or feedback value (in RPM, Hz, bar, and so on) that corresponds to the voltage or current set in parameter 35-43 Term. X48/2 High Current.

## 35-46 Term. X48/2 Filter Time Constant

|**Default value:**|0.005 s|**Parameter type:**|Range, 0.005 - 10 s|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

Enter the filter time constant. This is a first-order digital low-pass filter time constant for suppressing electrical noise in terminal X48/2. A high time constant value improves dampening but also increases the time delay through the filter.

## 35-47 Term. X48/2 Live Zero

|**Default value:**<br>[1] Enabled|**Parameter type:**|Option|
|---|---|---|

<span id="page-604"></span>

|**Setup:**|All setups|**Conversion index:**|–|
|---|---|---|---|
|**Data type:**|Uint8|**Change during operation:**|True|
|This parameter m<br>**Option**|akes it possible to enable the live zero monitoring.<br>**Name**|**Description**||
|[0]|Disabled|Live zero monitoring is disabled.||
|[1]*|Enabled|Live zero monitoring is enabled.||
