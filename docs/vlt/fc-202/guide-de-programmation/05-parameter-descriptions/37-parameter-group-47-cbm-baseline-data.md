# 5.37 Parameter Group 47- CBM Baseline Data

## 5.37.1 47-0* History

The parameters in this group hold the baseline history of start and stop timestamps of the active and previous baseline.

### 47-00 Actual Start Time

|**Default value:**|Size related|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|TimeOfDay|**Change during operation:**|True|

This parameter shows a timestamp of when the actual baseline capturing was started.

### 47-01 Actual Time Stop

|**Default value:**|Size related|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|TimeOfDay|**Change during operation:**|True|

This parameter shows a timestamp of when the actual baseline capturing was stopped.

<span id="page-679"></span>

### 47-02 Previous Start Time

|**Default value:**|Size related|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|TimeOfDay|**Change during operation:**|True|

This parameter shows a timestamp of when the previous baseline capturing was started.

### 47-03 Previous Stop Time

|**Default value:**|Size related|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|TimeOfDay|**Change during operation:**|True|

This parameter shows a timestamp of when the previous baseline capturing was stopped.

## 5.37.2 47-0* Speeds

The parameters in this group show the baseline speed points of active and previous baseline data.

### 47-04 Actual Speed

|**Default value:**|0 RPM|**Parameter type:**|Readout, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|67|
|**Change during**|True|||
|**operation:**||||

This parameter shows the baseline speed points of the actual baseline data captured.

### 47-05 Previous Speed

|**Default value:**|0 RPM|**Parameter type:**|Readout, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|67|
|**Data type:**|Uint16|**Change during operation:**|True|

This parameter shows the baseline speed points of the previous baseline data captured.

## 5.37.3 47-0* Stator

### 47-06 Actual Max

|**Default value:**|0%|**Parameter type:**|Readout, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|True|

This parameter shows the maximum stator winding readings for the active baseline.

### 47-07 Actual Mean + 3 Std. Dev.

|**Default value:**|0%|**Parameter type:**|Readout, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|True|

<span id="page-680"></span>

This parameter shows the mean and 3 standard deviations of stator winding readings for the active baseline.

### 47-08 Actual Mean

|**Default value:**|0%|**Parameter type:**|Readout, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**<br>his parameter shows|Uint16<br>the average of stator winding|**Change during operation:**<br>readings for the active baseline.|True|
|**7-09 Actual Min**<br>**Default value:**|0%|**Parameter type:**|Readout, Array [20]|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|True|

This parameter shows the average of stator winding readings for the active baseline.

### 47-09 Actual Min

The parameter shows the minimum value of motor stator windings for active baseline.

### 47-10 Actual Counter

|**Default value:**|0|**Parameter type:**|Readout, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|False|

The parameter shows the active minutes to capture monitoring values for speed points.

### 47-11 Previous Max

|**Default value:**|0%|**Parameter type:**|Readout, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|True|

This parameter shows the maximum stator winding readings for the previous baseline.

### 47-12 Previous Mean + 3 Std. Dev.

|**Default value:**|0%|**Parameter type:**|Readout, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|True|

This parameter shows the mean and 3 standard deviations of stator winding readings for the previous baseline.

### 47-13 Previous Mean

|**Default value:**|0%|**Parameter type:**|Readout, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|True|

This parameter shows the average of stator winding readings for the previous baseline.

### 47-14 Previous Min

|**Default value:**<br>0%|**Parameter type:**|Readout, Array [20]|
|---|---|---|

<span id="page-681"></span>

|**Setup:**|All setups|**Conversion index:**|-2|
|---|---|---|---|
|**Data type:**<br>he parameter show<br>**7-15 Previous C**|Uint16<br>s the minimum value of motor<br>**ounter**|**Change during operation:**<br>stator windings for previous baseline.|True|
|**Default value:**|0|**Parameter type:**|Readout, Array [20]|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|False|

The parameter shows the minimum value of motor stator windings for previous baseline.

### 47-15 Previous Counter

The parameter shows the previous minutes to capture monitoring values for speed points.

## 5.37.4 47-1* Stator Res. Active

### 47-16 Actual Max

|**Default value:**|0%|**Parameter type:**|Readout, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|False|

This parameter shows the active stator resistance.

### 47-17 Actual Mean + 3 Std. Dev.

|**Default value:**|0%|**Parameter type:**|Readout, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|False|

This parameter shows the mean and 3 standard deviations of stator resistance readings for the active baseline.

### 47-18 Actual Mean

|**Default value:**|0%|**Parameter type:**|Readout, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|False|

Shows the mean of stator resistance recordings for active load in the active baseline.

### 47-19 Actual Min

|**Default value:**|0%|**Parameter type:**|Readout, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|False|

Shows the minimum of all stator resistance recordings for active load in the active baseline.

### 47-20 Previous Max

|**Default value:**|0%|**Parameter type:**|Readout, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|False|

<span id="page-682"></span>

This parameter shows the maximum stator resistance readings for the previous baseline.

### 47-21 Previous Mean + 3 Std. Dev.

|**Default value:**|0%|**Parameter type:**|Readout, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|False|

This parameter shows the mean and 3 standard deviations of stator resistance readings for the previous baseline.

### 47-22 Previous Mean

|**Default value:**|0%|**Parameter type:**|Readout, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|False|

This parameter shows the average of stator resistance readings for the previous baseline.

### 47-23 Previous Min

|**Default value:**|0%|**Parameter type:**|Readout, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|False|

The parameter shows the minimum value of motor stator resistance for previous baseline.

## 5.37.5 47-2* Stator Res. Load

### 47-24 Actual Max

|**Default value:**|0%|**Parameter type:**|Readout, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|False|

This parameter shows the maximum load dependent stator resonance. An indexed parameter with 20 pointers showing stator resonance load recordings from minimum to maximum.

### 47-25 Actual Mean + 3 Std. Dev.

|**Default value:**|0%|**Parameter type:**|Readout, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|False|

This parameter shows the average and standard deviation of the stator resonance load recordings for the active baseline.

### 47-26 Actual Mean

|**Default value:**|0%|**Parameter type:**|Readout, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|False|

This parameter shows the average of the stator resonance load recordings for the active baseline.

<span id="page-683"></span>

### 47-27 Actual Min

|**Default value:**|0%|**Parameter type:**|Readout, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|False|

This parameter shows the minimum value of the stator resonance load recordings for the active baseline.

### 47-28 Previous Max

|**Default value:**|0%|**Parameter Type:**|Readout, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|False|

This parameter shows the maximum stator resonance readings for the previous baseline.

### 47-29 Previous Mean + 3 Std. Dev.

|**Default value:**|0%|**Parameter type:**|Readout, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|False|

This parameter shows the mean and 3 standard deviations of stator resonance readings for the previous baseline.

### 47-30 Previous Mean

|**Default value:**|0%|**Parameter type:**|Readout, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|False|

This parameter shows the average of stator resonance readings for the previous baseline.

### 47-31 Previous Min

|**Default value:**|0%|**Parameter type:**|Readout, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|False|

The parameter shows the minimum value of motor stator resonance for the previous baseline.

## 5.37.6 47-3* Load

### 47-32 Actual Max

|**Default value:**|0%|**Parameter type:**|Readout, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|False|

This parameter shows the maximum positive load envelope recordings for the active baseline. An indexed parameter with 20 pointers of positive load envelope recordings with minimum to maximum.

<span id="page-684"></span>

### 47-33 Actual Mean + 3 Std. Dev.

|**Default value:**|0%|**Parameter type:**|Readout, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|False|

This parameter shows the active mean and 3 standard deviation of load envelope recordings for active baseline.

### 47-34 Actual Mean

|**Default value:**|0%|**Parameter type:**|Readout, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|False|

This parameter shows the active mean of load envelope recordings for the active baseline.

### 47-35 Actual Mean - 3 Std. Dev.

|**Default value:**|0%|**Parameter type:**|Readout, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|False|

This parameter shows the active mean minus 3 standard deviation of load envelope recordings for the active baseline.

### 47-36 Actual Min

|**Default value:**|0%|**Parameter type:**|Readout, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|False|

This parameter shows the minimum value of load envelope recordings for the active baseline.

### 47-37 Actual Counter

|**Default value:**|0|**Parameter type:**|Readout, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|False|

The parameter shows the active minutes to capture monitoring values for load envelope.

### 47-38 Previous Max

|**Default value:**|0%|**Parameter type:**|Readout, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|False|

This parameter shows the maximum value for load envelope readings for the previous baseline.

### 47-39 Previous Mean + 3 Std. Dev.

|**Default value:**|0%|**Parameter type:**|Readout, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Converison index:**|-2|

![](../_img/p0684-21.png){width=701px}

<span id="page-685"></span>

|**Data type:**|Uint16|**Change during operation:**|False|
|---|---|---|---|
|his parameter sho<br>**7-40 Previous M**<br>**Default value:**|ws the mean and 3 standard deviat<br>**ean**<br>0%|ions of load envelope readings for the previou<br>**Parameter type:**|s baseline.<br>Readout, Array [20]|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**<br>his parameter sho<br>**7-41 Previous M**|Uint16<br>ws the average of load envelope re<br>**ean - 3 Std. Dev.**|**Change during operation:**<br>adings for the previous baseline.|False|
|**Default value:**|0%|**Parameter type:**|Readout, Array [20]|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|False|

This parameter shows the mean and 3 standard deviations of load envelope readings for the previous baseline.

### 47-40 Previous Mean

This parameter shows the average of load envelope readings for the previous baseline.

### 47-41 Previous Mean - 3 Std. Dev.

This parameter shows the mean minus 3 standard deviations of load envelope readings for the previous baseline.

### 47-42 Previous Min

|**Default value:**|0%|**Parameter type:**|Readout, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|False|

The parameter shows the minimum value of load envelope for the previous baseline.

### 47-43 Previous Counter

|**Default value:**|0|**Parameter type:**|Readout, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|False|

The parameter shows the previous minutes to capture monitoring values for load envelope.

## 5.37.7 47-4* Sensor 1

### 47-44 Actual Max

|**Default value:**|0%|**Parameter type:**|Readout, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|False|

This parameter shows the maximum recordings from vibration sensors for the active baseline.

### 47-45 Actual Mean + 3 Std. Dev.

|**Default value:**|0%|**Parameter type:**|Readout, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|False|

<span id="page-686"></span>

This parameter shows the average and 3 standard deviations for upper threshold of recordings from vibration sensors for active baseline.

### 47-46 Actual Mean

|**Default value:**|0%|**Parameter type:**|Readout, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|False|

This parameter shows the average value of recordings from vibration sensors for the active baseline.

### 47-47 Actual Min

|**Default value:**|0%|**Parameter type:**|Readout, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|False|

This parameter shows the minimum value of recordings from vibration sensors for the active baseline.

### 47-48 Actual Counter

|**Default value:**|0|**Parameter type:**|Readout, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|False|

The parameter shows the active minutes to capture monitoring values for Sensor 1.

### 47-49 Previous Max

|**Default value:**|0%|**Parameter type:**|Readout, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|False|

This parameter shows the maximum value for Sensor 1 readings for the previous baseline.

### 47-50 Previous Mean + 3 Std. Dev.

|**Default value:**|0%|**Parameter type:**|Readout, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|False|

This parameter shows the mean and 3 standard deviations of Sensor 1 readings for the previous baseline.

### 47-51 Previous Mean

|**Default value:**|0%|**Parameter type:**|Readout, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|False|

This parameter shows the average of Sensor 1 readings for the previous baseline.

### 47-52 Previous Min

|**Default value:**<br>0%|**Parameter type:**|Readout, Array [20]|
|---|---|---|

<span id="page-687"></span>

|**Setup:**|All setups|**Conversion index:**|-2|
|---|---|---|---|
|**Data type:**<br>he parameter show<br>**7-53 Previous C**|Uint16<br>s the minimum value of Sensor 1 for the<br>**ounter**|**Change during operation:**<br>previous baseline.|False|
|**Default value:**|0|**Parameter type:**|Readout, Array [20]|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|False|

The parameter shows the minimum value of Sensor 1 for the previous baseline.

### 47-53 Previous Counter

The parameter shows the previous minutes to capture monitoring values for Sensor 1.

## 5.37.8 47-5* Sensor 2

### 47-54 Actual Max

|**Default value:**|0%|**Parameter type:**|Readout, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|False|

This parameter shows the maximum recordings from vibration sensors for the active baseline.

### 47-55 Actual Mean + 3 Std. Dev.

|**Default value:**|0%|**Parameter type:**|Readout, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|False|

This parameter shows the average and 3 standard deviations for upper threshold of recordings from vibration sensors for active baseline.

### 47-56 Actual Mean

|**Default value:**|0%|**Parameter type:**|Readout, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|False|

Shows the average value of recordings from vibration sensors for active baseline.

### 47-57 Actual Min

|**Default value:**|0%|**Parameter type:**|Readout, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|False|

This parameter shows the minimum value of recordings from vibration sensors for active baseline.

### 47-58 Actual Counter

|**Default value:**|0|**Parameter type:**|Readout, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|False|

<span id="page-688"></span>

The parameter shows the active minutes to capture monitoring values for Sensor 2.

### 47-59 Previous Max

|**Default value:**|0%|**Parameter type:**|Readout, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|False|

This parameter shows the maximum value for Sensor 2 readings for the previous baseline.

### 47-60 Previous Mean + 3 Std. Dev.

|**Default value:**|0%|**Parameter type:**|Readout, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|False|

This parameter shows the mean and 3 standard deviations of Sensor 2 readings for the previous baseline.

### 47-61 Previous Mean

|**Default value:**|0%|**Parameter type:**|Readout, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|False|

This parameter shows the average of Sensor 2 readings for the previous baseline.

### 47-62 Previous Min

|**Default value:**|0%|**Parameter type:**|Readout, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|False|

The parameter shows the minimum value of Sensor 2 for the previous baseline.

### 47-63 Previous Counter

|**Default value:**|0|**Parameter type:**|Readout, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|False|

The parameter shows the previous minutes to capture monitoring values for Sensor 2.

## 5.37.9 47-6* Sensor 3

### 47-64 Actual Max

|**Default value:**|0%|**Parameter type:**|Readout, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|False|

This parameter shows the maximum recordings from vibration sensors for the active baseline.

<span id="page-689"></span>

### 47-65 Actual Mean + 3 Std. Dev.

|**Default value:**|0%|**Parameter type:**|Readout, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|False|

This parameter shows the average and 3 standard deviations for upper threshold of recordings from vibration sensors for active baseline.

### 47-66 Actual Mean

|**Default value:**|0%|**Parameter type:**|Readout, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|False|

Shows the average value of recordings from vibration sensors for active baseline.

### 47-67 Actual Min

|**Default value:**|0%|**Parameter type:**|Readout, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|False|

This parameter shows the minimum value of recordings from vibration sensors for active baseline.

### 47-68 Actual Counter

|**Default value:**|0|**Parameter type:**|Readout, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|False|

The parameter shows the active minutes to capture monitoring values for Sensor 3.

### 47-69 Previous Max

|**Default value:**|0%|**Parameter type:**|Readout, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|False|

This parameter shows the maximum value for Sensor 3 readings for the previous baseline.

### 47-70 Previous Mean + 3 Std. Dev.

|**Default value:**|0%|**Parameter type:**|Readout, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|False|

This parameter shows the mean and 3 standard deviations of Sensor 3 readings for the previous baseline.

### 47-71 Previous Mean

|**Default value:**|0%|**Parameter type:**|Readout,|Array [20]|
|---|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2||

![](../_img/p0689-21.png){width=701px}

<span id="page-690"></span>

|**Data type:**<br>his parameter shows t<br>**7-72 Previous Min**|Uint16<br>**Change during operation:**<br>he average of Sensor 3 readings for the previous baseline.|False|
|---|---|---|
|**Default value:**|0%<br>**Parameter type:**|Readout, Array [20]|
|**Setup:**|All setups<br>**Conversion index:**|-2|
|**Data type:**|Uint16<br>**Change during operation:**|False|

This parameter shows the average of Sensor 3 readings for the previous baseline.

### 47-72 Previous Min

The parameter shows the minimum value of Sensor 3 for the previous baseline.

### 47-73 Previous Counter

|**Default value:**|0|**Parameter type:**|Readout, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|False|

The parameter shows the previous minutes to capture monitoring values for Sensor 3.

## 5.37.10 47-7* Sensor 4

### 47-74 Actual Max

|**Default value:**|0%|**Parameter type:**|Readout, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|False|

This parameter shows the maximum recordings from vibration sensors for the active baseline.

### 47-75 Actual Mean + 3 Std. Dev.

|**Default value:**|0%|**Parameter type:**|Readout, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|False|

This parameter shows the average and 3 standard deviations for upper threshold of recordings from vibration sensors for active baseline.

### 47-76 Actual Mean

|**Default value:**|0%|**Parameter type:**|Readout, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|False|

Shows the average value of recordings from vibration sensors for active baseline.

### 47-77 Actual Min

|**Default value:**|0%|**Parameter type:**|Readout, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|False|

<span id="page-691"></span>

This parameter shows the minimum value of recordings from vibration sensors for active baseline.

### 47-78 Actual Counter

|**Default value:**|0|**Parameter type:**|Readout, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|False|

The parameter shows the active minutes to capture monitoring values for Sensor 4.

### 47-79 Previous Max

|**Default value:**|0%|**Parameter type:**|Readout, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|False|

This parameter shows the maximum value for Sensor 4 readings for the previous baseline.

### 47-80 Previous Mean + 3 Std. Dev.

|**Default value:**|0%|**Parameter type:**|Readout, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|False|

This parameter shows the mean and 3 standard deviations of Sensor 4 readings for the previous baseline.

### 47-81 Previous Mean

|**Default value:**|0%|**Parameter type:**|Readout, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|False|

This parameter shows the average of Sensor 4 readings for the previous baseline.

### 47-82 Previous Min

|**Default value:**|0%|**Parameter type:**|Readout, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|False|

The parameter shows the minimum value of Sensor 4 for the previous baseline.

### 47-83 Previous Counter

|**Default value:**|0|**Parameter type:**|Readout, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|False|

The parameter shows the previous minutes to capture monitoring values for Sensor 4.

<span id="page-692"></span>

## 5.37.11 47-8* Cavitation

### 47-84 Actual Max

|**Default value:**|0%|**Parameter type:**|Readout, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|False|

The parameter shows the maximum value of the actual baseline statistical data captured for cavitation values.

### 47-85 Actual Mean + 3 Std. Dev.

|**Default value:**|0%|**Parameter type:**|Readout, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|False|

The parameter shows the mean + 3 times standard deviation value of the actual baseline statistical data captured for cavitation values.

### 47-86 Actual Mean

|**Default value:**|0%|**Parameter type:**|Readout, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|False|

The parameter shows the mean value of the actual baseline statistical data captured for cavitation values.

### 47-87 Actual Min

|**Default value:**|0%|**Parameter type:**|Readout, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|False|

The parameter shows the minimum value of the actual baseline statistical data captured for cavitation values.

### 47-88 Actual Counter

|**Default value:**|0|**Parameter type:**|Readout, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|False|

The parameter shows the online baseline count for the actual baseline data for cavitation values.

### 47-89 Previous Max

|**Default value:**|0%|**Parameter type:**|Readout, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|False|

The parameter shows the maximum value of the previous baseline statistical data captured for cavitation values.

### 47-90 Previous Mean + 3 Std. Dev.

|**Default value:**<br>0%|**Parameter type:**|Readout, Array [20]|
|---|---|---|

<span id="page-693"></span>

|**Setup:**|All setups|**Conversion index:**|-2|
|---|---|---|---|
|**Data type:**<br>he parameter sho<br>**7-91 Previous M**|Uint16<br>ws the mean + 3 standard deviat<br>**ean**|**Change during operation:**<br>ion value of the previous baseline statistical data|False<br>captured for cavitation|
|**Default value:**|0%|**Parameter type:**|Readout, Array [20]|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|False|

The parameter shows the mean + 3 standard deviation value of the previous baseline statistical data captured for cavitation values.

### 47-91 Previous Mean

The parameter shows the mean value of the previous baseline statistical data captured for cavitation values.

### 47-92 Previous Min

|**Default value:**|0%|**Parameter type:**|Readout, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|False|

The parameter displays the minimum value of the previous baseline statistical data captured for cavitation values.

### 47-93 Previous Counter

|**Default value:**|0|**Parameter type:**|Readout, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|False|

The parameter shows the online baseline for the previous baseline data for cavitation values.

## 5.37.12 47-9* Min Max Speed

### 47-95 Actual Min Speed

|**Default value:**|0 RPM|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|67|
|**Data type:**|Uint16|**Change during operation:**|True|

This parameter shows the minimum speed of the actual baseline data.

### 47-96 Actual Max Speed

|**Default value:**|0 RPM|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|67|
|**Data type:**|Uint16|**Change during operation:**|True|

This parameter shows the maximum speed of the actual baseline data.

### 47-97 Previous Min Speed

|**Default value:**|0 RPM|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|67|
|**Data type:**|Uint16|**Change during operation:**|True|

![](../_img/p0693-20.png){width=701px}

<span id="page-694"></span>

This parameter shows the minimum speed of the previous baseline data.

### 47-98 Previous Max Speed

|**Default value:**|0 RPM|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|67|
|**Data type:**|Uint16|**Change during operation:**|True|

This parameter shows the maximum speed of the previous baseline data.
