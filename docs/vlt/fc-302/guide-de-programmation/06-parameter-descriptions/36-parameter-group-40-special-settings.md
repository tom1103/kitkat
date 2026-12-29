# 6.36 Parameter Group 40- Special Settings

## 6.36.1 40-1* Aux. Functions Control

#### 40-10 Kin. Back-up UdcRef

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 300 - 1080 V</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set DC-link voltage for kinetic backup mode. To set a higher DC-link voltage for riding through an unbalanced fault, set parameter 14-10 Mains Failure to [4] Kinetic back-up and leave parameter 40-14 Mains Loss Duration as set. If ride through is not required, set parameter 14-10 Mains Failure to either [1] Ctrl. ramp-down, [2] Ctrl. ramp-down, trip, or [5] Kinetic back-up, trip.

#### 40-11 Kin. Back-up Integral Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0.001 - 1.000 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The kinetic back-up controller integral time value enables optimizing the DC-link voltage response. If there is external capacitance on the DC link, increase the value. To obtain a fast control response, decrease the value. However, if the value is too low, the process becomes unstable.

#### 40-12 Kin. Back-up Lead Filter Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0.001 - 1.000 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: This parameter is only valid in VVC+ control.

This parameter specifies the kinetic back-up controller lead filter time. Increase this value to ensure stable DC-link voltage control for high-inertia applications.

#### 40-13 Kin. Back-up Min Run Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0.005 - 2 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<span id="page-709"></span>

Minimum runtime of the kinetic back-up. Kinetic backup control must run during this time, even mains voltage can come back within this time span. The purpose of this function is to avoid the drive frequently changing in and out of kinetic back-up mode, if fluctuating mains voltage occurs.

#### 40-14 Mains Loss Duration

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>60.00 s</td><td><strong>Parameter type:</strong></td><td>Range, 0.05 - 60.00 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>UInt16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the maximum value of mains loss duration. When parameter 14-10 Mains Failure = [4] Kinetic Back-up, the DC-link voltage boosts to the value set in parameter 40-10 Kin. Back-up UdcRef. The drive then returns to normal operation. The drive allows 2 successive mains faults. A 3rd mains fault triggers a trip. Setting this parameter to 60 s disables the function.

#### 40-15 Kin.Back-up Start Off

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, -200.0 - 200.0 V</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the voltage offset to be added to the kinetic back-up reference to boost the gain when kinetic back-up is activated. This function is used in low-inertia applications.

## 6.36.2 40-2* PM Motor Specific

NOTE: The following parameters are only available in FC 302:

l Parameter 40-28 Back EMF Protection

- Parameter 40-29 B-EMF Protection Log Readout

#### 40-26 Individual Currents

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Off</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select whether or not to use individual axis currents for induction calculations.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Off</td><td></td></tr>
<tr><td>[1]</td><td>On</td><td></td></tr>
</table>
</div>

#### 40-27 Back EMF Voltage

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0.0 V</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the calculated back EMF voltage.

<span id="page-710"></span>

#### 40-28 Back EMF Protection

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[1] Enabled</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

The drive is protected by default from Back EMF, which can be generated by IPM or SPM motor types due to calculated speed limitation. The actual limitation is based on parameter 1-40 Back EMF at 1000 RPM and protects the drive from motor-generated overvoltage.

**CAUTION**

By disabling the speed limitation, a risk of destructive effect on the IGBTs can be encountered when the drive loses the motor. If the function is disabled, ensure to protect the drive by other means to prevent motor-generated overvoltage.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Disabled</td><td></td></tr>
<tr><td>[1]*</td><td>Enabled</td><td></td></tr>
</table>
</div>

40-29 B-EMF Protection Log Readout

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Readout parameter to log events if the Back EMF has been enabled or disabled. The range of the readout parameter is between [0x0 -0xFFFF] hex. The value indicates the bit pattern to identify the current state of Back EMF in the drive. Bit 1 is set: When Back EMF is enabled, the bit is set to 1. Once enabled the Back EMF cannot be reversed. Bit 1 and bit 2: Motor frequency exceeded Back EMF limitation. Bit 2 can be reversed. Bit 1, bit 2, and bit 3: The drive has been coasted as motor frequency exceeded the Back EMF limitation. Bit 1, bit 2, bit 3, bit 4: The drive has generated an overvoltage alarm because the drive has coasted as the motor frequency exceeded Back EMF limitation.

## 6.36.3 40-3* Fieldbus Profile

#### 40-30 Acc. Delta Speed

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 2147483647</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Define the value of delta speed in either rotations per minute or user-defined velocity units. To achieve the best resolution, use the motor synchronous RMP x 100.

#### 40-31 Acc. Delta Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 s</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 65535 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Define the value of delta time in seconds. To achieve the best resolution, use values >100.

<span id="page-711"></span>

#### 40-32 Dec. Delta Speed

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 2147483647</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Define the value of delta speed in rotations per minute or in user-defined velocity units.

To achieve the best resolution, use the motors synchronous RMP x 100.

#### 40-33 Dec. Delta Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 s</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 65535 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Define the value of delta time in seconds. To achieve the best resolution, use values >100.

#### 40-34 Error Code

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

View the error code of the last error which occurred in the drive.

#### 40-35 DS402 Qstop

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0.01 s</td><td><strong>Parameter type:</strong></td><td>Range, 0.01 - 3600.00 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

#### 40-36 DS 402 Current Actual

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

View the actual current with respect to the rated motor current of the motor current.

#### 40-37 Motor Current

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>N2</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

View the current in percent of the motor current set in parameter 1-24 Motor Current.

<span id="page-712"></span>

#### 40-38 Motor Power

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Conversion index:</strong></td><td>-2</td><td><strong>Data type:</strong></td><td>N2</td></tr>
<tr><td><strong>Change during operation:</strong></td><td>True</td><td></td><td></td></tr>
</table>
</div>

View the power in percent of the motor power set in parameter 1-20 Motor Power [kW].

#### 40-39 Motor Torque

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>N2</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

View the torque in percent of the rated torque set in parameter 1-26 Motor Cont. Rated Torque.

## 6.36.4 40-4* Extend. Fault Log

Parameters in this group are array parameters, where up to 10 alarm logs can be viewed. [0] is the most recently logged data, and [9] is the oldest. This parameter group provides details on reference, frequency, motor current, voltage, DC-link voltage, status, and control word values at the time an alarm occurred.

#### 40-40 Fault Log: Ext. Reference

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Readout, Array [10]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the present reference value applied on impulse or analog basis when the logged event occurred.

#### 40-41 Alarm Log: Frequency

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 Hz</td><td><strong>Parameter type:</strong></td><td>Readout, Array [10]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the actual motor frequency when the logged event occurred.

#### 40-42 Fault Log: Current

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 A</td><td><strong>Parameter type:</strong></td><td>Readout, Array [10]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the motor current measured when the logged event occurred.

#### 40-43 Fault Log: Voltage

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 V</td><td><strong>Parameter type:</strong></td><td>Readout, Array [10]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
</table>
</div>

<span id="page-713"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the motor voltage when the logged event occurred.

#### 40-44 Fault Log: DC Link Voltage

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 V</td><td><strong>Parameter type:</strong></td><td>Readout, Array [10]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the DC-link voltage when the logged event occurred.

#### 40-45 Fault Log: Control Word

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout, Array [10]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>V2</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the control word sent from the drive when the logged event occurred.

#### 40-46 Fault Log: Status Word

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout, Array [10]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>V2</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the status word sent from the drive when the logged event occurred.

#### 40-47 Alarm Log: Torque

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 Nm</td><td><strong>Parameter type:</strong></td><td>Readout, Array [10]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the actual motor torque when the logged event occurred.

#### 40-48 Alarm Log: CBM Value

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Readout, Array [10]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the actual CBM value for this alarm.

#### 40-49 Alarm Log: CBM Threshold

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Readout, Array [10]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

![](../_img/p0713-19.png){width=720px}

<span id="page-714"></span>

View the CBM threshold for this alarm.

## 6.36.5 40-5* Advanced Control Settings

This parameter group contains parameters for configuring the advanced motor control settings.

#### 40-50 Flux Sensorless Model Shift

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Use this parameter to enable or disable the shifting between flux model 1 and flux model 2 at low speed. See also parameter 1-66 Min. Current at Low Speed.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Off</td><td>Shifting between flux models 1 and 2 is disabled.</td></tr>
<tr><td>[1]</td><td>On</td><td>Shifting between flux models 1 and 2 is enabled.</td></tr>
</table>
</div>

#### 40-51 Flux Sensorless Corr. Gain

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0.1 - 200.0</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Adjust the flux correction gain used at low speed.

#### 40-52 Speed PID Anti Windup Gain

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 500%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This Flux parameter is active in the drive when the following parameters are set to 1 of the values listed here:

- Parameter 1-00 Configuration Mode

   - ¢ [0] Speed open loop or

   - ¢ [1] Speed closed loop or

   - ¢ [4] Torque open loop

- Parameter 1-01 Motor Control Principle

   - ¢ [2] Flux sensorless or

   - ¢ [3] Flux w/motor feedback

- Parameter 1-10 Motor Construction

   - ¢ [0] Asynchron or

   - ¢ [1] PM, non-salient SPM or

   - ¢ [2] PM, salient IPM

<span id="page-715"></span>

#### 40-53 Current PID Anti Windup Gain

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Paramter type:</strong></td><td>Range, 0 - 500%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This Flux parameter is active in the drive when the following parameters are set to 1 of the values listed here:

- Parameter 1-00 Configuration Mode

- ¢ [0] Speed open loop or

   - ¢ [1] Speed closed loop or

   - ¢ [4] Torque open loop

- Parameter 1-01 Motor Control Principle

   - ¢ [2] Flux sensorless or

   - ¢ [3] Flux w/motor feedback

- Parameter 1-10 Motor Construction

   - ¢ [0] Asynchron or

   - ¢ [1] PM, non-salient SPM or

   - ¢ [2] PM, salient IPM

#### 40-54 Flux /w Feedback Dynamic Mode

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Off</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

NOTE: This parameter is only available in FC 302 with IMC software version 48.8X.

The position and speed controllers are executed on the fastest control task (up to 7 kHz depending on the switching frequency) in flux with motor feedback for PM motors and on the 1 ms task for induction motors. In dynamic mode, the position and speed controllers are also executed on the fastest control task for induction motors. This mode significantly improves control performance for induction motors.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Off</td><td>Dynamic mode is not activated.</td></tr>
<tr><td>[1]</td><td>On</td><td>Dynamic mode is activated.</td></tr>
</table>
</div>

#### 40-55 Modulation Index

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>100%</td><td><strong>Parameter type:</strong></td><td>Range, 80 - 106%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: This parameter is for IPM and SPM motors in VVC+ control principle only.

<span id="page-716"></span>

Activate this parameter by setting parameter 14-03 Overmodulation to [2] User Defined. Use this parameter to set the maximum modulation index and thus trim the application, especially if running with high-power motors without sine-wave filters. Increasing the maximum modulation index increases the motor voltage and improves efficiency and stability. Setting the modulation index too high may lead to torque ripples on the motor shaft.

#### 40-58 Control Word Source Internal

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[1] FC RS485</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>None</td><td></td></tr>
<tr><td>[1]*</td><td>FC RS485</td><td></td></tr>
<tr><td>[2]</td><td>FC USB</td><td></td></tr>
<tr><td>[3]</td><td>Option A</td><td></td></tr>
<tr><td>[4]</td><td>Option B</td><td></td></tr>
<tr><td>[5]</td><td>Option C0</td><td></td></tr>
<tr><td>[6]</td><td>Option C1</td><td></td></tr>
<tr><td>[30]</td><td>External Can</td><td></td></tr>
<tr><td>[35]</td><td>Option A fast</td><td>NOTE: This option is only available in FC 302.</td></tr>
<tr><td>[37]</td><td>Option C0 fast</td><td>NOTE: This option is only available in FC 302.</td></tr>
</table>
</div>
