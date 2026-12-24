# 8.7.4 Group 5.3 Load

## 8.7.4.1 Group 5.3.1 Load Status

### P 5.3.1.1 Inertia Estimation Status

Shows the status of the inertia estimation routine. 0 = Inactive, 1 = In progress, 2 = Completed successfully, 3 = Completed unsuccessfully.

|**Default Value:**|NA|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|666|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read Only|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Inactive||
|1|In progress||
|2|Completed successfully||
|3|Completed unsuccessfully||

## 8.7.4.2 Group 5.3.2 Inertia

### P 5.3.2.1 Inertia Estimation Mode

Set the mode for the intertia estimation.

|**Default Value:**|0 (Off)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|668|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Conditional Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Off|The feature is disabled.|
|1|Without load profile|The next start command intiates a test sequence - Without speed<br>dependent load.|
|2|With load profile|The next start command initiates a test sequence - With speed<br>dependent load.|

### P 5.3.2.2 Inertia Estimation Timeout

Set the time after which an event message is generated if inertia estimation cannot be finalized.

<span id="page-199"></span>

|**Default Value:**|900|**Parameter Type:**|Range (120 — 1800)|
|---|---|---|---|
|**Parameter Number:**|669|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.3.2.3 System Inertia

Set the system inertia.

|**Default Value:**|–|**Parameter Type:**|Range (0 — 10000)|
|---|---|---|---|
|**Parameter Number:**|667|**Unit:**|kgm²|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## 8.7.4.3 Group 5.3.3 Torque & AEO

### P 5.3.3.1 Torque Characteristic

Select the torque characteristics matching the application needs.

|**Default Value:**|0 (Constant torque (CT))|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2809|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Constant torque (CT)|Typically used for applications where high load is present in the<br>full speed range.|
|1|Variable torque (VT)|Typically used with quadratic loads like fans and centrifugal<br>pumps.|
|2|Automatic Energy Optimization (AEO)|Motor magnetization is adapted to the current load. This<br>functionality optimizes energy efficiency, but reduces dynamics to<br>torque changes.|

### P 5.3.3.2 AEO Minimum Speed

Set the speed above which Automatic Energy Optimization (AEO) is active.

|**Default Value:**|10|**Parameter Type:**|Range (0 — 2000)|
|---|---|---|---|
|**Parameter Number:**|2810|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.3.3.3 AEO Minimum Magnetization

Set the minimum magnetization current used by Automatic Energy Optimization (AEO).

|**Default Value:**|40|**Parameter Type:**|Range (0 — 100)|
|---|---|---|---|
|**Parameter Number:**|2811|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

P 5.3.3.4 Variable Torque Zero Speed Magnetization

<span id="page-200"></span>

Set the magnetization current level at 0 speed. Used in variable torque (VT) setting.

|**Default Value:**|66|**Parameter Type:**|Range (40 — 90)|
|---|---|---|---|
|**Parameter Number:**|8020|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|
