# 6.9 Parameter Group 7- Controllers

## 6.9.1 Speed PID Droop

This feature implements precise torque sharing between multiple motors on a common mechanical shaft. Speed PID droop is useful for marine and mining applications where redundancy and higher dynamics are required. Speed PID droop reduces inertia by utilizing multiple small motors instead of 1 large motor.

<span id="page-292"></span>

![](../_img/p0292-01.png){width=682px}

**Figure 76: Concept of Speed PID Droop**

The value in parameter 7-01 Speed PID Droop ensures that the load is shared equally between the motors. If the torque on the motor is 100% of nominal motor torque, the drive reduces its output to this motor by 100% of the value in parameter 7-01 Speed PID Droop. If the torque is 50% of nominal motor torque, the drive reduces its output to this motor by 50% of the value in parameter 7-01 Speed PID Droop. This ensures that the motors share the load evenly. A side effect of using speed PID droop is that the actual shaft speed does not match the reference exactly. Speed PID droop is not efficient in low-speed applications because the adjustment range may be insufficient.

Use the speed trim function if the application requires the following features:

- Accurate speed (the actual shaft speed matches the reference speed).

- Precise speed adjustment down to 0 RPM.

### Enabling PID droop

To enable speed PID droop:

- Run the drive in 1 of the following modes:

   - ¢ Flux closed loop (parameter 1-01 Motor Control Principle, [3] Flux w/ motor feedb).

   - ¢ Flux sensorless (parameter 1-01 Motor Control Principle, [2] Flux sensorless).

- Run the drive in speed mode (parameter 1-00 Configuration Mode, option [0] Speed open loop or [1] Speed closed loop).

- Ensure that parameter 1-62 Slip Compensation contains the default value (0%).

- Ensure that all drives in the torque sharing system use the same speed reference and start and stop signal.

- Ensure that all drives in the torque sharing system use the same parameter settings.

- Adjust the value in parameter 7-01 Speed PID Droop.

<span id="page-293"></span>

NOTE: Do not use overvoltage control when using the PID droop function (select [0] Disabled in parameter 2-17 Overvoltage Control).

NOTE: If the speed reference is lower than the value in parameter 7-01 Speed PID Droop, the drive makes the PID droop factor equal to the speed reference.

## 6.9.2 Speed Trim

The speed trim function is an add-on to the speed PID droop. The speed trim provides torque sharing with precise speed down to 0 RPM. The function requires wiring of analog signals.

In speed trim, the master drive runs normal speed PID without droop. The follower drives use the speed PID droop, but instead of reacting on their own load, they compare their own load to the load of other drives in the system. The follower drives then use that data as input for the speed PID droop. A setup with a single source, where the master drive sends information about torque to all followers, is limited by the number of available analog outputs on the master drive. It is possible to use a cascade principle which overcomes this limitation, but makes the control slower and less accurate. The master drive operates in speed mode. The follower drives operate in speed mode with the speed trim. The trim function uses torque data from all drives in the system.

![](../_img/p0293-06.png){width=682px}

**Figure 77: Concept of Speed Trim**

The drawing shows a single-source setup where the master sends the torque signal to all followers. The number of available analog outputs on the master limits this setup. To overcome the limitation of the number of analog outputs, use a cascade principle. The cascade principle makes the control slower and less accurate compared with the setup using analog outputs.

<span id="page-294"></span>

## 6.9.3 7-0* Speed PID Ctrl.

NOTE: If separate encoders are used (FC 302 only), adjust the ramp-related parameters according to the gear ratio between the 2 encoders.

### 7-00 Speed PID Feedback Source

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Motor feedb. P1-02</td><td>Use the feedback source selected as motor feedback in parameter 1-02 Flux Motor Feedback Source.<br>NOTE: This option is only available FC 302.</td></tr>
<tr><td>[1]</td><td>24V encoder 32/33</td><td>Single signal generated from 24 V High Threshold Logic (HTL) encoder connected to terminals 32 and 33. Configure the 24 V encoder interface in parameter group 5-7* 24V Encoder Input. Program terminals 32/33 to [0] No operation.</td></tr>
<tr><td>[2]</td><td>MCB 102</td><td>This is only available for VLT® Encoder Option MCB 102. Configure the encoder interface in parameter groups 17-0* Encoder Interface, 17-1* Inc. Enc. Interface, and 17-2* Abs. Inc. Interface.</td></tr>
<tr><td>[3]</td><td>MCB 103</td><td>This is only available for VLT® Resolver Option MCB 103. Configure the resolver interface in parameter group 17-5* Resolver Interface.</td></tr>
<tr><td>[4]</td><td>MCO Encoder 1 X56</td><td>The MCO encoder 1 X56 is only available with motion control options MCO 305, MCO 350, and MCO 351. Configure the encoder interface in parameter group 32-3* Encoder 1.</td></tr>
<tr><td>[5]</td><td>MCO Encoder 2 X55</td><td>The MCO encoder 1 X56 is only available with motion control options MCO 305, MCO 350, and MCO 351. Configure the encoder interface in parameter group 32-0* Encoder 2.</td></tr>
<tr><td>[6]</td><td>Analog input 53</td><td>Feedback source from analog input 53.</td></tr>
<tr><td>[7]</td><td>Analog input 54</td><td>Feedback source from analog input 54.</td></tr>
<tr><td>[8]</td><td>Frequency input 29</td><td>NOTE: This option is only available FC 302.<br>Feedback source from frequency input 29.</td></tr>
<tr><td>[9]</td><td>Frequency input 33</td><td>Feedback source from frequency input 33.</td></tr>
<tr><td>[11]</td><td>MCB15X</td><td></td></tr>
<tr><td>[12]</td><td>MCB 102 Absolute</td><td>NOTE: This parameter is only available in FC 302 with IMC software version 48.3X or newer.<br>The option is only available for VLT® Encoder Option MCB 102 module option with version 4.00 and newer and when parameter 17-00 Encoders Connected is set to [1] Two Encoders.</td></tr>
</table>
</div>

![](../_img/p0294-05.png){width=701px}

<span id="page-295"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[13]</td><td>24V encoder 27/29</td><td>NOTE: This parameter is only available in FC 302 with IMC software version 48.3X or newer.<br>Single signal generated from 24 V High Threshold Logic (HTL) encoder connected to terminals 27 and 29. Configure the 24 V encoder interface in parameter group 5-7* 24V Encoder Input. Program terminals 27/29 to [0] No operation.</td></tr>
<tr><td>[20]</td><td>None</td><td>NOTE: This parameter is only available in FC 302 with IMC software version 48.3X or newer.</td></tr>
</table>
</div>

### 7-01 Speed PID Droop

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 RPM</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 200 RPM</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>67</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The droop function allows the drive to decrease the motor speed proportional to the load. The droop value is directly proportional to the load value. Use the droop function when several motors are mechanically connected and the load on motors can differ. Ensure that parameter 1-62 Slip Compensation has a default setting. Enter the droop value at 100% load.

### 7-02 Speed PID Proportional Gain

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0.015</td><td><strong>Paramter type:</strong></td><td>Range, 0 - 1</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the speed controller proportional gain. The proportional gain amplifies the error (that is the deviation between the feedback signal and the setpoint). This parameter is used with parameter 1-00 Configuration Mode [0] Speed open loop and [1] Speed closed loop control. Quick control is obtained at high amplification. Increasing amplification makes the process less stable. For values with 4 decimals, use parameter 30-83 Speed PID Proportional Gain.

### 7-03 Speed PID Integral Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 1.0 - 20000 ms</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-4</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the speed controller integral time, which determines the time the internal PID control takes to correct errors. The greater the error, the more quickly the gain increases. The integral time causes a delay of the signal and therefore a dampening effect and can be used to eliminate steady-state speed error. Obtain quick control through a short integral time, though if the integral time is too short, the process becomes unstable. An excessively long integral time disables the integral action, leading to major deviations from the required reference, since the process regulator takes too long to regulate errors. This parameter is used with [0] Speed open loop and [1] Speed closed loop control, set in parameter 1-00 Configuration Mode.

### 7-04 Speed PID Differentiation Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 200 ms</td></tr>
</table>
</div>

<span id="page-296"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Setup:</strong></td><td>Alll setups</td><td><strong>Conversion index:</strong></td><td>-4</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the speed controller differentiation time. The differentiator does not react to constant error. It provides gain proportional to the rate of change of the speed feedback. The quicker the error changes, the stronger the gain from the differentiator. The gain is proportional with the speed at which errors change. Setting this parameter to 0 disables the differentiator. This parameter is used with parameter 1-00 Configuration Mode, [1] Speed closed loop control.

### 7-05 Speed PID Diff. Gain Limit

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>5</td><td><strong>Parameter type:</strong></td><td>Range, 1 - 20</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set a limit for the gain provided by the differentiator. Consider limiting the gain at higher frequencies. For example, set up a pure D- link at low frequencies and a constant D-link at higher frequencies. This parameter is used with parameter 1-00 Configuration Mode, [1] Speed closed loop control.

7-06 Speed PID Lowpass Filter Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0.1 - 100 ms</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-4</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: Severe filtering can be detrimental to dynamic performance. This parameter is used with parameter 1-00 Configuration Mode, [1] Speed closed loop and [2] Torque control. Adjust the filter time in flux sensorless to 3–5 ms.

Set a time constant for the speed control low-pass filter. The low-pass filter improves steady-state performance and dampens oscillations on the feedback signal. This is an advantage if there is a great amount of noise in the system. For example, if a time constant (τ) of 100 ms is programmed, the cut-off frequency for the low-pass filter is 1/0.1 = 10 RAD/s, corresponding to (10/2 x π) = 1.6 Hz. The PID regulator only regulates a feedback signal that varies by a frequency of less than 1.6 Hz. If the feedback signal varies by a higher frequency than 1.6 Hz, the PID regulator does not react. Practical settings of parameter 7-06 Speed PID Lowpass Filter Time taken from the number of pulses per revolutions from encoder:

**Table 40: Speed PID Low-pass Filter Time**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Encoder PPR</strong></th><th><strong>Parameter</strong> 7-06 Speed PID Lowpass Filter Time <strong>[ms]</strong></th></tr>
<tr><td>512</td><td>10</td></tr>
<tr><td>1024</td><td>5</td></tr>
<tr><td>2048</td><td>2</td></tr>
<tr><td>4096</td><td>1</td></tr>
</table>
</div>

<span id="page-297"></span>

![](../_img/p0297-01.png){width=682px}

**Figure 78: Feedback Signal**

7-07 Speed PID Feedback Gear Ratio

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>1</td><td><strong>Parameter type:</strong></td><td>Range, 0.0001 - 32.0000</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-4</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

The drive multiplies the speed feedback by this ratio.

<span id="page-298"></span>

![](../_img/p0298-01.png){width=682px}

**Figure 79: Speed PID Feedback Gear Ratio**

### 7-08 Speed PID Feed Forward Factor

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 500%</td></tr>
<tr><td><strong>Setup</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

The reference signal bypasses the speed controller by the amount specified. This feature increases the dynamic performance of the speed control loop.

### 7-09 Speed PID Error Correction w/Ramp

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 10 - 100000 RPM</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>67</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The speed error between ramp and actual speed is held up against the setting in this parameter. If the speed error exceeds this parameter entry, the speed error is corrected via ramping in a controlled way.

![](../_img/p0298-09.png){width=682px}

**Figure 80: Speed Error Between Ramp and Actual Speed**

## 6.9.4 7-1* Torque PI Control

This parameter group contains parameters for configuring the torque PI control.

<span id="page-299"></span>

### 7-10 Torque PID Feedback Source

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Controller off</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>UInt8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the feedback source for the torque controller.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Controller off</td><td>Select to operate in open loop.</td></tr>
<tr><td>[1]</td><td>Analog input 53</td><td>Select to use torque feedback from the analog input.</td></tr>
<tr><td>[2]</td><td>Analog input 54</td><td>Select to use torque feedback from the analog input.</td></tr>
<tr><td>[3]</td><td>Estimated torque</td><td>Select to use the torque feedback estimated by the drive.</td></tr>
</table>
</div>

### 7-12 Torque PI Proportional Gain

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>100%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 500%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the proportional gain value for the torque controller. Selection of a high value makes the controller react faster. Too high a setting leads to controller instability.

### 7-13 Torque PI Integration Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0.020 s</td><td><strong>Parameter type:</strong></td><td>Range, 0.002 - 2 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the integration time for the torque controller. Selection of a low value makes the controller react faster. Too low a setting leads to controller instability.

### 7-16 Torque PI Lowpass Filter Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>5 ms</td><td><strong>Parameter type:</strong></td><td>Range, 0.1 - 100 ms</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-4</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the time constant for the torque control low-pass filter.

### 7-18 Torque PI Feed Forward Factor

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 100%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the torque feed-forward factor value. The reference signal bypasses the torque controller by this value.

<span id="page-300"></span>

### 7-19 Current Controller Rise Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 15 - 100%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the value for the rise time of the current controller as a percentage of the control period.

## 6.9.5 7-2* Process Ctrl. Feedb.

Select the feedback sources for the process PID control, and how this feedback should be handled.

### 7-20 Process CL Feedback 1 Resource

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] No function</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The effective feedback signal is made up of the sum of up to 2 different input signals. Select which drive input should be treated as the source of the 1st of these signals. The 2nd input signal is defined in parameter 7-22 Process CL Feedback 2 Resource.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>No function</td><td></td></tr>
<tr><td>[1]</td><td>Analog input 53</td><td></td></tr>
<tr><td>[2]</td><td>Analog input 54</td><td></td></tr>
<tr><td>[3]</td><td>Frequency input 29</td><td>NOTE: This option is only available in FC 302.</td></tr>
<tr><td>[4]</td><td>Frequency input 33</td><td></td></tr>
<tr><td>[7]</td><td>Analog input X30/11</td><td></td></tr>
<tr><td>[8]</td><td>Analog input X30/12</td><td></td></tr>
<tr><td>[15]</td><td>Analog input X48/2</td><td></td></tr>
<tr><td>[16]</td><td>Analog input X49/1</td><td></td></tr>
<tr><td>[17]</td><td>Analog input X49/3</td><td></td></tr>
<tr><td>[18]</td><td>Analog input X49/5</td><td></td></tr>
<tr><td>[99]</td><td>Normal feedback</td><td></td></tr>
</table>
</div>

### 7-22 Process CL Feedback 2 Resource

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] No function</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The effective feedback signal is made up of the sum of up to 2 different input signals. Select which drive input should be treated as the source of the 2nd of these signals. The 1st input signal is defined in parameter 7-20 Process CL Feedback 1 Resource.

<span id="page-301"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>No function</td><td></td></tr>
<tr><td>[1]</td><td>Analog input 53</td><td></td></tr>
<tr><td>[2]</td><td>Analog input 54</td><td></td></tr>
<tr><td>[3]</td><td>Frequency input 29</td><td>NOTE: This option is only available in FC 302.</td></tr>
<tr><td>[4]</td><td>Frequency input 33</td><td></td></tr>
<tr><td>[7]</td><td>Analog input X30/11</td><td></td></tr>
<tr><td>[8]</td><td>Analog input X30/12</td><td></td></tr>
<tr><td>[15]</td><td>Analog input X48/2</td><td></td></tr>
<tr><td>[16]</td><td>Analog input X49/1</td><td></td></tr>
<tr><td>[17]</td><td>Analog input X49/3</td><td></td></tr>
<tr><td>[18]</td><td>Analog input X49/5</td><td></td></tr>
<tr><td>[99]</td><td>Normal feedback</td><td></td></tr>
</table>
</div>

## 6.9.6 7-3* Process PID Ctrl.

### 7-30 Process PID Normal/ Inverse Control

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Normal</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Normal and inverse controls are implemented by introducing a difference between the reference signal and the feedback signal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Normal</td><td>Set the process to increase the output frequency.</td></tr>
<tr><td>[1]</td><td>Inverse</td><td>Set the process to decrease the output frequency.</td></tr>
</table>
</div>

### 7-31 Process PID Anti Windup

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[1] On</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Normal and inverse controls are implemented by introducing a difference between the reference signal and the feedback signal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Off</td><td>Continue regulation of an error even when the output frequency cannot be increased or decreased.</td></tr>
<tr><td>[1]*</td><td>On</td><td>Cease regulation of an error when the output frequency can no longer be adjusted.</td></tr>
</table>
</div>

<span id="page-302"></span>

### 7-32 Process PID Start Speed

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 RPM</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 6000 RPM</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>67</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the motor speed to be attained as a start signal for commencement of PID control. When the power is switched on, the drive starts to ramp and then operates under speed open-loop control. When the process PID start speed is reached, the drive changes to process PID control.

### 7-33 Process PID Proportional Gain

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 10</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the PID proportional gain. The proportional gain multiplies the error between the setpoint and the feedback signal.

### 7-34 Process PID Integral Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>10000 s</td><td><strong>Parameter type:</strong></td><td>Range, 0.01 - 10000 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the PID integral time. The integrator provides an increasing gain at a constant error between the setpoint and the feedback signal. The integral time is the time needed by the integrator to reach the same gain as the proportional gain.

### 7-35 Process PID Differentiation Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 s</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 10 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the PID differentiation time. The differentiator does not react to a constant error, but provides a gain only when the error changes. The shorter the PID differentiation time, the stronger the gain from the differentiator.

### 7-36 Process PID Diff. Gain Limit

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>5</td><td><strong>Parameter type:</strong></td><td>Range, 1 - 50</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter a limit for the differentiator gain. If there is no limit, the differentiator gain increases when there are fast changes. To obtain a pure differentiator gain at slow changes and a constant differentiator gain where fast changes occur, limit the differentiator gain.

### 7-38 Process PID Feed Forward Factor

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 200%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
</table>
</div>

![](../_img/p0302-18.png){width=701px}

<span id="page-303"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the PID feed-forward factor. The factor sends a constant fraction of the reference signal to bypass the PID control, so the PID control only affects the remaining fraction of the control signal. Any change to this parameter affects the motor speed. When the feed-forward factor is activated, it provides less overshoot and high dynamics when changing the setpoint. Parameter 7-38 Process PID Feed Forward Factor is active when parameter 1-00 Configuration Mode is set to [3] Process.

### 7-39 On Reference Bandwidth

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>5%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 200%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the on-reference bandwidth. When the PID control error (the difference between the reference and the feedback) is less than the value of this parameter, the on-reference status bit is 1.

## 6.9.7 7-4* Advanced Process PID Ctrl.

NOTE: The following parameter is only available in FC 302.

This parameter group is only used if parameter 1-00 Configuration Mode is set to [7] Extended PID speed Cl or [8] Extended PID speed OL.

### 7-40 Process PID I-part Reset

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] No</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the feedback source for the torque controller.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>No</td><td></td></tr>
<tr><td>[1]</td><td>Yes</td><td>Select [1] Yes to reset the I-part of the process PID controller. The selection automatically returns to [0] No. Resetting the I-part makes it possible to start from a well-defined point after changing something in the process, for example changing a textile roll.</td></tr>
</table>
</div>

### 7-41 Process PID Output Neg. Clamp

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>-100%</td><td><strong>Parameter type:</strong></td><td>Range, -100 - par. 7-42 %</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter a negative limit for the process PID controller output.

### 7-42 Process PID Output Pos. Clamp

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>100%</td><td><strong>Parameter type:</strong></td><td>Range, par. 7-41 % - 100%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
</table>
</div>

![](../_img/p0303-18.png){width=720px}

<span id="page-304"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter a positive limit for the process PID controller output.

### 7-43 Process PID Gain Scale at Min. Ref.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>100%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 100%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter a scaling percentage to apply to the process PID output when operating at the minimum reference. The scaling percentage is adjusted linearly between the scale at minimum reference (parameter 7-43 Process PID Gain Scale at Min. Ref.) and the scale at maximum reference (parameter 7-44 Process PID Gain Scale at Max. Ref.).

### 7-44 Process PID Gain Scale at Max. Ref.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>100%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 100%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter a scaling percentage to apply to the process PID output when operating at the maximum reference. The scaling percentage is adjusted linearly between the scale at minimum reference (parameter 7-43 Process PID Gain Scale at Min. Ref.) and the scale at maximum reference (parameter 7-44 Process PID Gain Scale at Max. Ref.).

### 7-45 Process PID Feed Fwd Resource

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] No function</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>No function</td><td>Select which drive input should be used as the feed-forward factor. The factor is added to the output of the PID controller. This increases dynamic performance.</td></tr>
<tr><td>[1]</td><td>Analog input 53</td><td></td></tr>
<tr><td>[2]</td><td>Analog input 54</td><td></td></tr>
<tr><td>[7]</td><td>Frequency input 29</td><td>NOTE: This option is only available in FC 302.</td></tr>
<tr><td>[8]</td><td>Frequency input 33</td><td></td></tr>
<tr><td>[11]</td><td>Local bus reference</td><td></td></tr>
<tr><td>[20]</td><td>Digital pot.meter</td><td></td></tr>
<tr><td>[21]</td><td>Analog input X30/11</td><td></td></tr>
<tr><td>[22]</td><td>Analog input X30/12</td><td></td></tr>
</table>
</div>

<span id="page-305"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[29]</td><td>Analog input X48/2</td><td></td></tr>
<tr><td>[32]</td><td>Bus PCD</td><td>NOTE: This option is only available in FC 302.<br>Selects a fieldbus reference configured by parameter 8-02 Control Word Source. Change parameter 8-42 PCD Write Configuration for the bus used to make the feed forward available in parameter 7-48 PCD Feed Forward. Use index 1 for feed forward [748] (and index 2 for reference [1682]).</td></tr>
</table>
</div>

### 7-46 Process PID Feed Fwd Normal/Inv. Ctrl.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Normal</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Normal</td><td>Select [0] Normal to set the feed-forward factor to treat the FF resource as a positive value.</td></tr>
<tr><td>[1]</td><td>Inverse</td><td>Select [1] Inverse to treat the feed-forward resource as a negative value.</td></tr>
</table>
</div>

### 7-48 PCD Feed Forward

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 65535</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter contains the value of parameter 7-45 Process PID Feed Fwd Resource, [32] Bus PCD.

### 7-49 Process PID Output Normal/Inv. Ctrl.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Normal</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Normal</td><td>Select [0] Normal to use the resulting output from the process PID controller as is.</td></tr>
<tr><td>[1]</td><td>Inverse</td><td>Select [1] Inverse to invert the resulting output from the process PID controller. This operation is performed after the feed-forward factor is applied.</td></tr>
</table>
</div>

## 6.9.8 7-5* Ext. Process PID Ctrl.

This parameter group is only used if parameter 1-00 Configuration Mode is set to [7] Extended PID speed CL or [8] Extended PID speed OL.

<span id="page-306"></span>

### 7-50 Process PID Extended PID

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[1] Enabled</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Disabled</td><td>Disable the extended parts of the process PID controller.</td></tr>
<tr><td>[1]*</td><td>Enabled</td><td>Enable the extended parts of the PID controller.</td></tr>
</table>
</div>

### 7-51 Process PID Feed Fwd Gain

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>1</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 100</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The feed forward is used to obtain the required level based on a well-known signal available. The PID controller then only takes care of the smaller part of the control, necessary because of unknown characters. The standard feed-forward factor in parameter 7-38 Process PID Feed Forward Factor is always related to the reference, whereas parameter 7-51 Process PID Feed Fwd Gain has more options. In winder applications, the feed-forward factor is typically the line speed of the system.

### 7-52 Process PID Feed Fwd Ramp Up

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0.01 s</td><td><strong>Parameter type:</strong></td><td>Range, 0.01 - 10 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Controls the dynamics of the feed-forward signal when ramping up.

### 7-53 Process PID Feed Fwd Ramp Down

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0.01 s</td><td><strong>Parameter type:</strong></td><td>Range, 0.01 - 10 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Controls the dynamics of the feed-forward signal when ramping down.

### 7-56 Process PID Ref. Filter Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0.001 s</td><td><strong>Parameter type:</strong></td><td>Range, 0.001 - 1 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set a time constant for the reference first-order low-pass filter. The low-pass filter improves steady-state performance and dampens oscillations on the reference/feedback signals. However, severe filtering can be detrimental to dynamic performance.

### 7-57 Process PID Fb. Filter Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0.001 s</td><td><strong>Parameter type:</strong></td><td>Range, 0.001 - 1 s</td></tr>
</table>
</div>

<span id="page-307"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set a time constant for the feedback first-order low-pass filter. The low-pass filter improves steady-state performance and dampens oscillations on the reference/feedback signals. However, severe filtering can worsen dynamic performance.

## 6.9.9 7-7* Speed PID Ctrl. II

### 7-74 Speed Dependent Proportional Gain

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Array [4]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-4</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Specify the proportional gain values for the speed controller at different speeds. The controller will interpolate between these values based on the speed points defined in parameter 7-75 Speed Dep. P-Gain Associated Speed.

### 7-75 Speed Dep. P-Gain Associated Speed

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Array [4]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Define the speed breakpoints (as a percentage of nominal speed) where the proportional gain values from parameter 7-74 Speed Dependent Proportional Gain should apply. The controller will interpolate between these points.

### 7-76 Speed PID Feed Forward Filter Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0.0 ms</td><td><strong>Parameter type:</strong></td><td>Range, 0.0 - 100.0 ms</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-4</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set a time constant for the speed control feed forward low-pass filter. The low-pass filter improves steady-state performance and dampens noise or oscillations on the reference signal.

### 7-77 Speed PID Damping Gain

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0.000 ms</td><td><strong>Parameter type:</strong></td><td>Range, 0.000 - 1.000 ms</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The damping gain works on the speed error, similar to the proportional gain. However, before it is used, the error goes through a bandpass filter controlled by parameters 7-78 Speed PID Damping TIme Cont Low and 7-79 Speed PID Damping Time Const High.

### 7-78 Speed PID Damping Gain Const Low

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>50 ms</td><td><strong>Parameter type:</strong></td><td>Range, 5 - 500 ms</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

![](../_img/p0307-18.png){width=720px}

<span id="page-308"></span>

This parameter sets the low time constant, which determines the high-frequency cutoff of the bandpass filter used by the damping gain in parameter 7-77 Speed PID Damping Gain.

### 7-79 Speed PID Damping Time Const High

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>2000 ms</td><td><strong>Parameter type:</strong></td><td>Range, 200 - 20000 ms</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter sets the high time constant, which determines the low-frequency cutoff of the bandpass filter used by the damping gain in parameter 7-77 Speed PID Damping Gain.

## 6.9.10 7-9* Position PI Ctrl.

### 7-90 Position PI Feedback Source

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Motor feedb. P1-02</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: This parameter is only available with software version 48.0X or newer.

Select the feedback source for the position PI controller.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Motor feedb. P1-02</td><td>Use the feedback source selected as motor feedback in parameter 1-02 Flux Motor Feedback Source.</td></tr>
<tr><td>[1]</td><td>24V encoder 32/33</td><td>Single signal generated from 24 V High Threshold Logic (HTL) encoder connected to terminals 32 and 33. Configure the 24 V encoder interface in parameter group 5.7* 24V Encoder Input. Program terminals 32/33 to [0] No operation.</td></tr>
<tr><td>[2]</td><td>MCB 102</td><td>This is only available for VLT® Encoder Option MCB 102. Configure the encoder interface in parameter groups 17-0* Encoder Interface, 17-1* Inc. Enc. Interface, and 17-2* Abs. Enc. Interface.</td></tr>
<tr><td>[3]</td><td>MCB 103</td><td>This is only available for VLT® Resolver Option MCB 103. Configure the resolver interface in parameter group 17-5* Resolver Interface.</td></tr>
<tr><td>[4]</td><td>MCO encoder 1 X56</td><td>The MCO encoder 1 X56 is only available with motion control options MCO 305, MCO 350, and MCO 351. Configure the encoder interface in parameter group 32-3* Encoder 1.</td></tr>
<tr><td>[5]</td><td>MCO encoder 2 X55</td><td>The MCO encoder 2 X55 is only available with motion control options MCO 305, MCO 350, and MCO 351. Configure the encoder interface in parameter group 32-0* Encoder 2.</td></tr>
<tr><td>[6]</td><td>Analog input 53</td><td></td></tr>
<tr><td>[7]</td><td>Analog input 54</td><td></td></tr>
<tr><td>[8]</td><td>Frequency input 29</td><td></td></tr>
<tr><td>[9]</td><td>Frequency input 33</td><td></td></tr>
</table>
</div>

![](../_img/p0308-11.png){width=701px}

<span id="page-309"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[11]</td><td>MCB 15X</td><td></td></tr>
<tr><td>[12]</td><td>MCB 102 absolute</td><td>The option is only available for VLT® Encoder Option MCB 102 with version 4.00 and newer and when parameter 17-00 Encoders Connected is set to [1] Two Encoders.</td></tr>
<tr><td>[13]</td><td>24V encoder 27/29</td><td>Single signal generated from 24 V High Threshold Logic (HTL) encoder connected to terminals 27 and 29. Configure the 24 V encoder interface in parameter group 5.7* 24V Encoder Input. Program terminals 27/29 to [0] No operation.</td></tr>
<tr><td>[20]</td><td>None</td><td>No position feedback is received. This means that actual position remains unchanged. For example, when the drive is used for operating a 2nd motor without change in position via setup change.</td></tr>
</table>
</div>

### 7-91 Position PI Droop

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0.0°</td><td><strong>Parameter type:</strong></td><td>Range, 0.0 - 360.0°</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: This parameter is only available with software version 48.4X or newer.

Enter the motor angle deviation at 100% load in a load sharing system. The system is 2 or more mechanically connected motors in positioning or synchronization mode. In positioning mode, configure parameter 7-01 Speed PID Droop to allow a speed deviation.

### 7-92 Position PI Proportional Gain

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0.0150</td><td><strong>Parameter type:</strong></td><td>Range, 0.000 - 1.000</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-4</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: This parameter is only available with software version 48.0X or newer.

Enter the proportional gain for the position PI controller. Increasing the gain value makes the control more dynamic but less stable. 0=Off.

### 7-93 Position PI Integral Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>20000.0 ms</td><td><strong>Parameter type:</strong></td><td>Range, 1.0 - 20000.0 ms</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-4</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the integral time for the position PI controller. Decreasing the value makes the control more dynamic but less stable. 20000=Off.

<span id="page-310"></span>

### 7-94 Position PI Feedback Scale Numerator

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>1</td><td><strong>Parameter type:</strong></td><td>Range, -2000000000 -2000000000</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: This parameter is only available with software version 48.0X or newer.

This parameter is the numerator in the equation which defines the gear ratio between the motor and the feedback device when the feedback device is not mounted on the motor shaft. Encoder revolutions=

### 7-95 Position PI Feedback Scale Denominator

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>1</td><td><strong>Parameter type:</strong></td><td>Range, -2000000000 -2000000000</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: This parameter is only available with software version 48.0X or newer.

See parameter 7-94 Position PI Feedback Scale Numerator.

7-97 Position PI Max Speed Above Master

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>100 RPM</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 1500 RPM</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>67</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: This parameter is only available with software version 48.0X.

Enter the value by which the follower speed is allowed to exceed the actual master speed. Valid only in synchronization mode.

### 7-98 Position PI Feed Forward Factor

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>98%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 110%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the amount by which the speed reference calculated by the profile generator is allowed to bypass the position PI controller.

<span id="page-311"></span>

### 7-99 Position PI Minimum Ramp Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0.010 s</td><td><strong>Parameter type:</strong></td><td>Range, 0.000 - 3600.000 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: This parameter is only available with software version 48.0X or newer.

Enter the shortest ramp time for the output of the Position PI controller. Use this parameter to limit acceleration when correcting large position deviations, for example when starting synchronization with a running master or after recovering from an overload situation during positioning.
