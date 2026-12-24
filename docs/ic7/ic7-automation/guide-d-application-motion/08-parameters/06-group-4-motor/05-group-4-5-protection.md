# 8.6.5 Group 4.5 Protection

### P 4.5.1 Missing Phase Start-up Detection

Enables detection of missing motor phase at start-up.

|**Default Value:**|0 (Disabled)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6070|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Disabled|Disables the function.|
|1|Enabled|Enables the function.|

### P 4.5.2 Missing Motor Phase Response

Select the response to a missing motor phase.

|**Default Value:**|1 (Fault)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2348|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|No response|The event is ignored.|
|2|Warning|The drive issues a warning.|
|1|Fault|The drive issues a fault and coasts the motor.|

![](../../_img/p0176-18.png){width=701px}

<span id="page-177"></span>

### P 4.5.3 Disconnected Motor Response

Select the response to a disconnected motor.

|**Default Value:**|0 (No response)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2349|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|No response|The event is ignored.|
|2|Warning|The drive issues a warning.|
|1|Fault|The drive issues a fault and coasts the motor.|
|3|Motor Check|The drive checks if the motor is reconnected and resumes<br>operation.|

### P 4.5.4 ETR Overtemperature Response

Select the response to motor overtemperature indicated by the electronic thermal relay (ETR).

|**Default Value:**|0 (No response)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2825|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|No response|The event is ignored.|
|1|Info|The event is logged in the event log.|
|3|Warning|The drive issues a warning.|
|9|Fault, ramp to coast|Issues a fault, ramps down, and coast.|
|10|Fault|The drive issues a fault and coasts the motor.|

### P 4.5.5 Motor Thermistor Input

Select an input for the motor thermistor feedback.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>2839|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 4.5.6 Motor Thermistor Response

Select the response to a motor thermistor event.

<span id="page-178"></span>

|**Default Value:**|9 (Fault, ramp to coast)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2846|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|3|Warning|The drive issues a warning.|
|9|Fault, ramp to coast|Issues a fault, ramps down, and coast.|
|10|Fault|The drive issues a fault and coasts the motor.|

### P 4.5.7 Motor Temperature Input

Select the input for the motor temperature sensor.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2847|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 4.5.8 Motor Temperature Warning Level

Set the temperature level for issuing a warning.

|**Default Value:**|120|**Parameter Type:**|Range (-300 — 300)|
|---|---|---|---|
|**Parameter Number:**|2848|**Unit:**|°C|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 4.5.9 Motor Temperature Fault Level

Set the temperature level for issuing a fault. The response is ramp down and coast.

|**Default Value:**|150|**Parameter Type:**|Range (-300 — 300)|
|---|---|---|---|
|**Parameter Number:**|2919|**Unit:**|°C|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 4.5.10 Motor Sync Loss

Select the drive response if the synchronization between motor and drive is lost. This is only relevant when using a permanent magnet or synchronous reluctance motor.

|**Default Value:**|3 (Warning)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2922|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

<span id="page-179"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Disable|Synchronization loss detection is disabled.|
|1|Fault|The drive issues a fault if this event happens.|
|3|Warning|The drive will issue a warning if this event happens.|

### P 4.5.11 Motor Check Retry Time

Set the time for the motor check retry. Used in combination with Motor Check as Disconnected Motor response. If the retry check fails, a Disconnected Motor event is given. When set to zero, it keeps checking for a connected motor at regular time intervals.

|**Default Value:**|–|**Parameter Type:**|Range (0 — 5)|
|---|---|---|---|
|**Parameter Number:**|2350|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 4.5.12 Demagnetization Protection

Set the maximum allowed motor current. At this level the drive will disable the inverter to protect the motor. This limit can be used to protect PM motors from demagnetization caused by too high peak currents. The value is given in percentage of motor nominal current. If set to 0, the function is disabled.

|**Default Value:**|–|**Parameter Type:**|Range (0 — \*)|
|---|---|---|---|
|**Parameter Number:**|2368|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|
