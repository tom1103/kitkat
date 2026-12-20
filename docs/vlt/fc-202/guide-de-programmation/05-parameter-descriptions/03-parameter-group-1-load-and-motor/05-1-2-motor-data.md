# 5.3.5 1-2* Motor Data

This parameter group contains input data from the nameplate on the connected motor.

**NOTE:** Changing the value of these parameters affects the setting of other parameters.

**NOTE:** The following parameters have no effect when parameter 1-10 Motor Construction is set to [1] PM, non-salient SPM, [2] PM, salient IPM, [5] Sync. Reluctance:

- Parameter 1-20 Motor Power [kW]

- Parameter 1-21 Motor Power [HP]

- Parameter 1-22 Motor Voltage

- Parameter 1-23 Motor Frequency

### 1-20 Motor Power [kW]

![](../../_img/p0084-12.png){width=703px}

**NOTE:** This parameter cannot be adjusted while the motor is running.

**NOTE:** Changing this parameter will affect the settings of other parameters.

Enter the nominal motor power in kW according to the motor nameplate data. The default value corresponds to the nominal rated output of the drive. This parameter is visible in the LCP if parameter 0-03 Regional Settings is set to [0] International.

### 1-21 Motor Power [HP]

|**Default value:**|Size related|**Parameter type:**|Range, 0.09 - 500.00 hp|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint32|**Change during operation:**|False|

**NOTE:** This parameter cannot be adjusted while the motor is running.

**NOTE:** Changing this parameter will affect the settings of other parameters.

Enter the nominal motor power in hp according to the motor nameplate data. The default value corresponds to the nominal rated output of the drive. This parameter is visible in the LCP if parameter 0-03 Regional Settings is set to [1] North America.

<span id="page-85"></span>

### 1-22 Motor Voltage

|**Default value:**|Size related|**Parameter type:**|Range, 10 - 1000 V|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|False|

|**NO**|**TE:**Setting this parameter sets the following parameters to their default settings:|
|---|---|
|l|Parameter1-15 Low Speed Filter Time Const.|
|l|Parameter1-16 High Speed Filter Time Const.|
|l|Parameter1-17 Voltage Filter Time Const.|
|l|Parameter1-24 motor Current|
|l|Parameter1-30 Stator Resistance (Rs)|
|l|Parameter1-31 Rotor Resistance (Rr)|
|l|Parameter1-33 Stator Leakage Reactance (X1)|
|l|Parameter1-34 Rotor Leakage Reactance (X2)|
|l|Parameter1-35 Main Reactance (Xh)|
|l|Parameter1-36 Iron Loss Resistance (Rfe)|
|l|Parameter4-18 Current Limit|
|l|Parameter14-31 Current Lim Ctrl, Integration Time|
|l|Parameter14-43 Motor Cosphi|
|l|Parameter16-36 Inv. Nom. Current|
|l|Parameter16-37 Inv. Max. Current|
|l|Parameter45-33 Alarm High|
|l|Parameter45-62 Load Threshold|

Enter the nominal motor voltage according to the motor nameplate data. The default value corresponds to the nominal rated output of the unit.

### 1-23 Motor Frequency

|**Default value:**|Size related|**Parameter type:**|Range, 5 - 1000 Hz|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|False|

**NOTE:** This parameter cannot be adjusted while the motor is running.

Select the motor frequency value from the motor nameplate data. For 87 Hz operation with 230/400 V motors, set the nameplate data for 230 V/50 Hz. Adapt parameter 4-13 Motor Speed High Limit [RPM] and parameter 3-03 Maximum Reference to the 87 Hz application.

### 1-24 Motor Current

|**Default value:**|Size related|**Parameter type:**|Range, 0.10 - 10000.00 A|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint32|**Change during operation:**|False|

<span id="page-86"></span>

**NOTE:** Setting this parameter sets the following parameters to their default settings:

- Parameter 1-15 Low Speed Filter Time Const.

- Parameter 1-16 High Speed Filter Time Const.

- Parameter 1-17 Voltage Filter Time Const.

- Parameter 1-30 Stator Resistance (Rs)

- Parameter 1-31 Rotor Resistance (Rr)

- Parameter 1-33 Stator Leakage Reactance (X1)

- Parameter 1-34 Rotor Leakage Reactance (X2)

- Parameter 1-35 Main Reactance (Xh)

- Parameter 1-36 Iron Loss Resistance (Rfe)

- Parameter 4-18 Current Limit

- Parameter 14-31 Current Lim Ctrl, Integration Time

- Parameter 14-43 Motor Cosphi

- Parameter 45-33 Alarm High

- Parameter 45-62 Load Threshold

Enter the nominal motor current value from the motor nameplate data. The data is used for calculating torque, motor overload protection, and so on.

### 1-25 Motor Nominal Speed

|**Default value:**|Size related|**Parameter type:**|Range, 100 - 60000 RPM|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|67|
|**Data type:**|Uint16|**Change during operation:**|False|

**NOTE:** This parameter cannot be adjusted while the motor is running.

**NOTE:** Changing this parameter will affect the settings of other parameters.

Enter the nominal motor speed value from the motor nameplate data. The data is used for calculating motor compensations.

### 1-26 Motor Cont. Rated Torque

|**Default value:**|Size related|**Parameter type:**|Range, 0.1 - 10000.0 Nm|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Uint32|**Change during operation:**|False|

**NOTE:** Changing this parameter sets certain other parameters to their default settings.

<span id="page-87"></span>

Enter the value from the motor nameplate data. The default value corresponds to the nominal rated output. This parameter is available when parameter 1-10 Motor Construction is set to [1] PM, non-salient SPM, [2] PM, salient IPM, [5] SynRM, and [6] PMaSynRM.

### 1-28 Motor Rotation Check

|**Default value:**|[0] Off|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index.**|–|
|**Data type:**|Uint8|**Change during operation:**|False|

**WARNING**

### HIGH VOLTAGE

Drives contain high voltage when connected to AI mains input, DC supply, or load sharing. Disconnecting motor cables while mains power is turned on can result in death or serious injury.

l Remove mains power before disconnecting motor phase cables.

**NOTE:** Once the motor rotation check is enabled, the display shows: _Note! Motor may run in wrong direction_ . Pressing [ _OK_ ], [ _Back_ ], or [ _Cancel_ ] dismisses the message and shows a new message: _Press [Hand On] to start the motor. Press [Cancel] to abort_ . Pressing [ _Hand On_ ] starts the motor at 5 Hz in forward direction and the display shows: _Motor is running_ . Check if the motor rotation direction is correct. Press [ _Off_ ] to stop the motor. Pressing [ _Off_ ] stops the motor and resets parameter 1-28 Motor Rotation Check. If motor rotation direction is incorrect, interchange 2 motor phase cables.

Following installation and connection of the motor, this function allows the correct motor rotation direction to be verified. Enabling this function overrides any bus commands or digital inputs, except external interlock and STO (if Included).

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Off|Motor rotation check is not active.|
|[1]|Enabled|Motor rotation check is enabled.|

![](../../_img/p0087-11.png){width=362px}

### 1-29 Automatic Motor Adaptation (AMA)

|**Default value:**|[0] Off|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|

**NOTE:** This parameter cannot be adjusted while the motor is running.

The AMA function optimizes dynamic motor performance by automatically optimizing the advanced motor parameters (parameter 1-30 Stator Resistance (Rs) to parameter 1-35 Main Reactance (Xh)) at motor standstill. Activate the AMA function by pressing [Hand On] after selecting [1] Enable Complete AMA or [2] Enable Reduced AMA. See also the section _Automatic Motor Adaptation_ in the design guide. After a normal sequence, the display reads: _Press [OK] to finish AMA_ . After pressing [ _OK_ ], the drive is ready for operation.

**NOTE:** Ensure that a value is set in parameter 14-43 Motor Cosphi before running AMA II.

<span id="page-88"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Off||
|[1]|Enable complete AMA|Performs<br>l<br>AMA of the stator resistance Rs<br>l<br>The rotor resistance Rr|
|||l<br>The stator leakage reactance X1|
|||l<br>The rotor leakage reactance X2, and<br>l<br>The main reactance Xh<br>Do**not**select this option if an LC filter is used between the drive<br>and the motor. For best performance, it is recommended to obtain<br>the advanced motor data from the motor manufacturer to enter<br>into parameter1-31 Rotor Resistance (Rr)through parameter1-36<br>Iron Loss Resistance (Rfe). Complete AMA cannot be performed on<br>permanent magnet motors.|
|[2]|Enable Reduced AMA|Performs a reduced AMA of the stator resistance Rsin the system<br>only. This option is available for standard asynchronous motors<br>and non-salient PM motors. Select this option if an LC filter is<br>installed between the drive and the motor.|
|[3]|Enable reduced AMA II|Performs AMA of the stator resistance Rs, the rotor resistance Rr,<br>the stator leakage reactance X1, the rotor leakage reactance X21,<br>and the main reactance Xh.|
|[4]|Enable reduced AMA II|Performs a reduced AMA of the stator resistance Rsin the system<br>only. Select this option if an LC filter is used between the drive and<br>the motor. The AMA II is a variant of AMA, based on the principles<br>of the torque calibration. It is recommended for special motors<br>(for example S3) and high-power motors.|
|**NOTE:**|||

- For the best adaptation of the drive, run AMA on a cold motor. l AMA cannot be performed while the motor is running.

- AMA cannot run with a sine-wave filter connected.

**NOTE:** It is important to set parameter group 1-2* Motor Data correctly, since these form part of the AMA algorithm. Perform an AMA to achieve optimum dynamic motor performance. It may take up to 10 minutes, depending on the power rating of the motor.

**NOTE:** Avoid generating external torque during AMA. **NOTE:** If 1 of the settings in parameter group 1-2* Motor Data is changed, parameter 1-30 Stator Resistance (Rs) to parameter 1-39 Motor Poles return to their default settings.

<span id="page-89"></span>

**NOTE:** AMA works problem-free on 1 motor size down, typically works on 2 motor sizes down, rarely works on 3 sizes down, and never works on 4 sizes down. Keep in mind that the accuracy of the measured motor data is poorer when operating on motors smaller than the nominal drive size.
