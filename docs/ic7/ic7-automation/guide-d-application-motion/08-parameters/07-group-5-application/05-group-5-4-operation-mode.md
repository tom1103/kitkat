# 8.7.5 Group 5.4 Operation Mode

## 8.7.5.1 Group 5.4.1 Operation Mode Status

### P 5.4.1.1 Active Operation Mode

Shows the active operation mode.

|**Default Value:**|NA|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|3460|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read Only|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Speed Control||
|1|Torque control|The drive controls the motor torque.|
|3|Position Control||
|4|Homing Mode||
|5|Gear control||

## 8.7.5.2 Group 5.4.2 Settings

### P 5.4.2.16 Operation Mode

Select the drive operation mode.

|**Default Value:**|0 (Speed control)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2500|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Speed control|The drive controls the motor speed.|
|1|Torque control|The drive controls the motor torque.|
|3|Position control||
|5|Gear control||

### P 5.4.2.22 Alternative Operation Mode Input

Select the digital input terminal for activating the alternative operation mode.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|

<span id="page-201"></span>

|**Parameter Number:**|3469|**Unit:**|–|
|---|---|---|---|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

## P 5.4.2.23 Alternative Operation Mode

Select the alternative operation mode. This mode is used if the alternative operation mode input is active.

|**Default Value:**|0 (Speed control)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|3465|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Speed control|The drive controls the motor speed.|
|1|Torque control|The drive controls the motor torque.|
|3|Position control||
|5|Gear control||
