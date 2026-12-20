# Group 5.37 Emergency Mode

## Group 5.37.1 Emergency Mode Status

### P 5.37.1.1 Emergency Mode Active

Shows whether emergency mode is currently active.

|**Default Value:**|NA|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6810|**Unit:**|–|
|**Data Type:**|BOOL|**Access Type:**|Read Only|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Inactive||
|1|Active||

### P 5.37.1.2 Emergency Mode Active Output

Select an output for indicating that Emergency Mode is active.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6809|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

### P 5.37.1.3 Test Mode Active

Shows the state of Test Mode. Once Test Mode is activated this parameter remains active until the Test Mode Timeout has passed.

|**Default Value:**|NA|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|4634|**Unit:**|–|
|**Data Type:**|BOOL|**Access Type:**|Read Only|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Inactive||
|1|Active||

## Group 5.37.2 General Settings

### P 5.37.2.1 Enable Emergency Mode

Enable or disable all Emergency Mode activation logic.

|**Default Value:**<br>0 (Disabled)|**Parameter Type:**|Selection|
|---|---|---|

<span id="page-254"></span>

|**Parameter Number:**|6811|**Unit:**|–|
|---|---|---|---|
|**Data Type:**|BOOL|**Access Type:**|Read/Conditional Write|
|he following are the s<br>**Selection Number**|elections for the parameter.<br>**Selection Name**|**Selection Description**||
|0|Disabled|Disables the function.||
|1|Enabled|Enables the function.||

The following are the selections for the parameter.

### P 5.37.2.2 Fault Suppression

Select the level of fault suppression.

|**Default Value:**|2 (All Faults)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|4635|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Conditional Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|2|All Faults|Continue to run for as long as possible. Using this setting can put<br>the drive in a state that voids the warranty.|
|1|Non Drive Critical Only|Select this to only suppress faults that do not void the warranty<br>of the drive. This option can cause the drive to stop before the 'All<br>Faults' option.|

### P 5.37.2.3 Configuration

Select how the drive is controlled during Emergency Mode.

|**Default Value:**|False|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6860|**Unit:**|–|
|**Data Type:**|BOOL|**Access Type:**|Read/Conditional Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Emergency Mode Control|Use all Emergency Mode specific references and limits. Selecting<br>this will automatically apply a start signal, which cannot be<br>removed until Emergency Mode is disabled.|
|1|Normal Control Places|Continue to run with the current active control place. This will not<br>apply a start signal automatically, this setting will use the normal<br>start signal in the active control place.|

### P 5.37.2.4 Activation Input 1

Select the input used to activate emergency mode.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>6813|**Unit:**|–|

![](../../_img/p0254-16.png){width=701px}

<span id="page-255"></span>

|**Data Type:**|UINT|**Access Type:**|Read/Conditional Write|
|---|---|---|---|

### P 5.37.2.5 Activation Input 2

Select the input used to activate emergency mode.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6814|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Conditional Write|

### P 5.37.2.6 Activation Logic

Select the logic used to combine the activation inputs for enabling emergency mode.

|**Default Value:**|3 (OR)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6816|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Conditional Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|2|AND|Logically AND source 1 and 2.|
|3|OR|Logically OR source 1 and 2.|

### P 5.37.2.7 Rotational Direction Limit

Sets the limit for directional rotation of the motor.

|**Default Value:**|1 (Positive Direction)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6857|**Unit:**|–|
|**Data Type:**|USINT|**Access Type:**|Read/Conditional Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Both Directions|Allow the motor to spin both clockwise and counterclockwise.|
|1|Positive Direction||
|2|Negative Direction||

### P 5.37.2.8 Maximum Speed Limit

Set the maximum speed in both positive and negative directions.

|**Default Value:**|50|**Parameter Type:**|Range (0 — 590)|
|---|---|---|---|
|**Parameter Number:**|6858|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Conditional Write|

### P 5.37.2.9 Minimum Speed Limit

Set the minimum speed for positive and negative direction.

<span id="page-256"></span>

|**Default Value:**|0|**Parameter Type:**|Range (0 — 590)|
|---|---|---|---|
|**Parameter Number:**|6859|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Conditional Write|

### P 5.37.2.10 Ramp Accel. Time

Set the acceleration time from 0 to nominal motor speed.

|**Default Value:**|\*|**Parameter Type:**|Range (0 — 10000)|
|---|---|---|---|
|**Parameter Number:**|6121|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Conditional Write|

### P 5.37.2.11 Ramp Decel. Time

Set the deceleration time from nominal motor speed to 0.

|**Default Value:**|\*|**Parameter Type:**|Range (0 — 10000)|
|---|---|---|---|
|**Parameter Number:**|6122|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Conditional Write|

### P 5.37.2.12 Operation Mode

Select the drive operation mode.

|**Default Value:**|0 (Speed control)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|4577|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Conditional Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Speed control|The drive controls the motor speed.|
|21|Process control|The drive controls a process variable based on feedback to the<br>process controller.|

### P 5.37.2.13 Reference Loss Response

Select the response for reference loss during Emergency Mode. The response will be activated if a Live Zero or Process Data Timeout has been detected.

|**Default Value:**|0 (Disabled)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|5125|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Conditional Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Disabled|Response is disabled.|
|1|Fixed Speed|Use a fixed speed reference.|
|2|Last On Reference Speed|Use the last on reference speed.|

![](../../_img/p0256-18.png){width=701px}

<span id="page-257"></span>

### P 5.37.2.14 Ref. Loss Response Fixed Speed Reference

Set the fixed speed reference. This will be used when parameter Reference Loss Response is set to Fixed Speed.

|**Default Value:**|0|**Parameter Type:**|Range (-590 — 590)|
|---|---|---|---|
|**Parameter Number:**|5124|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Conditional Write|

## Group 5.37.3 Speed Reference

### P 5.37.3.1 Reference Source

Select the speed reference sources for when the drive operates in emergency mode. Select multiple sources to summarize them into 1 reference value.

|**Default Value:**|0|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6852|**Unit:**|–|
|**Data Type:**|WORD|**Access Type:**|Read/Conditional Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|2|Fieldbus Reference|Use reference from the fieldbus.|
|3|Reference 1 Input|Use the reference from I/O reference 1.|
|4|Reference 2 Input|Use the reference from I/O reference 2.|
|5|Preset Reference|Use reference from the preset reference.|
|9|Logic Reference|Use reference from Logic.|

### P 5.37.3.2 Speed Reference 1 Input

Select the input terminal or a predefined fixed value for the speed reference.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6848|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Conditional Write|

### P 5.37.3.3 Speed Reference 1 Max.

Set the maximum value of the reference. It defines the upper point for the scaling of the reference input.

|**Default Value:**|50|**Parameter Type:**|Range (-1000 — 1000)|
|---|---|---|---|
|**Parameter Number:**|6846|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Conditional Write|

### P 5.37.3.4 Speed Reference 1 Min.

Set the minimum value of the reference. It defines the lower point for the scaling of the reference input.

|**Default Value:**|0|**Parameter Type:**|Range (-1000 — 1000)|
|---|---|---|---|
|**Parameter Number:**|6847|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Conditional Write|

![](../../_img/p0257-19.png){width=720px}

<span id="page-258"></span>

### P 5.37.3.5 Speed Reference 2 Input

Select the input terminal or a predefined fixed value for the speed reference.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6851|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Conditional Write|

### P 5.37.3.6 Speed Reference 2 Max.

Set the maximum value of the reference. It defines the upper point for the scaling of the reference input.

|**Default Value:**|50|**Parameter Type:**|Range (-1000 — 1000)|
|---|---|---|---|
|**Parameter Number:**|6849|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Conditional Write|

### P 5.37.3.7 Speed Reference 2 Min.

Set the minimum value of the reference. It defines the lower point for the scaling of the reference input.

|**Default Value:**|0|**Parameter Type:**|Range (-1000 — 1000)|
|---|---|---|---|
|**Parameter Number:**|6850|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Conditional Write|

### P 5.37.3.8 Preset Speed Reference Selector

Select the preset reference. The preset reference can be selected as a fixed value or by 3 digital inputs.

|**Default Value:**|1 (Preset 1)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6845|**Unit:**|–|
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

### P 5.37.3.9 Preset Speed 1

Set the value of the preset reference.

|**Default Value:**<br>0|**Parameter Type:**|Range (-1000 — 1000)|
|---|---|---|

<span id="page-259"></span>

|**Parameter Number:**<br>6834|**Unit:**|Hz|
|---|---|---|
|**Data Type:**<br>REAL<br>5.37.3.10 Preset Speed 2<br>et the value of the preset reference.|**Access Type:**|Read/Conditional Write|
|**Default Value:**<br>0|**Parameter Type:**|Range (-1000 — 1000)|
|**Parameter Number:**<br>6835|**Unit:**|Hz|
|**Data Type:**<br>REAL|**Access Type:**|Read/Conditional Write|

### P 5.37.3.10 Preset Speed 2

Set the value of the preset reference.

### P 5.37.3.11 Preset Speed 3

Set the value of the preset reference.

|**Default Value:**|0|**Parameter Type:**|Range (-1000 — 1000)|
|---|---|---|---|
|**Parameter Number:**|6836|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Conditional Write|

### P 5.37.3.12 Preset Speed 4

Set the value of the preset reference.

|**Default Value:**|0|**Parameter Type:**|Range (-1000 — 1000)|
|---|---|---|---|
|**Parameter Number:**|6837|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Conditional Write|

### P 5.37.3.13 Preset Speed 5

Set the value of the preset reference.

|**Default Value:**|0|**Parameter Type:**|Range (-1000 — 1000)|
|---|---|---|---|
|**Parameter Number:**|6838|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Conditional Write|

### P 5.37.3.14 Preset Speed 6

Set the value of the preset reference.

|**Default Value:**|0|**Parameter Type:**|Range (-1000 — 1000)|
|---|---|---|---|
|**Parameter Number:**|6839|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Conditional Write|

### P 5.37.3.15 Preset Speed 7

Set the value of the preset reference.

|**Default Value:**|0|**Parameter Type:**|Range (-1000 — 1000)|
|---|---|---|---|
|**Parameter Number:**|6840|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Conditional Write|

P 5.37.3.16 Preset Speed 8

<span id="page-260"></span>

|**Default Value:**|0|**Parameter Type:**|Range (-1000 — 1000)|
|---|---|---|---|
|**Parameter Number:**|6841|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Conditional Write|

### P 5.37.3.17 Preset Speed Reference Bit 0 Input

Select the digital input used as bit 0 addressing the preset reference.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6842|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Conditional Write|

### P 5.37.3.18 Preset Speed Reference Bit 1 Input

Select the digital input used as bit 1 addressing the preset reference.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6843|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Conditional Write|

### P 5.37.3.19 Preset Speed Reference Bit 2 Input

Select the digital input used as bit 2 addressing the preset reference.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6844|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Conditional Write|

## Group 5.37.4 Process Controller Reference

### P 5.37.4.1 Reference Source

Select the process control reference sources for when the drive operates in emergency mode. Select multiple sources to summarize them into 1 reference value.

|**Default Value:**|0|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6827|**Unit:**|–|
|**Data Type:**|WORD|**Access Type:**|Read/Conditional Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|2|Fieldbus Reference|Use reference from the fieldbus.|
|3|Reference 1 Input|Use the reference from I/O reference 1.|
|4|Reference 2 Input|Use the reference from I/O reference 2.|
|5|Preset Reference|Use reference from the preset reference.|
|9|Logic Reference|Use reference from Logic.|

### P 5.37.4.2 Process Reference 1 Input

<span id="page-261"></span>

Select the input terminal or a predefined fixed value for the process reference.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6830|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Conditional Write|

### P 5.37.4.3 Process Reference 1 Max.

Set the maximum process reference for the input.

|**Default Value:**|10|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6828|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Conditional Write|

### P 5.37.4.4 Process Reference 1 Min.

Set the minimum process reference for the input.

|**Default Value:**|0|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6829|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Conditional Write|

### P 5.37.4.5 Process Reference 2 Input

Select the input terminal or a predefined fixed value for the the process reference.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6833|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Conditional Write|

### P 5.37.4.6 Process Reference 2 Max.

Set the maximum process reference for the input.

|**Default Value:**|10|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6831|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Conditional Write|

### P 5.37.4.7 Process Reference 2 Min.

Set the minimum process reference for the input.

|**Default Value:**|0|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6832|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Conditional Write|

### P 5.37.4.8 Input Norm. Max

Set the maximum value used for the normalization of emergency mode process controller reference and feedback.

|**Default Value:**<br>10|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|
|**Parameter Number:**<br>6817|**Unit:**|–|

![](../../_img/p0261-21.png){width=720px}

<span id="page-262"></span>

|**Data Type:**<br>REAL|**Access Type:**|Read/Conditional Write|
|---|---|---|

### P 5.37.4.9 Input Norm. Min

Set the minimum value used for the normalization of emergency mode process controller reference and feedback.

|**Default Value:**|0|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6818|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Conditional Write|

### P 5.37.4.10 Preset Process Reference Selector

Select the preset reference. The preset reference can be selected as a fixed value or by 3 digital inputs.

|**Default Value:**|1 (Preset 1)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6856|**Unit:**|–|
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

### P 5.37.4.11 Preset Process Ref. 1

Set the value of the preset reference.

|**Default Value:**|0|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6819|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Conditional Write|

### P 5.37.4.12 Preset Process Ref. 2

Set the value of the preset reference.

|**Default Value:**|0|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6820|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Conditional Write|

### P 5.37.4.13 Preset Process Ref. 3

<span id="page-263"></span>

|**Default Value:**|0|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6821|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Conditional Write|

### P 5.37.4.14 Preset Process Ref. 4

Set the value of the preset reference.

|**Default Value:**|0|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6822|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Conditional Write|

### P 5.37.4.15 Preset Process Ref. 5

Set the value of the preset reference.

|**Default Value:**|0|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6823|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Conditional Write|

### P 5.37.4.16 Preset Process Ref. 6

Set the value of the preset reference.

|**Default Value:**|0|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6824|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Conditional Write|

### P 5.37.4.17 Preset Process Ref. 7

Set the value of the preset reference.

|**Default Value:**|0|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6825|**Unit:**|–|
|**Data Type:**<br>5.37.4.18 Preset Pr<br>et the value of the pre|REAL<br>ocess Ref. 8<br>set reference.|**Access Type:**|Read/Conditional Write|
|**Default Value:**|0|**Parameter Type:**|Range (-1000000 — 1000000)|
|**Parameter Number:**|6826|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Conditional Write|

### P 5.37.4.18 Preset Process Ref. 8

Set the value of the preset reference.

### P 5.37.4.19 Preset Process Ref. Bit 0 Input

Select the digital input used as bit 0 addressing the preset reference.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>6853|**Unit:**|–|

![](../../_img/p0263-20.png){width=720px}

<span id="page-264"></span>

|**Data Type:**<br>UINT<br>5.37.4.20 Preset Process Ref. Bit 1 Input<br>elect the digital input used as bit 1 addressing the preset reference.|**Access Type:**|Read/Conditional Write|
|---|---|---|
|**Default Value:**<br>–|**Parameter Type:**|Selection|
|**Parameter Number:**<br>6854|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Conditional Write|

### P 5.37.4.20 Preset Process Ref. Bit 1 Input

Select the digital input used as bit 1 addressing the preset reference.

### P 5.37.4.21 Preset Process Ref. Bit 2 Input

Select the digital input used as bit 2 addressing the preset reference.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6855|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Conditional Write|

## Group 5.37.5 Process Controller Feedback

### P 5.37.5.1 Feedback Mode

|**Default Value:**|0 (Feedback 1)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6871|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Conditional Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Feedback 1|Use value from feedback source 1 only.|
|1|Feedback 2|Use value from feedback source 2 only.|
|3|Sum (All Active Feedbacks)||
|4|Difference (Feedback 1 - Feedback 2)||
|5|Minimum (All active feedbacks)||
|6|Maximum (All active feedbacks)||
|7|Average (All active feedbacks)||

### P 5.37.5.2 Feedback 1 Type

|**Default Value:**|1 (Analog Feedback Terminal)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6872|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Conditional Write|

<span id="page-265"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Feedback disabled||
|1|Analog Feedback Terminal|Use feedback value from the analog input.|
|2|Fieldbus Feedback|Use feedback value from the fieldbus.|

### P 5.37.5.3 Feedback 1 Maximum Scaling

|**Default Value:**|10|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6873|**Unit:**|CustomProcessUnit|
|**Data Type:**|REAL|**Access Type:**|Read/Conditional Write|

P 5.37.5.4 Feedback 1 Minimum Scaling

|**Default Value:**|0|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6874|**Unit:**|CustomProcessUnit|
|**Data Type:**|REAL|**Access Type:**|Read/Conditional Write|

### P 5.37.5.5 Analog Input Feedback 1

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6875|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Conditional Write|
|5.37.5.6 Feedback<br>**Default Value:**|2 Type<br>0 (Feedback disabled)|**Parameter Type:**|Selection|
|**Parameter Number:**|6876|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Conditional Write|

### P 5.37.5.6 Feedback 2 Type

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Feedback disabled||
|1|Analog Feedback Terminal|Use feedback value from the analog input.|
|2|Fieldbus Feedback|Use feedback value from the fieldbus.|

P 5.37.5.7 Feedback 2 Maximum Scaling

|**Default Value:**|10|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6877|**Unit:**|CustomProcessUnit|
|**Data Type:**<br>5.37.5.8 Feedback|REAL<br>2 Minimum Scaling|**Access Type:**|Read/Conditional Write|
|**Default Value:**|0|**Parameter Type:**|Range (-1000000 — 1000000)|
|**Parameter Number:**|6878|**Unit:**|CustomProcessUnit|

P 5.37.5.8 Feedback 2 Minimum Scaling

![](../../_img/p0265-14.png){width=720px}

<span id="page-266"></span>

|**Data Type:**<br>5.37.5.9 Analog Inp|REAL<br>ut Feedback 2|**Access Type:**|Read/Conditional Write|
|---|---|---|---|
|**Default Value:**|–|**Parameter Type:**|Selection|
|**Parameter Number:**|6879|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Conditional Write|
|5.37.5.10 Feedback<br>**Default Value:**|Filter Tc<br>100.00|**Parameter Type:**|Range (0.00 — 30000.00)|
|**Parameter Number:**|6884|**Unit:**|ms|
|**Data Type:**|REAL|**Access Type:**|Read/Conditional Write|

### P 5.37.5.9 Analog Input Feedback 2

P 5.37.5.10 Feedback Filter Tc

## Group 5.37.6 Test Mode

### P 5.37.6.1 Test Mode Activation Input

Select the input to activate test mode for Emergency Mode. When the signal goes high, the next Emergency Mode activation runs in test mode. Test mode is automatically disabled after a timeout.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6815|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

### P 5.37.6.2 Test Mode Timeout

Set the time that Test Mode Activation is valid.

|**Default Value:**|600000|**Parameter Type:**|Range (60000 — 3600000)|
|---|---|---|---|
|**Parameter Number:**|4633|**Unit:**|min|
|**Data Type:**|UDINT|**Access Type:**|Read/Write|
