# 6.3.4 1-2* Motor Data

This parameter group specifies input data required from the nameplate on the connected motor.

<span id="page-90"></span>

NOTE: Changing the value of these parameters affects the settings of other parameters.

The following parameters have no effect when parameter 1-10 Motor Construction is set to [1] PM, non-salient, [2] PM, salient IPM, [5] Sync. reluctance:

- Parameter 1-20 Motor Power [kW]

- Parameter 1-21 Motor Power [HP]

- Parameter 1-22 Motor Voltage

- Parameter 1-23 Motor Frequency

### 1-20 Motor Power [kW]

|**Default value:**|Size related|**Parameter type:**|Range, 0.09 - 3000.00 kW|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|1|
|**Data type:**|Uint32|**Change during operation:**|False|

NOTE: This parameter cannot be adjusted while the motor is running.

Enter the nominal motor power in kW according to the motor nameplate data. The default value corresponds to the nominal rated output of the drive. This parameter is visible in the LCP if parameter 0-03 Regional Settings is set to [0] International.

### 1-21 Motor Power [HP]

|**Default value:**|Size related|**Parameter type:**|Range, 0.09 - 3000.00 hp|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint32|**Change during operation:**|False|

Enter the nominal motor power in hp according to the motor nameplate data. The default value corresponds to the nominal rated output of the drive. This parameter is visible in the LCP if parameter 0-03 Regional Settings is set to [1] North America.

### 1-22 Motor Voltage

|**Default value:**|Size related|**Parameter type:**|Range, 10 - 1000 V|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|False|

<span id="page-91"></span>

- Parameter 1-15 Low Speed Filter Time Const.

- Parameter 1-16 High Speed Filter Time Const.

- Parameter 1-17 Voltage Filter Time Const.

- Parameter 1-24 motor Current

- Parameter 1-30 Stator Resistance (Rs)

- Parameter 1-31 Rotor Resistance (Rr)

- Parameter 1-33 Stator Leakage Reactance (X1)

- Parameter 1-34 Rotor Leakage Reactance (X2)

- Parameter 1-35 Main Reactance (Xh)

- Parameter 1-36 Iron Loss Resistance (Rfe)

- Parameter 4-18 Current Limit

- Parameter 14-31 Current Lim Ctrl, Integration Time

- Parameter 14-43 Motor Cosphi

- Parameter 16-36 Inv. Nom. Current

- Parameter 16-37 Inv. Max. Current

- Parameter 45-33 Alarm High

- Parameter 45-62 Load Threshold

Enter the nominal motor voltage according to the motor nameplate data. The default value corresponds to the nominal rated output of the unit.

### 1-23 Motor Frequency

|**Default value:**|–|**Parameter type:**|Range, 5 - 1000 Hz|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|False|

NOTE: From software version 6.72 onwards, the output frequency of the drive is limited to 590 Hz.

<span id="page-92"></span>

- Parameter 1-15 Low Speed Filter Time Const.

- Parameter 1-16 High Speed Filter Time Const.

- Parameter 1-17 Voltage Filter Time Const.

- Parameter 1-24 motor Current

- Parameter 1-30 Stator Resistance (Rs)

- Parameter 1-31 Rotor Resistance (Rr)

- Parameter 1-33 Stator Leakage Reactance (X1)

- Parameter 1-34 Rotor Leakage Reactance (X2)

- Parameter 1-35 Main Reactance (Xh)

- Parameter 1-36 Iron Loss Resistance (Rfe)

- Parameter 4-18 Current Limit

- Parameter 14-31 Current Lim Ctrl, Integration Time

- Parameter 14-43 Motor Cosphi

- Parameter 16-36 Inv. Nom. Current

- Parameter 16-37 Inv. Max. Current

- Parameter 45-33 Alarm High

- Parameter 45-62 Load Threshold

Select the motor frequency value from the motor nameplate data. If a value other than 50 Hz or 60 Hz is selected, adapt the loadindependent settings in parameter 1-50 Motor Magnetisation at Zero Speed to parameter 1-53 Model Shift Frequency. For 87 Hz operation with 230/400 V motors, set the nameplate data for 230 V/50 Hz. To run at 87 Hz, adapt parameter 4-13 Motor Speed High Limit [RPM] and parameter 3-03 Maximum Reference.

### 1-24 Motor Current

|**Default value:**|Size related|**Parameter type:**|Range, 0.10 - 10000.00 A|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint32|**Change during operation:**|False|

<span id="page-93"></span>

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

|**Default value:**|Size related|**Parameter type:**|Range, 10 - 60000 RPM|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|67|
|**Data type:**|Uint16|**Change during operation:**|False|

NOTE: This parameter cannot be adjusted while the motor is running.

NOTE: Changing this parameter will affect settings of other parameters.

Enter the nominal motor speed value from the motor nameplate data. The data is used for calculating motor compensations.

### 1-26 Motor Cont. Rated Torque

|**Default value:**|Size related|**Parameter type:**|Range, 0.1 - 10000.0 Nm|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Uint32|**Change during operation:**|False|

NOTE: Changing this parameter sets certain other parameters to their default settings.

<span id="page-94"></span>

Enter the value from the motor nameplate data. The default value corresponds to the nominal rated output. This parameter is available when parameter 1-10 Motor Construction is set to [1] PM, non-salient SPM, [2] PM, salient IPM, [5] SynRM, and [6] PMaSynRM.

### 1-29 Automatic Motor Adaptation (AMA)

|**Default value:**|[0] Off|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|

NOTE: This parameter cannot be adjusted while the motor is running.

The AMA function optimizes dynamic motor performance by automatically optimizing the advanced motor parameters (parameter 1-30 Stator Resistance (Rs) to parameter 1-35 Main Reactance (Xh)) on a cold motor at standstill. Activate the AMA function by pressing [ _Hand On_ ] after selecting [1] Enable Complete AMA or [2] Enable Reduced AMA. If an LC filter is used between the drive and the motor, always select [2] Enable Reduced AMA. See also the _section Automatic Motor Adaptation_ in the design guide. After a normal sequence, the display reads: _Press [OK] to finish AMA_ . After pressing [ _OK_ ], the drive is ready for operation.

NOTE: Ensure that a value is set in parameter 14-43 Motor Cosphi before running AMA II.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Off||
|[1]|Enable complete AMA|Performs<br>l<br>AMA of the stator resistance Rs<br>l<br>The rotor resistance Rr|
|||l<br>The stator leakage reactance X1|
|||l<br>The rotor leakage reactance X2|
|||l<br>The main reactance Xh<br>Do**not**select this option if an LC filter is used between the drive<br>and the motor. For best performance, it is recommended to obtain<br>the advanced motor data from the motor manufacturer to enter<br>into parameter1-31 Rotor Resistance (Rr)through parameter1-36<br>Iron Loss Resistance (Rfe). Complete AMA cannot be performed on<br>permanent magnet motors.|
|[2]|Enable Reduced AMA|Performs a reduced AMA of the stator resistance Rsin the system<br>only. This option is available for standard asynchronous motors<br>and non-salient PM motors.|
|[3]|Enable reduced AMA II|Performs AMA of the stator resistance Rs, the rotor resistance Rr,<br>the stator leakage reactance X1, the rotor leakage reactance X21,<br>and the main reactance Xh.|
|[4]|Enable reduced AMA II|Performs a reduced AMA of the stator resistance Rsin the system<br>only. Select this option if an LC filter is used between the drive and<br>the motor. The AMA II is a variant of AMA, based on the principles<br>of the torque calibration. It is recommended for special motors|
|||(for example S3) and high-power motors.|

<span id="page-95"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[5]|Enable rotating AMA II|Performs rotation with 60% of nominal speed in Flux Sensorless<br>with soft PID independent of selection in parameter1-01 Motor<br>Control Principle. Measures Back EMF on PM motors and re-<br>measures main reactance (Xh) on induction motors. Ensure that<br>the motor poles specified in parameter1-39 Motor Polesare<br>correct for accurate back EMF measurement.|
|[6]|Enable 360° turn OL|**Sensorless:**Performs a 360° test run in sensorless mode to verify<br>the number of motor poles specified in parameter1-39 Motor<br>Poles.<br>**Closed loop:**Performs a 360° test run in sensorless mode to test<br>the encoder before running in closed loop. The speed is set in<br>parameter3-19 Jog Speed [RPM]. During the test run, the direction<br>of rotation is verified and the number of pulses per revolution<br>is verified to match the configuration in parameter group_17-**_<br>_Motor Feedb. Option_or parameter group_5-** Digital In/Out_based<br>on the selected encoder.<br>After completing the 360° test run, either of the following<br>messages are shown:<br>l<br>Encoder/Resolver OK<br>l<br>Encoder/Resolver Fail<br>l<br>Encoder/Resolver Inverted<br>l<br>Encoder/Resolver resolution/poles low<br>l<br>Encoder/Resolver resolution/poles high<br>The parameter1-41 Motor Angle Offsetis automatically set when<br>using PM motor and absolute encoder or resolver.|
|[7]|Enable inertia run|Use this option to ramp up in the mode as specified in parameter<br>1-01 Motor Control Principle. Measured inertia is set in parameter<br>1-69 System Inertiaand parameter7-08 Speed PID Feed Forward<br>Factoris set to 90%.|

NOTE:

For the best adaptation of the drive, run AMA on a cold motor.

Option [5] Enable rotating AMA II runs the motor while measuring motor data.

Perform a reduced AMA if a sine-wave filter is connected.

NOTE: It is important to set parameter group 1-2* Motor Data correctly, since these parameters form part of the AMA algorithm. Perform an AMA to achieve optimum dynamic motor performance. It may take up to 10 minutes, depending on the power rating of the motor.

NOTE: Avoid generating external torque during AMA.

NOTE: If 1 of the settings in parameter group 1-2* Motor Data is changed, parameter 1-30 Stator Resistance (Rs) to parameter 1-39 Motor Poles  return to default setting.

<span id="page-96"></span>

NOTE: AMA works problem-free on 1 motor size down, it typically works on 2 motor sizes down, it rarely works on 3 motor sizes down, at it never works on 4 motor sizes down. Remember that the accuracy of the measured motor data is poorer when operating on motors than the nominal drive size.
