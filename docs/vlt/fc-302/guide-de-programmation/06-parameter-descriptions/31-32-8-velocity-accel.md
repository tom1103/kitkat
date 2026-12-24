# 6.31 32-8* Velocity & Accel.

### 32-80 Maximum Velocity (Encoder)

|**Default value:**|1500 RPM|**Parameter type:**|Range, 1 - 100000 RPM|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|67|
|**Data type:**|Uint32|**Change during operation:**|True|

This parameter defines the maximum velocity in RPM during motion control.

### 32-81 Shortest Ramp

|**Default value:**|1 s|**Parameter type:**|Range, 0.001 - 3600 s|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

This parameter defines the quick-stop ramp time from the maximum allowed velocity to 0 for motion control.

### 32-82 Ramp Type

|**Default value:**|[0] Linear|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|
|**Option**|**Name**|**Description**||
|[0]*|Linear|||
|[1]|S-ramp const jerk|||
|[2]|S-ramp const time|||
|[4]|Linear anti-sway|NOTE:This option is only av<br>version 48.96 and newer.|ailable in FC 302 with IMC software|

<span id="page-649"></span>

|**Option**|**Name**|**Description**||
|---|---|---|---|
|[5]|Linear anti-oscillate|||
|||NOTE:This option is only av<br>version 49.10 and newer.|ailable in FC 302 with IMC software|
|[6]|S-ramp anti-oscillate|||
|||NOTE:This option is only av<br>version 49.10 and newer.|ailable in FC 302 with IMC software|
|32-83 Velocity Re<br>|solution|||
|**Default value:**|100|**Parameter type:**|Range, 1 - 1073741823|
|**Setup:**|2 setups|**Conversion index:**|0|
|**Data type:**<br>32-84 Default Vel|Uint32<br>ocity|**Change during operation:**|True|
|**Default value:**|50|**Parameter type:**|Range, 1 - 1073741823|
|**Setup:**|2 setups|**Conversion index:**|0|
|**Data type:**<br>32-85 Default Acc|Uint32<br>eleration|**Change during operation:**|True|
|**Default value:**|50|**Parameter type:**|Range, 1 - 1073741823|
|**Setup:**|2 setups|**Conversion index:**|0|
|**Data type:**<br>32-86 Acc. Up for<br>|Uint32<br>Limited Jerk|**Change during operation:**<br>|True<br>|
|**Default value:**|100 ms|**Parameter type:**|Range, 0 - 1073741823 ms|
|**Setup:**|2 setups|**Conversion index:**|-3|
|**Data type:**<br>32-87 Acc. Down|Uint32<br>for Limited Jerk|**Change during operation:**|True|
|**Default value:**|0 ms|**Parameter type:**|Range, 0 - 1073741823 ms|
|**Setup:**|2 setups|**Conversion index:**|-3|
|**Data type:**<br>32-88 Dec. Up for|Uint32<br>Limited Jerk|**Change during operation:**|True|
|**Default value:**|0 ms|**Parameter type:**|Range, 0 - 1073741823 ms|
|**Setup:**|2 setups|**Conversion index:**|-3|
|**Data type:**|Uint32|**Change during operation:**|True|
|32-89 Dec. Down<br>**Default value:**|for Limited Jerk<br>0 ms|**Parameter type:**|Range, 0 - 1073741823 ms|

<span id="page-650"></span>

|**Setup:**|2 setups|**Conversion index:**|-3|
|---|---|---|---|
|**Data type:**|Uint32|**Change during operation:**|True|
