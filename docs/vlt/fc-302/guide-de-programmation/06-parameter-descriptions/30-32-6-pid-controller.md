# 6.30 32-6* PID Controller

### 32-60 Proportional Factor

|**Default value:**|30|**Parameter type:**|Range, 0 - 100000|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

The proportional factor indicates the linear correction factor with which the deviation between the current set and actual position is evaluated. The motor speed is then corrected accordingly.

### 32-61 Derivative Factor

|**Default value:**|0|**Parameter type:**|Range, 0 - 100000|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

<span id="page-646"></span>

The derivative value is the correction factor with which the changing speed of a motor position error is evaluated. The derivative value prevents overswing due to a high P-share and dampens the system.

### 32-62 Integral Factor

|**Default value:**|0|**Parameter type:**|Range, 0 - 100000|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

The integral factor is the weighting factor with which, at time n, the sum of all motor position errors are evaluated.

### 32-63 Limit Value for Integral Sum

|**Default value:**|1000|**Parameter type:**|Range, 0 - 1000|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

This parameter limits the integral sum to avoid instability and PID wind-up if a feedback error occurs.

### 32-64 PID Bandwidth

|**Default value:**|1000|**Parameter type:**|Range, 0 - 1000|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

The value 1000 means that the PID filter can output the full command value. For a Bandwidth of 500 only 50 % of the set value is output.

### 32-65 Velocity Feed-Forward

|**Default value:**|0|**Parameter type:**|Range, 0 - 100000|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

Velocity Feed-forward is a scaling factor that is multiplied with the derivative of the setpoint position (the velocity of the setpoint). Use this function to get a more dynamic controller.

### 32-66 Acceleration Feed-Forward

|**Default value:**|0|**Parameter type:**|Range, 0 - 100000|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

Acceleration Feed-forward is multiplied with the 2nd derivative of the setpoint position (the acceleration of the setpoint), and the result is added to the control signal. Use this function to give an extra boost during acceleration.

### 32-67 Max. Tolerated Position Error

|**Default value:**|20000|**Parameter type:**|Range,|1 - 1073741823|
|---|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|0||
|**Data type:**|Uint32|**Change during operation:**|True||

![](../_img/p0646-19.png){width=701px}

<span id="page-647"></span>

This parameter defines the maximum error allowed between the actual position and the calculated command position. If the actual error exceeds the value set in this parameter, the position control fault alarm is triggered.

### 32-68 Reverse Behavior for Slave

|**Default value:**|[0] Reversing|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|
|**Option**|**Name**|**Description**||
|[0]*|Reversing allowed|||
|[1]|Rev. when master|||
|[2]|Reversing blocked|||

### 32-69 Sampling Time for PID Control

|**Default value:**|1 ms|**Parameter type:**|Range,|1 - 1000 ms|
|---|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|-3||
|**Data type:**|Uint16|**Change during operation:**|True||

Sample time of the PID controller. Increase the time if the controller is unstable because of a low-resolution feedback signal or very high load inertia.

32-70 Scan Time for Profile Generator

|**Default value:**|1 ms|**Parameter type:**|Range, 1 - 5 ms|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|-3|
|**Data type:**|Uint8|**Change during operation:**|True|

Sample time of the profile generator. Increasing the time speeds up the execution of the application program execution. However, it also reduces control performance so the sample time should not be increased too much if dynamic control is required.

32-71 Size of the Control Window (Activation)

|**Default value:**|0|**Parameter type:**|Range, 0 - 1073741823|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

32-72 Size of the Control Window (Deactiv.)

|**Default value:**|0|**Parameter type:**|Range, 0 - 1073741823|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

32-73 Integral Limit Filter Time

|**Default value:**|0 ms|**Parameter type:**|Range, -10000 - 10000 ms|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|-3|

![](../_img/p0647-16.png){width=720px}

<span id="page-648"></span>

|**Data type:**<br>2-74 Position Err|Int16<br>or Filter Time|**Change during operation:**|True|
|---|---|---|---|
|**Default value:**|0 ms|**Parameter type:**|Range, 0 - 10000 ms|
|**Setup:**|2 setups|**Conversion index:**|-3|
|**Data type:**|Int16|**Change during operation:**|True|

32-74 Position Error Filter Time

The position error is only activated if the position error value set in parameter 32-67 Max. Tolerated Position Error is exceeded for a time longer than the setting in this parameter.
