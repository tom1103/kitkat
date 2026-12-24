# 5.3.9 1-7* Start Adjustments

### 1-70 Start Mode

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the start-up mode. This is done to initialize the VVC+ control core for previously free-running motor. Both selections estimate the speed and angle. Active for PM and SynRM motors in VVC+ only.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Rotor detection|Estimates the electrical angle of the rotor and uses this as a<br>starting point. Standard selection for automation applications.|
|[1]|Parking|The parking function applies DC current across the stator winding<br>and rotates the rotor to electrical 0 position (typically selected for<br>HVAC applications). Parking current and time are configured in<br>parameter2-06 Parking Currentand parameter2-07 Parking Time.|
|[2]|Rotor det. w/parking|Combining rotor detection with the parking function.|
|[4]|Rotor detection II|Estimates the electrical angle of the rotor by sending out test<br>pulses. If the motor is restarted in less than 1.0 s, this function<br>does a 2nd measurement. If movement is detected, the start will<br>be delayed for maximum 10 s.|

### 1-71 Start Delay

|**Default value:**|00 s|**Parameter type:**|Range, 0 - 300 s|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Uint16|**Change during operation:**|True|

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

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Disabled|No function.|
|[1]|Enabled|Enable after coast.|
|[2]|Enabled always|Enable at every start.|
|[3]|Enabled ref. dir.|Enable after coast, search in reference direction only.|
|[4]|Enab. always ref. dir.|Enable at every start, search in reference direction only.|
|[11]|v2 Enabled|Enable flying start version 2, after coast.|
|[12]|v2 Enabled Always|Enable flying start version 2, at every start.|
|[13]|v2 Enabled Ref. Dir.|Enable flying start version 2, after coast, search in reference<br>direction only.|
|[14]|v2 Enab. Alw. Ref. Dir.|Enable flying start version 2, OK at every start, search in reference<br>direction only.|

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

|**Default value:**|Size related|**Parameter type:**|Range, 0 - par. 4-13 Motor|
|---|---|---|---|
||||Speed High Limit [RPM]|
|**Setup:**|All setups|**Conversion index:**|67|
|**Data type:**|Uint 16|**Change during operation:**|True|

- **NOTE:** Parameter 1-77 Compressor Start Max Speed [RPM] has no effect when parameter 1-10 Motor Construction = [1] PM, non-salient SPM.

The parameter enables high starting torque. This is a function where the current limit and torque limit are ignored during start of the motor. The time from the start signal is given, until the speed exceeds the speed set in this parameter, becomes a start-zone where the current limit and motoric torque limit is set to what is maximally possible for the drive/motor combination. This parameter is normally set to the same value as parameter 4-11 Motor Speed Low Limit [RPM]. When set to 0, the function is inactive. In this starting-zone, parameter 3-82 Starting Ramp Up Time is active to ensure extra acceleration during the start and to minimize the time where the motor is operated under the minimum speed for the application. The time without protection from the current limit and torque limit must not exceed the value set in parameter 1-79 Compressor Start Max Time to Trip. If the value in parameter 1-79 Compressor Start Max Time to Trip is exceeded, the drive trips with _alarm 18, Start failed_ . When this function is activated to get a fast start, parameter 1-86 Trip Speed Low [RPM] is also activated to protect the application from running below minimum motor speed, for example when in current limit. This function allows high starting torque and use of a fast starting ramp. To ensure the build-up of a high torque during the start, enter appropriate values for start delay/start speed/start current.

### 1-78 Compressor Start Max Speed [Hz]

|**Default value:**|Size related|**Parameter type:**|Range, 0 - par. 4-14 Motor|
|---|---|---|---|
||||Speed High Limit [Hz]|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Uint16|**Change during operation:**|True|

<span id="page-106"></span>

**NOTE:** Parameter 1-78 Compressor Start Max Speed [Hz] has no effect when parameter 1-10 Motor Construction = [1] PM, non-salient SPM.

The parameter enables high starting torque. This is a function where the current limit and torque limit are ignored during start of the motor. The time, from the start signal is given until the speed exceeds the speed set in this parameter, becomes a start-zone where the current limit and motoric torque limit is set to what is maximally possible for the drive/motor combination. This parameter is normally set to the same value as parameter 4-11 Motor Speed Low Limit [RPM]. When set to 0, the function is inactive. In this starting-zone, parameter 3-82 Starting Ramp Up Time is active instead of parameter 3-41 Ramp 1 Ramp Up Time to ensure extra acceleration during the start, and to minimize the time where the motor is operated under the minimum speed for the application. The time without protection from the current limit and torque limit must not exceed the value set in parameter 1-79 Compressor Start Max Time to Trip. If the value in parameter 1-79 Compressor Start Max Time to Trip is exceeded, the drive trips with _alarm 18, Start failed_ . When this function is activated to get a fast start, parameter 1-86 Trip Speed Low [RPM] is also activated to protect the application from running below minimum motor speed, for example when in current limit. This function allows high starting torque and use of a fast starting ramp. To ensure the build-up of a high torque during the start, enter appropriate values for start delay/start speed/start current.

### 1-79 Compressor Start Max Time to Trip

|**Default value:**|0 s|**Parameter type:**|Range, 0 - 3600.0 s|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Uint16|**Change during operation:**|True|

- **NOTE:** Parameter 1-79 Compressor Start Max Time to Trip has no effect when parameter 1-10 Motor Construction = [1] PM, non-salient SPM.

The time from the start signal is given until the speed exceeds the speed set in parameter 1-77 Compressor Start Max Speed [RPM] must not exceed the time set in the parameter. If the time set is exceeded, the drive trips with _alarm 18, Start failed_ . Any time set in parameter 1-71 Start Delay for use of a start function must be executed within the time limit.
