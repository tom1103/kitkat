# 5.9 Parameter Group 7- Controllers

## 5.9.1 Speed PID Droop

This feature implements precise torque sharing between multiple motors on a common mechanical shaft. Speed PID droop is useful for marine and mining applications where redundancy and higher dynamics are required. Speed PID droop reduces inertia by utilizing multiple small motors instead of 1 large motor.

<span id="page-207"></span>

![](../_img/p0207-01.png){width=682px}

**Figure 70: Concept of Speed PID Droop**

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

<span id="page-208"></span>

- Adjust the value in parameter 7-01 Speed PID Droop.

**NOTE:** Do not use overvoltage control when using the PID droop function (select [0] Disabled in parameter 2-17 Overvoltage Control).

**NOTE:** If the speed reference is lower than the value in parameter 7-01 Speed PID Droop, the drive makes the PID droop factor equal to the speed reference.

## 5.9.2 Speed Trim

The speed trim function is an add-on to the speed PID droop. The speed trim provides torque sharing with precise speed down to 0 RPM. The function requires wiring of analog signals.

In speed trim, the master drive runs normal speed PID without droop. The follower drives use the speed PID droop, but instead of reacting on their own load, they compare their own load to the load of other drives in the system. The follower drives then use that data as input for the speed PID droop. A setup with a single source, where the master drive sends information about torque to all followers, is limited by the number of available analog outputs on the master drive. It is possible to use a cascade principle which overcomes this limitation, but makes the control slower and less accurate. The master drive operates in speed mode. The follower drives operate in speed mode with the speed trim. The trim function uses torque data from all drives in the system.

![](../_img/p0208-07.png){width=683px}

**Figure 71: Concept of Speed Trim**

The drawing shows a single-source setup where the master sends the torque signal to all followers. The number of available analog outputs on the master limits this setup. To overcome the limitation of the number of analog outputs, use a cascade principle. The cascade principle makes the control slower and less accurate compared with the setup using analog outputs.

<span id="page-209"></span>

## 5.9.3 7-0* Speed PID Ctrl.

**NOTE:** If separate encoders are used, adjust the ramp-related parameters according to the gear ratio between the 2 encoders.

### 7-02 Speed PID Proportional Gain

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 1</td></tr>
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

<span id="page-210"></span>

### 7-06 Speed PID Lowpass Filter Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0.1 - 100 ms</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-4</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

**NOTE:** Severe filtering can be detrimental to dynamic performance. This parameter is used with parameter 1-00 Configuration Mode, [1] Speed closed loop and [2] Torque control. Adjust the filter time in flux sensorless to 3–5 ms.

Set a time constant for the speed control low-pass filter. The low-pass filter improves steady-state performance and dampens oscillations on the feedback signal. This is an advantage if there is a great amount of noise in the system. For example, if a time constant (τ) of 100 ms is programmed, the cut-off frequency for the low-pass filter is 1/0.1 = 10 RAD/s, corresponding to (10/2 x π) = 1.6 Hz. The PID regulator only regulates a feedback signal that varies by a frequency of less than 1.6 Hz. If the feedback signal varies by a higher frequency than 1.6 Hz, the PID regulator does not react. Practical settings of parameter 7-06 Speed PID Lowpass Filter Time taken from the number of pulses per revolutions from encoder:

**Table 35: Speed PID Low-pass Filter Time**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Encoder PPR</strong></th><th><strong>Parameter</strong> 7-06 Speed PID Lowpass Filter Time <strong>[ms]</strong></th></tr>
<tr><td>512</td><td>10</td></tr>
<tr><td>1024</td><td>5</td></tr>
<tr><td>2048</td><td>2</td></tr>
<tr><td>4096</td><td>1</td></tr>
</table>
</div>

<span id="page-211"></span>

![](../_img/p0211-01.png){width=682px}

**Figure 72: Feedback Signal**

### 7-08 Speed PID Feed Forward Factor

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 500%</td></tr>
<tr><td><strong>Setup</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

The reference signal bypasses the speed controller by the amount specified. This feature increases the dynamic performance of the speed control loop.

<span id="page-212"></span>
