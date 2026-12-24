# 8.7.16 Group 5.16 Master

## 8.7.16.1 Group 5.16.1 Master Status

### P 5.16.1.1 Master Position

Shows the actual position of the master in position units.

|**Default Value:**|NA|**Parameter Type:**|Range (-2147483648 —|
|---|---|---|---|
||||2147483647)|
|**Parameter Number:**|350|**Unit:**|CustomPositionUnit|
|**Data Type:**|DINT|**Access Type:**|Read Only|

### P 5.16.1.2 Master Speed

Shows the actual speed of the master after the gear box.

|**Default Value:**|NA|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|352|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 5.16.1.3 Virtual Master Status

Shows the status of the Virtual Master profile.

|**Default Value:**|NA|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|1175|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read Only|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Idle||
|1|Active||
|2|Done|FeatureStatusDoneText.|
|3|Error|FeatureStatusErrorText.|
|4|Aborted|FeatureStatusAbortedText.|
|6|At Reference|FeatureStatusAtReferenceText.|

<span id="page-291"></span>

## 8.7.16.2 Group 5.16.2 Configuration

### P 5.16.2.1 Master Source Selection

Select a source that provides the master signal.

|**Default Value:**|0 (Disabled)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|351|**Unit:**|–|
|**Data Type:**|USINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Disabled||
|2|Feedback Device 1|Source is device 1 of Encoder/Resolver Option OC7M0.|
|3|Feedback Device 2|Source is device 2 of Encoder/Resolver Option OC7M0.|
|4|Virtual Master|Source is the virtual master.|
|5|Basic I/O Feedback|The source is basic I/O feedback.|

### P 5.16.2.2 Master Home Input

Select a digital input for activating homing of the master. The actual master position is set to the value of the master home position.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>354|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.16.2.3 Master Home Position

Set the master home position.

|**Default Value:**|0|**Parameter Type:**|Range (-2147483648 —|
|---|---|---|---|
||||2147483647)|
|**Parameter Number:**|355|**Unit:**|CustomPositionUnit|
|**Data Type:**|DINT|**Access Type:**|Read/Write|

### P 5.16.2.4 Virtual Output Source Selection

Select the source for the virtual output of Encoder/Resolver Option OC7M0.

|**Default Value:**|0 (Disabled)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|4109|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Conditional Write|

<span id="page-292"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Disabled|Disables the function.|
|1|Actual Position|Uses the actual position as the source for the virtual output of<br>Encoder/Resolver Option OC7M0.|
|2|Position Demanded|Uses the demanded position as source for the virtual output of<br>Encoder/Resolver Option OC7M0.|
|3|Virtual Master|Uses the virtual master as the source for the virtual output of|
|||Encoder/Resolver Option OC7M0.|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.16.2.5 Virtual Master Start Input

Select a digital input for starting the configured virtual master.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>1172|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.16.2.6 Virtual Master Speed Reference Source

Select the speed reference source for the virtual master.

|**Default Value:**|5 (Preset reference)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|1173|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|2|Fieldbus reference|Use reference from the fieldbus.|
|3|Reference 1 input|Use the reference from I/O reference 1.|
|4|Reference 2 input|Use the reference from I/O reference 2.|
|5|Preset reference|Use reference from the preset reference.|

### P 5.16.2.7 Virtual Master Ramp Selection

Select the set of ramp type and ramp times for the virtual master.

|**Default Value:**|0 (Ramp 1)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|1174|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

<span id="page-293"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|4|Bit Selection|Use digital inputs to select ramp.|
|0|Ramp 1|Use ramp 1.|
|1|Ramp 2|Use ramp 2.|
|2|Ramp 3|Use ramp 3.|
|3|Ramp 4|Use ramp 4.|
|5|Variable Ramp.||

### P 5.16.2.8 Virtual Master Ramp Reference

Set the ramp reference for the virtual master.

|**Default Value:**|0.00|**Parameter Type:**|Range (0.00 — 0.00)|
|---|---|---|---|
|**Parameter Number:**|1176|**Unit:**|RpmWithoutPolePair|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.16.2.9 Virtual Master Reversing Input

Select an input for inverting the reference of the virtual master. The reverse command does not provide a start signal.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>1177|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>
