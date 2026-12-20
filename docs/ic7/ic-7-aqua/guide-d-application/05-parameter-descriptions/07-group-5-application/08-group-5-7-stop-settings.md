# Group 5.7 Stop Settings

## Stop Settings Overview

### DC braking

The application software enables configuration of DC braking for induction motor control.

By default, the DC brake is disabled and parameter 5.6.2.1 DC Start Time is set to 0.

The following settings can be configured:

- Speed at which DC braking starts by setting the required speed with parameter 5.7.2.3 DC Brake Speed.

- Percentage of the brake current to be applied to the motor with parameter 5.7.2.2 DC Brake Current.

- Duration for which the DC brake is active for a DC-braking current injection with parameter 5.7.2.1 DC-Brake Time.

The following illustration shows a DC-braking scenario.

![](../../_img/p0173-11.png){width=682px}

**Figure 84: DC Braking and DC Stop**

### DC stop and stop delay

Besides the DC brake, the application software allows the configuring of DC stop, which can be used for DC hold or magnetization

purposes. DC stop is configured with parameters 5.7.2.5 DC Stop Current % and 5.7.2.4 DC Stop Time. By default, DC stop is disabled and the parameter 5.7.2.4 DC Stop Time is set to 0.

DC stop is always applied at zero speed and as the last activity before the drive begins to coast.

![](../../_img/p0173-17.png){width=682px}

**Figure 85: DC Stop and Stop Delay**

<span id="page-174"></span>

When both parameters 5.7.1.1 Stop Zero Speed Time and 5.7.2.4 DC Stop Timeare set to -1, parameter 5.7.1.1 Stop Zero Speed Time has priority.

To introduce stop delay, use parameter 5.7.1.1 Stop Zero Speed Time. By default, stop delay is disabled, and parameter 5.7.1.1 Stop Zero Speed Time is set to 0. The parameter defines the duration from reaching 0 speed to the time when the drive stops modulating or continues with DC stop. During the stop delay duration, the drive remains in run mode, modulates, and reacts to load changes.

IMPORTANT: When the drive is configured for DC braking, parameter 5.7.1.1 Stop Zero Speed Timehas no effect.

## Group 5.7.1 Settings

### P 5.7.1.1 Stop Zero Speed Time

Set the time that motor control stays active after reaching 0 speed. The value -1 means indefinitely.

|**Default Value:**|–|**Parameter Type:**|Range (-1 — 10000)|
|---|---|---|---|
|**Parameter Number:**|2331|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.7.1.3 Torque Ramp Down Time

Set the time for ramping down the remaining torque after reaching standstill.

|**Default Value:**|–|**Parameter Type:**|Range (0 — 10000)|
|---|---|---|---|
|**Parameter Number:**|2336|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.7.1.4 Zero-speed Detection Level

Set the speed that is considered standstill.

|**Default Value:**|0.2|**Parameter Type:**|Range (0 — 2)|
|---|---|---|---|
|**Parameter Number:**|2339|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.7.1.5 Zero-speed Detection Delay

Set the time that the speed must be below zero-speed detection level before standstill is detected.

|**Default Value:**|0.02|**Parameter Type:**|Range (0 — 2)|
|---|---|---|---|
|**Parameter Number:**|2356|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## Group 5.7.2 DC Injection

### P 5.7.2.1 DC-brake Time

Set the duration for a DC braking current injection.

|**Default Value:**|–|**Parameter Type:**|Range (0 — 10000)|
|---|---|---|---|
|**Parameter Number:**|2267|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

<span id="page-175"></span>

### P 5.7.2.2 DC-brake Current

Set the DC braking current in % of nominal motor current.

|**Default Value:**|–|**Parameter Type:**|Range (0 — 1000)|
|---|---|---|---|
|**Parameter Number:**|2266|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.7.2.3 DC-brake Speed

Set the speed below which DC braking is activated.

|**Default Value:**|–|**Parameter Type:**|Range (0 — \*)|
|---|---|---|---|
|**Parameter Number:**|2268|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.7.2.4 DC Stop Time

Set the DC stopping injection duration. The value -1 means indefinitely.

|**Default Value:**<br>–|**Parameter Type:**|Range (-1 — 10000)|
|---|---|---|
|**Parameter Number:**<br>2320|**Unit:**|s|
|**Data Type:**<br>REAL|**Access Type:**|Read/Write|

### P 5.7.2.5 DC Stop Current

Set the DC stopping current in % of nominal motor current. Applied after the drive has reached standstill.

|**Default Value:**<br>–|**Parameter Type:**|Range (0 — 1000)|
|---|---|---|
|**Parameter Number:**<br>2321|**Unit:**|%|
|**Data Type:**<br>REAL|**Access Type:**|Read/Write|

## Group 5.7.3 Quick Stop

### P 5.7.3.1 Quick Stop Inverse Input

Select an input terminal for activating the Quick Stop Inverse function.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>212|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

### P 5.7.3.2 Quick Stop Ramp Time

Set the deceleration time for the quick stop ramp.

|**Default Value:**|1|**Parameter Type:**|Range (0 — 10000)|
|---|---|---|---|
|**Parameter Number:**|1129|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.7.3.8 Allow Quick Stop In All Control Places

Allow quick stop in all control places, including local control.

<span id="page-176"></span>

|**Default Value:**|0 (Disabled)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|213|**Unit:**|–|
|**Data Type:**|BOOL|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Disabled|Disables the function.|
|1|Enabled|Enables the function.|

## Group 5.7.4 AC Brake

### P 5.7.4.1 AC Brake

Enables the AC Brake.

|**Default Value:**|False|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|4026|**Unit:**|–|
|**Data Type:**|BOOL|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Disabled|Disables the function.|
|1|Enabled|Enables the function.|

### P 5.7.4.2 AC-brake Voltage Control Kp

Set the scaling of the proportional gain of the AC-brake controller.

|**Default Value:**|100|**Parameter Type:**|Range (0 — 500)|
|---|---|---|---|
|**Parameter Number:**|4027|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.7.4.3 AC-brake Voltage Control Ti

Set the scaling of the integral time of the AC-brake controller.

|**Default Value:**|100|**Parameter Type:**|Range (0 — 500)|
|---|---|---|---|
|**Parameter Number:**|4028|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.7.4.4 AC-brake Current

Set the maximum allowed motor current in % of nominal motor current when AC brake is enabled.

|**Default Value:**|100|**Parameter Type:**|Range (0 — 150)|
|---|---|---|---|
|**Parameter Number:**|4057|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

<span id="page-177"></span>
