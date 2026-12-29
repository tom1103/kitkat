# 6.4 Parameter Group 2- Brakes

## 6.4.1 2-0* DC Brakes

Parameter group for configuring the DC brake and DC hold functions.

#### 2-00 DC Hold Current

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 160%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: The maximum value depends on the rated motor current. Avoid 100% current for too long. It may damage the motor. In VVC+ control core, low values (<20%) of DC hold may result in wrong currents with larger motor sizes (>90 kW) and should be avoided. In cases when low DC hold currents with larger motors are required, select Flux control core to ensure the right currents.

Enter a value for the holding current as a percentage of the rated motor current IM,N set in parameter 1-24 Motor Current. 100% DC hold current corresponds to IM,N. This parameter holds the motor function (holding torque) or preheats the motor. This parameter is active if DC hold is selected in parameter 1-72 Start Function [0] or parameter 1-80 Function at Stop [1].

#### 2-01 DC Brake Current

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>50%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 1000%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

- NOTE: The maximum value depends on the rated motor current. Avoid 100% current for too long. It may damage the motor.

Enter a value for current as a percentage of the rated motor current IM,N, see parameter 1-24 Motor Current. 100% DC brake current corresponds to IM,N. DC brake current is applied on a stop command, when the speed is lower than the limit set in parameter 2-03 DC Brake Cut In Speed [RPM]; when the DC brake inverse function is active, or via the serial communication port. The braking current is active during the time period set in parameter 2-02 DC Braking Time.

#### 2-02 DC Braking Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>10 s</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 60 s</td></tr>
</table>
</div>

<span id="page-129"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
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

#### 2-04 DC Brake Cut In Speed [Hz]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - par. 4-14 RPM</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: Parameter 2-04 DC Brake Cut In Speed [Hz] is not effective when parameter 1-10 Motor Construction = [1] PM, nonsalient SPM.

Set the DC brake cut-in speed for activation of the DC brake current set in parameter 2-01 DC Brake Current, upon a stop command.

#### 2-05 Maximum Reference

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Par. 3-03 ReferenceFeedbackUnit</td><td><strong>Parameter type:</strong></td><td>Range, par. 3-02 - 999999.999 ReferenceFeedbackUnit</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This is an access parameter to parameter 3-03 Maximum Reference for legacy products. The maximum reference is the highest value obtainable by summing all references. The maximum reference unit matches the option selected in parameter 1-00 Configuration Mode and the unit in parameter 3-01 Reference/Feedback Unit.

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

![](../_img/p0129-18.png){width=720px}

<span id="page-130"></span>

Set the duration of the parking current set in parameter 2-06 Parking Current, once activated.

## 6.4.2 2-1* Brake Energy Funct.

Parameter group for selecting dynamic brake parameters. Only valid for drives with brake chopper.

#### 2-10 Brake Function

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Off</td><td>No brake resistor installed.</td></tr>
<tr><td>[1]</td><td>Resistor brake</td><td>A brake resistor is incorporated in the system for dissipation of surplus brake energy as heat. Connecting a brake resistor allows a higher DC-link voltage during braking (generating operation). The resistor brake function is only active in drives with an integral dynamic brake.</td></tr>
<tr><td>[2]</td><td>AC brake</td><td>Improves braking without using a brake resistor. This parameter controls an overmagnetization of the motor when running with<br>a generatoric load. This function can improve the OVC function. Increasing the electrical losses in the motor allows the OVC function to increase the braking torque without exceeding the overvoltage limit.<br>NOTE: The AC brake is not as efficient as dynamic braking with resistor. AC brake is for VVC+ mode in both open and closed loop.</td></tr>
<tr><td>[3]</td><td>Forced AC brake</td><td>This option applies AC brake current at ramp down as defined in parameter 2-16 AC Brake Max. Current.</td></tr>
</table>
</div>

#### 2-11 Brake Resistor (ohm)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 65535 Ohm</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the brake resistor value in Ω. This value is used for monitoring the power to the brake resistor in parameter 2-13 Brake Power Monitoring. This parameter is only active in drives with an integral dynamic brake. Use this parameter for values without decimals. For a selection with 2 decimals, use parameter 30-81 Brake Resistor (ohm).

#### 2-12 Brake Power Limit (kW)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0.001 - 2000.000 kW</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<span id="page-131"></span>

Parameter 2-12 Brake Power Limit (kW) is the expected average power dissipated in the brake resistor over a period of 120 s. It is used as the monitoring limit for parameter 16-33 Brake Energy Average and thereby specifies when a warning/alarm is to be given. To calculate parameter 2-12 Brake Power Limit (kW), the following formula can be used. Pbr,avg is the average power dissipated in the brake resistor. Rbr is the resistance of the brake resistor. tbr is the active braking time within the 120 s period, Tbr. Ubr is the DC voltage where the brake resistor is active. This depends on the unit as follows:

- T2 units: 390 V

- T4 units: 778 V

- T5 units: 810 V

- T6 units: 943 V/1099 V for D–F enclosures

- T7 units: 1099 V

NOTE: If Rbr is not known, or if Tbr is different from 120 s, the practical approach is to run the brake application, read parameter 16-33 Brake Energy Average and then enter this + 20% in parameter 2-12 Brake Power Limit (kW).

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
<tr><td>[4]</td><td>Warning 30s</td><td>Activates a warning on the display when the power transmitted during the duty time exceeds 100% of the monitoring limit (parameter 2-12 Brake Power Limit (kW)). The warning disappears when the transmitted power drops below 80% of the monitoring limit.</td></tr>
<tr><td>[5]</td><td>Trip 30s</td><td>Trips the drive and shows an alarm when the calculated power exceeds 100% of the monitoring limit.</td></tr>
<tr><td>[6]</td><td>Warning &amp; trip 30s</td><td>Activates both of the above, including warning and alarm.</td></tr>
</table>
</div>

![](../_img/p0131-12.png){width=720px}

<span id="page-132"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[7]</td><td>Warning 60s</td><td>Activates a warning on the display when the power transmitted during the duty time exceeds 100% of the monitoring limit (parameter 2-12 Brake Power Limit (kW)). The warning disappears when the transmitted power drops below 80% of the monitoring limit.</td></tr>
<tr><td>[8]</td><td>Trip 60s</td><td>Trips the drive and shows an alarm when the calculated power exceeds 100% of the monitoring limit.</td></tr>
<tr><td>[9]</td><td>Warning &amp; trip 60s</td><td>Activates both of the above, including warning and alarm.</td></tr>
<tr><td>[10]</td><td>Warning 300s</td><td>Activates a warning on the display when the power transmitted during the duty time exceeds 100% of the monitoring limit (parameter 2-12 Brake Power Limit (kW)). The warning disappears when the transmitted power drops below 80% of the monitoring limit.</td></tr>
<tr><td>[11]</td><td>Trip 300s</td><td>Trips the drive and shows an alarm when the calculated power exceeds 100% of the monitoring limit.</td></tr>
<tr><td>[12]</td><td>Warning &amp; trip 300s</td><td>Activates both of the above, including warning and alarm.</td></tr>
<tr><td>[13]</td><td>Warning 600s</td><td>Activates a warning on the display when the power transmitted during the duty time exceeds 100% of the monitoring limit (parameter 2-12 Brake Power Limit (kW)). The warning disappears when the transmitted power drops below 80% of the monitoring limit.</td></tr>
<tr><td>[14]</td><td>Trip 600s</td><td>Trips the drive and shows an alarm when the calculated power exceeds 100% of the monitoring limit.</td></tr>
<tr><td>[15]</td><td>Warning &amp; trip 600s</td><td>Activates both of the above, including warning and alarm.</td></tr>
</table>
</div>

#### 2-14 Brake Voltage Reduce

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 V</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 200 V</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter can reduce the DC voltage where the brake resistor is active. It is only valid for T4 units. Setting this parameter may change the brake resistor (parameter 2-11 Brake Resistor (ohm)).

#### 2-15 Brake Check

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Off</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Parameter 2-15 Brake Check is only active in drives with an integral dynamic brake. Select type of test and monitoring function to check the connection to the brake resistor, or whether a brake resistor is present, and then show a warning or an alarm in the event of a fault.

NOTE: The brake resistor disconnection function is tested during power-up. However, the brake IGBT test is performed when there is no braking. A warning or trip disconnects the brake function.

<span id="page-133"></span>

The testing sequence is as follows:

- 1: The DC-link ripple amplitude is measured for 300 ms without braking.

- 2: The DC-link ripple amplitude is measured for 300 ms with the brake turned on.

   - ¢ If the DC-link ripple amplitude while braking is lower than the DC-link ripple amplitude before braking +1%: _Brake check has failed by returning a warning or alarm_ .

   - ¢ If the DC-link ripple amplitude while braking is higher than the DC-link ripple amplitude before braking +1%: _Brake check is OK_ .

NOTE: Remove a warning arising with [0] Off or [1] Warning by cycling the mains supply. The fault must be corrected first. For [0] Off or [1] Warning, the drive keeps running even if a fault is located.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Off</td><td>Monitors brake resistor and brake IGBT for a short circuit during operation. If a short circuit occurs, Warning 25 Brake resistor shortcircuited appears.</td></tr>
<tr><td>[1]</td><td>Warning</td><td>Monitors brake resistor and brake IGBT for a short circuit and runs a test for brake resistor disconnection during power-up.</td></tr>
<tr><td>[2]</td><td>Trip</td><td>Monitors for a short circuit or disconnection of the brake resistor, or a short circuit of the brake IGBT. If a fault occurs, the drive cuts out while showing an alarm (trip lock).</td></tr>
<tr><td>[3]</td><td>Stop and trip</td><td>Monitors for a short circuit or disconnection of the brake resistor, or a short circuit of the brake IGBT. If a fault occurs, the drive ramps down to coast and then trips. A trip lock alarm is shown (for example, warnings 25, 27, or 28).</td></tr>
<tr><td>[4]</td><td>AC brake</td><td>NOTE: This option is only available in FC 302.<br>Monitors for a short circuit or disconnection of the brake resistor, or a short circuit of the brake IGBT. If a fault occurs, the drive performs a controlled ramp-down.</td></tr>
<tr><td>[5]</td><td>Trip lock</td><td></td></tr>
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

NOTE: Parameter 2-16 AC brake Max. Current has no effect when parameter 1-10 Motor Construction = [1] PM, non salient SPM.

#### 2-17 Over-voltage Control

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Disabled</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
</table>
</div>

![](../_img/p0133-14.png){width=720px}

<span id="page-134"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Overvoltage control (OVC) reduces the risk of the drive tripping due to an overvoltage on the DC-link caused by generative power from the load.

NOTE: Do not enable OVC in hoisting applications.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Disabled</td><td>No OVC required.</td></tr>
<tr><td>[1]</td><td>Enabled (not at stop)</td><td>Activates OVC except when using a stop signal to stop the drive.</td></tr>
<tr><td>[2]</td><td>Enabled</td><td>Activates OVC.</td></tr>
</table>
</div>

#### 2-18 Brake Check Condition

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] At power up</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>At power up</td><td>Brake check at power-up.</td></tr>
<tr><td>[1]</td><td>After coast situations</td><td>Brake check is performed after coast situations.</td></tr>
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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Par. 16-37 A</td><td><strong>Parameter type:</strong></td><td>Range, 0 - par. 16-37 A</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the motor current for release of the mechanical braking when a start condition is present. The default value is the maximum current the inverter can provide for the particular power size. The upper limit is specified in parameter 16-37 Inv. Max. Current.

NOTE: When mechanical brake control output is selected, but no mechanical braking is connected, the function does not work by default setting due to too low motor current.

#### 2-21 Activate Brake Speed [RPM]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - par. 4-13 RPM</td></tr>
<tr><td><strong>Conversion index:</strong></td><td>67</td><td><strong>Data type:</strong></td><td>Uint16</td></tr>
<tr><td><strong>Change during operation:</strong></td><td>True</td><td></td><td></td></tr>
</table>
</div>

Set the motor speed for activation of the mechanical braking when a stop condition is present.

#### 2-22 Activate Brake Speed [Hz]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - par. 4-14</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

![](../_img/p0135-13.png){width=720px}

<span id="page-136"></span>

Set the motor frequency for activation of the mechanical braking when a stop condition is present.

#### 2-23 Activate Brake Delay

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 s</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 5 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the brake delay time of the coast after ramp-down time. The shaft is held at 0 speed with full holding torque. Ensure that the mechanical braking has locked the load before the motor enters coast mode. To adjust transition of the load to the mechanical braking, set parameter 2-23 Activate Brake Delay and parameter 2-24 Stop Delay. Setting of brake delay parameters does not affect the torque. The drive does not register that mechanical braking is holding the load. After setting parameter 2-23 Activate Brake Delay, the torque drops to 0 after a few minutes. The sudden torque change leads to movement and noise.

#### 2-24 Stop Delay

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 s</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 5 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the time interval from the moment when the motor is stopped until the brake closes. To adjust transition of the load to the mechanical braking, set parameter 2-23 Activate Brake Delay and parameter 2-24 Stop Delay. This parameter is a part of the stop function.

#### 2-25 Brake Release Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0.20 s</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 20 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This value defines the time it takes for the mechanical brake to open. This parameter must act as a timeout when brake feedback is activated.

#### 2-26 Torque Ref

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Range, -300 - 300%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The value defines the torque applied against the closed mechanical brake before release. The torque/load on a crane is positive and is 10–160%. To obtain the best starting point, set parameter 2-26 Torque Ref to approximately 70%. The torque/load on a lift can be both positive and negative and between -160% and +160%. To obtain the best starting point, set parameter 2-26 Torque Ref to 0%. The higher the torque error is (parameter 2-26 Torque Ref vs. actual torque), the more movement during load takeover.

#### 2-27 Torque Ramp Up Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0.2 s</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 5 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

![](../_img/p0136-16.png){width=701px}

<span id="page-137"></span>

The value defines the duration of the torque ramp in clockwise direction. Value 0 enables very fast magnetization in flux control principle.

#### 2-28 Gain Boost Factor

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>1</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 4</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Only active in flux closed loop. The function ensures a smooth transition from torque control mode to speed control mode when the motor takes over the load from the brake. Increase to minimize the movement. Activate the advanced mechanical braking (parameter group 2-3* Adv. Mech Brake) by setting parameter 2-28 Gain Boost Factor to 0.

#### 2-29 Torque Ramp Down Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 s</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 5 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0.0000</td><td><strong>Parameter type:</strong></td><td>Range, 0.0000 - 1.0000</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-4</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the position controller during start proportional gain. Quick control is obtained at high amplification. However, if the amplification is too high, the process may become unstable.

#### 2-31 Speed PID Start Proportional Gain

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0.0150</td><td><strong>Parameter type:</strong></td><td>Range, 0.0000 - 1.0000</td></tr>
<tr><td><strong>Seutp:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-4</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<span id="page-139"></span>

Enter the speed controller proportional gain during start. Quick control is obtained at high amplification. However, if amplification is too high, the process may become unstable.

#### 2-32 Speed PID Start Integral Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>200.0 ms</td><td><strong>Parameter type:</strong></td><td>Range, 1.0 - 20000.0 ms</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-4</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the speed controller integral time. Obtain quick control through a short integral time, though if the integral time is too short, the process becomes unstable. An excessively long integral time disables the integral action.

#### 2-33 Speed PID Start Lowpass Filter Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>10.0 ms</td><td><strong>Parameter type:</strong></td><td>Range, 0.1 - 100.0 ms</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-4</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set a time constant for the speed control low-pass filter. The low-pass filter improves steady-state performance and dampens oscillations on the feedback signal. However, severe filtering can be detrimental to dynamic performance.

#### 2-34 Zero Speed Position P Proportional Gain

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0.0000</td><td><strong>Parameter type:</strong></td><td>Range, 0.0000 - 1.000</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-4</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: This parameter is only available in FC 302 with IMC software version 48.1X and newer.

Enter the proportional gain for position control at standstill in speed mode.
