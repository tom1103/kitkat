# 6.15 Parameter Group 14- Special Functions

## 6.15.1 14-0* Inverter Switching

#### 14-00 Switching Pattern

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the switching pattern: 60° AVM or SFAVM.

NOTE: The drive may adjust the switching pattern automatically to avoid a trip.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>60 AVM</td><td></td></tr>
<tr><td>[1]</td><td>SFAVM</td><td></td></tr>
</table>
</div>

#### 14-01 Switching Frequency

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the drive switching frequency. Changing the switching frequency reduces acoustic noise from the motor. Default values depend on power rating.

NOTE: The output frequency value of the drive must not exceed 10% of the switching frequency. When the motor is running, adjust the switching frequency in parameter 14-01 Switching Frequency to minimize motor noise.

NOTE: To avoid a trip, the drive can adjust the switching frequency automatically.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>1.0 kHz</td><td></td></tr>
<tr><td>[1]</td><td>1.5 kHz</td><td>Default switching frequency for 355–1200 kW [500–1600 hp],<br>690 V.</td></tr>
<tr><td>[2]</td><td>2.0 kHz</td><td>Default switching frequency for 250–800 kW [350–1075 hp], 400 V, and 37–315 kW [50–450 hp], 690 V.</td></tr>
<tr><td>[3]</td><td>2.5 kHz</td><td></td></tr>
<tr><td>[4]</td><td>3.0 kHz</td><td>Default switching frequency for 18.5–37 kW [25–50 hp], 200 V, and 37–200 kW [50–300 hp], 400 V.</td></tr>
<tr><td>[5]</td><td>3.5 kHz</td><td></td></tr>
<tr><td>[6]</td><td>4.0 kHz</td><td>Default switching frequency for 5.5–15 kW [7.5–20 hp], 200 V, and 11–30 kW [15-40 hp], 400 V.</td></tr>
</table>
</div>

![](../_img/p0491-14.png){width=720px}

<span id="page-492"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[7]</td><td>5.0 kHz</td><td>Default switching frequency for 0.25–3.7 kW [0.34–5 hp], 200 V, and 0.37–7.5 kW [0.5–10 hp], 400 V.</td></tr>
<tr><td>[8]</td><td>6.0 kHz</td><td></td></tr>
<tr><td>[9]</td><td>7.0 kHz</td><td></td></tr>
<tr><td>[10]</td><td>8.0 kHz</td><td></td></tr>
<tr><td>[11]</td><td>10.0 kHz</td><td></td></tr>
<tr><td>[12]</td><td>12.0 kHz</td><td></td></tr>
<tr><td>[13]</td><td>14.0 kHz</td><td></td></tr>
<tr><td>[14]</td><td>16.0 kHz</td><td></td></tr>
</table>
</div>

#### 14-02 Switching Pattern Shift Frequency

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 15 - 590 Hz</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Set the frequency where the switching pattern shifts between SFAVM and 60° AVM. Set a value to keep high-speed motors in SFAVM mode during ramp-up and during low-speed operation. The value to set is motor-dependent. The pattern shift frequency can be set when parameter 14-00 Switching Pattern is set to [0] 60 AVM.

#### 14-03 Overmodulation

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

NOTE: Overmodulation leads to increased torque ripple as harmonics increase.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Off</td><td>Select [0] Off for no overmodulation of the output voltage to avoid torque ripple on the motor shaft. This feature may be useful for applications such as grinding machines.</td></tr>
<tr><td>[1]</td><td>On</td><td>Select [1] On to enable the overmodulation function for the output voltage. This is the right option when it is required that the output voltage is higher than 95% of the input voltage (typically when running over-synchronously). The output voltage is increased according to the degree of overmodulation. Control in flux control principle provides an output current of up to 98% of the input current, regardless of parameter 14-03 Overmodulation.</td></tr>
</table>
</div>

<span id="page-493"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[2]|User defined|Modulation index refers to the relation between motor voltage<br>and DC-link voltage. High overmodulation increases the motor<br>voltage and optimizes the motor torque and efficiency by<br>reducing the motor current. A high modulation index increases<br>the risk of torque ripple on the motor shaft. In applications<br>where the torque ripple occur, it can be beneficial to disable the<br>overmodulation. It is possible to configure the setup in the range<br>defined in parameter40-55 Modulation Index.|
|[3]|Limit output voltage|This option limits the motor voltage to the nominal motor voltage<br>in parameter1-22 Motor Voltage.|
|14-04 Acoustic Noise Reduction|||

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Off</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Off</td><td>No change of the acoustic motor switching noise.</td></tr>
<tr><td>[1]</td><td>On</td><td>Select to reduce the acoustic noise from the motor.</td></tr>
</table>
</div>

#### 14-05 PWM Generation

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Standard</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Use this parameter in VVC+ and U/f mode only. When running with low ratio between switch frequency and output frequency (especially close to or <10:1), it is possible to improve the resolution of the PWM modulation and optimize the output voltage.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Standard</td><td>Use this setting for standard motors.</td></tr>
<tr><td>[1]</td><td>Double update</td><td>Updates the PWM pattern twice per switch period. Select this option to achieve a more optimal sinus-wave and a slight increase of the output voltage.</td></tr>
</table>
</div>

#### 14-06 Dead Time Compensation

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[1] On</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Off</td><td>No compensation.</td></tr>
<tr><td>[1]*</td><td>On</td><td>Activates dead-time compensation.</td></tr>
</table>
</div>

![](../_img/p0493-09.png){width=720px}

<span id="page-494"></span>

## 6.15.2 14-1* Mains On/Off

The following parameter is only available in FC 302:

- Parameter 14-16 Kin. Back-up Gain

Parameter for configuring the monitoring and handling of a mains failure. If a mains failure appears, the drive tries to continue in a controlled way until the power in the DC link is exhausted.

#### 14-10 Mains Failure

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

When parameter 1-00 Configuration Mode is set to [2] Torque, the following options are inactive:

- [1] Ctrl. ramp-down

- [2] Ctrl. ramp-down, trip

- [5] Kinetic back-up, trip

- [7] Kin. back-up, trip w recovery

NOTE: This parameter cannot be changed while the motor is running.

Parameter 14-10 Mains Failure is typically used where short mains interruptions (voltage dips) are present. At 100% load and a short voltage interruption, the DC voltage on the main capacitors drops quickly. For larger drives, it only takes a few milliseconds before the DC level drops to about 373 V DC, and the IGBTs cut off and lose the control of the motor. When mains is restored, and the IGBTs start again, the output frequency and voltage vector do not correspond to the speed/frequency of the motor, and the result is normally an overvoltage or overcurrent, mostly resulting in a trip lock. Parameter 14-10 Mains Failure can be programmed to avoid this situation. Select the function according to which the drive must act when the threshold in parameter 14-11 Mains Fault Voltage Level is reached.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>No function</td><td>The drive does not compensate for a mains interruption. The voltage on the DC link drops quickly and motor control is lost within milliseconds to seconds. This situation results in a trip lock.</td></tr>
<tr><td>[1]</td><td>Ctrl. ramp-down</td><td>Control of the motor remains with the drive, and the drive performs a controlled ramp down from parameter 14-11 Mains Fault Voltage Level. If parameter 2-10 Brake Function is [0] Off<br>or [2] AC brake, the ramp follows the overvoltage ramping. If parameter 2-10 Brake Function is [1] Resistor Brake, the ramp follows the setting in parameter 3-81 Quick Stop Ramp Time.<br>This selection is useful in pump applications, where the inertia is low and the friction is high. When mains is restored, the output frequency ramps the motor up to the reference speed. If the mains interruption is prolonged, the controlled ramp down may bring the output frequency down to 0 RPM, and when the mains is restored, the application is ramped up from 0 RPM to the previous reference speed via the normal ramp-up. If the energy in the DC</td></tr>
</table>
</div>

![](../_img/p0494-16.png){width=701px}

<span id="page-495"></span>

|**Option**|**Name**|**Description**||
|---|---|---|---|
|||link disappears before the motor is ramped to 0, the<br>coasted.**Limitation:**See the introduction text in this|motor is<br>parameter.|
|[2]|Ctrl. ramp-down, trip|The functionality is the same as in[1] Ctrl. ramp-dow<br>this option a reset is necessary for starting up after p|n, except in<br>ower-up.|
|[3]|Coasting|Centrifuges can run for 1 hour without supply. In tho<br>it is possible to select a coast function at mains interr<br>together with a flying start, which occurs when the m<br>restored.|se situations,<br>uption,<br>ains is|
|[4]|Kinetic back-up|Kinetic back-up ensures that the drive keeps running<br>there is energy in the system due to the inertia from<br>load. This is done by converting the mechanical ener<br>DC link and maintaining control of the drive and mot<br>extend the controlled operation, depending on the i|as long as<br>motor and<br>gy to the<br>or. This can<br>nertia in the|
|||system. For fans, it is typically several seconds; for pu<br>and for compressors only for a fraction of a second. M<br>applications can extend controlled operation for man<br>which is often enough time for the mains to return.|mps up to 2 s;<br>any industry<br>y seconds,|
|||U<br>A<br>B<br>C<br>D E<br>A<br>DC<br>[V]|918.10|
|||UDC|e30bc|
|||SP-11*1.35||
|||n [RPM]<br>t [S]||
|||Ref||
|||t [S]<br>**Figure 87: Kinetic Back-up**||
|||A<br>Normal operation<br>B<br>Mains failure||
|||C<br>Kinetic back-up<br>D<br>Mains return||
|||E<br>Normal operation:||
|||Ramping||

The DC level during [4] Kinetic backup equals parameter 14-11 Mains Fault Voltage Level x 1.35. If the mains does not return, UDC is maintained as long as possible by ramping the speed down towards 0 RPM. Finally, the drive coasts. If the mains returns while in kinetic back-up mode, UDC increases above parameter 14-11 Mains Fault Voltage Level x 1.35. This is detected in 1 of the following ways:

- If UDC > parameter 14-11 Mains Fault Voltage Level x 1.35 x 1.05.

- If the speed is above the reference. This is relevant if the mains comes back at a lower level than before, for example parameter 14-11 Mains Fault Voltage Level x 1.35 x 1.02. This does not fulfill the criterion in point 1, and the drive tries to

![](../_img/p0495-05.png){width=720px}

<span id="page-496"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td></td><td></td><td>reduce UDC to parameter 14-11 Mains Fault Voltage Level<br>x 1.35 by increasing the speed. This cannot be done as the mains cannot be lowered.<br>• If the motor runs mechanically. The same mechanism as in point 2 applies, but the inertia prevents the speed from going above the reference speed. This leads to the motor running mechanically until the speed is above the reference speed and the situation in point 2 occurs. Instead of waiting for that criterion, point 3 is introduced.</td></tr>
<tr><td>[5]</td><td>Kinetic back-up, trip</td><td>The difference between kinetic back-up with and without trip is that the latter always ramps down to 0 RPM and trips, regardless of whether mains returns or not. The function does not detect if mains returns. This is the reason for the relatively high level on the DC link during ramp-down.<br>UDC [V] A B C D e30bc920.10<br>790 V<br>UDC<br>SP-11*1.35<br>n [RPM] t [S]<br>Ref<br>0<br>t [S]<br><strong>Figure 88: Kinetic Back-up Trip</strong><br>A Normal operation B Mains failure<br>C Kinetic back-up D Trip</td></tr>
<tr><td>[6]</td><td>Alarm</td><td></td></tr>
<tr><td>[7]</td><td>Kin. back-up, trip w recovery</td><td>This option is valid in VVC+ only. Kinetic back-up with recovery combines the features of kinetic back-up and kinetic back-up with trip. This feature makes it possible to select between kinetic back-up and kinetic back-up with trip, based on a recovery speed, configurable in Parameter 14-15 Kin. Back-up Trip Recovery Level. If mains does not return, the drive ramps down to 0 RPM and trips. If mains returns while in kinetic back-up at a speed above the value in Parameter 14-15 Kin. Back-up Trip Recovery Level, normal operation is resumed. This is equal to [4] Kinetic Back-up. The DC level during [7] Kin. back-up, trip w recovery is parameter 14-11 Mains Fault Voltage Level x 1.35.</td></tr>
</table>
</div>

<span id="page-497"></span>

![](../_img/p0497-01.png){width=161px}

![](../_img/p0497-02.png){width=362px}

**Figure 89: Kinetic Back-up Trip w/Recovery, Mains Returns Above Parameter** 14-15 Kin. Back-up Trip Recovery Level

![](../_img/p0497-04.png){width=346px}

If mains returns while in kinetic back-up at a speed below Parameter 14-15 Kin. Back-up Trip Recovery Level, the drive ramps down to 0 RPM using the ramp and then trips. If the ramp is slower than the system ramping down on its own, the ramping is done mechanically and UDC is at the normal level (UDC,m x 1.35).

![](../_img/p0497-06.png){width=332px}

**Figure 90: Kinetic Back-up Trip w/Recovery, Slow Ramp, Mains Returns Below Parameter** 14-15 Kin. Back-up Trip Recovery Level

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>A</td><td>Normal operation</td><td>B</td><td>Mains failure</td></tr>
<tr><td>C</td><td>Kinetic back-up</td><td>D</td><td>Mains return</td></tr>
<tr><td>E</td><td>Kinetic back-up, ramping to trip</td><td>F</td><td>Trip</td></tr>
</table>
</div>

If the ramp is quicker than the ramp-down speed of the application, the ramping generates current. This results in a higher UDC, which is limited using the brake chopper/resistor brake.

<span id="page-498"></span>

![](../_img/p0498-01.png){width=703px}

**Figure 91: Kinetic Back-up Trip w/Recovery, Quick Ramp, Mains Returns Below Parameter** 14-15 Kin. Back-up Trip Recovery Level

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>A</td><td>Normal operation</td><td>B</td><td>Mains failure</td></tr>
<tr><td>C</td><td>Kinetic back-up</td><td>D</td><td>Mains return</td></tr>
<tr><td>E</td><td>Kinetic back-up ramping to trip</td><td>F</td><td>Trip</td></tr>
</table>
</div>

![](../_img/p0498-04.png){width=250px}

NOTE: This option is not available with IMC.

NOTE: This option is not available with IMC. The purpose of this function is to avoid mains failure trips ( _Alarm 36_ ), for example, where mains is weak or can be disturbed by other motors being started directly. When the drive detects mains failure, the drive ramps down the motor using kinetic back-up and coasts the drive. The drive remains coasted for the time set in parameter 40-14 Mains Loss Duration - the actual ramp-down time in KB. If mains returns after that time, the drive ramps up again. When parameter 40-14 Mains Loss Duration = 60, the drive immediately restarts the ramp parameter up if the start command is still valid from PLC and mains voltage is back. When 40-14 Mains Loss Duration = <60, the drive waits for the timer in parameter 40-14 Mains Loss Duration to expire before restarting ramp up. This delay prevents an unintentional restart if the drive detects that mains is back at an acceptable level, but not being consistently back.

[10] Quick ramp-down

NOTE: This option is not available with IMC. The purpose of this function is to handle mains drop in low inertia applications, where the drive must continue running to make a ride-through by reducing the speed until the grid returns to full voltage. During the voltage drop, the speed ramps down using parameter 3-81 Quick Stop Ramp Time until voltage returns. After that, normal ramp up is used. The DC link is not regulated

![](../_img/p0498-09.png){width=701px}

<span id="page-499"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td></td><td></td><td>since this is not possible in a low-inertia application without any generative power in the motor/load. The selection is valid for IPM and SPM motors in Flux. To ensure that the function is activated, set parameter 14-11 Mains Failure Voltage Level higher than<br>the expected voltage drop level. The quick ramp down must be set fast enough to endure a significant load drop to allow the control to run at reduced voltage, and it must be slow enough not to reach standstill before voltage returns - if possible. If speed reaches 0, it stays there until voltage returns and ramps up. If an alarm is required at standstill, it can be programmed in the SLC. An optional delay, set in parameter 40-14 Mains Loss Duration, can be activated before ramping up to bypass and ripple on the DC link when power returns.</td></tr>
</table>
</div>

14-11 Mains Fault Voltage Level

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 140 - 800 V</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter defines the threshold voltage at which the function in parameter 14-10 Mains Failure is activated. Select the detection level depending on the supply quality. For a supply of 380 V, set parameter 14-11 Mains Fault Voltage Level to 342 V. This results in a DC detection level of 462 V (parameter 14-11 Mains Fault Voltage Level x 1.35).

NOTE: Converting from VLT 5000 to FC 300: Even though the setting of the mains voltage at mains fault is the same for VLT 5000 and FC 300, the detection level is different. Use the following formula to obtain the same detection level as in VLT 5000: Parameter 14-11 Mains Fault Voltage Level (VLT 5000 level) = value used in VLT 5000 x1.35/sqrt(2).

#### 14-12 Response to Mains Imbalance

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: Make sure that the setting in parameter 0-03 Regional Setting matches the actual grid.

Operation under severe mains imbalance conditions reduces the lifetime of the motor. Conditions are considered severe if the motor is operated continuously near nominal load (for example, a pump or a fan running near full speed). Select the level of operation when mains imbalance conditions occur. Options [5] Fast trip lock to [7] Fast warning are based on a principle which enures detection of a missing mains phase within 2 s and responds according to the selection. See parameter 14-17 Fast Mains Phase Loss and parameter 14-18 Fast Mains Phase Loss Min Power. A minimum load on the drive of 2% nominal power is required for detection of missing mains phase.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Trip Lock</td><td>A trip lock is triggered upon a mains phase imbalance.</td></tr>
<tr><td>[1]</td><td>Warning</td><td>A warning is issued upon a mains phase imbalance.</td></tr>
</table>
</div>

![](../_img/p0499-11.png){width=720px}

<span id="page-500"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[2]</td><td>Disabled</td><td>Mains failure detection is disabled.</td></tr>
<tr><td>[3]</td><td>Derate</td><td>The drive derates upon a mains phase imbalance.</td></tr>
<tr><td>[4]</td><td>Trip</td><td>The drive trips.</td></tr>
<tr><td>[5]</td><td>Fast Trip Lock</td><td>A trip lock occurs when a mains input phase is missing.</td></tr>
<tr><td>[6]</td><td>Fast Trip</td><td>The drive trips when a mains input phase is missing.</td></tr>
<tr><td>[7]</td><td>Fast Warning</td><td>A warning occurs when a mains input phase is missing.</td></tr>
<tr><td>[8]</td><td>Fast derate</td><td></td></tr>
</table>
</div>

#### 14-14 Kin. Back-up Time-up

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>60 s</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 60 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter defines the kinetic backup timeout in flux mode when running on low voltage grids. If the supply voltage does not exceed the value defined in parameter 14-11 Mains Fault Voltage Level +5% within the specified time, the drive automatically runs a controlled ramp-down profile before stop.

#### 14-15 Kin. Back-up Trip Recovery Level

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 60000.000 ReferenceFeedbackUnit</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter specifies the kinetic backup trip recovery level. The unit is defined in parameter 0-02 Motor Speed Unit.

#### 14-16 Kin. Back-up Gain

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 500%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the kinetic backup gain value in %.

#### 14-17 Fast Mains Phase Loss Level

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>100%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 500%</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the level at which the functions Fast Mains Phase Loss Trip or Fast Mains Phase Loss Warning (see parameter 14-12 Response to Mains Imbalance) should be activated.

NOTE: A lower level than the default might cause false alarms as it increases sensitivity.

<span id="page-501"></span>

#### 14-18 Fast Mains Phase Loss Min Power

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>2%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 100%</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the minimum power level (% of nominal power) at which the functions Fast Mains Phase Loss Trip or Fast Mains Phase Loss Warning (see parameter 14-12 Response to Mains Imbalance) should be activated.

NOTE: A minimum power level of 2% is a prerequisite for the Fast Mains Phase Loss function to work.

## 6.15.3 14-2* Trip Reset

Parameters for configuring auto reset handling, special trip handling, and control card self-test or initialization.

#### 14-20 Reset Mode

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Manual reset</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the reset function after tripping. Once reset, the drive can be restarted.

NOTE: The motor may start without warning. If the specified number of automatic resets is reached within 10 minutes, the drive enters [0] Manual reset mode. After the manual reset is performed, the setting of parameter 14-20 Reset Mode returns to the original selection. If the number of automatic resets are not reached within 10 minutes, or when a manual reset is performed, the internal automatic reset counter returns to 0.

- **Option Name Description** [0]* Manual reset Select [0] Manual reset to perform a reset via [Reset] or via the digital inputs.

- [1] Automatic reset x 1 Select [1]-[12] Automatic reset x 1… x20 to perform 1–20 automatic resets after tripping.

- [2] Automatic reset x 2 [3] Automatic reset x 3 [4] Automatic reset x 4 [5] Automatic reset x 5 [6] Automatic reset x 6 [7] Automatic reset x 7 [8] Automatic reset x 8 [9] Automatic reset x 9 [10] Automatic reset x 10 [11] Automatic reset x 15 [12] Automatic reset x 20

![](../_img/p0501-12.png){width=720px}

<span id="page-502"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[13]</td><td>Infinite auto reset</td><td>Select this option for continuous resetting after tripping.</td></tr>
<tr><td>[14]</td><td>Reset at power-up</td><td></td></tr>
</table>
</div>

#### 14-21 Automatic Restart Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 3600 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the time interval from trip to start of the automatic reset function. This parameter is active when parameter 14-20 Reset Mode is set to [1]–[13] Automatic reset.

#### 14-22 Operation Mode

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Normal operation</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Use this parameter to specify normal operation, to perform tests, or to initialize all parameters except parameter 15-03 Power Up's, parameter 15-04 Over Temp's, and parameter 15-05 Over Volt's. This function is active only when the power is cycled to the drive. Select [0] Normal operation for normal operation of the drive with the motor in the selected application. Select [1] Control card test to test the analog and digital inputs and outputs and the +10 V control voltage. The test requires a test connector with internal connections. Use the following procedure for the control card test:

- Select [1] Control card test.

- Disconnect the mains supply and wait for the indicator light in the display to go out.

- Set switches S201 (A53) and S202 (A54) to ON/I.

- Insert the test plug.

- Connect to mains supply.

- Carry out various tests.

- The results are shown on the LCP and the drive moved into an infinite loop.

- Parameter 14-22 Operation Mode is automatically set to normal operation. Carry out a power cycle to start up in normal operation after a control card test.

<span id="page-503"></span>

If the test is OK If the test fails

LCP readout: Control card OK. Disconnect the mains supply and remove the test plug. The green indicator light on the control card lights up.

LCP readout: Control card I/O failure.

Replace the drive or control card. The red indicator light on the control card is turned on. Test plugs (connect the following terminals to each other): 18 - 27 - 32; 19 - 29 - 33; 42 - 53 - 54.

![](../_img/p0503-05.png){width=332px}

**Figure 92: Test Plugs**

Select [2] Initialisation to reset all parameter values to default settings, except for: Parameter 15-03 Power Up's, parameter 15-04 Over Temp's, and parameter 15-05 Over Volt's. The drive resets during the next power-up. Parameter 14-22 Operation Mode also returns to the default setting [0] Normal operation.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Normal operation</td><td></td></tr>
<tr><td>[1]</td><td>Control card test</td><td>Remember to set switches S201 (A53) and S202 (A54) as specified in the parameter description when performing a control card test. Otherwise, the test fails.</td></tr>
<tr><td>[2]</td><td>Initialisation</td><td>Select this option to perform initialization. This option does not clear the service logs.</td></tr>
<tr><td>[3]</td><td>Boot mode</td><td></td></tr>
<tr><td>[4]</td><td>Initialize all parameters</td><td></td></tr>
<tr><td>[5]</td><td>Clear service logs</td><td>NOTE: Save the log information using MCT 10 Set-up Software before clearing the service logs.<br>Select this option and perform a power cycle to clear the log.</td></tr>
<tr><td>[6]</td><td>Clear param. log</td><td></td></tr>
</table>
</div>

![](../_img/p0503-09.png){width=720px}

<span id="page-504"></span>

#### 14-24 Trip Delay at Current Limit

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>60 s</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 60 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the current limit trip delay in s. When the output current reaches the current limit (parameter 4-18 Current Limit), a warning is triggered. When the current limit warning has been continuously present for the period specified in this parameter, the drive trips. To run continuously in current limit without tripping, set the parameter to 60 s. Thermal monitoring of the drive remains active.

#### 14-25 Trip Delay at Torque Limit

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>60 s</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 60 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the torque limit trip delay in s. When the output torque reaches the torque limits (parameter 4-16 Torque Limit Motor Mode and parameter 4-17 Torque Limit Generator Mode), a warning is triggered. When the torque limit warning has been continuously present for the period specified in this parameter, the drive trips. Disable the trip delay by setting the parameter to 60 s. Thermal monitoring of the drive remains active.

#### 14-26 Trip Delay at Inverter Fault

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 35 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

When the drive detects an overvoltage in the set time, a trip is effected after the set time. If the value is 0, protection mode is disabled.

NOTE: Disable protection mode in hoisting applications.

## 6.15.4 14-3* Current Limit Control

NOTE:

The following parameters are only available in FC 302:

- Parameter 14-33 Torque Change Detection

- Parameter 14-36 Field-weakening Function

- Parameter 14-37 Fieldweakening Speed

- Parameter 14-38 Field Weakening Controller Gain

- Parameter 14-39 Torque Change Threshold Limit

The drive features an integral current limit controller, which is activated when the motor current, and thus the torque, exceeds the torque limit set in parameter 4-16 Torque Limit Motor Mode and parameter 4-17 Torque Limit Generator Mode. When the current limit is reached during motor operation or regenerative operation, the drive tries to reduce torque below the preset torque limits as quickly as possible without losing control of the motor. While the current control is active, the drive can only be stopped by setting a digital input to [2] Coast inverseor [3] Coast and reset inv. Any signals on terminals 18–33 are not active until the drive is no longer near the current

<span id="page-505"></span>

limit. By using a digital input set to [2] Coast inverse or [3] Coast and reset inv, the motor dies not use the ramp-down time, since the drive is coasted. If a quick stop is necessary, use the mechanical brake control function along with an external electromechanical brake attached to the application.

14-30 Current Lim Ctrl, Proportional Gain

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 500%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Enter the proportional gain value for the current limit controller. Selection of a high value makes the controller react faster. Too high a setting leads to controller instability.

#### 14-31 Current Lim Ctrl, Integration Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0.002 - 2 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Controls the current limit control integration time. Selection of a low value makes it react faster. Too low a value leads to controller instability.

#### 14-32 Current Lim Ctrl, Filter Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 1 - 100 ms</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-4</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Controls the current limit control low-pass filter. This makes it possible to react to peak values or to average values. When selecting average values, it is sometimes possible to run with higher output current and instead trip on the hardware limit for current. However, the control reacts slower as it does not react on immediate values.

#### 14-33 Torque Change Detection

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Disabled</td><td></td></tr>
<tr><td>[1]</td><td>Enable</td><td>Use this function in VVC+, flux, and in speed mode. The torque load is minimum 15% of nominal torque and the actual speed equals to the reference. Parameter 14-39 Torque Change Threshold Limit is used for threshold limit generation.</td></tr>
</table>
</div>

#### 14-34 Stall Protection Adjustment Factor

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>100%</td><td><strong>Parameter type:</strong></td><td>Range, 50 - 200%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-4</td></tr>
</table>
</div>

![](../_img/p0505-15.png){width=720px}

<span id="page-506"></span>

**Data type:** Uint8 **Change during operation:**

##### True

Set this parameter to avoid overvoltage and overcurrent alarms occurring in the field-weakening area. Decrease the setting to reduce risk of overcurrent and overvoltage trips. Increase the setting if the stall protection is overprotecting and the torque is too low, for example, due to wrong motor data.

NOTE: This parameter is active when parameter 14-35 Stall Protection is set to [1] Enabled and parameter 14-36 Fieldweakening Function is set to _[1] 1/x_ .

#### 14-35 Stall Protection

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[1] Enabled</td><td><strong>Parmaeter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

NOTE: This parameter is active in flux mode only.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Disabled</td><td>Disables stall protection in field weakening flux mode and may cause loss of motor control.</td></tr>
<tr><td>[1]*</td><td>Enabled</td><td>Enables stall protection in field weakening flux mode.</td></tr>
</table>
</div>

#### 14-36 Field-weakening Function

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Auto</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the field-weakening function mode in flux mode.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option Number</strong></th><th><strong>Option Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Auto</td><td>In this mode, the drive calculates the optimal torque output. Measured DC-link voltage determines the phase-to-phase motor voltage. Magnetizing reference is based on the actual voltage and utilizes the information about the model of the motor.</td></tr>
<tr><td>[1]</td><td>1/x</td><td>The drive reduces torque output. The drive sets the magnetizing reference inversely proportional to the speed using a static curve that shows the relationship between DC-link voltage and the speed.</td></tr>
</table>
</div>

#### 14-37 Fieldweakening Speed

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 10 - 60000 RPM</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>67</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<span id="page-507"></span>

Enter the start speed for option [1] [1/x] in parameter 14-36 Fieldweakening Function.

#### 14-38 Field Weakening Controller Gain

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>20%</td><td><strong>Parameter type:</strong></td><td>Range, 10 - 100%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the integral gain for the field weakening controller.

#### 14-39 Torque Change Threshold Limit

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 10 - 100%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>67</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the torque change threshold limit in % of the actual torque. When the actual torque exceeds the torque threshold value, the drive trips within 10 ms.

## 6.15.5 14-4* Energy Optimizing

This parameter group contains parameters for adjusting the energy optimization level in both variable torque (VT) and automatic energy optimization (AEO) mode in parameter 1-03 Torque Characteristics.

#### 14-40 VT Level

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>66%</td><td><strong>Parameter type:</strong></td><td>Range, 40 - 90%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

NOTE: This parameter cannot be adjusted while the motor is running.

NOTE: This parameter is not active when parameter 1-10 Motor Construction is set to [1] PM non-salient SPM.

Enter the level of motor magnetization at low speed. Selection of a low value reduces energy loss in the motor but also reduces load capability.

14-41 AEO Minimum Magnetization

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 30 - 200%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: This parameter is not active when parameter 1-10 Motor Construction is set to [1] PM non-salient SPM.

Enter the minimum allowable magnetization for AEO. Selection of a low value reduces energy loss in the motor but can also reduce resistance to sudden load changes.

<span id="page-508"></span>

#### 14-42 Minimum AEO Frequency

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 255 Hz</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: This parameter is not active when parameter 1-10 Motor Construction is set to [1] PM non-salient SPM.

Enter the minimum frequency at which the automatic energy optimization (AEO) is to be active.

#### 14-43 Motor Cosphi

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0.40 - 0.95</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The Cos(phi) setpoint is automatically set for optimum AEO performance. This parameter should normally not be altered. However, in some situations it may be necessary to enter a new value to fine-tune.

#### 14-44 d-axis Reference Gain

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>100%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 200%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Adjustment parameter for the d-axis current. 100% indicates maximum torque per ampere value based on the motor parameters. Increasing the maximum torque can improve the power factor of the machine, which may increase the current consumption. The adjustment parameter allows to:

- Adjust minimum current consumption, allowing for tolerances in the motor parameters.

- Obtain the optimal balance between current consumption and power factor of the machine at a given point of operation.

#### 14-46 PROFIEnergy Times

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Array [3]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Parameter with an array of 3. _[0] Time to pause_ , _[1] Time min stay_ , _[2] Time regular operate_ .

#### 14-47 PROFIEnergy State

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[255] Ready to operate</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

<span id="page-509"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[1]</td><td>LCP off</td><td></td></tr>
<tr><td>[4]</td><td>Internal fan off</td><td></td></tr>
<tr><td>[7]</td><td>Gatedrive off</td><td></td></tr>
<tr><td>[10]</td><td>Mains off</td><td></td></tr>
<tr><td>[13]</td><td>External fan off</td><td></td></tr>
<tr><td>[255]*</td><td>Ready to operate</td><td></td></tr>
</table>
</div>

#### 14-48 PROFIEnergy Desired State

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[255] Ready to operate</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[1]</td><td>LCP off</td><td></td></tr>
<tr><td>[4]</td><td>Internal fan off</td><td></td></tr>
<tr><td>[7]</td><td>Gatedrive off</td><td></td></tr>
<tr><td>[10]</td><td>Mains off</td><td></td></tr>
<tr><td>[13]</td><td>External fan off</td><td></td></tr>
<tr><td>[255]*</td><td>Ready to operate</td><td></td></tr>
</table>
</div>

#### 14-49 PROFIEnergy Info

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Array [115]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Read-out information about PROFIEnergy.

## 6.15.6 14-5* Environment

#### AMA and motor filters

The following table details the recommended AMA options when motor filters are connected between the drive and the motor. AMA is independent of the selection made in parameter 1-00 Configuration Mode and parameter 1-01 Motor Control Principle.

<span id="page-510"></span>

**Table 49: Motor Filter Types**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="3"><strong>Motor construction</strong></th><th colspan="2"><strong>Filter type</strong></th></tr>
<tr><td><strong>MCC 102 dU/dt filters</strong></td><td><strong>MCC 101 Sine-wave filters and MCC 201 All-mode filters</strong></td></tr>
<tr><td colspan="2"><strong>Valid options in parameter</strong> 1-29 Automatic Motor Adaptation (AMA)</td></tr>
<tr><td rowspan="3">Induction and SPM</td><td>[1] Complete AMA</td><td>[2] Reduced AMA</td></tr>
<tr><td>[2] Reduced AMA</td><td>[4] Enabled reduced AMA II</td></tr>
<tr><td>[4] Enable reduced AMA II</td><td>–</td></tr>
<tr><td rowspan="3">IPM</td><td>[1] Complete AMA</td><td>[2] Reduced AMA</td></tr>
<tr><td>[2] Reduced AMA</td><td>AMA II not available</td></tr>
<tr><td>AMA II not available</td><td>–</td></tr>
</table>
</div>

NOTE:

The following parameter is only available in FC 302:

- Parameter 14-59 Actual Number of Inverter Units

NOTE: Perform a power cycle after changing any of the parameters in this parameter group.

Use these parameters when operating the drive under special environmental conditions.

#### 14-50 RFI Filter

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[1] On</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Turn the RFI filter on or off. The RFI filter ensures that the drive complies with EMC standards. Select [0] Off only when the drive is connected to an isolated mains source (IT mains).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Off</td><td></td></tr>
<tr><td>[1]*</td><td>On</td><td></td></tr>
</table>
</div>

14-51 DC-link Compensation

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Data type:</strong></td><td>Uint8</td></tr>
<tr><td><strong>Change during operation:</strong></td><td>True</td><td></td><td></td></tr>
</table>
</div>

<span id="page-511"></span>

The rectified AC-DC voltage in the DC link of the drive is associated with voltage ripples. These ripples can increase in magnitude with increased load. These ripples are undesirable because they can generate current and torque ripples. A compensation method is used to reduce these voltage ripples in the DC link. In general, DC-link compensation is recommended for most applications, but pay attention when operating in field weakening as it can generate speed oscillations at the motor shaft. In field weakening, turn off DC-link compensation.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Off</td><td>Disables DC-link compensation.</td></tr>
<tr><td>[1]</td><td>On</td><td>Enables DC-link compensation.</td></tr>
<tr><td>[2]</td><td>Advanced</td><td>Improved compensation of DC-link ripple caused by mains frequency and phase imbalance.<br>NOTE: Parameter 0-03 Regional Setting must be set correctly according to the actual mains grid.</td></tr>
</table>
</div>

#### 14-52 Fan Control

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Auto</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the minimum speed of the main fan.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Auto</td><td>Select [0] Auto to run fan only when internal temperature in the drive is in the range from 35 °C (95 °F) to approximately 55 °C (131 °F). The fan runs at low speed below 35 °C (95 °F), and at full speed at approximately 55 °C (131 °F).</td></tr>
<tr><td>[1]</td><td>On 50%</td><td>The fan always runs at 50% speed or above. The fan runs at 50% speed at 35 °C (95 °F), and at full speed at approximately 55 °C (131 °F).</td></tr>
<tr><td>[2]</td><td>On 75%</td><td>The fan always runs at 75% speed or above. The fan runs at 75% speed at 35 °C (95 °F), and at full speed at approximately 55 °C (131 °F).</td></tr>
<tr><td>[3]</td><td>On 100%</td><td>The fan always runs at 100% speed.</td></tr>
<tr><td>[4]</td><td>Auto (Low temp env.)</td><td>This option is the same as [0] Auto, but with special considerations around and below 0 °C (32 °F). In option [0] Auto there is a risk that the fan starts running around 0 °C as the drive detects a sensor fault and thus protects the drive while reporting warning 66, Heat sink Temperature Low. Option [4] Auto (Low temp env.) can be used in very cold environments and prevents the negative effects of this further cooling and avoids warning 66, Heat sink Temperature Low.</td></tr>
</table>
</div>

#### 14-53 Fan Monitor

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
</table>
</div>

![](../_img/p0511-08.png){width=720px}

<span id="page-512"></span>

|**Data type:**<br>Select the drive action|Uint8<br>if a fan fault is detected.|**Change during operation:**|True|
|---|---|---|---|
|**Option**|**Name**|**Description**||
|[0]|Disabled|||
|[1]|Warning|||
|[2]|Trip|||
|14-55 Output Filter||||
|**Default value:**|[0] No filter|**Parameter type:**|Option|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|
|||**CAUTION**||

#### OVERHEATING OF FILTER OR AC DRIVE

Incorrect setting of parameter 14-55 Output Filter can lead to overheating and cause equipment damage and personal injury.

l Always set parameter 14-55 Output Filter to [2] Sine-wave fixed when using a sine-wave filter.

NOTE: This parameter cannot be adjusted while the motor is running.

NOTE: Reset the drive after selecting [2] Sine-wave filter fixed.

Select the type of output filter connected.

**Option Name Description** [0]* No filter Set the parameter when VLT® MCC 102 dU/dt filters or VLT® MCC 105 high-frequency common-mode filters are connected to the drive. [1] Sine-wave filter

**NOTICE** COMPATIBILITY SETTING Set the option to support backward compatibility with the VLT® 5000–8000 Series drives. l Do not use the setting when VLT® MCC 101 Sinewave Filters and VLT® MCC 201 All-mode Filters are connected.

Use the setting for backward compatibility purposes. Set parameter 14-56 Capacitance Output Filter and parameter 14-57 Inductance Output Filter. Setting the parameter does not limit the range of the switching frequency.

<span id="page-513"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[2]|Sine-Wave Filter Fixed|**NOTICE**|
|||SINE-WAVE FILTER FIXED SETTING<br>Ensures that the filter is operated within the safe range of<br>switching frequencies.<br>l Use the setting only for VLT® MCC 101 Sine-wave<br>Filters.|
|||When setting the option for VLT® MCC 101 Sine-wave filters,<br>the parameter sets a minimum allowed limit to the switching<br>frequency and ensures the filter is operated within the safe range<br>of switching frequencies. The option supports all control principle<br>operations of the filter. Set parameter14-56 Capacitance Output<br>Filterand parameter14-57 Inductance Output Filter. Setting the<br>option allows the modulation pattern to be set to stator flux<br>asynchronous vector modulation (SFAVM), which reduces the<br>acoustic switching noise from the filter.|
|[5]|All-mode Filter|**NOTICE**|
|||ALL-MODE FILTERING<br>Enables all-mode filter operating condition and ensures<br>that the filter is operated within the safe range of switching<br>frequencies.<br>l Use this setting only for VLT® MCC 201 All-Mode Filters.|
|||When setting the option for VLT® MCC 201 All-mode Filter, the<br>parameter enables all-mode filter operating conditions, which<br>include settings for a minimum allowed limit to the switching<br>frequency and ensure the filter is operated within the safe range<br>of switching frequencies.<br>The option supports all control principle operations of the filter.<br>Set parameter14-56 Capacitance Output Filterand parameter<br>14-57 Inductance Output Filter.<br>Setting the option allows the modulation pattern to be set to<br>stator flux asynchronous vector modulation (SFAVM), which<br>reduces the acoustic switching noise from the filter.|
|14-56 Capacitance Output Filter|||

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0.1 - 6500 uF</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Set the Cy (capacitance) value of the output filter in uF, when using VLT® MCC 101 Sine-wave filter and VLT® MCC 201 All-mode filter. See the filter product label for the capacitance value. The value is the equivalent star-connected capacitance of the filter. When the filters are installed in parallel, enter the combined capacitance value of the paralleled filter. The value is the equivalent star-connected capacitance (Cy) of the filter multiplied by the number of installed paralleled filters.

<span id="page-514"></span>

**NOTICE**

#### SETTING FOR VLT® MCC 101 SINE-WAVE FILTER AND VLT® MCC 201 ALL-MODE FILTER

Enables accurate flux compensation when option [2] Flux sensorless or option [3] Flux w/motor feedback is selected in parameter 1-01 Motor Control Principle.

l Enter the correct capacitance value of the connected filter.

#### 14-57 Inductance Output Filter

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0.001 - 65 mH</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-6</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Set the inductance of the output filter in mH, when using VLT® MCC 101 Sine-wave Filter and VLT® MCC 201 All-mode Filter. See the product label of the filter for the value of inductance. When filters are installed in parallel, enter the combined inductance value of the installed paralleled filters. The inductance value in the parameter is the inductance value of the filter divided by the number of paralleled filters.

**NOTICE**

#### SETTING FOR VLT® MCC 201 ALL-MODE AND VLT® MCC 101 SINE-WAVE FILTERS

Enables accurate flux control compensation when option [2] Flux Sensorless or option [3] Flux w/Motor Feedback is selected in parameter 1-01 Motor Control Principle.

l Enter the correct inductance value of the connected filter.

#### 14-59 Actual Number of Inverter Units

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 1 - 1</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Set the actual number of power units.

## 6.15.7 14-6* Auto Derate

This parameter group contains parameters for derating the drive if the ambient temperature is high.

#### No trip at inverter overload

In some systems, the drive has not been sized properly to yield the current needed in all points of the operational flow-head characteristic. At these points, the motor needs a current higher than the rated current of the drive. The drive can yield 110% of the rated current continuously for 60 s. If still overloaded, the drive normally trips (causing the motor to stop by coasting) and issues an alarm.

<span id="page-515"></span>

![](../_img/p0515-01.png){width=682px}

**Figure 93: Output Current in Overload Condition**

If the motor is unable to run continuously with the demanded capacity, run it at reduced speed for a while.

Select parameter 14-61 Function at Inverter Overload to automatically reduce motor speed until the output current is below 100% of the rated current (set in parameter 14-62 Inv. Overload Derate Current). Parameter 14-61 Function at Inverter Overload is an alternative to letting the drive trip.

The drive estimates the load on the power section with an inverter load counter, which causes a warning at 98% and a reset of the warning at 90%. At the value 100%, the drive trips and issues an alarm. Status for the counter can be read in parameter 16-35 Inverter Thermal.

If parameter 14-61 Function at Inverter Overload is set to [3] Derate, the motor speed is reduced when the counter exceeds 98%, and stays reduced until the counter has dropped below 90.7%. If parameter 14-62 Inv. Overload Derate Current is set to for example 95%, a steady overload causes the pump speed to fluctuate between values corresponding to 110% and 95% of rated output current for the drive.

#### 14-60 Function at Over Temperature

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Trip</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

If either heat sink or control card temperature exceeds a factory-programmed temperature limit, a warning is activated. If the temperature increases further, select whether the drive should trip (trip lock) or derate the output current.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Trip</td><td>The drive trips (trip lock) and generates an alarm. Cycle power<br>to reset the alarm. The motor restarts when the heat sink temperature has dropped below the alarm limit.</td></tr>
<tr><td>[1]</td><td>Derate</td><td>If the critical temperature is exceeded, the output current is reduced until the allowable temperature has been reached.</td></tr>
</table>
</div>

![](../_img/p0515-11.png){width=720px}

<span id="page-516"></span>

#### 14-61 Function at Inverter Overload

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Trip</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Use if there is a steady overload beyond the thermal limits (110% for 60 s).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Trip</td><td>Select [0] Trip to make the drive trip and issue an alarm.</td></tr>
<tr><td>[1]</td><td>Derate</td><td>Reduces the motor speed to decrease the load on the power section and allowing it to cool down.</td></tr>
</table>
</div>

#### 14-62 Inv. Overload Derate Current

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>95%</td><td><strong>Parameter type:</strong></td><td>Range, 50 - 100%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the current level (in % of rated output current for the drive) when running with reduced motor speed after load on the drive has exceeded the allowable limit (110% for 60 s).

#### 14-68 Power Derating Ratio

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 30 - 250%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Adjust the fast active power derating gain during low voltage ride through. High derating gain values cannot increase the torque beyond the limits set in either parameter 4-16 Torque Limit Motor Mode or parameter 4-17 Torque Limit Generator Mode.

## 6.15.8 14-7* Compatibility

This parameter group contains parameters for compatibility of VLT 3000 and VLT 5000 with FC 300.

#### 14-72 Legacy Alarm Word

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 4294967295</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Readout of the alarm word corresponding to VLT 5000.

#### 14-73 Legacy Warning Word

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 4294967295</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Readout of the warning word corresponding to VLT 5000.

<span id="page-517"></span>

#### 14-74 Leg. Ext. Status Word

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 4294967295</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Readout of the external status word corresponding to VLT 5000.

## 6.15.9 14-8* Options

#### 14-80 Option Supplied by External 24VDC

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[1] Yes</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

NOTE: To activate the parameter change, perform a power cycle.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>No</td><td>Select this option to use the 24 V DC supply of the drive.</td></tr>
<tr><td>[1]*</td><td>Yes</td><td>Select this option if a 24 V DC external supply is used to power the option. Inputs/outputs are galvanically isolated from the drive when operated from an external supply.</td></tr>
</table>
</div>

#### 14-88 Option Data Storage

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Array [24]</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter stores information about options over a power cycle.

#### 14-89 Option Detection

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Protect option config.</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Selects the behavior of the drive when a change in the option configuration is detected.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Protect option config.</td><td>Freezes the current settings and prevents unwanted changes when missing or defective options are detected.</td></tr>
<tr><td>[1]</td><td>Enable option change</td><td>Changes drive settings and is used when modifying the system configuration. This parameter setting returns to [0] Protect option config. after an option change.</td></tr>
</table>
</div>

<span id="page-518"></span>

## 6.15.10 14-9* Fault Settings

#### 14-90 Fault Level

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Array [29]</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This is an array parameter with 26 elements. Each of the bits can be configured to any of the following options. Use this parameter to customize fault levels.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Off</td><td>Use [0] Off with caution as it ignores all warnings and alarms for the selected source.</td></tr>
<tr><td>[1]</td><td>Warning</td><td></td></tr>
<tr><td>[2]</td><td>Trip</td><td>Changing a fault level from default option [3] Trip Lock to [2] Trip leads to the automatic reset of the alarm. For alarms involving overcurrent, the drive has a hardware protection that issues a 3-minute recovery after 2 consecutive overcurrent incidents. This hardware protection cannot be overruled.</td></tr>
<tr><td>[3]</td><td>Trip lock</td><td></td></tr>
<tr><td>[4]</td><td>Trip w. delayed reset</td><td>This option adds a delay between automatic resets, otherwise<br>it is the same as option [2] Trip. The delay prevents a situation where reset is attempted repeatedly for an overcurrent situation. Hardware protection of the drive forces the 3-minute recovery time after 2 consecutive overcurrents (within a short time window).</td></tr>
</table>
</div>

**Table 50: Possible Actions when Selected Alarms Appear**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Failure</strong></th><th><strong>Parameter</strong></th><th><strong>Alarm</strong></th><th><strong>Off</strong></th><th><strong>Warning</strong></th><th><strong>Trip</strong></th><th><strong>Trip lock</strong></th><th><strong>Trip with delayed reset</strong></th></tr>
<tr><td>10 V low</td><td>1490.0</td><td>1</td><td>X<sup>(1)</sup></td><td>D<sup>(2)</sup></td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>24 V low</td><td>1490.1</td><td>47</td><td>X</td><td>–</td><td>–</td><td>D</td><td>–</td></tr>
<tr><td>1.8 V low</td><td>1490.2</td><td>48</td><td>X</td><td>–</td><td>–</td><td>D</td><td>–</td></tr>
<tr><td>Voltage limit</td><td>1490.3</td><td>64</td><td>X</td><td>D</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>Ground fault during ramp-ing</td><td>1490.4</td><td>14</td><td>–</td><td>–</td><td>D</td><td>X</td><td>–</td></tr>
<tr><td>Ground fault<br>2 during con-tinuous opera-tion</td><td>1490.5</td><td>45</td><td>–</td><td>–</td><td>D</td><td>X</td><td>–</td></tr>
<tr><td>Torque limit</td><td>1490.6</td><td>12</td><td>X</td><td>D</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>Overcurrent</td><td>1490.7</td><td>13</td><td>–</td><td>–</td><td>–</td><td>D</td><td>X</td></tr>
<tr><td>Short circuit</td><td>1490.8</td><td>16</td><td>–</td><td>–</td><td>X</td><td>D</td><td>–</td></tr>
</table>
</div>

<span id="page-519"></span>

**Table 50: Possible Actions when Selected Alarms Appear -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Failure</strong></th><th><strong>Parameter</strong></th><th><strong>Alarm</strong></th><th><strong>Off</strong></th><th><strong>Warning</strong></th><th><strong>Trip</strong></th><th><strong>Trip lock</strong></th><th><strong>Trip with delayed reset</strong></th></tr>
<tr><td>Heat sink temp.</td><td>1490.9</td><td>29</td><td>–</td><td>–</td><td>X</td><td>D</td><td>–</td></tr>
<tr><td>Heat sink sen-sor</td><td>1490.10</td><td>39</td><td>–</td><td>–</td><td>X</td><td>D</td><td>–</td></tr>
<tr><td>Control card temp.</td><td>1490.11</td><td>65</td><td>–</td><td>–</td><td>X</td><td>D</td><td>–</td></tr>
<tr><td>Power card temp.</td><td>1490.12</td><td>69</td><td>–</td><td>(3)</td><td>X</td><td>D</td><td>–</td></tr>
<tr><td>Heat sink temperature<sup>(4)(4)</sup></td><td>1490.13</td><td>244</td><td>–</td><td>–</td><td>X</td><td>D</td><td>–</td></tr>
<tr><td>Heat sink sensor<sup>(4)</sup></td><td>1490.14</td><td>245</td><td>–</td><td>–</td><td>X</td><td>D</td><td>–</td></tr>
<tr><td>Power card temperature<sup>(4)</sup></td><td>1490.15</td><td>247</td><td>–</td><td>–</td><td>X</td><td>D</td><td>–</td></tr>
<tr><td>Motor phase U missing</td><td>1490.16</td><td>30</td><td>–</td><td>–</td><td>X</td><td>D</td><td>–</td></tr>
<tr><td>Motor phase V missing</td><td>1490.16</td><td>31</td><td>–</td><td>–</td><td>X</td><td>D</td><td>–</td></tr>
<tr><td>Motor phase W missing</td><td>1490.16</td><td>32</td><td>–</td><td>–</td><td>X</td><td>D</td><td>–</td></tr>
<tr><td>Derag limit fault</td><td>1490.17</td><td>100</td><td>–</td><td>–</td><td>–</td><td>D</td><td>–</td></tr>
<tr><td>Inverter over-load</td><td>1490.18</td><td>9</td><td>–</td><td>–</td><td>–</td><td>D</td><td>–</td></tr>
<tr><td>Current limit<sup>(5)</sup></td><td>1490.19</td><td>59</td><td>X</td><td>D</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>Locked rotor</td><td>1490.20</td><td>99</td><td>–</td><td>–</td><td>D</td><td>X</td><td>–</td></tr>
<tr><td>AIC earth fault</td><td>1490.21</td><td>407</td><td>X</td><td>X</td><td>X</td><td>D</td><td>X</td></tr>
<tr><td>DC-link volt-age out of range</td><td>1490.22</td><td>404</td><td>X</td><td>X</td><td>X</td><td>D</td><td>X</td></tr>
<tr><td>Mains contac-tor fault</td><td>1490.23</td><td>300</td><td>X</td><td>X</td><td>X</td><td>D</td><td>X</td></tr>
<tr><td>Not used</td><td>1490.24</td><td>x</td><td>X</td><td>X</td><td>X</td><td>D</td><td>X</td></tr>
<tr><td>Fan contactor</td><td>1490.25</td><td>431</td><td>–</td><td>–</td><td>X</td><td>D</td><td>–</td></tr>
<tr><td>Inrush fault</td><td>1490.26</td><td>33</td><td>X</td><td>X</td><td>X</td><td>D</td><td>X</td></tr>
<tr><td>Fieldbus fault</td><td>1490.27</td><td>34</td><td>X</td><td>D</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>Protection mode</td><td>1490.28</td><td>217</td><td>X</td><td></td><td></td><td></td><td></td></tr>
</table>
</div>

<span id="page-520"></span>

**Table 50: Possible Actions when Selected Alarms Appear -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Failure</strong></th><th><strong>Parameter</strong></th><th><strong>Alarm</strong></th><th><strong>Off</strong></th><th><strong>Warning</strong></th><th><strong>Trip</strong></th><th><strong>Trip lock</strong></th><th><strong>Trip with delayed reset</strong></th></tr>
<tr><td>Power limit motor</td><td>1490.29</td><td>157</td><td></td><td>X</td><td></td><td></td><td></td></tr>
<tr><td>Power limit generator</td><td>1490.30</td><td>158</td><td></td><td>X</td><td></td><td></td><td></td></tr>
</table>
</div>

_1) X = Possible selection_

_2) D = Default value_

_3) In small and medium power drives, alarm 69, Power card temperature is only a warning._

_4) Only high-power drives._

_5) Warning 59 is configured in 1490.19. The current limit warning can be shown by choice. The alarm cannot be configured._

VLT® Motion Control Tool MCT 10 has the element numbers listed in the column ID. Use this table with MCT 10 to get information about specific fault levels.
