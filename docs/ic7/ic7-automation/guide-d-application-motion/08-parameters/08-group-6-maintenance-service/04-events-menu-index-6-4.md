# 8.8.4 Events (Menu Index 6.4)

## 8.8.4.1 Group 6.4.3 Event Simulation

### P 6.4.3.1 Simulate Event

Select a response to trigger a simulated event.

|**Default Value:**|0 (No Action)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|1400|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|No Action|No event is triggered.|
|1|Response 1|Activate event response 1.|

![](../../_img/p0349-22.png){width=720px}

<span id="page-350"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|2|Response 2|Activate event response 2.|
|3|Response 3|Activate event response 3.|
|4|Response 4|Activate event response 4.|
|5|Response 5|Activate event response 5.|
|6|Response 6|Activate event response 6.|
|7|Response 7|Activate event response 7.|
|8|Response 8|Activate event response 8.|
|9|Response 9|Activate event response 9.|
|10|Response 10|Activate event response 10.|

### P 6.4.3.2 Simulate Persisting Event

Select a response to trigger a persisting simulated event. Set back to 0 to allow a reset.

|**Default Value:**|0 (No Action)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|1401|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|No Action|No event is triggered.|
|1|Response 1|Activate event response 1.|
|2|Response 2|Activate event response 2.|
|3|Response 3|Activate event response 3.|
|4|Response 4|Activate event response 4.|
|5|Response 5|Activate event response 5.|
|6|Response 6|Activate event response 6.|
|7|Response 7|Activate event response 7.|
|8|Response 8|Activate event response 8.|
|9|Response 9|Activate event response 9.|
|10|Response 10|Activate event response 10.|

### P 6.4.3.3 Simulate Event Number

Set the number of the event to be simulated.

|**Default Value:**|5260|**Parameter Type:**|Range (0 — 65535)|
|---|---|---|---|
|**Parameter Number:**|1402|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

<span id="page-351"></span>

## 8.8.4.2 Group 6.4.4 Auto Reset

The automatic reset function enables the resetting of events without the need for a manual reset operation. This function is enabled with parameter 6.4.4.1 Auto Reset.

When the function is enabled, a timer starts when an event requiring a reset is first triggered. An automatic reset is attempted at the end of each time interval. If any event requiring a reset is still active, the automatic reset attempt does not succeed, and the timer continues running. Once the maximum number of automatic reset attempts is reached, the automatic reset function stops, and a manual reset is required to clear the events.

If all events are reset (through either an automatic or manual reset), the function resets the number of attempts and stops the timer. The next event to trigger will begin a new cycle.

**NOTICE**

Before activating any automatic fault reset functions or changing limit values, make sure that no dangerous situations can occur after restart. If the auto reset function is activated, the device connected to the drive output starts automatically after an automatic fault reset.

**NOTICE**

A small set of events cannot be reset by the auto reset functionality, either because of safety reasons or because the events are critical for the lifetime of the drive.

### P 6.4.4.1 Auto Reset

Enable the automatic resetting of faults.

|**Default Value:**|False|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|1405|**Unit:**|–|
|**Data Type:**|BOOL|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Disabled|Disables the function.|
|1|Enabled|Enables the function.|

### P 6.4.4.2 Auto Reset Max Attempts

Set the maximum number of automatic resets that is allowed before a manual reset is required. 0 means the drive will auto reset infinite times. Some events can not be auto reset due to hardware protection or for safety reasons.

|**Default Value:**|3|**Parameter Type:**|Range (0 — 20)|
|---|---|---|---|
|**Parameter Number:**|1406|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

### P 6.4.4.3 Auto Reset Time Interval

Set the time interval from when an event happens to when it is automatically reset.

|**Default Value:**|10|**Parameter Type:**|Range (1 — 600)|
|---|---|---|---|
|**Parameter Number:**|1407|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

![](../../_img/p0351-20.png){width=720px}

<span id="page-352"></span>
