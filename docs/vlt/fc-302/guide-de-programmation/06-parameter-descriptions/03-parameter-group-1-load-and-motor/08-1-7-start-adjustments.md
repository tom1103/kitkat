# 6.3.8 1-7* Start Adjustments

### 1-70 Start Mode

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Rotor detection</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the start-up mode. This is done to initialize the VVC+ control core for previously free-running motor. Both selections estimate the speed and angle. Active for PM and SynRM motors in VVC+ only.

<span id="page-112"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Rotor detection</td><td>Estimates the electrical angle of the rotor and uses this as a starting point. Standard selection for automation applications.</td></tr>
<tr><td>[1]</td><td>Parking</td><td>The parking function applies DC current across the stator winding and rotates the rotor to electrical 0 position (typically selected for HVAC applications). Parking current and time are configured in parameter 2-06 Parking Current and parameter 2-07 Parking Time.</td></tr>
<tr><td>[2]</td><td>Rotor det. w/parking</td><td>Combining rotor detection with the parking function.</td></tr>
<tr><td>[4]</td><td>Rotor Detection II</td><td>Estimates the electrical angle of the rotor by sending out test pulses. If the motor is restarted in less than 1.0 s, this function does a second measurement. If movement is detected, the start will be delayed for maximum 10 s.</td></tr>
</table>
</div>

### 1-71 Start Delay

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 s</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 25.5 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter refers to the start function selected in parameter 1-72 Start Function. Enter the time delay required before commencing acceleration.

### 1-72 Start Function

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[2] Coast/delay time</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the start function during start delay. This parameter is linked to parameter 1-71 Start Delay.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>DC hold/delay time</td><td>Energize the motor with a DC hold current (parameter 2-00 DC Hold Current) during the start delay time.</td></tr>
<tr><td>[1]</td><td>DC brake/delay time</td><td>Energize the motor with a DC brake current (parameter 2-01 DC Brake Current) during the start delay time.</td></tr>
<tr><td>[2]*</td><td>Coast/delay time</td><td>Motor coasted during the start delay time (inverter off).</td></tr>
<tr><td>[3]</td><td>Start speed cw</td><td>Only possible with VVC+. Connect the function described in parameter 1-74 Start Speed [RPM] and parameter 1-76 Start Current in the start delay time. Regardless of the value applied<br>by the reference signal, the output speed applies the setting of the start speed in parameter 1-74 Start Speed [RPM] or parameter 1-75 Start Speed [Hz], and the output current corresponds to<br>the setting of the start current in parameter 1-76 Start Current. This function is typically used in hoisting applications without counterweight and especially in applications with a cone-motor where the start is clockwise, followed by rotation in the reference direction.</td></tr>
</table>
</div>

<span id="page-113"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[4]</td><td>Horizontal operation</td><td>Only possible with VVC+. For obtaining the function described<br>in parameter 1-74 Start Speed [RPM] and parameter 1-76 Start Current during the start delay time. The motor rotates in the reference direction. If the reference signal equals 0, parameter 1-74 Start Speed [RPM] is ignored and the output speed equals 0. The output current corresponds to the setting of the start current in parameter 1-76 Start Current.</td></tr>
<tr><td>[5]</td><td>VVC+/flux clockwise</td><td>For the function described in parameter 1-74 Start Speed [RPM] only. The start current is calculated automatically. This function uses the start speed in the start delay time only. Regardless of the value set by the reference signal, the output speed equals the setting of the start speed in parameter 1-74 Start Speed [RPM]. [3] Start speed/current clockwise and [5] VVC+/Flux clockwise<br>are typically used in hoisting applications. [4] Start speed/current in reference direction is particularly used in applications with counterweight and horizontal movement.</td></tr>
<tr><td>[6]</td><td>Hoist mech. brake rel</td><td>For utilizing mechanical brake control functions (parameter 2-24 Stop Delay to parameter 2-28 Gain Boost Factor). This parameter is only active in flux control principle, in a mode with motor feedback or sensorless mode.</td></tr>
<tr><td>[7]</td><td>VVC+/flux counter-cw</td><td>Same function as in [5] VVC+/flux clockwise but running in the opposite direction.</td></tr>
</table>
</div>

### Flying start function

When flying start is enabled, parameter 1-71 Start Delay and parameter 1-72 Start Function have no function. When options [1] Enableand [2] Enabled always  are enabled, parameter 1-58 Flying Start Test Pulses Current and 1-59 Flying Start Test Pulses Frequency are used to specify conditions for flying start. For flying start version 2, option [11] to [14]are specific to asynchronous motor (induction motor) in VVC+ up to 132 Hz output frequency. These options provide a faster, more reliable, and robust flying start. When parameter 1-73 Flying Start is enabled, parameter 1-71 Start Delay has no function.

### 1-73 Flying Start

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

NOTE: This function is not recommended for hoisting applications. For power levels above 55 kW, flux mode must be used to achieve the best performance.

NOTE: To obtain the best flying start performance, the advanced motor data, parameter 1-30 Stator Resistance (Rs) to parameter 1-35 Main Reactance (Xh), must be correct.

This function makes it possible to catch a freely spinning motor, for example, coasted because of mains dropout. When parameter 1-73 Flying Start is enabled, parameter 1-71 Start Delay has no function. Search direction for flying start is linked to the setting in parameter 4-10 Motor Speed Direction. [0] Clockwise: Flying start searches in clockwise direction. If not successful, a DC brake is carried out. [2] Both

<span id="page-114"></span>

Directions: The flying start first searches in the direction determined by the last reference (direction). If the speed is not found, flying start searches in the other direction. If not successful, a DC brake activates in the time set in parameter 2-02 DC Braking Time. Start then takes place from 0 Hz.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Disabled</td><td>No function.</td></tr>
<tr><td>[1]</td><td>Enabled</td><td>Enable after coast.</td></tr>
<tr><td>[2]</td><td>Enabled always</td><td>Enable at every start.</td></tr>
<tr><td>[3]</td><td>Enabled ref. dir.</td><td>Enable after coast, search in reference direction only.</td></tr>
<tr><td>[4]</td><td>Enab. always ref. dir.</td><td>Enable at every start, search in reference direction only.</td></tr>
<tr><td>[11]</td><td>v2 Enabled</td><td>Enable flying start version 2, after coast.</td></tr>
<tr><td>[12]</td><td>v2 Enabled Always</td><td>Enable flying start version 2, at every start.</td></tr>
<tr><td>[13]</td><td>v2 Enabled Ref. Dir.</td><td>Enable flying start version 2, after coast, search in reference direction only.</td></tr>
<tr><td>[14]</td><td>v2 Enab. Alw. Ref. Dir.</td><td>Enable flying start version 2, OK at every start, search in reference direction only.</td></tr>
</table>
</div>

### 1-74 Start Speed [RPM]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 600 RPM</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>67</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set a motor start speed. After the start signal, the output speed leaps to set value. Set the start function in parameter 1-72 Start Function to [3] Start speed cw, [4] Horizontal operation, or [5] VVC+ /Flux clockwise, and set a start delay time in parameter 1-71 Start Delay.

### 1-75 Start Speed [HZ]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 500.0 Hz</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter can be used for hoist applications (cone rotor). Set a motor start speed. After the start signal, the output speed leaps to the set value. Set the start function in parameter 1-72 Start Function to [3] Start speed cw, [4] Horizontal operation, or [5] VVC+/Flux clockwise, and set a start delay time in parameter 1-71 Start Delay.

### 1-76 Start Current

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 A</td><td><strong>Parameter type:</strong></td><td>Range, 0 - par. 1-24 A</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Some motors, for example cone rotor motors, need extra current/starting speed to disengage the rotor. To obtain this boost, set the required current in parameter 1-76 Start Current. Set parameter 1-74 Start Speed [RPM]. Set parameter 1-72 Start Function to [3] Start speed cw or [4] Horizontal operation, and set a start delay time in parameter 1-71 Start Delay. This parameter can be used for hoist applications (cone rotor).

<span id="page-115"></span>
