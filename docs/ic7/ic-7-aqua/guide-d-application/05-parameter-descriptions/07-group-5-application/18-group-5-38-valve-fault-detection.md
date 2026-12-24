# Group 5.38 Valve Fault Detection

### P 5.38.1 Enable Valve Fault Detection

Enable or disable the valve fault detection monitor.

|**Default Value:**|0 (Disabled)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6640|**Unit:**|–|
|**Data Type:**|BOOL|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Disabled|Disables the function.|
|1|Enabled|Enables the function.|

<span id="page-267"></span>

### P 5.38.2 Valve Fault Response

Select the response level when a valve fault is detected.

|**Default Value:**|3 (Warning)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6647|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|3|Warning|The drive issues a warning.|
|9|Fault, Ramp down to stop|Event will trigger fault state, motor ramped to stop and entry|
|||added to event history log.|

### P 5.38.3 Detection Threshold

Set the threshold for detecting a valve fault. A lower value increases sensitivity.

|**Default Value:**|0.05|**Parameter Type:**|Range (0.01 — 0.3)|
|---|---|---|---|
|**Parameter Number:**|6641|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.38.4 Feedback Terminal

Select the analog input terminal used for the valve position feedback signal.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6643|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

### P 5.38.5 Setpoint Terminal

Select the analog output terminal used for the valve setpoint signal.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6644|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

### P 5.38.6 Valve Fault Status

Indicates if a valve fault has been detected.

|**Default Value:**|NA|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6645|**Unit:**|–|
|**Data Type:**|BOOL|**Access Type:**|Read Only|

<span id="page-268"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Not Detected|The situation is not detected.|
|1|Detected|The situation is detected.|

### P 5.38.7 Valve Fault Output

Select an output for indicating that a valve fault is detected.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6646|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

## Group 5.38.1 Monitor 1

### P 5.38.1.1 Enable Actuator Fault Detection

Enable or disable the actuator fault detection monitor.

|**Default Value:**|0 (Disabled)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6640|**Unit:**|–|
|**Data Type:**|BOOL|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Disabled|Disables the function.|
|1|Enabled|Enables the function.|

### P 5.38.1.2 Actuator Fault Response

Select the response level when a actuator fault is detected.

|**Default Value:**|3 (Warning)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6647|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|3|Warning|The drive issues a warning.|
|9|Fault, ramp down to stop|The event will trigger the fault state, the motor is ramped to stop,|
|||and an entry is added to the event history log.|

### P 5.38.1.3 Detection Threshold

Set the threshold for detecting a actuator fault. A lower value increases sensitivity.

|**Default Value:**|0.05|**Parameter Type:**|Range (0.01 — 0.3)|
|---|---|---|---|
|**Parameter Number:**|6641|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

![](../../_img/p0268-19.png){width=701px}

<span id="page-269"></span>

### P 5.38.1.4 Feedback Terminal

Select the analog input terminal used for the valve position feedback signal.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6643|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

### P 5.38.1.5 Setpoint Terminal

Select the analog output terminal used for the valve setpoint signal.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6644|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

### P 5.38.1.6 Actuator Fault Status

Indicates if a actuator fault has been detected.

|**Default Value:**|NA|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6645|**Unit:**|–|
|**Data Type:**|BOOL|**Access Type:**|Read Only|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Not detected|The situation is not detected.|
|1|Detected|The situation is detected.|

### P 5.38.1.7 Actuator Fault Output

Select an output for indicating that a actuator fault is detected.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6646|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

## Group 5.38.2 Monitor 2

### P 5.38.2.1 Enable Actuator Fault Detection

Enable or disable the actuator fault detection monitor.

|**Default Value:**|0 (Disabled)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6649|**Unit:**|–|
|**Data Type:**|BOOL|**Access Type:**|Read/Write|

<span id="page-270"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Disabled|Disables the function.|
|1|Enabled|Enables the function.|

### P 5.38.2.2 Actuator Fault Response

Select the response level when a actuator fault is detected.

|**Default Value:**|3 (Warning)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6651|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|3|Warning|The drive issues a warning.|
|9|Fault, ramp down to stop|The event will trigger the fault state, the motor is ramped to stop,<br>and an entry is added to the event history log.|

### P 5.38.2.3 Detection Threshold

Set the threshold for detecting a actuator fault. A lower value increases sensitivity.

|**Default Value:**|0.05|**Parameter Type:**|Range (0.01 — 0.3)|
|---|---|---|---|
|**Parameter Number:**|6653|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.38.2.4 Feedback Terminal

Select the analog input terminal used for the valve position feedback signal.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6650|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

### P 5.38.2.5 Setpoint Terminal

Select the analog output terminal used for the valve setpoint signal.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6652|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

### P 5.38.2.6 Actuator Fault Status

Indicates if a actuator fault has been detected.

|**Default Value:**|NA|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6654|**Unit:**|–|
|**Data Type:**|BOOL|**Access Type:**|Read Only|

![](../../_img/p0270-19.png){width=701px}

<span id="page-271"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Not detected|The situation is not detected.|
|1|Detected|The situation is detected.|

### P 5.38.2.7 Actuator Fault Output

Select an output for indicating that a actuator fault is detected.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6648|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

## Group 5.38.3 Monitor 3

### P 5.38.3.1 Enable Actuator Fault Detection

Enable or disable the actuator fault detection monitor.

|**Default Value:**|0 (Disabled)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6656|**Unit:**|–|
|**Data Type:**|BOOL|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Disabled|Disables the function.|
|1|Enabled|Enables the function.|

### P 5.38.3.2 Actuator Fault Response

Select the response level when a actuator fault is detected.

|**Default Value:**|3 (Warning)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6658|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|3|Warning|The drive issues a warning.|
|9|Fault, ramp down to stop|The event will trigger the fault state, the motor is ramped to stop,<br>and an entry is added to the event history log.|

### P 5.38.3.3 Detection Threshold

Set the threshold for detecting a actuator fault. A lower value increases sensitivity.

|**Default Value:**<br>0.05|**Parameter Type:**|Range (0.01 — 0.3)|
|---|---|---|
|**Parameter Number:**<br>6660|**Unit:**|%|

![](../../_img/p0271-20.png){width=720px}

<span id="page-272"></span>

|**Data Type:**<br>REAL<br>**Access Type:**|Read/Write|
|---|---|

### P 5.38.3.4 Feedback Terminal

Select the analog input terminal used for the valve position feedback signal.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6657|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

### P 5.38.3.5 Setpoint Terminal

Select the analog output terminal used for the valve setpoint signal.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6659|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

### P 5.38.3.6 Actuator Fault Status

Indicates if a actuator fault has been detected.

|**Default Value:**|NA|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6661|**Unit:**|–|
|**Data Type:**|BOOL|**Access Type:**|Read Only|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Not detected|The situation is not detected.|
|1|Detected|The situation is detected.|

### P 5.38.3.7 Actuator Fault Output

Select an output for indicating that a actuator fault is detected.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6655|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|
