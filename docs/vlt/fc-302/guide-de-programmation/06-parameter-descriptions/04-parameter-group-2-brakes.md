# 6.4 Parameter Group 2- Brakes

## 6.4.1 2-0* DC Brakes

Parameter group for configuring the DC brake and DC hold functions.

#### 2-00 DC Hold Current

|**Default value:**|Size related|**Parameter type:**|Range, 0 - 160%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint8|**Change during operation:**|True|

NOTE: The maximum value depends on the rated motor current. Avoid 100% current for too long. It may damage the motor. In VVC+ control core, low values (<20%) of DC hold may result in wrong currents with larger motor sizes (>90 kW) and should be avoided. In cases when low DC hold currents with larger motors are required, select Flux control core to ensure the right currents.

Enter a value for the holding current as a percentage of the rated motor current IM,N set in parameter 1-24 Motor Current. 100% DC hold current corresponds to IM,N. This parameter holds the motor function (holding torque) or preheats the motor. This parameter is active if DC hold is selected in parameter 1-72 Start Function [0] or parameter 1-80 Function at Stop [1].

#### 2-01 DC Brake Current

|**Default value:**|50%|**Parameter type:**|Range, 0 - 1000%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

- NOTE: The maximum value depends on the rated motor current. Avoid 100% current for too long. It may damage the motor.

Enter a value for current as a percentage of the rated motor current IM,N, see parameter 1-24 Motor Current. 100% DC brake current corresponds to IM,N. DC brake current is applied on a stop command, when the speed is lower than the limit set in parameter 2-03 DC Brake Cut In Speed [RPM]; when the DC brake inverse function is active, or via the serial communication port. The braking current is active during the time period set in parameter 2-02 DC Braking Time.

#### 2-02 DC Braking Time

|**Default value:**<br>10 s<br>**Parameter type:**|Range, 0 - 60 s|
|---|---|

<span id="page-129"></span>

|**Setup:**|All setups|**Conversion index:**|-1|
|---|---|---|---|
|**Data type:**|Uint16|**Change during operation:**|True|

Set the duration of the DC brake current set in parameter 2-01 DC Brake Current, once activated.

#### 2-03 DC Brake Cut In Speed [RPM]

|**Default value:**|Size related|**Parameter type:**|Range, 0 - par. 4-13 RPM|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|67|
|**Data type:**|Uint16|**Change during operation:**|True|

Set the DC brake cut-in speed for activation of the DC brake current set in parameter 2-01 DC Brake Current, upon a stop command.

#### 2-04 DC Brake Cut In Speed [Hz]

|**Default value:**|Size related|**Parameter type:**|Range, 0 - par. 4-14 RPM|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Uint16|**Change during operation:**|True|

NOTE: Parameter 2-04 DC Brake Cut In Speed [Hz] is not effective when parameter 1-10 Motor Construction = [1] PM, nonsalient SPM.

Set the DC brake cut-in speed for activation of the DC brake current set in parameter 2-01 DC Brake Current, upon a stop command.

#### 2-05 Maximum Reference

|**Default value:**|Par. 3-03 ReferenceFeedbackUnit|**Parameter type:**|Range, par. 3-02 - 999999.999|
|---|---|---|---|
||||ReferenceFeedbackUnit|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Int32|**Change during operation:**|True|

This is an access parameter to parameter 3-03 Maximum Reference for legacy products. The maximum reference is the highest value obtainable by summing all references. The maximum reference unit matches the option selected in parameter 1-00 Configuration Mode and the unit in parameter 3-01 Reference/Feedback Unit.

#### 2-06 Parking Current

|**Default value:**|50%|**Parameter type:**|Range, 0 - 1000%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

Set current as percentage of rated motor current, parameter 1-24 Motor Current. Is used when enabled in parameter 1-70 Start Mode.

#### 2-07 Parking Time

|**Default value:**|3 s|**Parameter type:**|Range, 0.1 - 60 s|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Uint16|**Change during operation:**|True|

![](../_img/p0129-18.png){width=720px}

<span id="page-130"></span>

Set the duration of the parking current set in parameter 2-06 Parking Current, once activated.

## 6.4.2 2-1* Brake Energy Funct.

Parameter group for selecting dynamic brake parameters. Only valid for drives with brake chopper.

#### 2-10 Brake Function

|**Default value:**|–|**Parameter type**<br>Option|
|---|---|---|
|**Setup:**|All setups|**Conversion index:**<br>–|
|**Data type:**|Uint8|**Change during operation:**<br>True|
|**Option**|**Name**|**Description**|
|[0]|Off|No brake resistor installed.|
|[1]|Resistor brake|A brake resistor is incorporated in the system for dissipation of<br>surplus brake energy as heat. Connecting a brake resistor allows<br>a higher DC-link voltage during braking (generating operation).<br>The resistor brake function is only active in drives with an integral<br>dynamic brake.|
|[2]|AC brake|Improves braking without using a brake resistor. This parameter<br>controls an overmagnetization of the motor when running with<br>a generatoric load. This function can improve the OVC function.<br>Increasing the electrical losses in the motor allows the OVC<br>function to increase the braking torque without exceeding the<br>overvoltage limit.|
|||NOTE:The AC brake is not as efficient as dynamic braking with<br>resistor. AC brake is for VVC+ mode in both open and closed loop.|
|[3]|Forced AC brake|This option applies AC brake current at ramp down as defined in<br>parameter2-16 AC Brake Max. Current.|

#### 2-11 Brake Resistor (ohm)

|**Default value:**|Size related|**Parameter type:**|Range, 0 - 65535 Ohm|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

Set the brake resistor value in Ω. This value is used for monitoring the power to the brake resistor in parameter 2-13 Brake Power Monitoring. This parameter is only active in drives with an integral dynamic brake. Use this parameter for values without decimals. For a selection with 2 decimals, use parameter 30-81 Brake Resistor (ohm).

#### 2-12 Brake Power Limit (kW)

|**Default value:**|Size related|**Parameter type:**|Range, 0.001 - 2000.000 kW|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

<span id="page-131"></span>

Parameter 2-12 Brake Power Limit (kW) is the expected average power dissipated in the brake resistor over a period of 120 s. It is used as the monitoring limit for parameter 16-33 Brake Energy Average and thereby specifies when a warning/alarm is to be given. To calculate parameter 2-12 Brake Power Limit (kW), the following formula can be used. Pbr,avg is the average power dissipated in the brake resistor. Rbr is the resistance of the brake resistor. tbr is the active braking time within the 120 s period, Tbr. Ubr is the DC voltage where the brake resistor is active. This depends on the unit as follows:

- T2 units: 390 V

- T4 units: 778 V

- T5 units: 810 V

- T6 units: 943 V/1099 V for D–F enclosures

- T7 units: 1099 V

NOTE: If Rbr is not known, or if Tbr is different from 120 s, the practical approach is to run the brake application, read parameter 16-33 Brake Energy Average and then enter this + 20% in parameter 2-12 Brake Power Limit (kW).

#### 2-13 Brake Power Monitoring

|**Default value:**|[0] Off|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

This parameter is only active in drives with a brake. This parameter enables monitoring of the power to the brake resistor. The power is calculated based on the resistance (parameter 2-11 Brake Resistor (ohm)), the DC-link voltage, and the resistor duty time. If power monitoring is set to [0] Off or [1] Warning, the brake function remains active, even if the monitoring limit is exceeded. This may lead to thermal overload of the resistor. It is also possible to generate a warning via a relay/digital output. The measuring accuracy of the power monitoring depends on the accuracy of the resistance of the resistor (better than ±20%).

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Off|No brake power monitoring required.|
|[1]|Warning 120s|Activates a warning on the display when the power transmitted<br>during the duty time exceeds 100% of the monitoring limit<br>(parameter2-12 Brake Power Limit (kW)). The warning disappears<br>when the transmitted power drops below 80% of the monitoring<br>limit.|
|[2]|Trip 120s|Trips the drive and shows an alarm when the calculated power<br>exceeds 100% of the monitoring limit.|
|[3]|Warning & Trip 120s|Activates both of the above, including warning and alarm.|
|[4]|Warning 30s|Activates a warning on the display when the power transmitted<br>during the duty time exceeds 100% of the monitoring limit<br>(parameter2-12 Brake Power Limit (kW)). The warning disappears<br>when the transmitted power drops below 80% of the monitoring<br>limit.|
|[5]|Trip 30s|Trips the drive and shows an alarm when the calculated power<br>exceeds 100% of the monitoring limit.|
|[6]|Warning & trip 30s|Activates both of the above, including warning and alarm.|

![](../_img/p0131-12.png){width=720px}

<span id="page-132"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[7]|Warning 60s|Activates a warning on the display when the power transmitted<br>during the duty time exceeds 100% of the monitoring limit<br>(parameter2-12 Brake Power Limit (kW)). The warning disappears<br>when the transmitted power drops below 80% of the monitoring<br>limit.|
|[8]|Trip 60s|Trips the drive and shows an alarm when the calculated power<br>exceeds 100% of the monitoring limit.|
|[9]|Warning & trip 60s|Activates both of the above, including warning and alarm.|
|[10]|Warning 300s|Activates a warning on the display when the power transmitted<br>during the duty time exceeds 100% of the monitoring limit<br>(parameter2-12 Brake Power Limit (kW)). The warning disappears<br>when the transmitted power drops below 80% of the monitoring<br>limit.|
|[11]|Trip 300s|Trips the drive and shows an alarm when the calculated power<br>exceeds 100% of the monitoring limit.|
|[12]|Warning & trip 300s|Activates both of the above, including warning and alarm.|
|[13]|Warning 600s|Activates a warning on the display when the power transmitted<br>during the duty time exceeds 100% of the monitoring limit<br>(parameter2-12 Brake Power Limit (kW)). The warning disappears<br>when the transmitted power drops below 80% of the monitoring<br>limit.|
|[14]|Trip 600s|Trips the drive and shows an alarm when the calculated power<br>exceeds 100% of the monitoring limit.|
|[15]|Warning & trip 600s|Activates both of the above, including warning and alarm.|

#### 2-14 Brake Voltage Reduce

|**Default value:**|0 V|**Parameter type:**|Range, 0 - 200 V|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

This parameter can reduce the DC voltage where the brake resistor is active. It is only valid for T4 units. Setting this parameter may change the brake resistor (parameter 2-11 Brake Resistor (ohm)).

#### 2-15 Brake Check

|**Default value:**|[0] Off|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Parameter 2-15 Brake Check is only active in drives with an integral dynamic brake. Select type of test and monitoring function to check the connection to the brake resistor, or whether a brake resistor is present, and then show a warning or an alarm in the event of a fault.

NOTE: The brake resistor disconnection function is tested during power-up. However, the brake IGBT test is performed when there is no braking. A warning or trip disconnects the brake function.

<span id="page-133"></span>

The testing sequence is as follows:

- 1: The DC-link ripple amplitude is measured for 300 ms without braking.

- 2: The DC-link ripple amplitude is measured for 300 ms with the brake turned on.

   - ¢ If the DC-link ripple amplitude while braking is lower than the DC-link ripple amplitude before braking +1%: _Brake check has failed by returning a warning or alarm_ .

   - ¢ If the DC-link ripple amplitude while braking is higher than the DC-link ripple amplitude before braking +1%: _Brake check is OK_ .

NOTE: Remove a warning arising with [0] Off or [1] Warning by cycling the mains supply. The fault must be corrected first. For [0] Off or [1] Warning, the drive keeps running even if a fault is located.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Off|Monitors brake resistor and brake IGBT for a short circuit during<br>operation. If a short circuit occurs,_Warning 25 Brake resistor_<br>_shortcircuited_appears.|
|[1]|Warning|Monitors brake resistor and brake IGBT for a short circuit and runs<br>a test for brake resistor disconnection during power-up.|
|[2]|Trip|Monitors for a short circuit or disconnection of the brake resistor,<br>or a short circuit of the brake IGBT. If a fault occurs, the drive cuts<br>out while showing an alarm (trip lock).|
|[3]|Stop and trip|Monitors for a short circuit or disconnection of the brake resistor,<br>or a short circuit of the brake IGBT. If a fault occurs, the drive<br>ramps down to coast and then trips. A trip lock alarm is shown (for<br>example, warnings 25, 27, or 28).|
|[4]|AC brake|NOTE:This option is only available in FC 302.|
|||Monitors for a short circuit or disconnection of the brake resistor,<br>or a short circuit of the brake IGBT. If a fault occurs, the drive<br>performs a controlled ramp-down.|
|[5]|Trip lock||

#### 2-16 AC Brake Max. Current

|**Default value:**|100%|**Parameter type:**|Range, 0 - 1000.0%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Uint32|**Change during operation:**|True|

Enter the maximum allowed current when using AC braking to avoid overheating of motor windings.

NOTE: Parameter 2-16 AC brake Max. Current has no effect when parameter 1-10 Motor Construction = [1] PM, non salient SPM.

#### 2-17 Over-voltage Control

|**Default value:**|[0] Disabled|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|

![](../_img/p0133-14.png){width=720px}

<span id="page-134"></span>

|**Data type:**<br>Uint8|**Change during operation:**<br>True|
|---|---|

Overvoltage control (OVC) reduces the risk of the drive tripping due to an overvoltage on the DC-link caused by generative power from the load.

NOTE: Do not enable OVC in hoisting applications.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Disabled|No OVC required.|
|[1]|Enabled (not at stop)|Activates OVC except when using a stop signal to stop the drive.|
|[2]|Enabled|Activates OVC.|

#### 2-18 Brake Check Condition

|**Default value:**|[0] At power up|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|
|**Option**|**Name**|**Description**||
|[0]*|At power up|Brake check at power-up.||
|[1]|After coast situations|Brake check is performed after|coast situations.|

#### 2-19 Over-voltage Gain

|**Default value:**|100%|**Parameter type:**|Range, 10 - 200%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

Use this parameter for adjusting the overvoltage gain for parameter 2-17 Over-voltage Controlin the low-speed area.

## 6.4.3 2-2* Mechanical Brake

Parameters for controlling operation of an electro-magnetic (mechanical) brake, typically required in hoisting applications.

To control a mechanical braking, a relay output (relay 01 or relay 02) or a programmed digital output (terminal 27 or 29) is required. Normally, this output must be closed during periods when the drive is unable to hold the motor, for example due to an excessive load.

Select [32] Mechanical Brake Control for applications with an electro-magnetic brake in parameter 5-40 Function Relay, parameter 5-30 Terminal 27 Digital Output, or parameter 5-31 Terminal 29 Digital Output. When selecting [32] Mechanical brake control, the mechanical braking is closed from start-up until the output current is above the level selected in parameter 2-20 Release Brake Current. During stop, the mechanical braking activates when the speed drops below the level specified in parameter 2-21 Activate Brake Speed [RPM]. If the drive enters an alarm condition, an overcurrent, or overvoltage situation, the mechanical braking immediately cuts in. This is also the case during Safe Torque Off.

NOTE: Protection mode and trip delay features (parameter 14-25 Trip Delay at Torque Limit and parameter 14-26 Trip Delay at Inverter Fault) may delay the activation of the mechanical braking in an alarm condition. These features must be disabled in hoisting applications.

<span id="page-135"></span>

![](../_img/p0135-01.png){width=609px}

![](../_img/p0135-02.png){width=8px}

**Figure 48: Mechanical Braking**

#### 2-20 Release Brake Current

|**Default value:**|Par. 16-37 A|**Parameter type:**|Range, 0 - par. 16-37 A|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint32|**Change during operation:**|True|

Set the motor current for release of the mechanical braking when a start condition is present. The default value is the maximum current the inverter can provide for the particular power size. The upper limit is specified in parameter 16-37 Inv. Max. Current.

NOTE: When mechanical brake control output is selected, but no mechanical braking is connected, the function does not work by default setting due to too low motor current.

#### 2-21 Activate Brake Speed [RPM]

|**Default value:**|Size related|**Parameter type:**|Range, 0 - par. 4-13 RPM|
|---|---|---|---|
|**Conversion index:**|67|**Data type:**|Uint16|
|**Change during**|True|||
|**operation:**||||

Set the motor speed for activation of the mechanical braking when a stop condition is present.

#### 2-22 Activate Brake Speed [Hz]

|**Default value:**|Size related|**Parameter type:**|Range, 0 - par. 4-14|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Uint16|**Change during operation:**|True|

![](../_img/p0135-13.png){width=720px}

<span id="page-136"></span>

Set the motor frequency for activation of the mechanical braking when a stop condition is present.

#### 2-23 Activate Brake Delay

|**Default value:**|0 s|**Parameter type:**|Range, 0 - 5 s|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Uint8|**Change during operation:**|True|

Enter the brake delay time of the coast after ramp-down time. The shaft is held at 0 speed with full holding torque. Ensure that the mechanical braking has locked the load before the motor enters coast mode. To adjust transition of the load to the mechanical braking, set parameter 2-23 Activate Brake Delay and parameter 2-24 Stop Delay. Setting of brake delay parameters does not affect the torque. The drive does not register that mechanical braking is holding the load. After setting parameter 2-23 Activate Brake Delay, the torque drops to 0 after a few minutes. The sudden torque change leads to movement and noise.

#### 2-24 Stop Delay

|**Default value:**|0 s|**Parameter type:**|Range, 0 - 5 s|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Uint8|**Change during operation:**|True|

Set the time interval from the moment when the motor is stopped until the brake closes. To adjust transition of the load to the mechanical braking, set parameter 2-23 Activate Brake Delay and parameter 2-24 Stop Delay. This parameter is a part of the stop function.

#### 2-25 Brake Release Time

|**Default value:**|0.20 s|**Parameter type:**|Range, 0 - 20 s|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|True|

This value defines the time it takes for the mechanical brake to open. This parameter must act as a timeout when brake feedback is activated.

#### 2-26 Torque Ref

|**Default value:**|0%|**Parameter type:**|Range, -300 - 300%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Int16|**Change during operation:**|True|

The value defines the torque applied against the closed mechanical brake before release. The torque/load on a crane is positive and is 10–160%. To obtain the best starting point, set parameter 2-26 Torque Ref to approximately 70%. The torque/load on a lift can be both positive and negative and between -160% and +160%. To obtain the best starting point, set parameter 2-26 Torque Ref to 0%. The higher the torque error is (parameter 2-26 Torque Ref vs. actual torque), the more movement during load takeover.

#### 2-27 Torque Ramp Up Time

|**Default value:**|0.2 s|**Parameter type:**|Range, 0 - 5 s|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Uint8|**Change during operation:**|True|

![](../_img/p0136-16.png){width=701px}

<span id="page-137"></span>

The value defines the duration of the torque ramp in clockwise direction. Value 0 enables very fast magnetization in flux control principle.

#### 2-28 Gain Boost Factor

|**Default value:**|1|**Parameter type:**|Range, 0 - 4|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|True|

Only active in flux closed loop. The function ensures a smooth transition from torque control mode to speed control mode when the motor takes over the load from the brake. Increase to minimize the movement. Activate the advanced mechanical braking (parameter group 2-3* Adv. Mech Brake) by setting parameter 2-28 Gain Boost Factor to 0.

#### 2-29 Torque Ramp Down Time

|**Default value:**|0 s|**Parameter type:**|Range, 0 - 5 s|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Uint8|**Change during operation:**|True|

Torque ramp-down time.

## 6.4.4 Hoist Mechanical Brake

The hoist mechanical brake control supports the following functions:

- 2 channels for mechanical braking feedback to offer further protection against unintended behavior resulting from broken cable.

- Monitoring of mechanical braking feedback throughout the complete cycle. This helps protect the mechanical brake, especially if more drives are connected to the same shaft.

- No ramp-up until feedback confirms that mechanical brake is open.

- Improved load control at stop. If the value of parameter 2-23 Activate Brake Delay is too low, _Warning 22, Hoist mech. brake_ is activated and the torque is not allowed to ramp down.

- The transition when motor takes over the load from the brake can be configured. Parameter 2-28 Gain Boost Factor can be increased to minimize the movement. To achieve smooth transition, change the setting from the speed control to the position control during the changeover.

- Set parameter 2-28 Gain Boost Factor to 0 to enable position control during parameter 2-02 DC Braking Time. This enables parameter 2-30 Position P Start Proportional Gain to parameter 2-33 Speed PID Start Lowpass Filter Time, which are PID parameters for the position control.

<span id="page-138"></span>

![](../_img/p0138-01.png){width=682px}

**Figure 49: Brake Release Sequence for Hoist Mechanical Brake Control**

Parameter 2-26 Torque Ref to parameter 2-33 Speed PID Start Lowpass Filter Time are only available for the hoist mechanical brake control (flux with motor feedback).

## 6.4.5 2-3* Adv. Mech. Brake

Parameter 2-30 Position P Start Proportional Gain to parameter 2-33 Speed PID Start Lowpass Filter Time can be set up for very smooth transition change from speed control to position control during parameter 2-25 Brake Release Time - the time when the load is transferred from the mechanical brake to the drive. Parameter 2-30 Position P Start Proportional Gain to parameter 2-33 Speed PID Start Lowpass Filter Time are activated when parameter 2-28 Gain Boost Factor is set to 0.

#### 2-30 Position P Start Proportional Gain

|**Default value:**|0.0000|**Parameter type:**|Range, 0.0000 - 1.0000|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-4|
|**Data type:**|Uint32|**Change during operation:**|True|

Enter the position controller during start proportional gain. Quick control is obtained at high amplification. However, if the amplification is too high, the process may become unstable.

#### 2-31 Speed PID Start Proportional Gain

|**Default value:**|0.0150|**Parameter type:**|Range, 0.0000 - 1.0000|
|---|---|---|---|
|**Seutp:**|All setups|**Conversion index:**|-4|
|**Data type:**|Uint32|**Change during operation:**|True|

<span id="page-139"></span>

Enter the speed controller proportional gain during start. Quick control is obtained at high amplification. However, if amplification is too high, the process may become unstable.

#### 2-32 Speed PID Start Integral Time

|**Default value:**|200.0 ms|**Parameter type:**|Range, 1.0 - 20000.0 ms|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-4|
|**Data type:**|Uint32|**Change during operation:**|True|

Enter the speed controller integral time. Obtain quick control through a short integral time, though if the integral time is too short, the process becomes unstable. An excessively long integral time disables the integral action.

#### 2-33 Speed PID Start Lowpass Filter Time

|**Default value:**|10.0 ms|**Parameter type:**|Range, 0.1 - 100.0 ms|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-4|
|**Data type:**|Uint16|**Change during operation:**|True|

Set a time constant for the speed control low-pass filter. The low-pass filter improves steady-state performance and dampens oscillations on the feedback signal. However, severe filtering can be detrimental to dynamic performance.

#### 2-34 Zero Speed Position P Proportional Gain

|**Default value:**|0.0000|**Parameter type:**|Range, 0.0000 - 1.000|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-4|
|**Data type:**|Uint32|**Change during operation:**|True|

NOTE: This parameter is only available in FC 302 with IMC software version 48.1X and newer.

Enter the proportional gain for position control at standstill in speed mode.
