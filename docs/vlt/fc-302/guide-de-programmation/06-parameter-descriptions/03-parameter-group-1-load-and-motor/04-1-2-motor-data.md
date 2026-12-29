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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0.09 - 3000.00 kW</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

NOTE: This parameter cannot be adjusted while the motor is running.

Enter the nominal motor power in kW according to the motor nameplate data. The default value corresponds to the nominal rated output of the drive. This parameter is visible in the LCP if parameter 0-03 Regional Settings is set to [0] International.

### 1-21 Motor Power [HP]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0.09 - 3000.00 hp</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Enter the nominal motor power in hp according to the motor nameplate data. The default value corresponds to the nominal rated output of the drive. This parameter is visible in the LCP if parameter 0-03 Regional Settings is set to [1] North America.

### 1-22 Motor Voltage

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 10 - 1000 V</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Range, 5 - 1000 Hz</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0.10 - 10000.00 A</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 10 - 60000 RPM</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>67</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

NOTE: This parameter cannot be adjusted while the motor is running.

NOTE: Changing this parameter will affect settings of other parameters.

Enter the nominal motor speed value from the motor nameplate data. The data is used for calculating motor compensations.

### 1-26 Motor Cont. Rated Torque

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0.1 - 10000.0 Nm</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

NOTE: Changing this parameter sets certain other parameters to their default settings.

<span id="page-94"></span>

Enter the value from the motor nameplate data. The default value corresponds to the nominal rated output. This parameter is available when parameter 1-10 Motor Construction is set to [1] PM, non-salient SPM, [2] PM, salient IPM, [5] SynRM, and [6] PMaSynRM.

### 1-29 Automatic Motor Adaptation (AMA)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Off</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

NOTE: This parameter cannot be adjusted while the motor is running.

The AMA function optimizes dynamic motor performance by automatically optimizing the advanced motor parameters (parameter 1-30 Stator Resistance (Rs) to parameter 1-35 Main Reactance (Xh)) on a cold motor at standstill. Activate the AMA function by pressing [ _Hand On_ ] after selecting [1] Enable Complete AMA or [2] Enable Reduced AMA. If an LC filter is used between the drive and the motor, always select [2] Enable Reduced AMA. See also the _section Automatic Motor Adaptation_ in the design guide. After a normal sequence, the display reads: _Press [OK] to finish AMA_ . After pressing [ _OK_ ], the drive is ready for operation.

NOTE: Ensure that a value is set in parameter 14-43 Motor Cosphi before running AMA II.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Off</td><td></td></tr>
<tr><td>[1]</td><td>Enable complete AMA</td><td>Performs<br>• AMA of the stator resistance Rs<br>• The rotor resistance Rr<br>• The stator leakage reactance X1<br>• The rotor leakage reactance X2<br>• The main reactance Xh<br>Do <strong>not</strong> select this option if an LC filter is used between the drive and the motor. For best performance, it is recommended to obtain the advanced motor data from the motor manufacturer to enter into parameter 1-31 Rotor Resistance (Rr) through parameter 1-36 Iron Loss Resistance (Rfe). Complete AMA cannot be performed on permanent magnet motors.</td></tr>
<tr><td>[2]</td><td>Enable Reduced AMA</td><td>Performs a reduced AMA of the stator resistance Rs in the system only. This option is available for standard asynchronous motors and non-salient PM motors.</td></tr>
<tr><td>[3]</td><td>Enable reduced AMA II</td><td>Performs AMA of the stator resistance Rs, the rotor resistance Rr, the stator leakage reactance X1, the rotor leakage reactance X21, and the main reactance Xh.</td></tr>
<tr><td>[4]</td><td>Enable reduced AMA II</td><td>Performs a reduced AMA of the stator resistance Rs in the system only. Select this option if an LC filter is used between the drive and the motor. The AMA II is a variant of AMA, based on the principles of the torque calibration. It is recommended for special motors (for example S3) and high-power motors.</td></tr>
</table>
</div>

<span id="page-95"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[5]</td><td>Enable rotating AMA II</td><td>Performs rotation with 60% of nominal speed in Flux Sensorless with soft PID independent of selection in parameter 1-01 Motor Control Principle. Measures Back EMF on PM motors and re-measures main reactance (Xh) on induction motors. Ensure that the motor poles specified in parameter 1-39 Motor Poles are correct for accurate back EMF measurement.</td></tr>
<tr><td>[6]</td><td>Enable 360° turn OL</td><td><strong>Sensorless:</strong> Performs a 360° test run in sensorless mode to verify the number of motor poles specified in parameter 1-39 Motor Poles.<br><strong>Closed loop:</strong> Performs a 360° test run in sensorless mode to test the encoder before running in closed loop. The speed is set in parameter 3-19 Jog Speed [RPM]. During the test run, the direction of rotation is verified and the number of pulses per revolution<br>is verified to match the configuration in parameter group 17-** Motor Feedb. Option or parameter group 5-** Digital In/Out based on the selected encoder.<br>After completing the 360° test run, either of the following messages are shown:<br>• Encoder/Resolver OK<br>• Encoder/Resolver Fail<br>• Encoder/Resolver Inverted<br>• Encoder/Resolver resolution/poles low<br>• Encoder/Resolver resolution/poles high<br>The parameter 1-41 Motor Angle Offset is automatically set when using PM motor and absolute encoder or resolver.</td></tr>
<tr><td>[7]</td><td>Enable inertia run</td><td>Use this option to ramp up in the mode as specified in parameter 1-01 Motor Control Principle. Measured inertia is set in parameter 1-69 System Inertia and parameter 7-08 Speed PID Feed Forward Factor is set to 90%.</td></tr>
</table>
</div>

NOTE:

For the best adaptation of the drive, run AMA on a cold motor.

Option [5] Enable rotating AMA II runs the motor while measuring motor data.

Perform a reduced AMA if a sine-wave filter is connected.

NOTE: It is important to set parameter group 1-2* Motor Data correctly, since these parameters form part of the AMA algorithm. Perform an AMA to achieve optimum dynamic motor performance. It may take up to 10 minutes, depending on the power rating of the motor.

NOTE: Avoid generating external torque during AMA.

NOTE: If 1 of the settings in parameter group 1-2* Motor Data is changed, parameter 1-30 Stator Resistance (Rs) to parameter 1-39 Motor Poles  return to default setting.

<span id="page-96"></span>

NOTE: AMA works problem-free on 1 motor size down, it typically works on 2 motor sizes down, it rarely works on 3 motor sizes down, at it never works on 4 motor sizes down. Remember that the accuracy of the measured motor data is poorer when operating on motors than the nominal drive size.
