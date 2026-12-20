# Group 5.2 Protection

## Group 5.2.1 Cooling Monitor

### P 5.2.1.1 Cooling Monitor Input

Select the input for the negated cooling monitor signal.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>2400|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

### P 5.2.1.2 Cooling Monitor Fault Delay

Set a delay before the cooling monitor issues a fault. Only valid if fault is selected.

|**Default Value:**|3|**Parameter Type:**|Range (0 — 100)|
|---|---|---|---|
|**Parameter Number:**|2401|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.2.1.3 Cooling Monitor Response

Select the response to a missing cooling monitor signal. The response is selected for both stopped and running states.

|**Default Value:**|2 (Warning, Fault after Timeout while<br>running)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2402|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Warning while running|The drive issues a warning if the drive is in running state.|
|1|Warning|Drive issues a warning immediately.|
|2|Warning, Fault after Timeout while running|Drive issues a warning immediately, and if the drive is running, the<br>warning escalates into a fault after a timeout.|
|3|Warning and Fault after Timeout while<br>running|When stopped, no response is given. When running, the drive<br>issues a warning immediately. The warning escalates into a fault<br>after a timeout.|

## Group 5.2.2 External Interlock

Events can be issued via an external signal with the parameters of the External Event parameter group. The event can be delayed with parameters 5.2.2.9 External Event 1 Delay and 5.2.2.10 External Event 2 Delay.

<span id="page-143"></span>

### P 5.2.2.2 External Event 1 Inverse Input

Select an input for external event 1.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|4558|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

### P 5.2.2.3 External Event 1 Response

Select the response to an external event.

|**Default Value:**|9 (Fault, Ramp down to stop)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|4559|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|9|Fault, Ramp down to stop|Event will trigger fault state, motor ramped to stop and entry<br>added to event history log.|
|10|Fault, Coast|The event triggers a fault, immediately coasts the motor, and an<br>entry is added to the event history log.|

### P 5.2.2.5 External Event 2 Inverse Input

Select an input for external event 2.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|4561|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

### P 5.2.2.6 External Event 2 Response

Select the response to an external event.

|**Default Value:**|9 (Fault, Ramp down to stop)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|4562|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|9|Fault, Ramp down to stop|Event will trigger fault state, motor ramped to stop and entry<br>added to event history log.|
|10|Fault, Coast|The event triggers a fault, immediately coasts the motor, and an<br>entry is added to the event history log.|

### P 5.2.2.9 External Event 1 Delay

Set the time delay before external event 1 is raised.

<span id="page-144"></span>

|**Default Value:**|–|**Parameter Type:**|Range (0 — 600)|
|---|---|---|---|
|**Parameter Number:**|4592|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.2.2.10 External Event 2 Delay

Set the time delay before external event 2 is raised.

|**Default Value:**|–|**Parameter Type:**|Range (0 — 600)|
|---|---|---|---|
|**Parameter Number:**|4593|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## Group 5.2.3 Measured Temp. Protection

## Group 5.2.3.1 Measured Temp. Protection Status

### P 5.2.3.1.1 Protection 1 Temp.

Shows the temperature measured for the temperature protection.

|**Default Value:**|NA|**Parameter Type:**|Range (-300 — 300)|
|---|---|---|---|
|**Parameter Number:**|5200|**Unit:**|°C|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 5.2.3.1.2 Protection 2 Temp.

Shows the temperature measured for the temperature protection.

|**Default Value:**|NA|**Parameter Type:**|Range (-300 — 300)|
|---|---|---|---|
|**Parameter Number:**|5201|**Unit:**|°C|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 5.2.3.1.3 Protection 3 Temp.

Shows the temperature measured for the temperature protection.

|**Default Value:**|NA|**Parameter Type:**|Range (-300 — 300)|
|---|---|---|---|
|**Parameter Number:**|5202|**Unit:**|°C|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 5.2.3.1.4 Protection 4 Temp.

Shows the temperature measured for the temperature protection.

|**Default Value:**|NA|**Parameter Type:**|Range (-300 — 300)|
|---|---|---|---|
|**Parameter Number:**|5203|**Unit:**|°C|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 5.2.3.1.5 Protection 5 Temp.

Shows the temperature measured for the temperature protection.

|**Default Value:**<br>NA<br>**Parameter Type:**|Range (-300 — 300)|
|---|---|

<span id="page-145"></span>

|**Parameter Number:**|5204|**Unit:**|°C|
|---|---|---|---|
|**Data Type:**<br>5.2.3.1.6 Protection|REAL<br>6 Temp.|**Access Type:**|Read Only|
|hows the temperatur<br>**Default Value:**|e measured for the temperature protection.<br>NA|**Parameter Type:**|Range (-300 — 300)|
|**Parameter Number:**|5205|**Unit:**|°C|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 5.2.3.1.6 Protection 6 Temp.

Shows the temperature measured for the temperature protection.

## Group 5.2.3.2 Temp. 1 Protection

### P 5.2.3.2.1 Temp. 1 Input

Select the temperature sensor input for the temperature protection.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|5206|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

### P 5.2.3.2.2 Temp. 1 Limit 1

Set the temperature level for issuing a warning.

|**Default Value:**|120|**Parameter Type:**|Range (-300 — 300)|
|---|---|---|---|
|**Parameter Number:**|5207|**Unit:**|°C|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.2.3.2.3 Temp. 1 Limit 2

Set the temperature level for issuing a protection response.

|**Default Value:**|150|**Parameter Type:**|Range (-300 — 300)|
|---|---|---|---|
|**Parameter Number:**|5208|**Unit:**|°C|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.2.3.2.4 Temp. 1 Limit 2 Response

Select the response for exceeding the limit.

|**Default Value:**|9 (Fault, ramp to coast)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|5209|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|3|Warning|The drive issues a warning.|
|9|Fault, ramp to coast|Issues a fault, ramps down, and coast.|
|10|Fault|The drive issues a fault and coasts the motor.|

![](../../_img/p0145-19.png){width=720px}

<span id="page-146"></span>

## Group 5.2.3.3 Temp. 2 Protection

### P 5.2.3.3.1 Temp. 2 Input

Select the temperature sensor input for the temperature protection.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>5210|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

### P 5.2.3.3.2 Temp. 2 Limit 1

Set the temperature level for issuing a warning.

|**Default Value:**|120|**Parameter Type:**|Range (-300 — 300)|
|---|---|---|---|
|**Parameter Number:**|5211|**Unit:**|°C|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.2.3.3.3 Temp. 2 Limit 2

Set the temperature level for issuing a protection response.

|**Default Value:**|150|**Parameter Type:**|Range (-300 — 300)|
|---|---|---|---|
|**Parameter Number:**|5212|**Unit:**|°C|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.2.3.3.4 Temp. 2 Limit 2 Response

Select the response for exceeding the limit.

|**Default Value:**|9 (Fault, ramp to coast)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|5213|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|3|Warning|The drive issues a warning.|
|9|Fault, ramp to coast|Issues a fault, ramps down, and coast.|
|10|Fault|The drive issues a fault and coasts the motor.|

## Group 5.2.3.4 Temp. 3 Protection

### P 5.2.3.4.1 Temp. 3 Input

Select the temperature sensor input for the temperature protection.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>5214|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

P 5.2.3.4.2 Temp. 3 Limit 1

<span id="page-147"></span>

Set the temperature level for issuing a warning.

|**Default Value:**|120|**Parameter Type:**|Range (-300 — 300)|
|---|---|---|---|
|**Parameter Number:**|5215|**Unit:**|°C|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.2.3.4.3 Temp. 3 Limit 2

Set the temperature level for issuing a protection response.

|**Default Value:**|150|**Parameter Type:**|Range (-300 — 300)|
|---|---|---|---|
|**Parameter Number:**|5216|**Unit:**|°C|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.2.3.4.4 Temp. 3 Limit 2 Response

Select the response for exceeding the limit.

|**Default Value:**|9 (Fault, ramp to coast)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|5217|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|3|Warning|The drive issues a warning.|
|9|Fault, ramp to coast|Issues a fault, ramps down, and coast.|
|10|Fault|The drive issues a fault and coasts the motor.|

## Group 5.2.3.5 Temp. 4 Protection

### P 5.2.3.5.1 Temp. 4 Input

Select the temperature sensor input for the temperature protection.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|5218|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

### P 5.2.3.5.2 Temp. 4 Limit 1

Set the temperature level for issuing a warning.

|**Default Value:**|120|**Parameter Type:**|Range (-300 — 300)|
|---|---|---|---|
|**Parameter Number:**|5219|**Unit:**|°C|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.2.3.5.3 Temp. 4 Limit 2

Set the temperature level for issuing a protection response.

|**Default Value:**<br>150|**Parameter Type:**|Range (-300 — 300)|
|---|---|---|

<span id="page-148"></span>

|**Parameter Number:**|5220|**Unit:**|°C|
|---|---|---|---|
|**Data Type:**<br>5.2.3.5.4 Temp. 4 Li<br>elect the response for|REAL<br>mit 2 Response<br>exceeding the limit.|**Access Type:**|Read/Write|
|**Default Value:**|9 (Fault, ramp to coast)|**Parameter Type:**|Selection|
|**Parameter Number:**|5221|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

### P 5.2.3.5.4 Temp. 4 Limit 2 Response

Select the response for exceeding the limit.

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|3|Warning|The drive issues a warning.|
|9|Fault, ramp to coast|Issues a fault, ramps down, and coast.|
|10|Fault|The drive issues a fault and coasts the motor.|

## Group 5.2.3.6 Temp. 5 Protection

### P 5.2.3.6.1 Temp. 5 Input

Select the temperature sensor input for the temperature protection.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|5222|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

### P 5.2.3.6.2 Temp. 5 Limit 1

Set the temperature level for issuing a warning.

|**Default Value:**|120|**Parameter Type:**|Range (-300 — 300)|
|---|---|---|---|
|**Parameter Number:**|5223|**Unit:**|°C|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.2.3.6.3 Temp. 5 Limit 2

Set the temperature level for issuing a protection response.

|**Default Value:**|150|**Parameter Type:**|Range (-300 — 300)|
|---|---|---|---|
|**Parameter Number:**|5224|**Unit:**|°C|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.2.3.6.4 Temp. 5 Limit 2 Response

Select the response for exceeding the limit.

|**Default Value:**|9 (Fault, ramp to coast)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|5225|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

![](../../_img/p0148-19.png){width=701px}

<span id="page-149"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|3|Warning|The drive issues a warning.|
|9|Fault, ramp to coast|Issues a fault, ramps down, and coast.|
|10|Fault|The drive issues a fault and coasts the motor.|

## Group 5.2.3.7 Temp. 6 Protection

### P 5.2.3.7.1 Temp. 6 Input

Select the temperature sensor input for the temperature protection.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|5226|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

### P 5.2.3.7.2 Temp. 6 Limit 1

Set the temperature level for issuing a warning.

|**Default Value:**|120|**Parameter Type:**|Range (-300 — 300)|
|---|---|---|---|
|**Parameter Number:**|5227|**Unit:**|°C|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.2.3.7.3 Temp. 6 Limit 2

Set the temperature level for issuing a protection response.

|**Default Value:**|150|**Parameter Type:**|Range (-300 — 300)|
|---|---|---|---|
|**Parameter Number:**|5228|**Unit:**|°C|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.2.3.7.4 Temp. 6 Limit 2 Response

Select the response for exceeding the limit.

|**Default Value:**|9 (Fault, ramp to coast)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|5229|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|3|Warning|The drive issues a warning.|
|9|Fault, ramp to coast|Issues a fault, ramps down, and coast.|
|10|Fault|The drive issues a fault and coasts the motor.|

<span id="page-150"></span>

## Group 5.2.6 Blocked Rotor Detection

Use the blocked rotor detection function to detect if the rotor is blocked by the application. This feature can protect the motor or application and identify if something is preventing the drive from ramping up the motor to the desired speed reference. If the motor is running in either torque or current limit for the set detection time, the blocked rotor function triggers an event. The function only is active in the speed range from 0 up to the set blocked rotor maximum speed.

### P 5.2.6.1 Blocked Rotor Response

Select how the drive responds when detecting a blocked rotor.

|**Default Value:**|0 (No response)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2370|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|No response|The event is ignored.|
|3|Warning|The drive issues a warning.|
|1|Fault|The drive issues a fault and coasts the motor.|

### P 5.2.6.2 Blocked Rotor Max. Speed

Set the maximum speed for checking for a blocked rotor.

|**Default Value:**|10|**Parameter Type:**|Range (0 — 100)|
|---|---|---|---|
|**Parameter Number:**|2371|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.2.6.3 Blocked Rotor Detection Time

Set the duration that the rotor can be blocked before a response is triggered.

|**Default Value:**|0.5|**Parameter Type:**|Range (0.1 — 100)|
|---|---|---|---|
|**Parameter Number:**|2372|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## Group 5.2.7 Lost Load Detection

### P 5.2.7.1 Lost-load Response

Select an action for the lost-load detection. The lost-load detection is active if the motor speed is above 15 Hz.

|**Default Value:**|0 (No response)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|9072|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

<span id="page-151"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|No response|The event is ignored.|
|1|Info|The event is logged in the event log.|
|3|Warning|The drive issues a warning.|
|9|Fault, ramp to coast|Issues a fault, ramps down, and coast.|
|10|Fault|The drive issues a fault and coasts the motor.|

## P 5.2.7.2 Lost-load Detection Torque Level

Set the minimum allowed torque level in % of nominal motor torque. The lost-load detection can be activated below the set level.

|**Default Value:**|10|**Parameter Type:**|Range (5 — 100)|
|---|---|---|---|
|**Parameter Number:**|9070|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## P 5.2.7.3 Lost-load Detection Delay

Set the minimum duration that the torque has to be below the detection limit before activating the lost-load exception.

|**Default Value:**|10|**Parameter Type:**|Range (0 — 600)|
|---|---|---|---|
|**Parameter Number:**|9071|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## Group 5.2.9 HMI Connection Loss

## P 5.2.9.1 HMI Connection Loss Response

Select the response after connection is lost to the control panel or PC tool while they are in control. The response occurs after the timeout defined with 5.2.9.2 HMI Connection Loss Delay. If Fault is selected, then the control place switches to REM when HMI connection loss happens.

|**Default Value:**|0 (No response)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|5420|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|No response|The event is ignored.|
|1|Info|The event is logged in the event log.|
|3|Warning|Event will raise a warning and be added to event history log.|
|9|Fault, ramp to coast|Issues a fault, ramps down, and coast.|
|10|Fault|The drive issues a fault and coasts the motor.|

## P 5.2.9.2 HMI Connection Loss Delay

Set the delay before the selected response is triggered after the drive loses connection to control panel or PC tool.

**Default Value:** 5 **Parameter Type:** Range (0 — 120)

<span id="page-152"></span>

|**Parameter Number:**|5421|**Unit:**|s|
|---|---|---|---|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## Group 5.2.11 Run Permissive

## P 5.2.11.1 Run Permissive Enable

Enables the run permissive functionality.

|**Default Value:**|False|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|5002|**Unit:**|–|
|**Data Type:**|BOOL|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Disabled|Disables the function.|
|1|Enabled|Enables the function.|

## P 5.2.11.2 Run Permissive Input

Select the run permissive digital input terminal. Used to monitor for the external condition to become true, after which the motor can start spinning.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>5003|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

## P 5.2.11.3 Run Permissive Output

Select the run permissive digital output terminal. Set to trigger an external component when the motor starts.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|5007|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

## Group 5.2.14 Torque Limits

## P 5.2.14.1 Motoring Torque Limit

Set the torque limit in motoring mode (quadrants 1 and 3) in % of nominal motor torque.

|**Default Value:**|300|**Parameter Type:**|Range (0 — 500)|
|---|---|---|---|
|**Parameter Number:**|1321|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Conditional Write|

## P 5.2.14.2 Regenerative Torque Limit

Set the torque limit in regenerative mode (quadrants 2 and 4) in % of nominal motor torque.

|**Default Value:**|300|**Parameter Type:**|Range (0 — 500)|
|---|---|---|---|
|**Parameter Number:**|1323|**Unit:**|%|

![](../../_img/p0152-21.png){width=701px}

<span id="page-153"></span>

|**Data Type:**<br>5.2.14.3 Motoring<br>elect the response for|REAL<br>Torque Limit Response<br>running in motoring torque limit af|**Access Type:**<br>ter the time delay defined.|Read/Conditional Write|
|---|---|---|---|
|**Default Value:**|0 (No response)|**Parameter Type:**|Selection|
|**Parameter Number:**|2361|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

## P 5.2.14.3 Motoring Torque Limit Response

Select the response for running in motoring torque limit after the time delay defined.

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|No response|The event is ignored.|
|1|Info|The event is logged in the event log.|
|3|Warning|Event will raise a warning and be added to event history log.|
|10|Fault|The drive issues a fault and coasts the motor.|

## P 5.2.14.4 Motoring Torque Limit Delay

Set the delay the drive is allowed to be in motoring torque limit before a response is issued.

|**Default Value:**|–|**Parameter Type:**|Range (0 — 65000)|
|---|---|---|---|
|**Parameter Number:**|2358|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## P 5.2.14.5 Regenerative Torque Limit Response

Select the response for running in regenerative torque limit after the time delay defined.

|**Default Value:**|0 (No response)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2362|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|No response|The event is ignored.|
|1|Info|The event is logged in the event log.|
|3|Warning|Event will raise a warning and be added to event history log.|
|10|Fault|The drive issues a fault and coasts the motor.|

## P 5.2.14.6 Regenerative Torque Limit Delay

Set the delay the drive is allowed to be in regenerative torque limit before a response is issued.

|**Default Value:**|–|**Parameter Type:**|Range (0 — 65000)|
|---|---|---|---|
|**Parameter Number:**|2363|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

![](../../_img/p0153-17.png){width=720px}

<span id="page-154"></span>

## Group 5.2.15 Live Zero

## P 5.2.15.2 Live Zero Response

Select the drive response to a missing input signal (live zero).

|**Default Value:**|3 (Warning)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|4555|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|No Action|The event is ignored.|
|1|Info|The event is logged in the event log.|
|3|Warning|The drive issues a warning.|
|10|Fault|The drive issues a fault.|
