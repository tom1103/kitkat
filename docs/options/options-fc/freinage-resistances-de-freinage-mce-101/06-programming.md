# 6 Programming

## 6.1 Parameters for iC2-Micro

##### P 3.1.1 Brake Energy

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Range (0.000–10000.000)</td></tr>
<tr><td><strong>Parameter number:</strong></td><td>1633</td><td><strong>Unit:</strong></td><td>kW</td></tr>
<tr><td><strong>Data type:</strong></td><td>uint32</td><td><strong>Access type:</strong></td><td>Read</td></tr>
</table>
</div>

View the brake power transmitted to an external brake resistor. The mean power is calculated on an average basis for the most recent 120 s.

##### P 3.2.1 Enable Brake Chopper

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 [Disable]</td><td><strong>Parameter type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter number:</strong></td><td>215</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>enum</td><td><strong>Access type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

Select method for dissipation of excess brake energy.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection number</strong></th><th><strong>Selection name</strong></th></tr>
<tr><td>0</td><td>Disable</td></tr>
<tr><td>1</td><td>Enable</td></tr>
</table>
</div>

##### P 3.2.2 Brake Chopper Voltage Reduce

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size Related</td><td><strong>Parameter type:</strong></td><td>Range (Size Related)</td></tr>
<tr><td><strong>Parameter number:</strong></td><td>214</td><td><strong>Unit:</strong></td><td>V</td></tr>
<tr><td><strong>Data type:</strong></td><td>uint16</td><td><strong>Access type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

This parameter can reduce the DC voltage where the brake resistor is active. It is only valid for T4 units.

##### P 3.3.2 Brake Resistor Value

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size Related</td><td><strong>Parameter type:</strong></td><td>Range (Size Related)</td></tr>
<tr><td><strong>Parameter number:</strong></td><td>211</td><td><strong>Unit:</strong></td><td>Ω</td></tr>
<tr><td><strong>Data type:</strong></td><td>uint16</td><td><strong>Access type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

Set the brake resistor value in Ω. This value is used for monitoring the power to the brake resistor. P 3.3.2 Brake Resistor Value is only active in frequency converters with an integral dynamic brake. Use this parameter for values without decimals.

##### P 3.3.3 Brake Resistor Power Limit

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size Related</td><td><strong>Parameter type:</strong></td><td>Range (0.001–2000)</td></tr>
<tr><td><strong>Parameter number:</strong></td><td>212</td><td><strong>Unit:</strong></td><td>kW</td></tr>
<tr><td><strong>Data type:</strong></td><td>uint32</td><td><strong>Access type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

<span id="page-35"></span>

Set the monitoring limit of the brake power transmitted to the resistor. This parameter is only active in drives with an integral dynamic brake.

To calculate the value of the P 3.3.3 Brake Resistor Power Limit, the following formula can be used.

The following are the elements of the formula:

- Pbr, avg is the average power dissipated in the brake resistor.

- Rbr is the resistance of the brake resistor.

- tbr is the active braking time within the 120 s period Tbr.

- Ubr is the DC voltage where the brake resistor is active.

For T4 units, the DC voltage is 770 V, which can be reduced by P 3.2.2 Brake Chopper Voltage Reduce .

IMPORTANT:

If Rbr is not known or if Tbr is different from 120 s, the practical approach is to run the brake application, readout P 3.1.1 Brake Energy, and then enter this value + 20% in P 3.3.3 Brake Resistor Power Limit.

Selection of a low value reduces energy loss in the motor but can also reduce resistance to sudden load changes. P 4.4.1.3 Torque Characteristic must be set to AEO.

## 6.2 Parameters for iC7-Automation

###### IMPORTANT:

Enabling the brake chopper switches off the overvoltage controller. Set parameter 2.3.2.1 Overvoltage Control to [0] Disabled when using a brake resistor.

###### IMPORTANT:

When a brake resistor test is running, it is not possible to start the drive before the test has finished.

##### P 3.1.1 Brake Power

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (0.00 — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2933</td><td><strong>Unit:</strong></td><td>kW</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

Shows the power dissipated in the brake resistor.

##### P 3.1.2 Average Brake Power

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (0.00 — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2934</td><td><strong>Unit:</strong></td><td>kW</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

Shows the average power dissipated in the brake resistor, calculated over 120 s.

<span id="page-36"></span>

##### P 3.2.1 Brake Chopper

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Disabled)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2935</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

Select the brake chopper operation mode. If enabled, the OVC controller is no longer active.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Disabled</td><td></td></tr>
<tr><td>1</td><td>Enabled in Run and Coast</td><td>Enables the brake chopper both while running and at coast.</td></tr>
<tr><td>2</td><td>Enabled in Run Only</td><td>Enables the brake chopper while running.</td></tr>
</table>
</div>

##### P 3.2.2 Brake Chopper Voltage Reduce

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 50)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2938</td><td><strong>Unit:</strong></td><td>V</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

Lower the activation level of the brake chopper. If set to 0, the value will be the highest one possible for the drive.

##### P 3.3.1 Brake Resistor Test

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>430</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

Enables the brake resistor test. The drive conducts a test of brake resistor presence while the drive is coasted. Starting of the drive is prohibited until the test is completed.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Off</td><td></td></tr>
<tr><td>1</td><td>Enable brake chopper test run</td><td>Executes a test of the brake chopper and brake resistor to check if they are operational.</td></tr>
</table>
</div>

##### P 3.3.2 Brake Resistor Resistance

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>5</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2936</td><td><strong>Unit:</strong></td><td>Ω</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

Set the resistance value of the brake resistor.

##### P 3.3.3 Brake Resistor Power Limit

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1</td><td><strong>Parameter Type:</strong></td><td>Range (0 — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2937</td><td><strong>Unit:</strong></td><td>kW</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

![](_img/p0036-17.png){width=701px}

<span id="page-37"></span>

Set the power limit for resistor braking.

## 6.3 Parameters for VLT® HVAC Drive FC 102

##### 2-02 DC Braking Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>10 s</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 60 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the duration of the DC brake current set in parameter 2-01 DC Brake Current, once activated.

##### 2-03 DC Brake Cut In Speed [RPM]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 0 RPM</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>67</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the DC brake cut-in speed for activation of the DC brake current set in parameter 2-01 DC Brake Current, upon a stop command.

##### 2-04 DC Brake Cut In Speed [Hz]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 0 Hz</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

###### IMPORTANT:

Parameter 2-04 DC Brake Cut In Speed [Hz] is not effective when parameter 1-10 Motor Construction = [1] PM, nonsalient SPM.

Set the DC brake cut-in speed for activation of the DC brake current set in parameter 2-01 DC Brake Current, upon a stop command.

##### 2-10 Brake Function

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<span id="page-38"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Off</td><td>No brake resistor installed.</td></tr>
<tr><td>[1]</td><td>Resistor brake</td><td>A brake resistor is incorporated in the system for dissipation of surplus brake energy as heat. Connecting a brake resistor allows a higher DC-link voltage during braking (generating operation). The resistor brake function is only active in drives with an integral dynamic brake.</td></tr>
<tr><td>[2]</td><td>AC brake</td><td>Improves braking without using a brake resistor. This parameter controls an overmagnetization of the motor when running with<br>a generatoric load. This function can improve the OVC function. Increasing the electrical losses in the motor allows the OVC function to increase the braking torque without exceeding the overvoltage limit.<br>IMPORTANT:<br>The AC brake is not as efficient as dynamic braking with resistor. AC brake is for VVC+ mode in both open and closed loop.</td></tr>
</table>
</div>

##### 2-11 Brake Resistor (ohm)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 5.00 - 65535.00 Ohm</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the brake resistor value in Ω. This value is used for monitoring the power to the brake resistor in parameter 2-13 Brake Power Monitoring. This parameter is only active in drives with an integral dynamic brake. Use this parameter for values without decimals. For a selection with 2 decimals, use parameter 30-81 Brake Resistor (ohm).

##### 2-12 Brake Power Limit (kW)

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

<span id="page-39"></span>

###### IMPORTANT:

If Rbr is not known, or if Tbr is different from 120 s, the practical approach is to run the brake application, read parameter 16-33 Brake Energy Average and then enter this + 20% in parameter 2-12 Brake Power Limit (kW).

##### 2-13 Brake Power Monitoring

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
<tr><td>[7]</td><td>Warning 60s</td><td>Activates a warning on the display when the power transmitted during the duty time exceeds 100% of the monitoring limit (parameter 2-12 Brake Power Limit (kW)). The warning disappears when the transmitted power drops below 80% of the monitoring limit.</td></tr>
<tr><td>[8]</td><td>Trip 60s</td><td>Trips the drive and shows an alarm when the calculated power exceeds 100% of the monitoring limit.</td></tr>
<tr><td>[9]</td><td>Warning &amp; trip 60s</td><td>Activates both of the above, including warning and alarm.</td></tr>
</table>
</div>

<span id="page-40"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[10]</td><td>Warning 300s</td><td>Activates a warning on the display when the power transmitted during the duty time exceeds 100% of the monitoring limit (parameter 2-12 Brake Power Limit (kW)). The warning disappears when the transmitted power drops below 80% of the monitoring limit.</td></tr>
<tr><td>[11]</td><td>Trip 300s</td><td>Trips the drive and shows an alarm when the calculated power exceeds 100% of the monitoring limit.</td></tr>
<tr><td>[12]</td><td>Warning &amp; trip 300s</td><td>Activates both of the above, including warning and alarm.</td></tr>
<tr><td>[13]</td><td>Warning 600s</td><td>Activates a warning on the display when the power transmitted during the duty time exceeds 100% of the monitoring limit (parameter 2-12 Brake Power Limit (kW)). The warning disappears when the transmitted power drops below 80% of the monitoring limit.</td></tr>
<tr><td>[14]</td><td>Trip 600s</td><td>Trips the drive and shows an alarm when the calculated power exceeds 100% of the monitoring limit.</td></tr>
<tr><td>[15]</td><td>Warning &amp; trip 600s</td><td>Activates both of the above, including warning and alarm.</td></tr>
</table>
</div>

##### 2-15 Brake Check

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Off</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Parameter 2-15 Brake Check is only active in drives with an integral dynamic brake. Select type of test and monitoring function to check the connection to the brake resistor, or whether a brake resistor is present, and then show a warning or an alarm in the event of a fault.

###### IMPORTANT:

The brake resistor disconnection function is tested during power-up. However, the brake IGBT test is performed when there is no braking. A warning or trip disconnects the brake function.

The testing sequence is as follows:

- 1: The DC-link ripple amplitude is measured for 300 ms without braking.

- 2: The DC-link ripple amplitude is measured for 300 ms with the brake turned on.

   - ¢ If the DC-link ripple amplitude while braking is lower than the DC-link ripple amplitude before braking +1%: _Brake check has failed by returning a warning or alarm_ .

   - ¢ If the DC-link ripple amplitude while braking is higher than the DC-link ripple amplitude before braking +1%: _Brake check is OK_ .

###### IMPORTANT:

<span id="page-41"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Off</td><td>Monitors brake resistor and brake IGBT for a short circuit during operation. If a short circuit occurs, Warning 25, Brake resistor short-circuited appears.</td></tr>
<tr><td>[1]</td><td>Warning</td><td>Monitors brake resistor and brake IGBT for a short circuit and runs a test for brake resistor disconnection during power-up.</td></tr>
<tr><td>[2]</td><td>Trip</td><td>Monitors for a short circuit or disconnection of the brake resistor, or a short circuit of the brake IGBT. If a fault occurs, the drive cuts out while showing an alarm (trip lock).</td></tr>
<tr><td>[3]</td><td>Stop and trip</td><td>Monitors for a short circuit or disconnection of the brake resistor, or a short circuit of the brake IGBT. If a fault occurs, the drive ramps down to coast and then trips. A trip lock alarm is shown (for example, warnings 25, 27, or 28).</td></tr>
<tr><td>[4]</td><td>AC brake</td><td>Monitors for a short circuit or disconnection of the brake resistor, or a short circuit of the brake IGBT. If a fault occurs, the drive performs a controlled ramp-down.</td></tr>
</table>
</div>

##### 2-16 AC Brake Max. Current

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>100%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 1000.0%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the maximum allowed current when using AC braking to avoid overheating of motor windings.

###### IMPORTANT:

Parameter 2-16 AC brake Max. Current has no effect when parameter 1-10 Motor Construction = [1] PM, non salient SPM.

##### 2-17 Overvoltage Control

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[2] Enabled</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Overvoltage control (OVC) reduces the risk of the drive tripping due to an overvoltage on the DC link caused by generative power from the load.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Disabled</td><td>No OVC required.</td></tr>
<tr><td>[2]*</td><td>Enabled</td><td>Activates OVC.</td></tr>
</table>
</div>

##### 16-32 Brake Energy/s

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 kW</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

![](_img/p0041-13.png){width=720px}

<span id="page-42"></span>

View the brake power transmitted to an external brake resistor, stated as an instant value.

##### 16-33 Brake Energy Average

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 kW</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the brake power transmitted to an external brake resistor. The mean power is calculated on an average level based on the selected time period within parameter 2-13 Brake Power Monitoring.

## 6.4 Parameters for VLT® AQUA Drive FC 202

##### 2-02 DC Braking Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>10 s</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 60 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the duration of the DC brake current set in parameter 2-01 DC Brake Current, once activated.

##### 2-03 DC Brake Cut In Speed [RPM]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - par. 4-13 RPM</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>67</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the DC brake cut-in speed for activation of the DC brake current set in parameter 2-01 DC Brake Current, upon a stop command.

##### 2-04 DC Brake Cut In Speed [Hz]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 0 Hz</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

###### IMPORTANT:

Parameter 2-04 DC Brake Cut In Speed [Hz] is not effective when parameter 1-10 Motor Construction = [1] PM, nonsalient

SPM.

Set the DC brake cut-in speed for activation of the DC brake current set in parameter 2-01 DC Brake Current, upon a stop command.

##### 2-10 Brake Function

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<span id="page-43"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Off</td><td>No brake resistor installed.</td></tr>
<tr><td>[1]</td><td>Resistor brake</td><td>A brake resistor is incorporated in the system for dissipation of surplus brake energy as heat. Connecting a brake resistor allows a higher DC-link voltage during braking (generating operation). The resistor brake function is only active in drives with an integral dynamic brake.</td></tr>
<tr><td>[2]</td><td>AC brake</td><td>Improves braking without using a brake resistor. This parameter controls an overmagnetization of the motor when running with<br>a generatoric load. This function can improve the OVC function. Increasing the electrical losses in the motor allows the OVC function to increase the braking torque without exceeding the overvoltage limit.<br>IMPORTANT:<br>The AC brake is not as efficient as dynamic braking with resistor. AC brake is for VVC+ mode in both open and closed loop.</td></tr>
</table>
</div>

##### 2-11 Brake Resistor (ohm)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 5 - 65535 Ohm</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the brake resistor value in Ω. This value is used for monitoring the power to the brake resistor in parameter 2-13 Brake Power Monitoring. This parameter is only active in drives with an integral dynamic brake. Use this parameter for values without decimals. For a selection with 2 decimals, use parameter 30-81 Brake Resistor (ohm).

##### 2-12 Brake Power Limit (kW)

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

<span id="page-44"></span>

###### IMPORTANT:

If Rbr is not known, or if Tbr is different from 120 s, the practical approach is to run the brake application, read parameter 16-33 Brake Energy Average and then enter this + 20% in parameter 2-12 Brake Power Limit (kW).

##### 2-13 Brake Power Monitoring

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
<tr><td>[7]</td><td>Warning 60s</td><td>Activates a warning on the display when the power transmitted during the duty time exceeds 100% of the monitoring limit (parameter 2-12 Brake Power Limit (kW)). The warning disappears when the transmitted power drops below 80% of the monitoring limit.</td></tr>
<tr><td>[8]</td><td>Trip 60s</td><td>Trips the drive and shows an alarm when the calculated power exceeds 100% of the monitoring limit.</td></tr>
<tr><td>[9]</td><td>Warning &amp; trip 60s</td><td>Activates both of the above, including warning and alarm.</td></tr>
</table>
</div>

<span id="page-45"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[10]</td><td>Warning 300s</td><td>Activates a warning on the display when the power transmitted during the duty time exceeds 100% of the monitoring limit (parameter 2-12 Brake Power Limit (kW)). The warning disappears when the transmitted power drops below 80% of the monitoring limit.</td></tr>
<tr><td>[11]</td><td>Trip 300s</td><td>Trips the drive and shows an alarm when the calculated power exceeds 100% of the monitoring limit.</td></tr>
<tr><td>[12]</td><td>Warning &amp; trip 300s</td><td>Activates both of the above, including warning and alarm.</td></tr>
<tr><td>[13]</td><td>Warning 600s</td><td>Activates a warning on the display when the power transmitted during the duty time exceeds 100% of the monitoring limit (parameter 2-12 Brake Power Limit (kW)). The warning disappears when the transmitted power drops below 80% of the monitoring limit.</td></tr>
<tr><td>[14]</td><td>Trip 600s</td><td>Trips the drive and shows an alarm when the calculated power exceeds 100% of the monitoring limit.</td></tr>
<tr><td>[15]</td><td>Warning &amp; trip 600s</td><td>Activates both of the above, including warning and alarm.</td></tr>
</table>
</div>

##### 2-15 Brake Check

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Off</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Parameter 2-15 Brake Check is only active in drives with an integral dynamic brake. Select type of test and monitoring function to check the connection to the brake resistor, or whether a brake resistor is present, and then show a warning or an alarm in the event of a fault.

###### IMPORTANT:

The brake resistor disconnection function is tested during power-up. However, the brake IGBT test is performed when there is no braking. A warning or trip disconnects the brake function.

The testing sequence is as follows:

- 1: The DC-link ripple amplitude is measured for 300 ms without braking.

- 2: The DC-link ripple amplitude is measured for 300 ms with the brake turned on.

   - ¢ If the DC-link ripple amplitude while braking is lower than the DC-link ripple amplitude before braking +1%: _Brake check has failed by returning a warning or alarm_ .

   - ¢ If the DC-link ripple amplitude while braking is higher than the DC-link ripple amplitude before braking +1%: _Brake check is OK_ .

###### IMPORTANT:

<span id="page-46"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Off</td><td>Monitors brake resistor and brake IGBT for a short circuit during operation. If a short circuit occurs, Warning 25, Brake resistor short-circuited appears.</td></tr>
<tr><td>[1]</td><td>Warning</td><td>Monitors brake resistor and brake IGBT for a short circuit and runs a test for brake resistor disconnection during power-up.</td></tr>
<tr><td>[2]</td><td>Trip</td><td>Monitors for a short circuit or disconnection of the brake resistor, or a short circuit of the brake IGBT. If a fault occurs, the drive cuts out while showing an alarm (trip lock).</td></tr>
<tr><td>[3]</td><td>Stop and trip</td><td>Monitors for a short circuit or disconnection of the brake resistor, or a short circuit of the brake IGBT. If a fault occurs, the drive ramps down to coast and then trips. A trip lock alarm is shown (for example, warnings 25, 27, or 28).</td></tr>
<tr><td>[4]</td><td>AC brake</td><td>Monitors for a short circuit or disconnection of the brake resistor, or a short circuit of the brake IGBT. If a fault occurs, the drive performs a controlled ramp-down.</td></tr>
</table>
</div>

##### 2-16 AC Brake Max. Current

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>100%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 1000.0%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the maximum allowed current when using AC braking to avoid overheating of motor windings.

###### IMPORTANT:

Parameter 2-16 AC brake Max. Current has no effect when parameter 1-10 Motor Construction = [1] PM, non salient SPM.

##### 2-17 Overvoltage Control

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[2] Enabled</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Overvoltage control (OVC) reduces the risk of the drive tripping due to an overvoltage on the DC link caused by generative power from the load.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Disabled</td><td>No OVC required.</td></tr>
<tr><td>[2]*</td><td>Enabled</td><td>Activates OVC.</td></tr>
</table>
</div>

##### 16-32 Brake Energy/s

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 kW</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

![](_img/p0046-13.png){width=701px}

<span id="page-47"></span>

View the brake power transmitted to an external brake resistor, stated as an instant value.

##### 16-33 Brake Energy Average

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 kW</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

View the brake power transmitted to an external brake resistor. The mean power is calculated on an average level based on the selected time period within parameter 2-13 Brake Power Monitoring.

##### 30-81 Brake Resistor (ohm)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 5 - 65535.00 Ohm</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the brake resistor value in Ω. This value is used for monitoring the power to the brake resistor in parameter 2-13 Brake Power Monitoring. This parameter is only active in drives with an integral dynamic brake.

## 6.5 Parameters for VLT® AutomationDrive FC 301/FC 302 and VLT® Decentral Drive FCD 302

##### 2-02 DC Braking Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>10 s</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 60 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the duration of the DC brake current set in parameter 2-01 DC Brake Current, once activated.

##### 2-03 DC Brake Cut In Speed [RPM]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - par. 4-13 RPM</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>67</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the DC brake cut-in speed for activation of the DC brake current set in parameter 2-01 DC Brake Current, upon a stop command.

##### 2-04 DC Brake Cut In Speed [Hz]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - par. 4-14 RPM</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Parameter 2-04 DC Brake Cut In Speed [Hz] is not effective when parameter 1-10 Motor Construction = [1] PM, nonsalient SPM.

<span id="page-48"></span>

Set the DC brake cut-in speed for activation of the DC brake current set in parameter 2-01 DC Brake Current, upon a stop command.

##### 2-10 Brake Function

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
<tr><td>[2]</td><td>AC brake</td><td>Improves braking without using a brake resistor. This parameter controls an overmagnetization of the motor when running with<br>a generatoric load. This function can improve the OVC function. Increasing the electrical losses in the motor allows the OVC function to increase the braking torque without exceeding the overvoltage limit.<br>IMPORTANT:<br>The AC brake is not as efficient as dynamic braking with resistor. AC brake is for VVC+ mode in both open and closed loop.</td></tr>
<tr><td>[3]</td><td>Forced AC brake</td><td>This option applies AC brake current at ramp down as defined in parameter 2-16 AC Brake Max. Current.</td></tr>
</table>
</div>

##### 2-11 Brake Resistor (ohm)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 65535 Ohm</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the brake resistor value in Ω. This value is used for monitoring the power to the brake resistor in parameter 2-13 Brake Power Monitoring. This parameter is only active in drives with an integral dynamic brake. Use this parameter for values without decimals. For a selection with 2 decimals, use parameter 30-81 Brake Resistor (ohm).

##### 2-12 Brake Power Limit (kW)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0.001 - 2000.000 kW</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<span id="page-49"></span>

Parameter 2-12 Brake Power Limit (kW) is the expected average power dissipated in the brake resistor over a period of 120 s. It is used as the monitoring limit for parameter 16-33 Brake Energy Average and thereby specifies when a warning/alarm is to be given. To calculate parameter 2-12 Brake Power Limit (kW), the following formula can be used. Pbr,avg is the average power dissipated in the brake resistor. Rbr is the resistance of the brake resistor. tbr is the active braking time within the 120 s period, Tbr. Ubr is the DC voltage where the brake resistor is active. This depends on the unit as follows:

- T2 units: 390 V

- T4 units: 778 V

- T5 units: 810 V

- T6 units: 943 V/1099 V for D–F enclosures

- T7 units: 1099 V

###### IMPORTANT:

If Rbr is not known, or if Tbr is different from 120 s, the practical approach is to run the brake application, read parameter 16-33 Brake Energy Average and then enter this + 20% in parameter 2-12 Brake Power Limit (kW).

##### 2-13 Brake Power Monitoring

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
</table>
</div>

![](_img/p0049-13.png){width=720px}

<span id="page-50"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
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
<tr><td>2-15 Brake Check</td><td></td><td></td></tr>
<tr><td><strong>Default value:</strong></td><td>[0] Off</td><td><strong>Parameter type:</strong> Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong> –</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong> True</td></tr>
</table>
</div>

Parameter 2-15 Brake Check is only active in drives with an integral dynamic brake. Select type of test and monitoring function to check the connection to the brake resistor, or whether a brake resistor is present, and then show a warning or an alarm in the event of a fault.

###### IMPORTANT:

The brake resistor disconnection function is tested during power-up. However, the brake IGBT test is performed when there is no braking. A warning or trip disconnects the brake function.

The testing sequence is as follows:

- 1: The DC-link ripple amplitude is measured for 300 ms without braking.

- 2: The DC-link ripple amplitude is measured for 300 ms with the brake turned on.

   - ¢ If the DC-link ripple amplitude while braking is lower than the DC-link ripple amplitude before braking +1%: _Brake check has failed by returning a warning or alarm_ .

   - ¢ If the DC-link ripple amplitude while braking is higher than the DC-link ripple amplitude before braking +1%: _Brake check is OK_ .

<span id="page-51"></span>

###### IMPORTANT:

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Off</td><td>Monitors brake resistor and brake IGBT for a short circuit during operation. If a short circuit occurs, Warning 25 Brake resistor short-circuited appears.</td></tr>
<tr><td>[1]</td><td>Warning</td><td>Monitors brake resistor and brake IGBT for a short circuit and runs a test for brake resistor disconnection during power-up.</td></tr>
<tr><td>[2]</td><td>Trip</td><td>Monitors for a short circuit or disconnection of the brake resistor, or a short circuit of the brake IGBT. If a fault occurs, the drive cuts out while showing an alarm (trip lock).</td></tr>
<tr><td>[3]</td><td>Stop and trip</td><td>Monitors for a short circuit or disconnection of the brake resistor, or a short circuit of the brake IGBT. If a fault occurs, the drive ramps down to coast and then trips. A trip lock alarm is shown (for example, warnings 25, 27, or 28).</td></tr>
<tr><td>[4]</td><td>AC brake</td><td>IMPORTANT:<br>This option is only available in FC 302.<br>Monitors for a short circuit or disconnection of the brake resistor, or a short circuit of the brake IGBT. If a fault occurs, the drive performs a controlled ramp-down.</td></tr>
<tr><td>[5]</td><td>Trip lock</td><td></td></tr>
</table>
</div>

##### 2-16 AC Brake Max. Current

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>100%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 1000.0%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the maximum allowed current when using AC braking to avoid overheating of motor windings.

###### IMPORTANT:

Parameter 2-16 AC brake Max. Current has no effect when parameter 1-10 Motor Construction = [1] PM, non salient SPM.

##### 2-17 Over-voltage Control

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Disabled</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Overvoltage control (OVC) reduces the risk of the drive tripping due to an overvoltage on the DC-link caused by generative power from the load.

<span id="page-52"></span>

###### IMPORTANT:

Do not enable OVC in hoisting applications.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Disabled</td><td>No OVC required.</td></tr>
<tr><td>[1]</td><td>Enabled (not at stop)</td><td>Activates OVC except when using a stop signal to stop the drive.</td></tr>
<tr><td>[2]</td><td>Enabled</td><td>Activates OVC.</td></tr>
</table>
</div>

##### 2-18 Brake Check Condition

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

##### 16-32 Brake Energy/s

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 kW</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the brake power transmitted to an external brake resistor, stated as an instant value.

##### 16-33 Brake Energy Average

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 kW</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the brake power transmitted to an external brake resistor. The mean power is calculated on an average level based on the selected time period within parameter 2-13 Brake Power Monitoring.

##### 30-81 Brake Resistor (ohm)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0.01 - 65535.00 ohm</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the brake resistor value in Ω. This value is used for monitoring the power to the brake resistor in parameter 2-13 Brake Power Monitoring. This parameter is only active in drives with an integral dynamic brake.

<span id="page-53"></span>

## 6.6 Parameters for VLT® AutomationDrive FC 360

##### 2-10 Brake Function

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Off</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select method for dissipation of excess brake energy.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Off</td><td>No brake resistor is installed.</td></tr>
<tr><td>[1]</td><td>Resistor brake</td><td>A brake resistor is incorporated in the system for dissipating surplus brake energy as heat. Connecting a brake resistor allows a higher DC-link voltage during braking (generating operation). The brake resistor function is only active in drives with an integral dynamic brake.</td></tr>
<tr><td>[2]</td><td>AC brake</td><td>IMPORTANT:<br>The AC brake is not as efficient as dynamic braking with resistor. AC brake is for VVC+ and flux mode in both open and closed loop. Improves braking without using a brake resistor. This parameter controls an overmagnetization of the motor when running<br>with a generatoric load. This function can improve the OVC function. Increasing the electrical losses in the motor allows the OVC function to increase braking torque without exceeding the voltage limit.</td></tr>
</table>
</div>

##### 2-11 Brake Resistor (ohm)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range (0.0–6200.0 Ohm)</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Set the brake resistor value in Ω. This value is used for monitoring the power to the brake resistor. Parameter 2-11 Brake Resistor (ohm) is only active in drives with an integral dynamic brake. Use this parameter for values without decimals.

##### 2-12 Brake Power Limit (kW)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range (0.001–2000.000 kW)</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Parameter 2-12 Brake Power Limit (kW) is the expected average power dissipated in the brake resistor over a period of 120 s. It is used as the monitoring limit for parameter 16-33 Brake Energy Average and specifies when a warning/alarm is given. To calculate parameter 2-12 Brake Power Limit (kW), the following formula can be used.

<span id="page-54"></span>

Pbr,avg is the average power dissipated in the brake resistor. Rbr is the resistance of the brake resistor. tbr is the active breaking time within the 120 s period Tbr. Ubr is the DC voltage where the brake resistor is active. For T4 units, the DC voltage is 770 V, which can be reduced by parameter 2-14 Brake Voltage Reduce.

###### IMPORTANT:

If Rbr is not known or if Tbr is different from 120 s, the practical approach is to run the brake application, read out parameter 16-33 Brake Energy Average, and then enter this value + 20% in parameter 2-12 Brake Power Limit (kW).

##### 2-16 AC Brake, Max Current

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>100%</td><td><strong>Parameter type:</strong></td><td>Range (0–160%)</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the maximum allowed current when using AC brake to avoid overheating of motor windings.

IMPORTANT:

Parameter 2-16 AC Brake, Max Current is only available for induction motors.

##### 2-17 Overvoltage Control

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Disabled</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Overvoltage control (OVC) reduces the risk of the drive tripping due to an overvoltage on the DC link caused by generative power from the load.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Disabled|No OVC required.|
|[1]|Enabled (not at stop)|Activate OVC except when using a stop signal to stop the drive.|
|[2]|Enabled|Activate OVC.|

|**CAUTION**|
|---|

PERSONAL INJURY AND EQUIPMENT DAMAGE Enabling OVC in hoisting applications may lead to personal injuries and equipment damage. l DO NOT enable OVC in hoisting applications.

<span id="page-55"></span>
