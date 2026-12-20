# Group 5.26 Additional Status Outputs

|Group 5.26 Additional Status Outputs|||
|Group 5.26.1 General Digital Outputs|||

### P 5.26.1.1 Ready Output

Select an output to indicate that the unit is in ready mode.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>205|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

### P 5.26.1.2 Run Output

Select an output to indicate that the unit is in run mode.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>206|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

### P 5.26.1.3 On Reference Output

Select an output to indicate that the unit is on reference.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>207|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

### P 5.26.1.4 Fault Event Output

Select an output to indicate that a fault has occurred.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>208|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

### P 5.26.1.5 Warning Event Output

Select an output to indicate that a warning has occurred.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>209|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

### P 5.26.1.26 Motor Disconnected Output

Select an output to indicate that the motor is disconnected. Motor check must be enabled in disconnected motor response.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>216|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

<span id="page-210"></span>

## Group 5.26.5 Scalable Analog Output

## Group 5.26.5.1 Scalable Analog Signal 1

### P 5.26.5.1.1 Analog Signal 1 Signal Selection

Select a signal for the analog output with custom scaling.

|**Default Value:**|0 (None)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2380|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|None|Nothing selected.|
|2950|Heat Sink Temperature|Shows the temperature of the power unit heat sink.|
|9044|DC-link Voltage|Shows the actual DC-link voltage.|
|9000|Motor Current|Shows the actual motor current.|
|9005|Motor Voltage|Shows the actual motor voltage.|
|9009|Motor Torque|Shows the actual motor torque.|
|9008|Motor Shaft Power|Shows the actual power at the motor shaft.|
|9011|Motor Speed|Shows the actual motor speed.|
|9015|Output Frequency|Shows the output frequency.|
|1718|Speed Reference|Shows the speed reference.|

### P 5.26.5.1.2 Analog Signal 1 Terminal Output

Select an output for analog signal 1.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>2381|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

### P 5.26.5.1.3 Analog Signal 1 Scale Minimum

Set the minimum value used for the scaling of analog signal 1.

|**Default Value:**|0|**Parameter Type:**|Range (-30000 — 30000)|
|---|---|---|---|
|**Parameter Number:**|2382|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.26.5.1.4 Analog Signal 1 Scale Maximum

Set the maximum value used for the scaling of analog signal 1.

|**Default Value:**|50|**Parameter Type:**|Range (-30000 — 30000)|
|---|---|---|---|
|**Parameter Number:**|2383|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

![](../../_img/p0210-17.png){width=701px}

<span id="page-211"></span>

### P 5.26.5.1.5 Analog Signal 1 Filter time

Set the filter time for the scaling of analog signal 1.

|**Default Value:**|0.01|**Parameter Type:**|Range (0 — 50)|
|---|---|---|---|
|**Parameter Number:**|2384|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## Group 5.26.5.2 Scalable Analog Signal 2

### P 5.26.5.2.1 Analog Signal 2 Signal Selection

Select a signal for the analog output with custom scaling.

|**Default Value:**|0 (None)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2385|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|None|Nothing selected.|
|2950|Heat Sink Temperature|Shows the temperature of the power unit heat sink.|
|9044|DC-link Voltage|Shows the actual DC-link voltage.|
|9000|Motor Current|Shows the actual motor current.|
|9005|Motor Voltage|Shows the actual motor voltage.|
|9009|Motor Torque|Shows the actual motor torque.|
|9008|Motor Shaft Power|Shows the actual power at the motor shaft.|
|9011|Motor Speed|Shows the actual motor speed.|
|9015|Output Frequency|Shows the output frequency.|
|1718|Speed Reference|Shows the speed reference.|

### P 5.26.5.2.2 Analog Signal 2 Terminal Output

Select an output for analog signal 2.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2386|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

### P 5.26.5.2.3 Analog Signal 2 Scale Minimum

Set the minimum value used for the scaling of analog signal 2.

|**Default Value:**|0|**Parameter Type:**|Range (-30000 — 30000)|
|---|---|---|---|
|**Parameter Number:**|2387|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

P 5.26.5.2.4 Analog Signal 2 Scale Maximum

<span id="page-212"></span>

Set the maximum value used for the scaling of analog signal 2.

|**Default Value:**|50|**Parameter Type:**|Range (-30000 — 30000)|
|---|---|---|---|
|**Parameter Number:**|2388|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.26.5.2.5 Analog Signal 2 Filter time

Set the filter time for the scaling of analog signal 2.

|**Default Value:**|0.01|**Parameter Type:**|Range (0 — 50)|
|---|---|---|---|
|**Parameter Number:**|2389|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## Group 5.26.5.3 Scalable Analog Signal 3

### P 5.26.5.3.1 Analog Signal 3 Signal Selection

Select a signal for the analog output with custom scaling.

|**Default Value:**|0 (None)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2390|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|None|Nothing selected.|
|2950|Heat Sink Temperature|Shows the temperature of the power unit heat sink.|
|9044|DC-link Voltage|Shows the actual DC-link voltage.|
|9000|Motor Current|Shows the actual motor current.|
|9005|Motor Voltage|Shows the actual motor voltage.|
|9009|Motor Torque|Shows the actual motor torque.|
|9008|Motor Shaft Power|Shows the actual power at the motor shaft.|
|9011|Motor Speed|Shows the actual motor speed.|
|9015|Output Frequency|Shows the output frequency.|
|1718|Speed Reference|Shows the speed reference.|

### P 5.26.5.3.2 Analog Signal 3 Terminal Output

Select an output for analog signal 3.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>2391|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

### P 5.26.5.3.3 Analog Signal 3 Scale Minimum

Set the minimum value used for the scaling of analog signal 3.

<span id="page-213"></span>

|**Default Value:**|0|**Parameter Type:**|Range (-30000 — 30000)|
|---|---|---|---|
|**Parameter Number:**|2392|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.26.5.3.4 Analog Signal 3 Scale Maximum

Set the maximum value used for the scaling of analog signal 3.

|**Default Value:**|50|**Parameter Type:**|Range (-30000 — 30000)|
|---|---|---|---|
|**Parameter Number:**|2393|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.26.5.3.5 Analog Signal 3 Filter time

Set the filter time for the scaling of analog signal 3.

|**Default Value:**|0.01|**Parameter Type:**|Range (0 — 50)|
|---|---|---|---|
|**Parameter Number:**|2394|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## Group 5.26.5.4 Scalable Analog Signal 4

### P 5.26.5.4.1 Analog Signal 4 Signal Selection

Select a signal for the analog output with custom scaling.

|**Default Value:**|0 (None)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2395|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|None|Nothing selected.|
|2950|Heat Sink Temperature|Shows the temperature of the power unit heat sink.|
|9044|DC-link Voltage|Shows the actual DC-link voltage.|
|9000|Motor Current|Shows the actual motor current.|
|9005|Motor Voltage|Shows the actual motor voltage.|
|9009|Motor Torque|Shows the actual motor torque.|
|9008|Motor Shaft Power|Shows the actual power at the motor shaft.|
|9011|Motor Speed|Shows the actual motor speed.|
|9015|Output Frequency|Shows the output frequency.|
|1718|Speed Reference|Shows the speed reference.|

### P 5.26.5.4.2 Analog Signal 4 Terminal Output

Select an output for analog signal 4.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|

<span id="page-214"></span>

|**Parameter Number:**<br>2396|**Unit:**|–|
|---|---|---|
|**Data Type:**<br>UINT<br>5.26.5.4.3 Analog Signal 4 Scale Minimum|**Access Type:**|Read/Write|
|et the minimum value used for the scaling of analog signal 4.<br>**Default Value:**<br>0|**Parameter Type:**|Range (-30000 — 30000)|
|**Parameter Number:**<br>2397|**Unit:**|–|
|**Data Type:**<br>REAL|**Access Type:**|Read/Write|

### P 5.26.5.4.3 Analog Signal 4 Scale Minimum

Set the minimum value used for the scaling of analog signal 4.

### P 5.26.5.4.4 Analog Signal 4 Scale Maximum

Set the maximum value used for the scaling of analog signal 4.

|**Default Value:**|50|**Parameter Type:**|Range (-30000 — 30000)|
|---|---|---|---|
|**Parameter Number:**|2398|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.26.5.4.5 Analog Signal 4 Filter time

Set the filter time for the scaling of analog signal 4.

|**Default Value:**|0.01|**Parameter Type:**|Range (0 — 50)|
|---|---|---|---|
|**Parameter Number:**|2399|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|
