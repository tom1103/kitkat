# 8.7.20 Group 5.26 Additional Status Outputs

## 8.7.20.1 Group 5.26.1 General Digital Outputs

### P 5.26.1.1 Ready Output

Select an output to indicate that the unit is in ready mode.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>205|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

### P 5.26.1.2 Run Output

<span id="page-314"></span>

Select an output to indicate that the unit is in run mode.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>206|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.26.1.3 On Reference Output

Select an output to indicate that the unit is on reference.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|207|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.26.1.4 Fault Event Output

Select an output to indicate that a fault has occurred.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>208|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.26.1.5 Warning Event Output

Select an output to indicate that a warning has occurred.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>209|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.26.1.26 Motor Disconnected Output

Select an output to indicate that the motor is disconnected. Motor check must be enabled in disconnected motor response.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>216|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

<span id="page-315"></span>

## 8.7.20.2 Group 5.26.5 Scalable Analog Output

### 8.7.20.2.1 Group 5.26.5.1 Scalable Analog Signal 1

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
|1718|Speed Reference||
|729|Actual Position|Shows the actual position in position units.|
|737|Actual Position Error|Shows the position error (difference between actual position and<br>demanded position).|
|881|Touch Probe 1 Recorded Position|Shows the recorded actual position at the latest touch probe 1<br>event.|
|882|Touch Probe 1 Counter|Shows the number of detected touch probe 1 events since the<br>counter was reset.|
|894|Touch Probe 2 Recorded Position|Shows the recorded actual position at the latest touch probe 2<br>event.|
|895|Touch Probe 2 Counter|Shows the number of detected touch probe 2 events since the<br>counter was reset.|
|896|Touch Probe Distance|Shows the distance between the events at source B and source A.|
|||The value is updated at the event of source B.|

<span id="page-316"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|897|Distance Measurement Counter|Shows a continuous counter which is incremented with each<br>event of a distance calculation. The counter starts from 0 and<br>wraps around when exceeding 65535. The counter is reset to 0<br>when a source selection is set to Disabled.|
|9013|Superimposed Actual Distance|Shows the actual covered distance of an active superimposed<br>movement. The value is reset a every start of a superimposed<br>movement.|

### P 5.26.5.1.2 Analog Signal 1 Terminal Output

Select an output for analog signal 1.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>2381|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.26.5.1.3 Analog Signal 1 Scale Minimum

Set the minimum value used for the scaling of analog signal 1.

|**Default Value:**|-1500|**Parameter Type:**|Range (-30000 — 30000)|
|---|---|---|---|
|**Parameter Number:**|2382|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.26.5.1.4 Analog Signal 1 Scale Maximum

Set the maximum value used for the scaling of analog signal 1.

|**Default Value:**|1500|**Parameter Type:**|Range (-30000 — 30000)|
|---|---|---|---|
|**Parameter Number:**|2383|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.26.5.1.5 Analog Signal 1 Filter time

Set the filter time for the scaling of analog signal 1.

|**Default Value:**|0.005|**Parameter Type:**|Range (0 — 50)|
|---|---|---|---|
|**Parameter Number:**|2384|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### 8.7.20.2.2 Group 5.26.5.2 Scalable Analog Signal 2

### P 5.26.5.2.1 Analog Signal 2 Signal Selection

Select a signal for the analog output with custom scaling.

|**Default Value:**<br>0 (None)|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>2385|**Unit:**|–|

![](../../_img/p0316-19.png){width=701px}

<span id="page-317"></span>

|**Data Type:**|UINT|**Access Type:**<br>Read/Write|
|---|---|---|
|he following are the<br>**Selection Number**|selections for the parameter.<br>**Selection Name**|**Selection Description**|
|0|None|Nothing selected.|
|2950|Heat Sink Temperature|Shows the temperature of the power unit heat sink.|
|9044|DC-link Voltage|Shows the actual DC-link voltage.|
|9000|Motor Current|Shows the actual motor current.|
|9005|Motor Voltage|Shows the actual motor voltage.|
|9009|Motor Torque|Shows the actual motor torque.|
|9008|Motor Shaft Power|Shows the actual power at the motor shaft.|
|9011|Motor Speed|Shows the actual motor speed.|
|9015|Output Frequency|Shows the output frequency.|
|1718|Speed Reference||
|729|Actual Position|Shows the actual position in position units.|
|737|Actual Position Error|Shows the position error (difference between actual position and<br>demanded position).|
|881|Touch Probe 1 Recorded Position|Shows the recorded actual position at the latest touch probe 1<br>event.|
|882|Touch Probe 1 Counter|Shows the number of detected touch probe 1 events since the<br>counter was reset.|
|894|Touch Probe 2 Recorded Position|Shows the recorded actual position at the latest touch probe 2<br>event.|
|895|Touch Probe 2 Counter|Shows the number of detected touch probe 2 events since the<br>counter was reset.|
|896|Touch Probe Distance|Shows the distance between the events at source B and source A.<br>The value is updated at the event of source B.|
|897|Distance Measurement Counter|Shows a continuous counter which is incremented with each<br>event of a distance calculation. The counter starts from 0 and<br>wraps around when exceeding 65535. The counter is reset to 0<br>when a source selection is set to Disabled.|
|9013|Superimposed Actual Distance|Shows the actual covered distance of an active superimposed<br>movement. The value is reset a every start of a superimposed<br>movement.|

The following are the selections for the parameter.

### P 5.26.5.2.2 Analog Signal 2 Terminal Output

Select an output for analog signal 2.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>2386|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

<span id="page-318"></span>

### P 5.26.5.2.3 Analog Signal 2 Scale Minimum

Set the minimum value used for the scaling of analog signal 2.

|**Default Value:**|-1500|**Parameter Type:**|Range (-30000 — 30000)|
|---|---|---|---|
|**Parameter Number:**|2387|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.26.5.2.4 Analog Signal 2 Scale Maximum

Set the maximum value used for the scaling of analog signal 2.

|**Default Value:**|1500|**Parameter Type:**|Range (-30000 — 30000)|
|---|---|---|---|
|**Parameter Number:**|2388|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.26.5.2.5 Analog Signal 2 Filter time

Set the filter time for the scaling of analog signal 2.

|**Default Value:**|0.005|**Parameter Type:**|Range (0 — 50)|
|---|---|---|---|
|**Parameter Number:**|2389|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### 8.7.20.2.3 Group 5.26.5.3 Scalable Analog Signal 3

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

![](../../_img/p0318-17.png){width=701px}

<span id="page-319"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|1718|Speed Reference||
|729|Actual Position|Shows the actual position in position units.|
|737|Actual Position Error|Shows the position error (difference between actual position and<br>demanded position).|
|881|Touch Probe 1 Recorded Position|Shows the recorded actual position at the latest touch probe 1<br>event.|
|882|Touch Probe 1 Counter|Shows the number of detected touch probe 1 events since the<br>counter was reset.|
|894|Touch Probe 2 Recorded Position|Shows the recorded actual position at the latest touch probe 2<br>event.|
|895|Touch Probe 2 Counter|Shows the number of detected touch probe 2 events since the<br>counter was reset.|
|896|Touch Probe Distance|Shows the distance between the events at source B and source A.<br>The value is updated at the event of source B.|
|897|Distance Measurement Counter|Shows a continuous counter which is incremented with each<br>event of a distance calculation. The counter starts from 0 and<br>wraps around when exceeding 65535. The counter is reset to 0<br>when a source selection is set to Disabled.|
|9013|Superimposed Actual Distance|Shows the actual covered distance of an active superimposed<br>movement. The value is reset a every start of a superimposed<br>movement.|

### P 5.26.5.3.2 Analog Signal 3 Terminal Output

Select an output for analog signal 3.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>2391|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.26.5.3.3 Analog Signal 3 Scale Minimum

Set the minimum value used for the scaling of analog signal 3.

|**Default Value:**|-1500|**Parameter Type:**|Range (-30000 — 30000)|
|---|---|---|---|
|**Parameter Number:**|2392|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.26.5.3.4 Analog Signal 3 Scale Maximum

Set the maximum value used for the scaling of analog signal 3.

|**Default Value:**<br>1500|**Parameter Type:**|Range (-30000 — 30000)|
|---|---|---|
|**Parameter Number:**<br>2393|**Unit:**|–|

![](../../_img/p0319-12.png){width=720px}

<span id="page-320"></span>

|**Data Type:**<br>REAL<br>5.26.5.3.5 Analog Signal 3 Filter time<br>et the filter time for the scaling of analog signal 3.|**Access Type:**|Read/Write|
|---|---|---|
|**Default Value:**<br>0.005|**Parameter Type:**|Range (0 — 50)|
|**Parameter Number:**<br>2394|**Unit:**|s|
|**Data Type:**<br>REAL|**Access Type:**|Read/Write|

### P 5.26.5.3.5 Analog Signal 3 Filter time

Set the filter time for the scaling of analog signal 3.

### 8.7.20.2.4 Group 5.26.5.4 Scalable Analog Signal 4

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
|1718|Speed Reference||
|729|Actual Position|Shows the actual position in position units.|
|737|Actual Position Error|Shows the position error (difference between actual position and<br>demanded position).|
|881|Touch Probe 1 Recorded Position|Shows the recorded actual position at the latest touch probe 1<br>event.|
|882|Touch Probe 1 Counter|Shows the number of detected touch probe 1 events since the<br>counter was reset.|
|894|Touch Probe 2 Recorded Position|Shows the recorded actual position at the latest touch probe 2<br>event.|
|895|Touch Probe 2 Counter|Shows the number of detected touch probe 2 events since the<br>counter was reset.|
|896|Touch Probe Distance|Shows the distance between the events at source B and source A.<br>The value is updated at the event of source B.|

![](../../_img/p0320-10.png){width=701px}

<span id="page-321"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|897|Distance Measurement Counter|Shows a continuous counter which is incremented with each<br>event of a distance calculation. The counter starts from 0 and<br>wraps around when exceeding 65535. The counter is reset to 0<br>when a source selection is set to Disabled.|
|9013|Superimposed Actual Distance|Shows the actual covered distance of an active superimposed<br>movement. The value is reset a every start of a superimposed<br>movement.|

### P 5.26.5.4.2 Analog Signal 4 Terminal Output

Select an output for analog signal 4.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2396|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.26.5.4.3 Analog Signal 4 Scale Minimum

Set the minimum value used for the scaling of analog signal 4.

|**Default Value:**|-1500|**Parameter Type:**|Range (-30000 — 30000)|
|---|---|---|---|
|**Parameter Number:**|2397|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.26.5.4.4 Analog Signal 4 Scale Maximum

Set the maximum value used for the scaling of analog signal 4.

|**Default Value:**|1500|**Parameter Type:**|Range (-30000 — 30000)|
|---|---|---|---|
|**Parameter Number:**|2398|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.26.5.4.5 Analog Signal 4 Filter time

Set the filter time for the scaling of analog signal 4.

|**Default Value:**|0.005|**Parameter Type:**|Range (0 — 50)|
|---|---|---|---|
|**Parameter Number:**|2399|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|
