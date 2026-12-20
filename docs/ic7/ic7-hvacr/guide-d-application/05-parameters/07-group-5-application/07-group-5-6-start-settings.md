# Group 5.6 Start Settings

## Start Settings Overview

The application software provides the possibility to configure a DC start before entering normal motor control, for purposes of motor pre-heating, pre-magnetization, DC holding, or a start delay.

<span id="page-167"></span>

![](../../_img/p0167-01.png){width=682px}

**Figure 81: Induction Motor Start from Zero Speed with DC Start and Start Zero Speed Time > 0**

DC start is configured using 3 parameters, 5.6.2.3 DC Start Current %, 5.6.2.1 DC Start Time, and 5.6.2.2 DC Start Rise Time.

By default, DC start is disabled by setting parameter 5.6.2.1 DC Start Time to 0. The following illustration shows an example of starting an induction at zero speed.

DC start is also used as a start delay by setting parameter 5.6.2.1 DC Start Time to the desired delay time and 5.6.2.3 DC Start Current % to 0.

DC start is only applied when starting at zero speed, or when parameter 5.6.1.2 Enable Flying Start is set to 0 [Disable] and motor backemf voltage is not detected.

### Synchronous motor control start settings

DC start is also possible from zero speed with synchronous motor control.

The following illustration shows a zero-speed example with DC start and initial position handling as rotor angle detection. To set the initial position handling to rotor angle detection, set parameter 5.6.3.1 Sync. Motor Start Mode to 0 [Rotor angle detection].

![](../../_img/p0167-10.png){width=682px}

**Figure 82: Synchronous Motor Start from Zero Speed with DC Start**

<span id="page-168"></span>

As an alternative to rotor angle detection for a synchronous motor, it is possible to set the initial position handling as rotor angle parking by setting parameter 5.6.3.1 Sync. Motor Start Mode to 1 [Rotor angle parking]. This option forces the motor shaft to move to a fixed position defined by the parameter 5.6.3.5 Sync. Motor Parking Angle Reference, before ramp release.

Synchronous motor start from zero speed with DC-Start and parking is shown in the following illustration.

![](../../_img/p0168-03.png){width=438px}

![](../../_img/p0168-04.png){width=7px}

**Figure 83: Synchronous Motor Start from Zero Speed with DC Start and Parking**

## Group 5.6.1 General Settings

### P 5.6.1.1 Magnetization Time

Set a delay to magnetize the motor or synchronize parallel motors before starting ramping. Set to -1 for automatic calculation.

|**Default Value:**|-1|**Parameter Type:**|Range (-1 — 10000)|
|---|---|---|---|
|**Parameter Number:**|2328|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.6.1.2 Flying Start

Enables a flying start. The drive will detect its current speed at the moment the start signal is given, and start to ramp towards the given reference.

|**Default Value:**|False|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|4025|**Unit:**|–|
|**Data Type:**|BOOL|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Disabled|Disables the function.|
|1|Enabled|Enables the function.|

### P 5.6.1.5 Run Enable Input

Select an input enabling the drive to run.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>103|**Unit:**|–|

![](../../_img/p0168-18.png){width=701px}

<span id="page-169"></span>

|**Data Type:**<br>5.6.1.11 Flying Star<br>elect whether the sea|UINT<br>t Search Direction<br>rch direction for flying start can be li|**Access Type:**<br>mited by speed limits.|Read/Write|
|---|---|---|---|
|**Default Value:**|0 (Based on speed limits)|**Parameter Type:**|Selection|
|**Parameter Number:**|4622|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

### P 5.6.1.11 Flying Start Search Direction

Select whether the search direction for flying start can be limited by speed limits.

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Based on speed limits|Flying start does not search for the motor in rotating directions<br>limited by speed limit parameters.|
|1|Both directions|Flying start searches for the motor in both rotating directions<br>regardless of any speed limits.|

## Group 5.6.2 DC Start

### P 5.6.2.1 DC Start Time

Set the duration of the current injection during DC start.

|**Default Value:**|–|**Parameter Type:**|Range (0 — 10000)|
|---|---|---|---|
|**Parameter Number:**|2264|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.6.2.2 DC Start Current Rise Time

Set the time to ramp the current from 0 to the specified injection level.

|**Default Value:**|–|**Parameter Type:**|Range (0 — 100)|
|---|---|---|---|
|**Parameter Number:**|2265|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.6.2.3 DC Start Current

Set the DC current in % of nominal motor current. This current is injected during the DC start time.

|**Default Value:**|–|**Parameter Type:**|Range (0 — 1000)|
|---|---|---|---|
|**Parameter Number:**|2263|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## Group 5.6.3 Synchronous Motor Start

### P 5.6.3.1 Sync. Motor Start Mode

Set the synchronous motor initial postion handling.

|**Default Value:**|1 (Rotor angle detection)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2322|**Unit:**|–|

<span id="page-170"></span>

|**Data Type:**|UINT|**Access Type:**<br>Read/Write|
|---|---|---|
|he following are the<br>**Selection Number**|selections for the parameter.<br>**Selection Name**|**Selection Description**|
|0|Disabled|Drive will not try to obtain motor angle.|
|1|Rotor angle detection|The drive will force the motor to be at the angle set as motor<br>parking angle.|
|2|Rotor angle parking|The drive will force the motor to be at the angle set as motor<br>parking angle.|

The following are the selections for the parameter.

### P 5.6.3.2 Sync. Motor Detection Current

Set the rotor angle detection gain in % of the nominal motor current.

|**Default Value:**|150|**Parameter Type:**|Range (0 — 200)|
|---|---|---|---|
|**Parameter Number:**|2323|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.6.3.3 Sync. Motor Parking Time

Set the duration of the rotor parking.

|**Default Value:**|3|**Parameter Type:**|Range (0 — 10000)|
|---|---|---|---|
|**Parameter Number:**|2324|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.6.3.4 Sync. Motor Parking Current

Set the rotor angle parking current in % of the nominal motor current.

|**Default Value:**|100|**Parameter Type:**|Range (0 — 1000)|
|---|---|---|---|
|**Parameter Number:**|2325|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.6.3.5 Sync. Motor Parking Angle

Set the electrical parking angle for the rotor.

|**Default Value:**|–|**Parameter Type:**|Range (0 — 360)|
|---|---|---|---|
|**Parameter Number:**|2326|**Unit:**|°|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.6.3.6 Sync. Motor Parking Current Rise Time

Set the ramp-up time of the current applied during the motor parking function. A longer time provides a smoother hold, reducing mechanical stress and audible noise at standstill.

|**Default Value:**|0|**Parameter Type:**|Range (0 — 100)|
|---|---|---|---|
|**Parameter Number:**|2327|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

![](../../_img/p0170-18.png){width=701px}

<span id="page-171"></span>
