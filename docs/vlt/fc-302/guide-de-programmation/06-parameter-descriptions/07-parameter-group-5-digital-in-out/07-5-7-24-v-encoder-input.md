# 6.7.7 5-7* 24 V Encoder Input

Connect the 24 V encoder to terminal 12 (24 V DC supply), terminal 32 (channel A), terminal 33 (channel B), and terminal 20 (GND). The digital inputs 32/33 are active for encoder inputs when [1] 24 V encoder is selected in parameter 1-02 Flux Motor Feedback Source and parameter 7-00 Speed PID Feedback Source. The encoder used is a dual-channel (A and B) 24 V type. Maximum input frequency: 110 kHz.

## Encoder connection to the drive

24 V incremental encoder. Maximum cable length is 5 m (16.4 ft).

<span id="page-265"></span>

![](../../_img/p0265-01.png){width=392px}

**Figure 71: Encoder Connection**

![](../../_img/p0265-04.png){width=682px}

**Figure 72: Encoder Rotation Direction**

<span id="page-266"></span>

## 5-70 Term 32/33 Pulses Per Revolution

|**Default value:**|1024|**Parameter type:**|Range, 1 - 4096 (with IMC, 1 -|
|---|---|---|---|
||||16384)|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|False|

Set the resolution of the encoder connected to terminal 32/33 in pulses per revolution.

## 5-71 Term 32/33 Encoder Direction

|**Default value:**|[0] Clockwise|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|

NOTE: This parameter cannot be adjusted while the motor is running.

Change the detected encoder rotation direction without changing the wiring to the encoder.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Clockwise|Sets channel A 90° (electrical degrees) behind channel B upon<br>clockwise rotation of the encoder shaft.|
|[1]|Counter clockwise|Sets channel A 90° (electrical degrees) ahead of channel B upon|
|||clockwise rotation of the encoder shaft.|

## 5-72 Term 32/33 Encoder Type

|**Default value:**|[0] Quadrature A/B format|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|

NOTE: This parameter is only available in FC 302 with IMC software version 48.0X or newer.

Select the signal type of the encoder connected to terminals 32, 33.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Quadrature A/B format|Encoder with 2 tracks: A and B, displaced 90° for detecting the<br>rotational direction.|
|[1]|Single channel 33|Encoder with 1 track connected to terminal 33.|
|[2]|Single channel w/dir.|Encoder with 1 track connected to terminal 33. The direction is<br>set with a signal on terminal 32: 0 V = forward/clockwise, 24 V =<br>reverse/counterclockwise.|

## 5-75 Term 27/29 Pulses Per Revolution

|**Default value:**<br>1024|**Parameter type:**<br>Range,|1 - 16384|
|---|---|---|

<span id="page-267"></span>

|**Setup:**|All setups|**Conversion index:**|0|
|---|---|---|---|
|**Data type:**|Uint16|**Change during operation:**|False|

NOTE: This parameter is only available in FC 302 with IMC software version 48.3X or newer.

Set the resolution of the encoder connected to terminal 27/29 in pulses per revolution.

## 5-76 Term 27/29 Encoder Direction

|**Default value:**|[0] Clockwise|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|

NOTE: This parameter cannot be adjusted while the motor is running.

NOTE: This parameter is only available in FC 302 with IMC software version 48.3X or newer.

Change the detected encoder rotation direction without changing the wiring to the encoder.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Clockwise|Sets channel A 90° (electrical degrees) behind channel B upon<br>clockwise rotation of the encoder shaft.|
|[1]|Counter clockwise|Sets channel A 90° (electrical degrees) ahead of channel B upon|
|||clockwise rotation of the encoder shaft.|

## 5-77 Term 27/29 Encoder Type

|**Default value:**|[0] Quadrature A/B format|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|

NOTE: This parameter is only available in FC 302 with IMC software version 48.3X or newer.

Select the signal type of the encoder connected to terminals 27, 29.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Quadrature A/B format|Encoder with 2 tracks: A and B, displaced 90° for detecting the<br>rotational direction.|
|[1]|Single channel 33|Encoder with 1 track connected to terminal 29.|
|[2]|Single channel w/dir.|Encoder with 1 track connected to terminal 29. The direction is<br>set with a signal on terminal 32: 0 V = forward/clockwise, 24 V =<br>reverse/counterclockwise.|

<span id="page-268"></span>

## 5-78 Term 27/29 Encoder Sim

|**Default value:**|[1] Actual position|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|

NOTE: This parameter is only available in FC 302 with IMC software version 48.3X or newer.

Select the source for generation of the encoder simulation output. To enable 24 V encoder simulation on terminal 27/29, set parameter 5-30 Terminal 27 Digital Output and parameter 5-31 Terminal 29 Digital Output to [54] 24V Encoder Sim.

|**Option**|**Name**|**Description**|
|---|---|---|
|[1]*|Actual position|The encoder simulation is a mirror of the actual position. The<br>output is scaled by parameter5-75 Term 27/29 Pulses Per<br>Revolutionrelated to 1 motor revolution. One motor revolution is<br>represented by the number of pulses set in parameter5-75 Term<br>27/29 Pulses Per Revolution. This means that 1 motor revolution is<br>represented by the number of pulses set in parameter5-75 Term<br>27/29 Pulses Per Revolution.|
|[2]|Commanded position|The encoder simulation is a mirror of the commanded position<br>(position setpoint for the position PI controller). The output is<br>scaled by parameter5-75 Term 27/29 Pulses Per Revolutionrelated<br>to 1 motor revolution. This means that 1 motor revolution is<br>represented by the number of pulses set in parameter5-75 Term<br>27/29 Pulses Per Revolution.|
|[3]|Vir. master position|The encoder simulation is generated by the virtual master<br>function. The output is scaled byparameter 5-75 Term 27/29<br>Pulses Per Revolution. Virtual master speed reference can be<br>set by fieldbus REF 1 or the source selected in parameter3-16<br>Reference Resource 2relative to parameter3-27 Virtual Master<br>Max Ref. Example: With parameter3-27 Virtual Master Max Ref=<br>50 Hz and a reference of 50% the output corresponds to a master<br>speed of 50 Hz x 60/min x 50% =1500 RPM. The pulse frequency<br>will be parameter5-75 Term 27/29 Pulses Per Revolution, for<br>example, 1024 x 1500 RPM / 60 = 25.6 kHz. Speed of the individual<br>followers is determined by their scaling in parameter3-22 Master<br>Scale Numerator, parameter3-23 Master Scale Denominator,<br>parameter17-72 Position Unit Numerator, and parameter17-73<br>Position Unit Denominator.|
|[4]|24V encoder 32/33|The encoder simulation is a mirror of the encoder signal on<br>terminal 32/33. The drive can be used as repeater.|
