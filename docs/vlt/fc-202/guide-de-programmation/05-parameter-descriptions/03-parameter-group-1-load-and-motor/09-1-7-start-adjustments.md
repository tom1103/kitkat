# 5.3.9 1-7* Start Adjustments

### 1-70 Start Mode

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the start-up mode. This is done to initialize the VVC+ control core for previously free-running motor. Both selections estimate the speed and angle. Active for PM and SynRM motors in VVC+ only.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Rotor detection</td><td>Estimates the electrical angle of the rotor and uses this as a starting point. Standard selection for automation applications.</td></tr>
<tr><td>[1]</td><td>Parking</td><td>The parking function applies DC current across the stator winding and rotates the rotor to electrical 0 position (typically selected for HVAC applications). Parking current and time are configured in parameter 2-06 Parking Current and parameter 2-07 Parking Time.</td></tr>
<tr><td>[2]</td><td>Rotor det. w/parking</td><td>Combining rotor detection with the parking function.</td></tr>
<tr><td>[4]</td><td>Rotor detection II</td><td>Estimates the electrical angle of the rotor by sending out test pulses. If the motor is restarted in less than 1.0 s, this function does a 2nd measurement. If movement is detected, the start will be delayed for maximum 10 s.</td></tr>
</table>
</div>

### 1-71 Start Delay

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>00 s</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 300 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the time delay between the start command and the time when the drive supplies the power to the motor. This parameter refers to the start function selected in parameter 1-72 Start Function. Enter the time delay required before commencing acceleration.

<span id="page-104"></span>

### 1-72 Start Function

|**Default value:**|[2] Coast|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|
|Select the start functi<br>**Option**|on during start delay. This parameter<br>**Name**|is linked to parameter1-71 Start Delay.<br>**Description**||
|[0]|DC hold/motor preheat|Energize the motor with a DC h<br>Hold Current) during the start d|old current (parameter2-00 DC<br>elay time.|
|[2]*|Coast|Motor coasted during the start|delay time (inverter off).|
|**1-73 Flying Start**||||
|**Default value:**|–|**Parameter type:**|Option|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|

**NOTE:** This function is not recommended for hoisting applications. For power levels above 55 kW, flux mode must be used to achieve the best performance.

**NOTE:** To obtain the best flying start performance, the advanced motor data, parameter 1-30 Stator Resistance (Rs) to parameter 1-35 Main Reactance (Xh), must be correct.

This function makes it possible to catch a freely spinning motor, for example, coasted because of mains dropout. When parameter 1-73 Flying Start is enabled, parameter 1-71 Start Delay has no function. Search direction for flying start is linked to the setting in parameter 4-10 Motor Speed Direction. [0] Clockwise: Flying start searches in clockwise direction. If not successful, a DC brake is carried out. [2] Both Directions: The flying start first searches in the direction determined by the last reference (direction). If the speed is not found, flying start searches in the other direction. If not successful, a DC brake activates in the time set in parameter 2-02 DC Braking Time. Start then takes place from 0 Hz.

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

<span id="page-105"></span>

The flying-start function used for PM motors is based on an initial parameter speed estimation. The speed is always estimated as the 1st thing after an active start signal is given. Based on the setting of 1-70 Start Mode, the following happens:

Parameter 1-70 Start Mode = [0] Rotor Detection: If the speed estimate appears as greater than 0 Hz, the drive catches the motor at that speed and resumes normal operation. Otherwise, the drive estimates the rotor position and starts normal operation from there.

Parameter 1-70 Start Mode = [1] Parking: A speed estimate lower than the setting in parameter 1-59 Flying Start Test Pulses Frequency engages the parking function (see parameter 2-06 Parking Current and parameter 2-07 Parking Time). Otherwise, the drive catches the motor at that speed and resumes normal operation. Refer to the description of parameter 1-70 Start Mode for recommended settings.

Current limitations of the flying-start principle used for PM motors:

- The speed range is up to 100% nominal speed or the field weakening speed (whichever is lowest).

- PMSM with high back EMF (>300 VLL(rms)) and high-winding inductance (>10 mH) needs more time for reducing short-circuit current to 0 and may be susceptibe to error in estimation.

- Current testing limited to a speed range up to 300 Hz. For certain units, the limit is 250 Hz; all 200–240 V units up to and including 2.2 kW (3.0 hp) and all 380–480 V units up to and including 4 kW (5.0 hp).

- Current testing limited to a machine power size up to 22 kW (30 hp).

- Prepared for salient-pole machine (IPMSM) but not yet verified on those types of machines.

- For high-inertia applications (that is, where the load inertia is more than 30 times larger than the motor inertia), use a brake resistor to avoid overvoltage trip during high-speed engagement of the flying-start function.

### 1-77 Compressor Start Max Speed [RPM]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - par. 4-13 Motor Speed High Limit [RPM]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>67</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint 16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

- **NOTE:** Parameter 1-77 Compressor Start Max Speed [RPM] has no effect when parameter 1-10 Motor Construction = [1] PM, non-salient SPM.

The parameter enables high starting torque. This is a function where the current limit and torque limit are ignored during start of the motor. The time from the start signal is given, until the speed exceeds the speed set in this parameter, becomes a start-zone where the current limit and motoric torque limit is set to what is maximally possible for the drive/motor combination. This parameter is normally set to the same value as parameter 4-11 Motor Speed Low Limit [RPM]. When set to 0, the function is inactive. In this starting-zone, parameter 3-82 Starting Ramp Up Time is active to ensure extra acceleration during the start and to minimize the time where the motor is operated under the minimum speed for the application. The time without protection from the current limit and torque limit must not exceed the value set in parameter 1-79 Compressor Start Max Time to Trip. If the value in parameter 1-79 Compressor Start Max Time to Trip is exceeded, the drive trips with _alarm 18, Start failed_ . When this function is activated to get a fast start, parameter 1-86 Trip Speed Low [RPM] is also activated to protect the application from running below minimum motor speed, for example when in current limit. This function allows high starting torque and use of a fast starting ramp. To ensure the build-up of a high torque during the start, enter appropriate values for start delay/start speed/start current.

### 1-78 Compressor Start Max Speed [Hz]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - par. 4-14 Motor Speed High Limit [Hz]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<span id="page-106"></span>

**NOTE:** Parameter 1-78 Compressor Start Max Speed [Hz] has no effect when parameter 1-10 Motor Construction = [1] PM, non-salient SPM.

The parameter enables high starting torque. This is a function where the current limit and torque limit are ignored during start of the motor. The time, from the start signal is given until the speed exceeds the speed set in this parameter, becomes a start-zone where the current limit and motoric torque limit is set to what is maximally possible for the drive/motor combination. This parameter is normally set to the same value as parameter 4-11 Motor Speed Low Limit [RPM]. When set to 0, the function is inactive. In this starting-zone, parameter 3-82 Starting Ramp Up Time is active instead of parameter 3-41 Ramp 1 Ramp Up Time to ensure extra acceleration during the start, and to minimize the time where the motor is operated under the minimum speed for the application. The time without protection from the current limit and torque limit must not exceed the value set in parameter 1-79 Compressor Start Max Time to Trip. If the value in parameter 1-79 Compressor Start Max Time to Trip is exceeded, the drive trips with _alarm 18, Start failed_ . When this function is activated to get a fast start, parameter 1-86 Trip Speed Low [RPM] is also activated to protect the application from running below minimum motor speed, for example when in current limit. This function allows high starting torque and use of a fast starting ramp. To ensure the build-up of a high torque during the start, enter appropriate values for start delay/start speed/start current.

### 1-79 Compressor Start Max Time to Trip

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 s</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 3600.0 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

- **NOTE:** Parameter 1-79 Compressor Start Max Time to Trip has no effect when parameter 1-10 Motor Construction = [1] PM, non-salient SPM.

The time from the start signal is given until the speed exceeds the speed set in parameter 1-77 Compressor Start Max Speed [RPM] must not exceed the time set in the parameter. If the time set is exceeded, the drive trips with _alarm 18, Start failed_ . Any time set in parameter 1-71 Start Delay for use of a start function must be executed within the time limit.
