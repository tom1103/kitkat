# 5.4 Parameter Group 2- Brakes

## 5.4.1 2-0* DC Brakes

Use the parameters in this group for configuring the DC brake and DC hold functions.

#### 2-00 DC Hold/Preheat

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>50%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 160%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

**NOTE:** The maximum value depends on the rated motor current. Avoid 100% current for too long. It may damage the motor. In VVC+ control core, low values (<20%) of DC hold may result in wrong currents with larger motor sizes (>90 kW) and should be avoided. In cases when low DC hold currents with larger motors are required, select Flux control core to ensure the right currents.

Enter a value for holding current as a percentage of the rated motor current I M,N set in parameter 1-24 Motor Current. 100% DC hold current corresponds to I M,N. This parameter holds the motor function (holding torque) or preheats the motor. This parameter is active if DC hold is selected in parameter 1-72 Start Function or parameter 1-80 Function at Stop.

#### 2-01 DC Brake Current

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>50%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 1000%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

**NOTE:** The maximum value depends on the rated motor current. Avoid 100% current for too long. It may damage the motor.

Enter a value for current as a percentage of the rated motor current IM,N, see parameter 1-24 Motor Current. 100% DC brake current corresponds to IM,N. DC brake current is applied on a stop command, when the speed is lower than the limit set in parameter 2-03 DC Brake Cut In Speed [RPM]; when the DC brake inverse function is active, or via the serial communication port. The braking current is active during the time period set in parameter 2-02 DC Braking Time.

#### 2-02 DC Braking Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>10 s</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 60 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the duration of the DC brake current set in parameter 2-01 DC Brake Current, once activated.

#### 2-03 DC Brake Cut In Speed [RPM]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - par. 4-13 RPM</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>67</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the DC brake cut-in speed for activation of the DC brake current set in parameter 2-01 DC Brake Current, upon a stop command.

<span id="page-117"></span>

#### 2-06 Parking Current

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>50%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 1000%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set current as percentage of rated motor current, parameter 1-24 Motor Current. Is used when enabled in parameter 1-70 Start Mode.

#### 2-07 Parking Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>3 s</td><td><strong>Parameter type:</strong></td><td>Range, 0.1 - 60 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 5 - 65535 Ohm</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<span id="page-118"></span>

Set the brake resistor value in Ω. This value is used for monitoring the power to the brake resistor in parameter 2-13 Brake Power Monitoring. This parameter is only active in drives with an integral dynamic brake. Use this parameter for values without decimals. For a selection with 2 decimals, use parameter 30-81 Brake Resistor (ohm).

#### 2-12 Brake Power Limit (kW)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0.001 - 2000.000 kW</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Parameter 2-12 Brake Power Limit (kW) is the expected average power dissipated in the brake resistor over a period of 120 s. It is used as the monitoring limit for parameter 16-33 Brake Energy Average and thereby specifies when a warning/alarm is to be given. To calculate parameter 2-12 Brake Power Limit (kW), the following formula can be used. Pbr,avg is the average power dissipated in the brake resistor. Rbr is the resistance of the brake resistor. tbr is the active braking time within the 120 s period, Tbr. Ubr is the DC voltage where the brake resistor is active. This depends on the unit as follows:

- T2 units: 390 V

- T4 units: 778 V

- T5 units: 810 V

- T6 units: 943 V/1099 V for D–F enclosures

- T7 units: 1099 V

**NOTE:** If Rbr is not known, or if Tbr is different from 120 s, the practical approach is to run the brake application, read parameter 16-33 Brake Energy Average and then enter this + 20% in parameter 2-12 Brake Power Limit (kW).

#### 2-13 Brake Power Monitoring

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Off</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter is only active in drives with a brake. This parameter enables monitoring of the power to the brake resistor. The power is calculated based on the resistance (parameter 2-11 Brake Resistor (ohm)), the DC-link voltage, and the resistor duty time. If power monitoring is set to [0] Off or [1] Warning, the brake function remains active, even if the monitoring limit is exceeded. This may lead to thermal overload of the resistor. It is also possible to generate a warning via a relay/digital output. The measuring accuracy of the power monitoring depends on the accuracy of the resistance of the resistor (better than ±20%).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Off</td><td>No brake power monitoring required.</td></tr>
<tr><td>[1]</td><td>Warning 120s</td><td>Activates a warning on the display when the power transmitted during the duty time exceeds 100% of the monitoring limit (parameter 2-12 Brake Power Limit (kW)). The warning disappears when the transmitted power drops below 80% of the monitoring limit.</td></tr>
<tr><td>[2]</td><td>Trip 120s</td><td>Trips the drive and shows an alarm when the calculated power exceeds 100% of the monitoring limit.</td></tr>
<tr><td>[3]</td><td>Warning &amp; Trip 120s</td><td>Activates both of the above, including warning and alarm.</td></tr>
</table>
</div>

<span id="page-119"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[4]</td><td>Warning 30s</td><td>Activates a warning on the display when the power transmitted during the duty time exceeds 100% of the monitoring limit (parameter 2-12 Brake Power Limit (kW)). The warning disappears when the transmitted power drops below 80% of the monitoring limit.</td></tr>
<tr><td>[5]</td><td>Trip 30s</td><td>Trips the drive and shows an alarm when the calculated power exceeds 100% of the monitoring limit.</td></tr>
<tr><td>[6]</td><td>Warning &amp; trip 30s</td><td>Activates both of the above, including warning and alarm.</td></tr>
<tr><td>[7]</td><td>Warning 60s</td><td>Activates a warning on the display when the power transmitted during the duty time exceeds 100% of the monitoring limit (parameter 2-12 Brake Power Limit (kW)). The warning disappears when the transmitted power drops below 80% of the monitoring limit.</td></tr>
<tr><td>[8]</td><td>Trip 60s</td><td>Trips the drive and shows an alarm when the calculated power exceeds 100% of the monitoring limit.</td></tr>
<tr><td>[9]</td><td>Warning &amp; trip 60s</td><td>Activates both of the above, including warning and alarm.</td></tr>
<tr><td>[10]</td><td>Warning 300s</td><td>Activates a warning on the display when the power transmitted during the duty time exceeds 100% of the monitoring limit (parameter 2-12 Brake Power Limit (kW)). The warning disappears when the transmitted power drops below 80% of the monitoring limit.</td></tr>
<tr><td>[11]</td><td>Trip 300s</td><td>Trips the drive and shows an alarm when the calculated power exceeds 100% of the monitoring limit.</td></tr>
<tr><td>[12]</td><td>Warning &amp; trip 300s</td><td>Activates both of the above, including warning and alarm.</td></tr>
<tr><td>[13]</td><td>Warning 600s</td><td>Activates a warning on the display when the power transmitted during the duty time exceeds 100% of the monitoring limit (parameter 2-12 Brake Power Limit (kW)). The warning disappears when the transmitted power drops below 80% of the monitoring limit.</td></tr>
<tr><td>[14]</td><td>Trip 600s</td><td>Trips the drive and shows an alarm when the calculated power exceeds 100% of the monitoring limit.</td></tr>
<tr><td>[15]</td><td>Warning &amp; trip 600s</td><td>Activates both of the above, including warning and alarm.</td></tr>
<tr><td><strong>2-15 Brake Check</strong></td><td></td><td></td></tr>
<tr><td><strong>Default value:</strong></td><td>[0] Off</td><td><strong>Parameter type:</strong> Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong> –</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong> True</td></tr>
</table>
</div>

Parameter 2-15 Brake Check is only active in drives with an integral dynamic brake. Select type of test and monitoring function to check the connection to the brake resistor, or whether a brake resistor is present, and then show a warning or an alarm in the event of a fault.

**NOTE:** The brake resistor disconnection function is tested during power-up. However, the brake IGBT test is performed when there is no braking. A warning or trip disconnects the brake function.

<span id="page-120"></span>

The testing sequence is as follows:

- 1: The DC-link ripple amplitude is measured for 300 ms without braking.

- 2: The DC-link ripple amplitude is measured for 300 ms with the brake turned on.

   - ¢ If the DC-link ripple amplitude while braking is lower than the DC-link ripple amplitude before braking +1%: _Brake check has failed by returning a warning or alarm_ .

   - ¢ If the DC-link ripple amplitude while braking is higher than the DC-link ripple amplitude before braking +1%: _Brake check is OK_ .

**NOTE:** Remove a warning arising with [0] Off or [1] Warning by cycling the mains supply. The fault must be corrected first. For [0] Off or [1] Warning, the drive keeps running even if a fault is located.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Off</td><td>Monitors brake resistor and brake IGBT for a short circuit during operation. If a short circuit occurs, Warning 25 Brake resistor shortcircuited appears.</td></tr>
<tr><td>[1]</td><td>Warning</td><td>Monitors brake resistor and brake IGBT for a short circuit and runs a test for brake resistor disconnection during power-up.</td></tr>
<tr><td>[2]</td><td>Trip</td><td>Monitors for a short circuit or disconnection of the brake resistor, or a short circuit of the brake IGBT. If a fault occurs, the drive cuts out while showing an alarm (trip lock).</td></tr>
<tr><td>[3]</td><td>Stop and trip</td><td>Monitors for a short circuit or disconnection of the brake resistor, or a short circuit of the brake IGBT. If a fault occurs, the drive ramps down to coast and then trips. A trip lock alarm is shown (for example, warnings 25, 27, or 28).</td></tr>
<tr><td>[4]</td><td>AC brake</td><td>Monitors for a short circuit or disconnection of the brake resistor, or a short circuit of the brake IGBT. If a fault occurs, the drive performs a controlled ramp-down.</td></tr>
</table>
</div>

#### 2-16 AC Brake Max. Current

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>100%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 1000.0%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the maximum allowed current when using AC braking to avoid overheating of motor windings.

**NOTE:** Parameter 2-16 AC brake Max. Current has no effect when parameter 1-10 Motor Construction = [1] PM, non salient SPM.

#### 2-17 Over-voltage Control

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[2] Enabled</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Overvoltage control (OVC) reduces the risk of the drive tripping due to an overvoltage on the DC link caused by generative power from the load.

<span id="page-121"></span>

**NOTE:** Do not enable OVC in hoisting applications.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Disabled</td><td>No OVC required.</td></tr>
<tr><td>[2]*</td><td>Enabled</td><td>Activates OVC.</td></tr>
</table>
</div>

#### 2-19 Over-voltage Gain

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>100%</td><td><strong>Parameter type:</strong></td><td>Range, 10 - 200%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Use this parameter for adjusting the overvoltage gain for parameter 2-17 Over-voltage Controlin the low-speed area.
