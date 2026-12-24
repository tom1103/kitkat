# Group 5.36 Bypass Panel

### P 5.36.1 Bypass Panel Status

Shows the current active unit of the bypass panel.

<span id="page-259"></span>

|**Default Value:**|NA|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6800|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read Only|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|None||
|1|Drive|Control the motor with the variable frequency converter.|
|2|Bypass|Bypass drive control and connect the motor directly to the grid.|

### P 5.36.2 Bypass Mode Change

Select the requested mode for bypass panel.

|**Default Value:**|0 (Drive)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6801|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Drive|Control the motor with the variable frequency converter.|
|1|Bypass|Bypass drive control and connect the motor directly to the grid.|

### P 5.36.3 Bypass Auto Switch Delay

Set the time delay before automatically switching to bypass mode when the drive unit reports a fault.

|**Default Value:**|Parameter Type:|**Selection**||
|---|---|---|---|
|**Parameter Number:**|6802|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Off|The feature is disabled.|
|5|5 s|Fixed value: 5 s.|
|10|10 s|Fixed value: 10 s.|
|30|30 s|Fixed value: 30 s.|

### P 5.36.4 Unit Output Phase Sequence

Set the output phase sequence of the panel unit. This function virtually swaps the output phases, which can be used to change the direction of motor rotation without having to physically rewire motor cables.

|**Default Value:**<br>0 (UVW)|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>6803|**Unit:**|–|

![](../../_img/p0259-17.png){width=720px}

<span id="page-260"></span>

|**Data Type:**|UINT|**Access Type:**|Read/Conditional Write|
|---|---|---|---|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**||
|---|---|---|---|
|0|UVW|Select the normal phase sequence.||
|1|WVU|Select the reverse phase sequence.||
