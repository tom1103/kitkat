# 5.29 Parameter Group 31- Bypass Option

Parameter group for configuring the electronically controlled bypass option board, VLT® Bypass Option MCO 104.

<span id="page-594"></span>

### 31-00 Bypass Mode

|**Default value:**|[0] Drive|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**<br>elect the bypass o<br>**Option**|Uint8<br>perating mode.<br>**Name**|**Change during operation:**<br>**Description**|True|
|[0]*<br>[1]<br>**1-01 Bypass Sta**<br>**Default value:**|Drive<br>Bypass<br>**rt Time Delay**<br>30 s|The drive operates the motor.<br>The motor is operated at full sp<br>**Parameter type:**|eed during bypas<br>Range, 0 - 60 s|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

Select the bypass operating mode.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Drive|The drive operates the motor.|
|[1]|Bypass|The motor is operated at full speed during bypass mode.|

### 31-01 Bypass Start Time Delay

Setting the time delay to pass from the bypass receives a run command until it starts the motor at full speed. A countdown timer shows the remaining time.

### 31-02 Bypass Trip Time Delay

|**Default value:**|0 s|**Parameter type:**|Range, 0 - 300 s|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

Setting the time delay to pass from the drive experiences an alarm that stops it and until the motor is automatically switched to bypass control. If the delay is set to 0, a drive alarm does not automatically switch the motor to bypass control.

### 31-03 Test Mode Activation

|**Default value:**|[0] Disabled|**Parameter type:**<br>Option|
|---|---|---|
|**Setup:**|All setups|**Conversion index:**<br>–|
|**Data type:**|Uint8|**Change during operation:**<br>True|
|**Option**|**Name**|**Description**|
|[0]*|Disabled|Test mode is disabled.|
|[1]|Enabled|The motor runs in bypass while the drive can be tested into an<br>open circuit. In this mode, keypad does not control start/stop of<br>bypass.|

### 31-10 Bypass Status Word

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|74|
|**Data type:**|V2|**Change during operation:**|False|

View the status of the bypass as a hexadecimal value.

<span id="page-595"></span>

### 31-11 Bypass Running Hours

|**Default value:**|0 h|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|74|
|**Data type:**|Uint32|**Change during operation:**|False|

View the number of hours in which the motor has run in bypass mode. The counter can be reset in parameter 15-07 Reset Running Hours Counter. The value is saved when the drive is turned off.

### 31-19 Remote Bypass Activation

|**Default value:**|[0] Disabled|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|
|**Option**|**Name**|**Description**||
|[0]*|Disabled|||
|[1]|Enabled|||
