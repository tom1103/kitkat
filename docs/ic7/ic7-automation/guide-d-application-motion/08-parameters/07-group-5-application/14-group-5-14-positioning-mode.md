# 8.7.14 Group 5.14 Positioning Mode

## 8.7.14.1 Group 5.14.1 Positioning Mode Status

### P 5.14.1.1 Positioning Status

Shows the status of positioning.

|**Default Value:**|NA|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|730|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read Only|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Idle||
|1|Active||

![](../../_img/p0278-17.png){width=701px}

<span id="page-279"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|2|Done|FeatureStatusDoneText.|
|3|Error|FeatureStatusErrorText.|
|4|Aborted|FeatureStatusAbortedText.|

### P 5.14.1.2 Positioning Active Output

Select a digital output to signal that positioning is active.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>731|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.14.1.3 Positioning Target Reached Output

Select a digital output to signal that target is reached.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>732|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.14.1.4 Positioning Aborted Output

Select a digital output to signal that positioning was interrupted before the target was reached.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>733|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.14.1.5 Positioning Error Output

Select a digital output to signal that positioning was interrupted by an error before target was reached.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>734|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

<span id="page-280"></span>

### P 5.14.1.6 Target Position

Shows the target position in position units.

|**Default Value:**|NA|**Parameter Type:**|Range (-2147483648 —|
|---|---|---|---|
||||2147483647)|
|**Parameter Number:**|742|**Unit:**|CustomPositionUnit|
|**Data Type:**|DINT|**Access Type:**|Read Only|

### P 5.14.1.7 Reference Position

Shows the reference position in position units.

|**Default Value:**|NA|**Parameter Type:**|Range (-2147483648 —|
|---|---|---|---|
||||2147483647)|
|**Parameter Number:**|736|**Unit:**|CustomPositionUnit|
|**Data Type:**|DINT|**Access Type:**|Read Only|

### P 5.14.1.8 Control Panel Position Reference

Shows the value of the position reference given from the control panel.

|**Default Value:**|NA|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|759|**Unit:**|CustomPositionUnit|
|**Data Type:**|DINT|**Access Type:**|Read/Write|

### P 5.14.1.9 Logic Position Reference

Shows Logic position reference.

|**Default Value:**|NA|**Parameter Type:**|Range (-2147483648 —|
|---|---|---|---|
||||2147483647)|
|**Parameter Number:**|21113|**Unit:**|–|
|**Data Type:**|DINT|**Access Type:**|Read/Write|

## 8.7.14.2 Group 5.14.2 Reference

### P 5.14.2.1 Enable Reference Input

Select a digtal input for the enable reference signal which activates the next position reference/target. The signal is level-triggered for absolute positioning and edge-triggered for relative positioning.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>780|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see

#### <u>8.2.5 I/O Addressing.</u>

### P 5.14.2.2 Preset Position Selector

Select an external preset selector or a specific preset position reference/target.

<span id="page-281"></span>

|**Default Value:**|1 (Preset 1)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|786|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Bit Selection|Use digital inputs to select the preset reference number.|
|1|Preset 1|Use preset 1.|
|2|Preset 2|Use preset 2.|
|3|Preset 3|Use preset 3.|
|4|Preset 4|Use preset 4.|
|5|Preset 5|Use preset 5.|
|6|Preset 6|Use preset 6.|
|7|Preset 7|Use preset 7.|
|8|Preset 8|Use preset 8.|

### P 5.14.2.3 Preset Position Ref. 1

Set the value for preset position reference/target 1.

|**Default Value:**|0|**Parameter Type:**|Range (-2147483648 —|
|---|---|---|---|
||||2147483647)|
|**Parameter Number:**|750|**Unit:**|CustomPositionUnit|
|**Data Type:**|DINT|**Access Type:**|Read/Write|

### P 5.14.2.4 Preset Position Ref. 2

Set the value for preset position reference/target 2.

|**Default Value:**|2000|**Parameter Type:**|Range (-2147483648 —|
|---|---|---|---|
||||2147483647)|
|**Parameter Number:**|751|**Unit:**|CustomPositionUnit|
|**Data Type:**|DINT|**Access Type:**|Read/Write|

### P 5.14.2.5 Preset Position Ref. 3

Set the value for preset position reference/target 3.

|**Default Value:**|3000|**Parameter Type:**|Range (-2147483648 —|
|---|---|---|---|
||||2147483647)|
|**Parameter Number:**|752|**Unit:**|CustomPositionUnit|
|**Data Type:**|DINT|**Access Type:**|Read/Write|

### P 5.14.2.6 Preset Position Ref. 4

Set the value for preset position reference/target 4.

<span id="page-282"></span>

|**Default Value:**|4000|**Parameter Type:**|Range (-2147483648 —|
|---|---|---|---|
||||2147483647)|
|**Parameter Number:**|753|**Unit:**|CustomPositionUnit|
|**Data Type:**|DINT|**Access Type:**|Read/Write|

### P 5.14.2.7 Preset Position Ref. 5

Set the value for preset position reference/target 5.

|**Default Value:**|5000|**Parameter Type:**|Range (-2147483648 —|
|---|---|---|---|
||||2147483647)|
|**Parameter Number:**|754|**Unit:**|CustomPositionUnit|
|**Data Type:**|DINT|**Access Type:**|Read/Write|

### P 5.14.2.8 Preset Position Ref. 6

Set the value for preset position reference/target 6.

|**Default Value:**|6000|**Parameter Type:**|Range (-2147483648 —|
|---|---|---|---|
||||2147483647)|
|**Parameter Number:**|755|**Unit:**|CustomPositionUnit|
|**Data Type:**|DINT|**Access Type:**|Read/Write|

### P 5.14.2.9 Preset Position Ref. 7

Set the value for preset position reference/target 7.

|**Default Value:**|7000|**Parameter Type:**|Range (-2147483648 —|
|---|---|---|---|
||||2147483647)|
|**Parameter Number:**|756|**Unit:**|CustomPositionUnit|
|**Data Type:**|DINT|**Access Type:**|Read/Write|

### P 5.14.2.10 Preset Position Ref. 8

Set the value for preset position reference/target 8.

|**Default Value:**|8000|**Parameter Type:**|Range (-2147483648 —|
|---|---|---|---|
||||2147483647)|
|**Parameter Number:**|757|**Unit:**|CustomPositionUnit|
|**Data Type:**|DINT|**Access Type:**|Read/Write|

### P 5.14.2.11 Preset Position Bit 0 Input

Select a digital input for bit 0 of the preset position selector.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>783|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

<span id="page-283"></span>

### P 5.14.2.12 Preset Position Bit 1 Input

Select a digital input for bit 1 of the preset position selector.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>784|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.14.2.13 Preset Position Bit 2 Input

Select a digital input for bit 2 of the preset position selector.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>785|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.14.2.14 Relative Positioning Input

Select a digital input for selecting between absolute or relative positioning.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>776|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.14.2.15 Relative Positioning Mode

Select the reference/starting point for calculating the relative positioning target.

|**Default Value:**|1 (Relative to Position Demanded)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|768|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

<span id="page-284"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Additive|The selected position reference is added to the current target<br>even if the target has not been reached. The selected position<br>reference is added at every triggering of Enable Reference.|
|1|Relative to Position Demanded|The selected position reference is added to the demanded<br>position (reference for the position controller) when Enable<br>Reference is activated.|
|2|Relative to Actual Position|The selected position reference is added to the actual position<br>when Enable Reference is activated.|
|3|Relative to Touch Probe 1|The selected position reference is added to the position of the<br>latest Touch Probe 1.|
|4|Relative to Touch Probe 2|The selected position reference is added to the position of the<br>latest Touch Probe 2.|

### P 5.14.2.16 Touch Probe Positioning Enable Input

Select a digital input to enable touch probe positioning.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>789|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.14.2.17 Touch Probe Position Ref.

Set the relative distance to a detected touch probe event. Used for touch probe positioning.

|**Default Value:**|NA|**Parameter Type:**|Range (-2147483648 —|
|---|---|---|---|
||||2147483647)|
|**Parameter Number:**|758|**Unit:**|CustomPositionUnit|
|**Data Type:**|DINT|**Access Type:**|Read/Write|

### P 5.14.2.18 Absolute Positioning Direction

Select the direction of movement for absolute positioning in rotary mode.

|**Default Value:**|0 (Disable Direction Selection)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|775|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Disable Direction Selection|Absolute positioning within the rotary range similar to linear axis,<br>no crossing of minimum and maximum positions.|
|1|Positive Direction|Movement always in the positive direction, even if it means<br>crossing the minimum or maximum position.|

![](../../_img/p0284-14.png){width=701px}

<span id="page-285"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|2|Shortest Way|Always takes the shortest way, even if it means crossing the<br>minimum or maximum position.|
|3|Negative Direction|Movement always in the negative direction, even if it means<br>crossing the minimum or maximum position.|

### P 5.14.2.19 On-target Window

Set a position window for activating the on-target position signal. The on-target signal is set when the actual position has been within +/- the on-target window for the time set by on-target delay.

|**Default Value:**|5|**Parameter Type:**|Range (0 — 2147483647)|
|---|---|---|---|
|**Parameter Number:**|790|**Unit:**|CustomPositionUnit|
|**Data Type:**|DINT|**Access Type:**|Read/Write|

### P 5.14.2.20 On-target Delay

Set a delay for the on-target signal. Relates to the on-target window.

|**Default Value:**|1.00|**Parameter Type:**|Range (0.00 —|
|---|---|---|---|
||||16777216000.00)|
|**Parameter Number:**|791|**Unit:**|ms|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.14.2.21 Position Reference 1 Input

Select the input (terminal or as a percentage) for position reference 1.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>781|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.14.2.22 Position Reference 2 Input

Select the input (terminal or as a percentage) for position reference 2.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>782|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

<span id="page-286"></span>
