# 6.15 Parameter Group 14- Special Functions

## 6.15.1 14-0* Inverter Switching

#### 14-00 Switching Pattern

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the switching pattern: 60° AVM or SFAVM.

NOTE: The drive may adjust the switching pattern automatically to avoid a trip.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|60 AVM||
|[1]|SFAVM||

#### 14-01 Switching Frequency

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the drive switching frequency. Changing the switching frequency reduces acoustic noise from the motor. Default values depend on power rating.

NOTE: The output frequency value of the drive must not exceed 10% of the switching frequency. When the motor is running, adjust the switching frequency in parameter 14-01 Switching Frequency to minimize motor noise.

NOTE: To avoid a trip, the drive can adjust the switching frequency automatically.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|1.0 kHz||
|[1]|1.5 kHz|Default switching frequency for 355–1200 kW [500–1600 hp],<br>690 V.|
|[2]|2.0 kHz|Default switching frequency for 250–800 kW [350–1075 hp], 400 V,<br>and 37–315 kW [50–450 hp], 690 V.|
|[3]|2.5 kHz||
|[4]|3.0 kHz|Default switching frequency for 18.5–37 kW [25–50 hp], 200 V, and<br>37–200 kW [50–300 hp], 400 V.|
|[5]|3.5 kHz||
|[6]|4.0 kHz|Default switching frequency for 5.5–15 kW [7.5–20 hp], 200 V, and<br>11–30 kW [15-40 hp], 400 V.|

![](../_img/p0491-14.png){width=720px}

<span id="page-492"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[7]|5.0 kHz|Default switching frequency for 0.25–3.7 kW [0.34–5 hp], 200 V,<br>and 0.37–7.5 kW [0.5–10 hp], 400 V.|
|[8]|6.0 kHz||
|[9]|7.0 kHz||
|[10]|8.0 kHz||
|[11]|10.0 kHz||
|[12]|12.0 kHz||
|[13]|14.0 kHz||
|[14]|16.0 kHz||

#### 14-02 Switching Pattern Shift Frequency

|**Default value:**|Size related|**Parameter type:**|Range, 15 - 590 Hz|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|False|

Set the frequency where the switching pattern shifts between SFAVM and 60° AVM. Set a value to keep high-speed motors in SFAVM mode during ramp-up and during low-speed operation. The value to set is motor-dependent. The pattern shift frequency can be set when parameter 14-00 Switching Pattern is set to [0] 60 AVM.

#### 14-03 Overmodulation

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|

NOTE: Overmodulation leads to increased torque ripple as harmonics increase.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Off|Select[0] Offfor no overmodulation of the output voltage to<br>avoid torque ripple on the motor shaft. This feature may be useful<br>for applications such as grinding machines.|
|[1]|On|Select[1] Onto enable the overmodulation function for the<br>output voltage. This is the right option when it is required that<br>the output voltage is higher than 95% of the input voltage<br>(typically when running over-synchronously). The output voltage<br>is increased according to the degree of overmodulation. Control in<br>flux control principle provides an output current of up to 98% of<br>the input current, regardless of parameter14-03 Overmodulation.|

<span id="page-493"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[2]|User defined|Modulation index refers to the relation between motor voltage<br>and DC-link voltage. High overmodulation increases the motor<br>voltage and optimizes the motor torque and efficiency by<br>reducing the motor current. A high modulation index increases<br>the risk of torque ripple on the motor shaft. In applications<br>where the torque ripple occur, it can be beneficial to disable the<br>overmodulation. It is possible to configure the setup in the range<br>defined in parameter40-55 Modulation Index.|
|[3]|Limit output voltage|This option limits the motor voltage to the nominal motor voltage<br>in parameter1-22 Motor Voltage.|
|14-04 Acoustic Noise Reduction|||

|**Default value:**|[0] Off|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|
|**Option**|**Name**|**Description**||
|[0]*|Off|No change of the acoustic motor switching noise.||
|[1]|On|Select to reduce the acoustic noise from the motor.||

#### 14-05 PWM Generation

|**Default value:**|[0] Standard|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Use this parameter in VVC+ and U/f mode only. When running with low ratio between switch frequency and output frequency (especially close to or <10:1), it is possible to improve the resolution of the PWM modulation and optimize the output voltage.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Standard|Use this setting for standard motors.|
|[1]|Double update|Updates the PWM pattern twice per switch period. Select this<br>option to achieve a more optimal sinus-wave and a slight increase<br>of the output voltage.|

#### 14-06 Dead Time Compensation

|**Default value:**|[1] On|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|
|**Option**|**Name**|**Description**||
|[0]|Off|No compensation.||
|[1]*|On|Activates dead-time compensation.||

![](../_img/p0493-09.png){width=720px}

<span id="page-494"></span>

## 6.15.2 14-1* Mains On/Off

The following parameter is only available in FC 302:

- Parameter 14-16 Kin. Back-up Gain

Parameter for configuring the monitoring and handling of a mains failure. If a mains failure appears, the drive tries to continue in a controlled way until the power in the DC link is exhausted.

#### 14-10 Mains Failure

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

When parameter 1-00 Configuration Mode is set to [2] Torque, the following options are inactive:

- [1] Ctrl. ramp-down

- [2] Ctrl. ramp-down, trip

- [5] Kinetic back-up, trip

- [7] Kin. back-up, trip w recovery

NOTE: This parameter cannot be changed while the motor is running.

Parameter 14-10 Mains Failure is typically used where short mains interruptions (voltage dips) are present. At 100% load and a short voltage interruption, the DC voltage on the main capacitors drops quickly. For larger drives, it only takes a few milliseconds before the DC level drops to about 373 V DC, and the IGBTs cut off and lose the control of the motor. When mains is restored, and the IGBTs start again, the output frequency and voltage vector do not correspond to the speed/frequency of the motor, and the result is normally an overvoltage or overcurrent, mostly resulting in a trip lock. Parameter 14-10 Mains Failure can be programmed to avoid this situation. Select the function according to which the drive must act when the threshold in parameter 14-11 Mains Fault Voltage Level is reached.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|No function|The drive does not compensate for a mains interruption. The<br>voltage on the DC link drops quickly and motor control is lost<br>within milliseconds to seconds. This situation results in a trip lock.|
|[1]|Ctrl. ramp-down|Control of the motor remains with the drive, and the drive<br>performs a controlled ramp down from parameter14-11 Mains<br>Fault Voltage Level. If parameter2-10 Brake Functionis[0] Off<br>or[2] AC brake, the ramp follows the overvoltage ramping. If<br>parameter2-10 Brake Functionis[1] Resistor Brake, the ramp<br>follows the setting in parameter3-81 Quick Stop Ramp Time.<br>This selection is useful in pump applications, where the inertia is<br>low and the friction is high. When mains is restored, the output<br>frequency ramps the motor up to the reference speed. If the<br>mains interruption is prolonged, the controlled ramp down may<br>bring the output frequency down to 0 RPM, and when the mains is<br>restored, the application is ramped up from 0 RPM to the previous<br>reference speed via the normal ramp-up. If the energy in the DC|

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

|**Option**|**Name**|**Description**|
|---|---|---|
|||reduce UDCto parameter14-11 Mains Fault Voltage Level<br>x 1.35 by increasing the speed. This cannot be done as the<br>mains cannot be lowered.<br>l<br>If the motor runs mechanically. The same mechanism as in<br>point 2 applies, but the inertia prevents the speed from going<br>above the reference speed. This leads to the motor running<br>mechanically until the speed is above the reference speed<br>and the situation in point 2 occurs. Instead of waiting for that<br>criterion, point 3 is introduced.|
|[5]|Kinetic back-up, trip|The difference between kinetic back-up with and without trip is<br>that the latter always ramps down to 0 RPM and trips, regardless<br>of whether mains returns or not. The function does not detect if<br>mains returns. This is the reason for the relatively high level on the|
|||DC link during ramp-down.|
|||A<br>B<br>C<br>D<br>920.10<br>UDC<br>[V]|
|||790 V<br>e30bc|
|||UDC|
|||SP-11*1.35|
|||n [RPM]<br>t [S]|
|||Ref<br>0<br>t [S]|
|||**Figure 88: Kinetic Back-up Trip**|
|||A<br>Normal operation<br>B<br>Mains failure|
|||C<br>Kinetic back-up<br>D<br>Trip|
|[6]|Alarm||
|[7]|Kin. back-up, trip w recovery|This option is valid in VVC+ only. Kinetic back-up with recovery<br>combines the features of kinetic back-up and kinetic back-up<br>with trip. This feature makes it possible to select between kinetic<br>back-up and kinetic back-up with trip, based on a recovery speed,<br>configurable in Parameter14-15 Kin. Back-up Trip Recovery Level.<br>If mains does not return, the drive ramps down to 0 RPM and trips.<br>If mains returns while in kinetic back-up at a speed above the<br>value in Parameter14-15 Kin. Back-up Trip Recovery Level, normal<br>operation is resumed. This is equal to[4] Kinetic Back-up. The DC<br>level during_[7] Kin. back-up, trip w recovery_is parameter14-11<br>Mains Fault Voltage Levelx 1.35.|

<span id="page-497"></span>

![](../_img/p0497-01.png){width=161px}

![](../_img/p0497-02.png){width=362px}

**Figure 89: Kinetic Back-up Trip w/Recovery, Mains Returns Above Parameter** 14-15 Kin. Back-up Trip Recovery Level

![](../_img/p0497-04.png){width=346px}

If mains returns while in kinetic back-up at a speed below Parameter 14-15 Kin. Back-up Trip Recovery Level, the drive ramps down to 0 RPM using the ramp and then trips. If the ramp is slower than the system ramping down on its own, the ramping is done mechanically and UDC is at the normal level (UDC,m x 1.35).

![](../_img/p0497-06.png){width=332px}

**Figure 90: Kinetic Back-up Trip w/Recovery, Slow Ramp, Mains Returns Below Parameter** 14-15 Kin. Back-up Trip Recovery Level

|A|Normal operation|B|Mains failure|
|---|---|---|---|
|C|Kinetic back-up|D|Mains return|
|E|Kinetic back-up, ramping|F|Trip|
||to trip|||

If the ramp is quicker than the ramp-down speed of the application, the ramping generates current. This results in a higher UDC, which is limited using the brake chopper/resistor brake.

<span id="page-498"></span>

![](../_img/p0498-01.png){width=703px}

**Figure 91: Kinetic Back-up Trip w/Recovery, Quick Ramp, Mains Returns Below Parameter** 14-15 Kin. Back-up Trip Recovery Level

|A|Normal operation|B|Mains failure|
|---|---|---|---|
|C|Kinetic back-up|D|Mains return|
|E|Kinetic back-up ramping to|F|Trip|
||trip|||

![](../_img/p0498-04.png){width=250px}

NOTE: This option is not available with IMC.

NOTE: This option is not available with IMC. The purpose of this function is to avoid mains failure trips ( _Alarm 36_ ), for example, where mains is weak or can be disturbed by other motors being started directly. When the drive detects mains failure, the drive ramps down the motor using kinetic back-up and coasts the drive. The drive remains coasted for the time set in parameter 40-14 Mains Loss Duration - the actual ramp-down time in KB. If mains returns after that time, the drive ramps up again. When parameter 40-14 Mains Loss Duration = 60, the drive immediately restarts the ramp parameter up if the start command is still valid from PLC and mains voltage is back. When 40-14 Mains Loss Duration = <60, the drive waits for the timer in parameter 40-14 Mains Loss Duration to expire before restarting ramp up. This delay prevents an unintentional restart if the drive detects that mains is back at an acceptable level, but not being consistently back.

[10] Quick ramp-down

NOTE: This option is not available with IMC. The purpose of this function is to handle mains drop in low inertia applications, where the drive must continue running to make a ride-through by reducing the speed until the grid returns to full voltage. During the voltage drop, the speed ramps down using parameter 3-81 Quick Stop Ramp Time until voltage returns. After that, normal ramp up is used. The DC link is not regulated

![](../_img/p0498-09.png){width=701px}

<span id="page-499"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|||since this is not possible in a low-inertia application without any<br>generative power in the motor/load. The selection is valid for IPM<br>and SPM motors in Flux. To ensure that the function is activated,<br>set parameter14-11 Mains Failure Voltage Levelhigher than<br>the expected voltage drop level. The quick ramp down must be<br>set fast enough to endure a significant load drop to allow the<br>control to run at reduced voltage, and it must be slow enough<br>not to reach standstill before voltage returns - if possible. If speed<br>reaches 0, it stays there until voltage returns and ramps up. If an<br>alarm is required at standstill, it can be programmed in the SLC. An<br>optional delay, set in parameter40-14 Mains Loss Duration, can be<br>activated before ramping up to bypass and ripple on the DC link<br>when power returns.|

14-11 Mains Fault Voltage Level

|**Default value:**|Size related|**Parameter type:**|Range, 140 - 800 V|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

This parameter defines the threshold voltage at which the function in parameter 14-10 Mains Failure is activated. Select the detection level depending on the supply quality. For a supply of 380 V, set parameter 14-11 Mains Fault Voltage Level to 342 V. This results in a DC detection level of 462 V (parameter 14-11 Mains Fault Voltage Level x 1.35).

NOTE: Converting from VLT 5000 to FC 300: Even though the setting of the mains voltage at mains fault is the same for VLT 5000 and FC 300, the detection level is different. Use the following formula to obtain the same detection level as in VLT 5000: Parameter 14-11 Mains Fault Voltage Level (VLT 5000 level) = value used in VLT 5000 x1.35/sqrt(2).

#### 14-12 Response to Mains Imbalance

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

NOTE: Make sure that the setting in parameter 0-03 Regional Setting matches the actual grid.

Operation under severe mains imbalance conditions reduces the lifetime of the motor. Conditions are considered severe if the motor is operated continuously near nominal load (for example, a pump or a fan running near full speed). Select the level of operation when mains imbalance conditions occur. Options [5] Fast trip lock to [7] Fast warning are based on a principle which enures detection of a missing mains phase within 2 s and responds according to the selection. See parameter 14-17 Fast Mains Phase Loss and parameter 14-18 Fast Mains Phase Loss Min Power. A minimum load on the drive of 2% nominal power is required for detection of missing mains phase.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Trip Lock|A trip lock is triggered upon a mains phase imbalance.|
|[1]|Warning|A warning is issued upon a mains phase imbalance.|

![](../_img/p0499-11.png){width=720px}

<span id="page-500"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[2]|Disabled|Mains failure detection is disabled.|
|[3]|Derate|The drive derates upon a mains phase imbalance.|
|[4]|Trip|The drive trips.|
|[5]|Fast Trip Lock|A trip lock occurs when a mains input phase is missing.|
|[6]|Fast Trip|The drive trips when a mains input phase is missing.|
|[7]|Fast Warning|A warning occurs when a mains input phase is missing.|
|[8]|Fast derate||

#### 14-14 Kin. Back-up Time-up

|**Default value:**|60 s|**Parameter type:**|Range, 0 - 60 s|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint8|**Change during operation:**|True|

This parameter defines the kinetic backup timeout in flux mode when running on low voltage grids. If the supply voltage does not exceed the value defined in parameter 14-11 Mains Fault Voltage Level +5% within the specified time, the drive automatically runs a controlled ramp-down profile before stop.

#### 14-15 Kin. Back-up Trip Recovery Level

|**Default value:**|Size related|**Parameter type:**|Range, 0 - 60000.000|
|---|---|---|---|
||||ReferenceFeedbackUnit|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Uint32|**Change during operation:**|True|

This parameter specifies the kinetic backup trip recovery level. The unit is defined in parameter 0-02 Motor Speed Unit.

#### 14-16 Kin. Back-up Gain

|**Default value:**|Size related|**Parameter type:**|Range, 0 - 500%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

Enter the kinetic backup gain value in %.

#### 14-17 Fast Mains Phase Loss Level

|**Default value:**|100%|**Parameter type:**|Range, 0 - 500%|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

Set the level at which the functions Fast Mains Phase Loss Trip or Fast Mains Phase Loss Warning (see parameter 14-12 Response to Mains Imbalance) should be activated.

NOTE: A lower level than the default might cause false alarms as it increases sensitivity.

<span id="page-501"></span>

#### 14-18 Fast Mains Phase Loss Min Power

|**Default value:**|2%|**Parameter type:**|Range, 0 - 100%|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

Set the minimum power level (% of nominal power) at which the functions Fast Mains Phase Loss Trip or Fast Mains Phase Loss Warning (see parameter 14-12 Response to Mains Imbalance) should be activated.

NOTE: A minimum power level of 2% is a prerequisite for the Fast Mains Phase Loss function to work.

## 6.15.3 14-2* Trip Reset

Parameters for configuring auto reset handling, special trip handling, and control card self-test or initialization.

#### 14-20 Reset Mode

|**Default value:**|[0] Manual reset|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the reset function after tripping. Once reset, the drive can be restarted.

NOTE: The motor may start without warning. If the specified number of automatic resets is reached within 10 minutes, the drive enters [0] Manual reset mode. After the manual reset is performed, the setting of parameter 14-20 Reset Mode returns to the original selection. If the number of automatic resets are not reached within 10 minutes, or when a manual reset is performed, the internal automatic reset counter returns to 0.

- **Option Name Description** [0]* Manual reset Select [0] Manual reset to perform a reset via [Reset] or via the digital inputs.

- [1] Automatic reset x 1 Select [1]-[12] Automatic reset x 1… x20 to perform 1–20 automatic resets after tripping.

- [2] Automatic reset x 2 [3] Automatic reset x 3 [4] Automatic reset x 4 [5] Automatic reset x 5 [6] Automatic reset x 6 [7] Automatic reset x 7 [8] Automatic reset x 8 [9] Automatic reset x 9 [10] Automatic reset x 10 [11] Automatic reset x 15 [12] Automatic reset x 20

![](../_img/p0501-12.png){width=720px}

<span id="page-502"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[13]|Infinite auto reset|Select this option for continuous resetting after tripping.|
|[14]|Reset at power-up||

#### 14-21 Automatic Restart Time

|**Default value:**|Size related|**Parameter type:**|Range, 0 - 3600 s|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

Enter the time interval from trip to start of the automatic reset function. This parameter is active when parameter 14-20 Reset Mode is set to [1]–[13] Automatic reset.

#### 14-22 Operation Mode

|**Default value:**|[0] Normal operation|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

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

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Normal operation||
|[1]|Control card test|Remember to set switches S201 (A53) and S202 (A54) as specified<br>in the parameter description when performing a control card test.<br>Otherwise, the test fails.|
|[2]|Initialisation|Select this option to perform initialization. This option does not<br>clear the service logs.|
|[3]|Boot mode||
|[4]|Initialize all parameters||
|[5]|Clear service logs|NOTE:Save the log information using MCT 10 Set-up Software<br>before clearing the service logs.|
|||Select this option and perform a power cycle to clear the log.|
|[6]|Clear param. log||

![](../_img/p0503-09.png){width=720px}

<span id="page-504"></span>

#### 14-24 Trip Delay at Current Limit

|**Default value:**|60 s|**Parameter type:**|Range, 0 - 60 s|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint8|**Change during operation:**|True|

Enter the current limit trip delay in s. When the output current reaches the current limit (parameter 4-18 Current Limit), a warning is triggered. When the current limit warning has been continuously present for the period specified in this parameter, the drive trips. To run continuously in current limit without tripping, set the parameter to 60 s. Thermal monitoring of the drive remains active.

#### 14-25 Trip Delay at Torque Limit

|**Default value:**|60 s|**Parameter type:**|Range, 0 - 60 s|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint8|**Change during operation:**|True|

Enter the torque limit trip delay in s. When the output torque reaches the torque limits (parameter 4-16 Torque Limit Motor Mode and parameter 4-17 Torque Limit Generator Mode), a warning is triggered. When the torque limit warning has been continuously present for the period specified in this parameter, the drive trips. Disable the trip delay by setting the parameter to 60 s. Thermal monitoring of the drive remains active.

#### 14-26 Trip Delay at Inverter Fault

|**Default value:**|Size related|**Parameter type:**|Range, 0 - 35 s|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint8|**Change during operation:**|True|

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

|**Default value:**|Size related|**Parameter type:**|Range, 0 - 500%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|False|

Enter the proportional gain value for the current limit controller. Selection of a high value makes the controller react faster. Too high a setting leads to controller instability.

#### 14-31 Current Lim Ctrl, Integration Time

|**Default value:**|Size related|**Parameter type:**|Range, 0.002 - 2 s|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Uint16|**Change during operation:**|False|

Controls the current limit control integration time. Selection of a low value makes it react faster. Too low a value leads to controller instability.

#### 14-32 Current Lim Ctrl, Filter Time

|**Default value:**|Size related|**Parameter type:**|Range,|1 - 100 ms|
|---|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-4||
|**Data type:**|Uint16|**Change during operation:**|True||

Controls the current limit control low-pass filter. This makes it possible to react to peak values or to average values. When selecting average values, it is sometimes possible to run with higher output current and instead trip on the hardware limit for current. However, the control reacts slower as it does not react on immediate values.

#### 14-33 Torque Change Detection

|**Default value:**|–|**Parameter type:**<br>Option|
|---|---|---|
|**Setup:**|All setups|**Conversion index:**<br>–|
|**Data type:**|Uint8|**Change during operation:**<br>True|
|**Option**|**Name**|**Description**|
|[0]|Disabled||
|[1]|Enable|Use this function in VVC+, flux, and in speed mode. The torque<br>load is minimum 15% of nominal torque and the actual speed<br>equals to the reference. Parameter14-39 Torque Change<br>Threshold Limitis used for threshold limit generation.|

#### 14-34 Stall Protection Adjustment Factor

|**Default value:**|100%|**Parameter type:**|Range, 50 - 200%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-4|

![](../_img/p0505-15.png){width=720px}

<span id="page-506"></span>

**Data type:** Uint8 **Change during operation:**

##### True

Set this parameter to avoid overvoltage and overcurrent alarms occurring in the field-weakening area. Decrease the setting to reduce risk of overcurrent and overvoltage trips. Increase the setting if the stall protection is overprotecting and the torque is too low, for example, due to wrong motor data.

NOTE: This parameter is active when parameter 14-35 Stall Protection is set to [1] Enabled and parameter 14-36 Fieldweakening Function is set to _[1] 1/x_ .

#### 14-35 Stall Protection

|**Default value:**|[1] Enabled|**Parmaeter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|

NOTE: This parameter is active in flux mode only.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Disabled|Disables stall protection in field weakening flux mode and may|
|||cause loss of motor control.|
|[1]*|Enabled|Enables stall protection in field weakening flux mode.|

#### 14-36 Field-weakening Function

|**Default value:**|[0] Auto|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the field-weakening function mode in flux mode.

|**Option Number**|**Option Name**|**Description**|
|---|---|---|
|[0]*|Auto|In this mode, the drive calculates the optimal torque output.<br>Measured DC-link voltage determines the phase-to-phase motor<br>voltage. Magnetizing reference is based on the actual voltage and<br>utilizes the information about the model of the motor.|
|[1]|1/x|The drive reduces torque output. The drive sets the magnetizing<br>reference inversely proportional to the speed using a static curve<br>that shows the relationship between DC-link voltage and the<br>speed.|

#### 14-37 Fieldweakening Speed

|**Default value:**|Size related|**Parameter type:**|Range, 10 - 60000 RPM|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|67|
|**Data type:**|Uint16|**Change during operation:**|True|

<span id="page-507"></span>

Enter the start speed for option [1] [1/x] in parameter 14-36 Fieldweakening Function.

#### 14-38 Field Weakening Controller Gain

|**Default value:**|20%|**Parameter type:**|Range, 10 - 100%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

Set the integral gain for the field weakening controller.

#### 14-39 Torque Change Threshold Limit

|**Default value:**|Size related|**Parameter type:**|Range, 10 - 100%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|67|
|**Data type:**|Uint16|**Change during operation:**|True|

Set the torque change threshold limit in % of the actual torque. When the actual torque exceeds the torque threshold value, the drive trips within 10 ms.

## 6.15.5 14-4* Energy Optimizing

This parameter group contains parameters for adjusting the energy optimization level in both variable torque (VT) and automatic energy optimization (AEO) mode in parameter 1-03 Torque Characteristics.

#### 14-40 VT Level

|**Default value:**|66%|**Parameter type:**|Range, 40 - 90%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint8|**Change during operation:**|False|

NOTE: This parameter cannot be adjusted while the motor is running.

NOTE: This parameter is not active when parameter 1-10 Motor Construction is set to [1] PM non-salient SPM.

Enter the level of motor magnetization at low speed. Selection of a low value reduces energy loss in the motor but also reduces load capability.

14-41 AEO Minimum Magnetization

|**Default value:**|Size related|**Parameter type:**|Range, 30 - 200%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint8|**Change during operation:**|True|

NOTE: This parameter is not active when parameter 1-10 Motor Construction is set to [1] PM non-salient SPM.

Enter the minimum allowable magnetization for AEO. Selection of a low value reduces energy loss in the motor but can also reduce resistance to sudden load changes.

<span id="page-508"></span>

#### 14-42 Minimum AEO Frequency

|**Default value:**|Size related|**Parameter type:**|Range, 0 - 255 Hz|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint8|**Change during operation:**|True|

NOTE: This parameter is not active when parameter 1-10 Motor Construction is set to [1] PM non-salient SPM.

Enter the minimum frequency at which the automatic energy optimization (AEO) is to be active.

#### 14-43 Motor Cosphi

|**Default value:**|Size related|**Parameter type:**|Range, 0.40 - 0.95|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|True|

The Cos(phi) setpoint is automatically set for optimum AEO performance. This parameter should normally not be altered. However, in some situations it may be necessary to enter a new value to fine-tune.

#### 14-44 d-axis Reference Gain

|**Default value:**|100%|**Parameter type:**|Range, 0 - 200%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint8|**Change during operation:**|True|

Adjustment parameter for the d-axis current. 100% indicates maximum torque per ampere value based on the motor parameters. Increasing the maximum torque can improve the power factor of the machine, which may increase the current consumption. The adjustment parameter allows to:

- Adjust minimum current consumption, allowing for tolerances in the motor parameters.

- Obtain the optimal balance between current consumption and power factor of the machine at a given point of operation.

#### 14-46 PROFIEnergy Times

|**Default value:**|Size related|**Parameter type:**|Array [3]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

Parameter with an array of 3. _[0] Time to pause_ , _[1] Time min stay_ , _[2] Time regular operate_ .

#### 14-47 PROFIEnergy State

|**Default value:**|[255] Ready to operate|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|

<span id="page-509"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[1]|LCP off||
|[4]|Internal fan off||
|[7]|Gatedrive off||
|[10]|Mains off||
|[13]|External fan off||
|[255]*|Ready to operate||

#### 14-48 PROFIEnergy Desired State

|**Default value:**|[255] Ready to operate|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|
|**Option**|**Name**|**Description**||
|[1]|LCP off|||
|[4]|Internal fan off|||
|[7]|Gatedrive off|||
|[10]|Mains off|||
|[13]|External fan off|||
|[255]*|Ready to operate|||

#### 14-49 PROFIEnergy Info

|**Default value:**|0|**Parameter type:**|Array [115]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

Read-out information about PROFIEnergy.

## 6.15.6 14-5* Environment

#### AMA and motor filters

The following table details the recommended AMA options when motor filters are connected between the drive and the motor. AMA is independent of the selection made in parameter 1-00 Configuration Mode and parameter 1-01 Motor Control Principle.

<span id="page-510"></span>

**Table 49: Motor Filter Types**

|**Motor construction**|**Filter type**||
|---|---|---|
||**MCC 102 dU/dt filters**<br>**Valid options in parameter**1-29 Aut|**MCC 101 Sine-wave filters and MCC 201**<br>**All-mode filters**<br>omatic Motor Adaptation (AMA)|
|Induction and SPM|[1] Complete AMA|[2] Reduced AMA|
||[2] Reduced AMA|[4] Enabled reduced AMA II|
||[4] Enable reduced AMA II|–|
|IPM|[1] Complete AMA|[2] Reduced AMA|
||[2] Reduced AMA|AMA II not available|
||AMA II not available|–|

NOTE:

The following parameter is only available in FC 302:

- Parameter 14-59 Actual Number of Inverter Units

NOTE: Perform a power cycle after changing any of the parameters in this parameter group.

Use these parameters when operating the drive under special environmental conditions.

#### 14-50 RFI Filter

|**Default value:**|[1] On|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|

Turn the RFI filter on or off. The RFI filter ensures that the drive complies with EMC standards. Select [0] Off only when the drive is connected to an isolated mains source (IT mains).

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Off||
|[1]*|On||

14-51 DC-link Compensation

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Data type:**|Uint8|
|**Change during**|True|||
|**operation:**||||

<span id="page-511"></span>

The rectified AC-DC voltage in the DC link of the drive is associated with voltage ripples. These ripples can increase in magnitude with increased load. These ripples are undesirable because they can generate current and torque ripples. A compensation method is used to reduce these voltage ripples in the DC link. In general, DC-link compensation is recommended for most applications, but pay attention when operating in field weakening as it can generate speed oscillations at the motor shaft. In field weakening, turn off DC-link compensation.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Off|Disables DC-link compensation.|
|[1]|On|Enables DC-link compensation.|
|[2]|Advanced|Improved compensation of DC-link ripple caused by mains<br>frequency and phase imbalance.|
|||NOTE:Parameter0-03 Regional Settingmust be set correctly<br>according to the actual mains grid.|

#### 14-52 Fan Control

|**Default value:**|[0] Auto|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the minimum speed of the main fan.

|**Option**|**Name**|**Description**||
|---|---|---|---|
|[0]*|Auto|Select [0] Auto to run fan only when internal temperature in the<br>drive is in the range from 35 °C (95 °F) to approximately 55 °C (131<br>°F). The fan runs at low speed below 35 °C (95 °F), and at full speed<br>at approximately 55 °C (131 °F).||
|[1]|On 50%|The fan always runs at 50% speed or above. The fan runs at 50%<br>speed at 35 °C (95 °F), and at full speed at approximately 55 °C<br>(131 °F).||
|[2]|On 75%|The fan always runs at 75% speed or above. The fan runs at 75%<br>speed at 35 °C (95 °F), and at full speed at approximately 55 °C<br>(131 °F).||
|[3]|On 100%|The fan always runs at 100% speed.||
|[4]|Auto (Low temp env.)|This option is the same as [0] Auto , but with special considerations<br>around and below 0 °C (32 °F). In option [0] Auto there is a risk that<br>the fan starts running around 0 °C as the drive detects a sensor<br>fault and thus protects the drive while reporting warning 66, Heat<br>sink Temperature Low . Option [4] Auto (Low temp env.) can be used<br>in very cold environments and prevents the negative effects of<br>this further cooling and avoids warning 66, Heat sink Temperature<br>Low .||

#### 14-53 Fan Monitor

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|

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

|**Default value:**|Size related|**Parameter type:**|Range, 0.1 - 6500 uF|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint16|**Change during operation:**|False|

Set the Cy (capacitance) value of the output filter in uF, when using VLT® MCC 101 Sine-wave filter and VLT® MCC 201 All-mode filter. See the filter product label for the capacitance value. The value is the equivalent star-connected capacitance of the filter. When the filters are installed in parallel, enter the combined capacitance value of the paralleled filter. The value is the equivalent star-connected capacitance (Cy) of the filter multiplied by the number of installed paralleled filters.

<span id="page-514"></span>

**NOTICE**

#### SETTING FOR VLT® MCC 101 SINE-WAVE FILTER AND VLT® MCC 201 ALL-MODE FILTER

Enables accurate flux compensation when option [2] Flux sensorless or option [3] Flux w/motor feedback is selected in parameter 1-01 Motor Control Principle.

l Enter the correct capacitance value of the connected filter.

#### 14-57 Inductance Output Filter

|**Default value:**|Size related|**Parameter type:**|Range, 0.001 - 65 mH|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-6|
|**Data type:**|Uint16|**Change during operation:**|False|

Set the inductance of the output filter in mH, when using VLT® MCC 101 Sine-wave Filter and VLT® MCC 201 All-mode Filter. See the product label of the filter for the value of inductance. When filters are installed in parallel, enter the combined inductance value of the installed paralleled filters. The inductance value in the parameter is the inductance value of the filter divided by the number of paralleled filters.

**NOTICE**

#### SETTING FOR VLT® MCC 201 ALL-MODE AND VLT® MCC 101 SINE-WAVE FILTERS

Enables accurate flux control compensation when option [2] Flux Sensorless or option [3] Flux w/Motor Feedback is selected in parameter 1-01 Motor Control Principle.

l Enter the correct inductance value of the connected filter.

#### 14-59 Actual Number of Inverter Units

|**Default value:**|Size related|**Parameter type:**|Range, 1 - 1|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|Uint8|**Change during operation:**|False|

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

|**Default value:**|[0] Trip|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

If either heat sink or control card temperature exceeds a factory-programmed temperature limit, a warning is activated. If the temperature increases further, select whether the drive should trip (trip lock) or derate the output current.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Trip|The drive trips (trip lock) and generates an alarm. Cycle power<br>to reset the alarm. The motor restarts when the heat sink<br>temperature has dropped below the alarm limit.|
|[1]|Derate|If the critical temperature is exceeded, the output current is<br>reduced until the allowable temperature has been reached.|

![](../_img/p0515-11.png){width=720px}

<span id="page-516"></span>

#### 14-61 Function at Inverter Overload

|**Default value:**|[0] Trip|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Use if there is a steady overload beyond the thermal limits (110% for 60 s).

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Trip|Select[0] Tripto make the drive trip and issue an alarm.|
|[1]|Derate|Reduces the motor speed to decrease the load on the power<br>section and allowing it to cool down.|

#### 14-62 Inv. Overload Derate Current

|**Default value:**|95%|**Parameter type:**|Range, 50 - 100%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

Enter the current level (in % of rated output current for the drive) when running with reduced motor speed after load on the drive has exceeded the allowable limit (110% for 60 s).

#### 14-68 Power Derating Ratio

|**Default value:**|Size related|**Parameter type:**|Range, 30 - 250%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

Adjust the fast active power derating gain during low voltage ride through. High derating gain values cannot increase the torque beyond the limits set in either parameter 4-16 Torque Limit Motor Mode or parameter 4-17 Torque Limit Generator Mode.

## 6.15.8 14-7* Compatibility

This parameter group contains parameters for compatibility of VLT 3000 and VLT 5000 with FC 300.

#### 14-72 Legacy Alarm Word

|**Default value:**|0|**Parameter type:**|Range, 0 - 4294967295|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|False|

Readout of the alarm word corresponding to VLT 5000.

#### 14-73 Legacy Warning Word

|**Default value:**|0|**Parameter type:**|Range, 0 - 4294967295|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|False|

Readout of the warning word corresponding to VLT 5000.

<span id="page-517"></span>

#### 14-74 Leg. Ext. Status Word

|**Default value:**|0|**Parameter type:**|Range, 0 - 4294967295|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|False|

Readout of the external status word corresponding to VLT 5000.

## 6.15.9 14-8* Options

#### 14-80 Option Supplied by External 24VDC

|**Default value:**|[1] Yes|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|

NOTE: To activate the parameter change, perform a power cycle.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|No|Select this option to use the 24 V DC supply of the drive.|
|[1]*|Yes|Select this option if a 24 V DC external supply is used to power<br>the option. Inputs/outputs are galvanically isolated from the drive<br>when operated from an external supply.|

#### 14-88 Option Data Storage

|**Default value:**|0|**Parameter type:**|Array [24]|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

This parameter stores information about options over a power cycle.

#### 14-89 Option Detection

|**Default value:**|[0] Protect option config.|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Selects the behavior of the drive when a change in the option configuration is detected.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Protect option config.|Freezes the current settings and prevents unwanted changes<br>when missing or defective options are detected.|
|[1]|Enable option change|Changes drive settings and is used when modifying the system<br>configuration. This parameter setting returns to[0] Protect option<br>config.after an option change.|

<span id="page-518"></span>

## 6.15.10 14-9* Fault Settings

#### 14-90 Fault Level

|**Default value:**|–|**Parameter type:**|Array [29]|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

This is an array parameter with 26 elements. Each of the bits can be configured to any of the following options. Use this parameter to customize fault levels.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Off|Use[0] Offwith caution as it ignores all warnings and alarms for<br>the selected source.|
|[1]|Warning||
|[2]|Trip|Changing a fault level from default option[3] Trip Lockto[2] Trip<br>leads to the automatic reset of the alarm. For alarms involving<br>overcurrent, the drive has a hardware protection that issues a 3-<br>minute recovery after 2 consecutive overcurrent incidents. This<br>hardware protection cannot be overruled.|
|[3]|Trip lock||
|[4]|Trip w. delayed reset|This option adds a delay between automatic resets, otherwise<br>it is the same as option[2] Trip. The delay prevents a situation<br>where reset is attempted repeatedly for an overcurrent situation.<br>Hardware protection of the drive forces the 3-minute recovery<br>time after 2 consecutive overcurrents (within a short time<br>window).|

**Table 50: Possible Actions when Selected Alarms Appear**

|**Failure**|**Parameter**|**Alarm**|**Off**|**Warning**|**Trip**|**Trip lock**|**Trip with**<br>**delayed reset**|
|---|---|---|---|---|---|---|---|
|10 V low|1490.0|1|X<sup>(1)</sup>|D<sup>(2)</sup>|–|–|–|
|24 V low|1490.1|47|X|–|–|D|–|
|1.8 V low|1490.2|48|X|–|–|D|–|
|Voltage limit|1490.3|64|X|D|–|–|–|
|Ground fault<br>during ramp-<br>ing|1490.4|14|–|–|D|X|–|
|Ground fault<br>2 during con-<br>tinuous opera-<br>tion|1490.5|45|–|–|D|X|–|
|Torque limit|1490.6|12|X|D|–|–|–|
|Overcurrent|1490.7|13|–|–|–|D|X|
|Short circuit|1490.8|16|–|–|X|D|–|

<span id="page-519"></span>

**Table 50: Possible Actions when Selected Alarms Appear -** (continued)

|**Failure**|**Parameter**|**Alarm**|**Off**|**Warning**|**Trip**|**Trip lock**|**Trip with**<br>**delayed reset**|
|---|---|---|---|---|---|---|---|
|Heat sink<br>temp.|1490.9|29|–|–|X|D|–|
|Heat sink sen-<br>sor|1490.10|39|–|–|X|D|–|
|Control card<br>temp.|1490.11|65|–|–|X|D|–|
|Power card<br>temp.|1490.12|69|–|(3)|X|D|–|
|Heat sink<br>temperature<sup>(4)(4)</sup>|1490.13|244|–|–|X|D|–|
|Heat sink<br>sensor<sup>(4)</sup>|1490.14|245|–|–|X|D|–|
|Power card<br>temperature<sup>(4)</sup>|1490.15|247|–|–|X|D|–|
|Motor phase U<br>missing|1490.16|30|–|–|X|D|–|
|Motor phase V<br>missing|1490.16|31|–|–|X|D|–|
|Motor phase<br>W missing|1490.16|32|–|–|X|D|–|
|Derag limit<br>fault|1490.17|100|–|–|–|D|–|
|Inverter over-<br>load|1490.18|9|–|–|–|D|–|
|Current limit<sup>(5)</sup>|1490.19|59|X|D|–|–|–|
|Locked rotor|1490.20|99|–|–|D|X|–|
|AIC earth fault|1490.21|407|X|X|X|D|X|
|DC-link volt-<br>age out of<br>range|1490.22|404|X|X|X|D|X|
|Mains contac-<br>tor fault|1490.23|300|X|X|X|D|X|
|Not used|1490.24|x|X|X|X|D|X|
|Fan contactor|1490.25|431|–|–|X|D|–|
|Inrush fault|1490.26|33|X|X|X|D|X|
|Fieldbus fault|1490.27|34|X|D|–|–|–|
|Protection<br>mode|1490.28|217|X|||||

<span id="page-520"></span>

**Table 50: Possible Actions when Selected Alarms Appear -** (continued)

|**Failure**|**Parameter**|**Alarm**|**Off**|**Warning**|**Trip**|**Trip lock**|**Trip with**<br>**delayed reset**|
|---|---|---|---|---|---|---|---|
|Power limit|1490.29|157||X||||
|motor||||||||
|Power limit|1490.30|158||X||||
|generator||||||||

_1) X = Possible selection_

_2) D = Default value_

_3) In small and medium power drives, alarm 69, Power card temperature is only a warning._

_4) Only high-power drives._

_5) Warning 59 is configured in 1490.19. The current limit warning can be shown by choice. The alarm cannot be configured._

VLT® Motion Control Tool MCT 10 has the element numbers listed in the column ID. Use this table with MCT 10 to get information about specific fault levels.
