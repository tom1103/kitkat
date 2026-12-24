# 8.7.19 Group 5.19 Superimposed

## 8.7.19.1 Group 5.19.1 Superimposed Status

### P 5.19.1.1 Superimposed Status

Shows the status of the superimposed movements.

|**Default Value:**|NA|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|833|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read Only|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Idle||
|1|Active||
|2|Done|FeatureStatusDoneText.|
|3|Error|FeatureStatusErrorText.|
|4|Aborted|FeatureStatusAbortedText.|

### P 5.19.1.2 Superimposed Active Output

Select a digital output to signal that a superimposed movement is on going.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>828|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.19.1.3 Superimposed Target Reached Output

Select a digital output to signal that the superimposed movement is completed.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>829|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.19.1.4 Superimposed Error Output

Select a digital output to signal that the superimposed movement is incomplete due to an error.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|830|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

![](../../_img/p0310-19.png){width=701px}

<span id="page-311"></span>

### P 5.19.1.5 Superimposed Aborted Output

Select a digital output to signal that the superimposed movement was aborted.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|831|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.19.1.6 Superimposed Actual Distance

Shows the actual covered distance of an active superimposed movement. The value is reset a every start of a superimposed movement.

|**Default Value:**|NA|**Parameter Type:**|Range (-2147483648 —|
|---|---|---|---|
||||2147483647)|
|**Parameter Number:**|9013|**Unit:**|CustomPositionUnit|
|**Data Type:**|DINT|**Access Type:**|Read Only|

### P 5.19.1.7 Superimposed Actual Distance Output

Select an analog output to represent the actual covered distance of an active superimposed movement. The signal is scaled between Min. Position Limit and Max. Position Limit.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>9014|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.19.1.8 Superimposed Speed Difference Scaled

Shows the set speed reference for superimposed movement in position units per second.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — 16777216)|
|---|---|---|---|
|**Parameter Number:**|832|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 5.19.1.9 Superimposed Acceleration

Shows the set acceleration for superimposed movement in position units per second².

|**Default Value:**|NA|**Parameter Type:**|Range (0 — 16777216)|
|---|---|---|---|
|**Parameter Number:**|820|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read Only|

<span id="page-312"></span>

### P 5.19.1.10 Superimposed Deceleration

Shows the set deceleration for superimposed movement in position units per second².

|**Default Value:**|NA|**Parameter Type:**|Range (0 — 16777216)|
|---|---|---|---|
|**Parameter Number:**|821|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 5.19.1.11 Superimposed Accumulated Distance

Shows the accumulated distance of the superimposed movement.

|**Default Value:**|NA|**Parameter Type:**|Range (-2147483648 —|
|---|---|---|---|
||||2147483647)|
|**Parameter Number:**|9019|**Unit:**|CustomPositionUnit|
|**Data Type:**|DINT|**Access Type:**|Read Only|

## 8.7.19.2 Group 5.19.2 Configuration

### P 5.19.2.1 Superimposed Start Input

Select a digital input for starting the configured superimposed movement.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|827|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.19.2.2 Superimposed Mode

Select the starting point for the superimposed distance.

|**Default Value:**|1 (Additive to Covered Distance)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|825|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**||
|---|---|---|---|
|0|Additive to Previous Target|Distance is added to the previous superimposed target even if the<br>target is not yet reached.||
|1|Additive to Covered Distance|Distance is added to the actual position, meaning that the target<br>of an ongoing superimposed movement is replaced by the new<br>target.||
|2|Absolute|Distance is used as the absolute target, relative to the starting<br>point of the first superimposed movement since the underlying<br>movement was started.||

P 5.19.2.4 Superimposed Speed Difference

<span id="page-313"></span>

Set the speed reference for the superimposed motion which is added to the actual speed of the underlying motion.

|**Default Value:**|10|**Parameter Type:**|Range (0.000000001 —|
|---|---|---|---|
||||16777216)|
|**Parameter Number:**|823|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.19.2.5 Superimposed Distance

Set the distance for the superimposed movement in position units.

|**Default Value:**|50|**Parameter Type:**|Range (-16777216 — 16777216)|
|---|---|---|---|
|**Parameter Number:**|824|**Unit:**|CustomPositionUnit|
|**Data Type:**|DINT|**Access Type:**|Read/Write|

### P 5.19.2.6 Superimposed Ramp Selection

Select the set of ramp type and ramp times for the superimposed movement.

|**Default Value:**|0 (Ramp 1)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|796|**Unit:**|–|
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
