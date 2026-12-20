# 5.4 Parameter Group 2- Brakes

## 5.4.1 2-0* DC Brakes

Use the parameters in this group for configuring the DC brake and DC hold functions.

#### 2-00 DC Hold/Preheat

|**Default value:**|50%|**Parameter type:**|Range, 0 - 160%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint8|**Change during operation:**|True|

**NOTE:** The maximum value depends on the rated motor current. Avoid 100% current for too long. It may damage the motor. In VVC+ control core, low values (<20%) of DC hold may result in wrong currents with larger motor sizes (>90 kW) and should be avoided. In cases when low DC hold currents with larger motors are required, select Flux control core to ensure the right currents.

Enter a value for holding current as a percentage of the rated motor current I M,N set in parameter 1-24 Motor Current. 100% DC hold current corresponds to I M,N. This parameter holds the motor function (holding torque) or preheats the motor. This parameter is active if DC hold is selected in parameter 1-72 Start Function or parameter 1-80 Function at Stop.

#### 2-01 DC Brake Current

|**Default value:**|50%|**Parameter type:**|Range, 0 - 1000%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

**NOTE:** The maximum value depends on the rated motor current. Avoid 100% current for too long. It may damage the motor.

Enter a value for current as a percentage of the rated motor current IM,N, see parameter 1-24 Motor Current. 100% DC brake current corresponds to IM,N. DC brake current is applied on a stop command, when the speed is lower than the limit set in parameter 2-03 DC Brake Cut In Speed [RPM]; when the DC brake inverse function is active, or via the serial communication port. The braking current is active during the time period set in parameter 2-02 DC Braking Time.

#### 2-02 DC Braking Time

|**Default value:**|10 s|**Parameter type:**|Range, 0 - 60 s|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Uint16|**Change during operation:**|True|

Set the duration of the DC brake current set in parameter 2-01 DC Brake Current, once activated.

#### 2-03 DC Brake Cut In Speed [RPM]

|**Default value:**|Size related|**Parameter type:**|Range, 0 - par. 4-13 RPM|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|67|
|**Data type:**|Uint16|**Change during operation:**|True|

Set the DC brake cut-in speed for activation of the DC brake current set in parameter 2-01 DC Brake Current, upon a stop command.

<span id="page-117"></span>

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

Set the duration of the parking current set in parameter 2-06 Parking Current, once activated.

## 5.4.2 2-1* Brake Energy Funct.

This parameter group contains dynamic brake parameters. The parameters in this group are only valid for drives with brake chopper.

#### 2-10 Brake Function

|**Default value:**|–|**Parameter type:**<br>Option|
|---|---|---|
|**Setup:**|All setups|**Conversion index:**<br>–|
|**Data type:**|Uint8|**Change during operation:**<br>True|
|**Option**|**Name**|**Description**|
|[0]|Off|No brake resistor installed.|
|[1]|Resistor brake|A brake resistor is incorporated in the system for dissipation of<br>surplus brake energy as heat. Connecting a brake resistor allows<br>a higher DC-link voltage during braking (generating operation).<br>The resistor brake function is only active in drives with an integral<br>dynamic brake.|
|[2]|AC brake|Improves braking without using a brake resistor. This parameter<br>controls an overmagnetization of the motor when running with<br>a generatoric load. This function can improve the OVC function.<br>Increasing the electrical losses in the motor allows the OVC<br>function to increase the braking torque without exceeding the<br>overvoltage limit.|

**NOTE:** The AC brake is not as efficient as dynamic braking with resistor. AC brake is for VVC+ mode in both open and closed loop.

#### 2-11 Brake Resistor (ohm)

|**Default value:**|Size related|**Parameter type:**|Range, 5 - 65535 Ohm|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

<span id="page-118"></span>

Set the brake resistor value in Ω. This value is used for monitoring the power to the brake resistor in parameter 2-13 Brake Power Monitoring. This parameter is only active in drives with an integral dynamic brake. Use this parameter for values without decimals. For a selection with 2 decimals, use parameter 30-81 Brake Resistor (ohm).

#### 2-12 Brake Power Limit (kW)

|**Default value:**|Size related|**Parameter type:**|Range, 0.001 - 2000.000 kW|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

Parameter 2-12 Brake Power Limit (kW) is the expected average power dissipated in the brake resistor over a period of 120 s. It is used as the monitoring limit for parameter 16-33 Brake Energy Average and thereby specifies when a warning/alarm is to be given. To calculate parameter 2-12 Brake Power Limit (kW), the following formula can be used. Pbr,avg is the average power dissipated in the brake resistor. Rbr is the resistance of the brake resistor. tbr is the active braking time within the 120 s period, Tbr. Ubr is the DC voltage where the brake resistor is active. This depends on the unit as follows:

- T2 units: 390 V

- T4 units: 778 V

- T5 units: 810 V

- T6 units: 943 V/1099 V for D–F enclosures

- T7 units: 1099 V

**NOTE:** If Rbr is not known, or if Tbr is different from 120 s, the practical approach is to run the brake application, read parameter 16-33 Brake Energy Average and then enter this + 20% in parameter 2-12 Brake Power Limit (kW).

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

<span id="page-119"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[4]|Warning 30s|Activates a warning on the display when the power transmitted<br>during the duty time exceeds 100% of the monitoring limit<br>(parameter2-12 Brake Power Limit (kW)). The warning disappears<br>when the transmitted power drops below 80% of the monitoring<br>limit.|
|[5]|Trip 30s|Trips the drive and shows an alarm when the calculated power<br>exceeds 100% of the monitoring limit.|
|[6]|Warning & trip 30s|Activates both of the above, including warning and alarm.|
|[7]|Warning 60s|Activates a warning on the display when the power transmitted<br>during the duty time exceeds 100% of the monitoring limit<br>(parameter2-12 Brake Power Limit (kW)). The warning disappears<br>when the transmitted power drops below 80% of the monitoring<br>limit.|
|[8]|Trip 60s|Trips the drive and shows an alarm when the calculated power<br>exceeds 100% of the monitoring limit.|
|[9]|Warning & trip 60s|Activates both of the above, including warning and alarm.|
|[10]|Warning 300s|Activates a warning on the display when the power transmitted<br>during the duty time exceeds 100% of the monitoring limit<br>(parameter2-12 Brake Power Limit (kW)). The warning disappears<br>when the transmitted power drops below 80% of the monitoring<br>limit.|
|[11]|Trip 300s|Trips the drive and shows an alarm when the calculated power<br>exceeds 100% of the monitoring limit.|
|[12]|Warning & trip 300s|Activates both of the above, including warning and alarm.|
|[13]|Warning 600s|Activates a warning on the display when the power transmitted<br>during the duty time exceeds 100% of the monitoring limit<br>(parameter2-12 Brake Power Limit (kW)). The warning disappears<br>when the transmitted power drops below 80% of the monitoring<br>limit.|
|[14]|Trip 600s|Trips the drive and shows an alarm when the calculated power<br>exceeds 100% of the monitoring limit.|
|[15]|Warning & trip 600s|Activates both of the above, including warning and alarm.|
|**2-15 Brake Check**|||
|**Default value:**|[0] Off|**Parameter type:**<br>Option|
|**Setup:**|All setups|**Conversion index:**<br>–|
|**Data type:**|Uint8|**Change during operation:**<br>True|

Parameter 2-15 Brake Check is only active in drives with an integral dynamic brake. Select type of test and monitoring function to check the connection to the brake resistor, or whether a brake resistor is present, and then show a warning or an alarm in the event of a fault.

**NOTE:** The brake resistor disconnection function is tested during power-up. However, the brake IGBT test is performed when there is no braking. A warning or trip disconnects the brake function.

<span id="page-120"></span>

The testing sequence is as follows:

- 1: The DC-link ripple amplitude is measured for 300 ms without braking.

- 2: The DC-link ripple amplitude is measured for 300 ms with the brake turned on.

   - ¢ If the DC-link ripple amplitude while braking is lower than the DC-link ripple amplitude before braking +1%: _Brake check has failed by returning a warning or alarm_ .

   - ¢ If the DC-link ripple amplitude while braking is higher than the DC-link ripple amplitude before braking +1%: _Brake check is OK_ .

**NOTE:** Remove a warning arising with [0] Off or [1] Warning by cycling the mains supply. The fault must be corrected first. For [0] Off or [1] Warning, the drive keeps running even if a fault is located.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Off|Monitors brake resistor and brake IGBT for a short circuit during<br>operation. If a short circuit occurs,_Warning 25 Brake resistor_<br>_shortcircuited_appears.|
|[1]|Warning|Monitors brake resistor and brake IGBT for a short circuit and runs<br>a test for brake resistor disconnection during power-up.|
|[2]|Trip|Monitors for a short circuit or disconnection of the brake resistor,<br>or a short circuit of the brake IGBT. If a fault occurs, the drive cuts<br>out while showing an alarm (trip lock).|
|[3]|Stop and trip|Monitors for a short circuit or disconnection of the brake resistor,<br>or a short circuit of the brake IGBT. If a fault occurs, the drive<br>ramps down to coast and then trips. A trip lock alarm is shown (for<br>example, warnings 25, 27, or 28).|
|[4]|AC brake|Monitors for a short circuit or disconnection of the brake resistor,<br>or a short circuit of the brake IGBT. If a fault occurs, the drive<br>performs a controlled ramp-down.|

#### 2-16 AC Brake Max. Current

|**Default value:**|100%|**Parameter type:**|Range, 0 - 1000.0%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Uint32|**Change during operation:**|True|

Enter the maximum allowed current when using AC braking to avoid overheating of motor windings.

**NOTE:** Parameter 2-16 AC brake Max. Current has no effect when parameter 1-10 Motor Construction = [1] PM, non salient SPM.

#### 2-17 Over-voltage Control

|**Default value:**|[2] Enabled|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Overvoltage control (OVC) reduces the risk of the drive tripping due to an overvoltage on the DC link caused by generative power from the load.

<span id="page-121"></span>

**NOTE:** Do not enable OVC in hoisting applications.

|**Option**|**Name**|**Description**||
|---|---|---|---|
|[0]|Disabled|No OVC required.||
|[2]*<br>**-19 Over-voltag**|Enabled<br>**e Gain**|Activates OVC.||
|**Default value:**|100%|**Parameter type:**|Range, 10 - 200%|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

#### 2-19 Over-voltage Gain

Use this parameter for adjusting the overvoltage gain for parameter 2-17 Over-voltage Controlin the low-speed area.
