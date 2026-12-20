# 8.7.15 Group 5.15 Synchronous Modes

## 8.7.15.1 Group 5.15.1 Synchronous Modes Status

### P 5.15.1.1 Synchronizing Status

Shows the status of synchronizing.

|**Default Value:**|NA|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|319|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read Only|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Idle||
|1|Active||
|3|Error|FeatureStatusErrorText.|
|4|Aborted|FeatureStatusAbortedText.|
|5|In Sync|FeatureStatusInSyncText.|

### P 5.15.1.2 Synchronizing Active Output

Select a digital output to signal that synchronizing is active.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>320|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.15.1.3 Synchronizing In Sync Output

Select a digital output to signal that the drive is in sync with the master. Tolerance for in sync is set by the synchronization window.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|321|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see

#### <u>8.2.5 I/O Addressing.</u>

### P 5.15.1.4 Synchronizing Aborted Output

Select a digital output to signal that synchronizing has been aborted, for example, by a stop command.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>322|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

![](../../_img/p0286-20.png){width=701px}

<span id="page-287"></span>

### P 5.15.1.5 Synchronizing Error Output

Select a digital output to signal that synchronizing has been aborted or not started due to an error.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>323|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.15.1.6 Synchronizing Error

Shows the synchronizing error which is active when correcting a position deviation at start, during catch up of a running master, or when superimposed movement is active.

|**Default Value:**|NA|**Parameter Type:**|Range (-2147483648 —|
|---|---|---|---|
||||2147483647)|
|**Parameter Number:**|332|**Unit:**|CustomPositionUnit|
|**Data Type:**|DINT|**Access Type:**|Read Only|

## 8.7.15.2 Group 5.15.2 Configuration

### P 5.15.2.1 Start Synchronizing Input

Select a digital input for starting synchronization. Start behavior defines at which point the follower position is locked to the master position. The signal is level triggered.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>324|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.15.2.2 Synchronization Window

Set a synchronization window for activating the in-sync signal. The in sync is set when the difference between follower position and master position has been within +/- the synchronization window for the time set by synchronization window delay.

|**Default Value:**|100|**Parameter Type:**|Range (0 — 2147483647)|
|---|---|---|---|
|**Parameter Number:**|325|**Unit:**|CustomPositionUnit|
|**Data Type:**|DINT|**Access Type:**|Read/Write|

### P 5.15.2.3 Synchronization Window Delay

Set a delay for the in-sync signal. Relates to synchronization window.

<span id="page-288"></span>

|**Default Value:**|50.00|**Parameter Type:**|Range (0.00 —|
|---|---|---|---|
||||16777216000.00)|
|**Parameter Number:**|326|**Unit:**|ms|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## 8.7.15.3 Group 5.15.3 Gear Mode Settings

### P 5.15.3.1 Sync Mode & Start Behavior

Select synchronizing with or without marker correction and start behavior. This defines at which point the follower position is locked to the master position.

|**Default Value:**|0 (Relative Sync At Start)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|327|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Relative Sync At Start|Follower position is locked to the master position when operation<br>mode is gear control, the drive is enabled and started, and start<br>synchronizing is true.|
|1|Relative Sync|Follower position is locked to the master position when start<br>synchronizing is true, independent of the operation mode and<br>drive status.|
|2|Absolute Sync|With Start AND Start Synchronizing signals set the follower<br>position is locked to the same master position.|
|3|Marker Catch Up|Start Synchronizing signal locks the follower position to the<br>master position, and marker alignment is done when the first valid<br>pair of markers is found. The first marker alignment is done by the<br>follower catching up.|
|4|Marker Sync|Start Synchronizing signal locks the follower position to the<br>master position and marker alignment is done when the first valid<br>pair of markers is found. The first marker alignment is done by<br>catching up or slowing down, depending on the order of detected<br>markers.|
|5|Marker Slow Down|Start Synchronizing signal locks the follower position to the<br>master position and marker alignment is done when the first valid<br>pair of markers is found. The first marker alignment is done by the<br>follower slowing down.|

### P 5.15.3.2 Gear Ratio Numerator

Set the numerator for the gear ratio used in gear mode. Is used in combination with gear ratio denominator.

|**Default Value:**|1|**Parameter Type:**|Range (-2147483648 —|
|---|---|---|---|
||||2147483647)|
|**Parameter Number:**|328|**Unit:**|–|
|**Data Type:**|DINT|**Access Type:**|Read/Write|

![](../../_img/p0288-11.png){width=701px}

<span id="page-289"></span>

### P 5.15.3.3 Gear Ratio Denominator

Set the denominator for the gear ratio used in gear mode. Is used in combination with gear ratio numerator.

|**Default Value:**|1|**Parameter Type:**|Range (-2147483648 —|
|---|---|---|---|
||||2147483647)|
|**Parameter Number:**|329|**Unit:**|–|
|**Data Type:**|DINT|**Access Type:**|Read/Write|

### P 5.15.3.4 Superimposed Speed Difference

Set the speed reference for the superimposed motion which is added to the actual speed of the underlying motion.

|**Default Value:**|10|**Parameter Type:**|Range (0.000000001 —|
|---|---|---|---|
||||16777216)|
|**Parameter Number:**|823|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## 8.7.15.4 Group 5.15.4 Marker Correction Settings

### P 5.15.4.1 Master Marker Selection

Select which signal is used as master marker sensor.

|**Default Value:**|0 (Touch Probe 1)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|330|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Touch Probe 1|Use Touch Probe 1 as the source.|
|1|Touch Probe 2|Use Touch Probe 2 as the source.|

### P 5.15.4.2 Follower Marker Selection

Select which signal is used as the follower marker sensor.

|**Default Value:**|1 (Touch Probe 2)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|331|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Touch Probe 1|Use Touch Probe 1 as the source.|
|1|Touch Probe 2|Use Touch Probe 2 as the source.|

### P 5.15.4.3 Marker Distance

Set the distance between two consecutive instances of master markers. 0 disables the functionality and accepts every marker.

|**Default Value:**<br>0|**Parameter Type:**|Range (0 — 2147483647)|
|---|---|---|

<span id="page-290"></span>

|**Parameter Number:**|336|**Unit:**|CustomPositionUnit|
|---|---|---|---|
|**Data Type:**|DINT|**Access Type:**|Read/Write|

### P 5.15.4.4 Marker Window

Set the marker position tolerance window around the marker distance. Signals detected outside the window are ignored.

|**Default Value:**|0|**Parameter Type:**|Range (0 — 2147483647)|
|---|---|---|---|
|**Parameter Number:**|334|**Unit:**|CustomPositionUnit|
|**Data Type:**|DINT|**Access Type:**|Read/Write|
