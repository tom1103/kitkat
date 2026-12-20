# 6.3.8 1-7* Start Adjustments

### 1-70 Start Mode

|**Default value:**|[0] Rotor detection|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the start-up mode. This is done to initialize the VVC+ control core for previously free-running motor. Both selections estimate the speed and angle. Active for PM and SynRM motors in VVC+ only.

<span id="page-112"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Rotor detection|Estimates the electrical angle of the rotor and uses this as a<br>starting point. Standard selection for automation applications.|
|[1]|Parking|The parking function applies DC current across the stator winding<br>and rotates the rotor to electrical 0 position (typically selected for<br>HVAC applications). Parking current and time are configured in<br>parameter2-06 Parking Currentand parameter2-07 Parking Time.|
|[2]|Rotor det. w/parking|Combining rotor detection with the parking function.|
|[4]|Rotor Detection II|Estimates the electrical angle of the rotor by sending out test<br>pulses. If the motor is restarted in less than 1.0 s, this function<br>does a second measurement. If movement is detected, the start<br>will be delayed for maximum 10 s.|

### 1-71 Start Delay

|**Default value:**|0 s|**Parameter type:**|Range, 0 - 25.5 s|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Uint8|**Change during operation:**|True|

This parameter refers to the start function selected in parameter 1-72 Start Function. Enter the time delay required before commencing acceleration.

### 1-72 Start Function

|**Default value:**|[2] Coast/delay time|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the start function during start delay. This parameter is linked to parameter 1-71 Start Delay.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|DC hold/delay time|Energize the motor with a DC hold current (parameter2-00 DC<br>Hold Current) during the start delay time.|
|[1]|DC brake/delay time|Energize the motor with a DC brake current (parameter2-01 DC<br>Brake Current) during the start delay time.|
|[2]*|Coast/delay time|Motor coasted during the start delay time (inverter off).|
|[3]|Start speed cw|Only possible with VVC+. Connect the function described in<br>parameter1-74 Start Speed [RPM]and parameter1-76 Start<br>Currentin the start delay time. Regardless of the value applied<br>by the reference signal, the output speed applies the setting of<br>the start speed in parameter1-74 Start Speed [RPM]or parameter<br>1-75 Start Speed [Hz], and the output current corresponds to<br>the setting of the start current in parameter1-76 Start Current.<br>This function is typically used in hoisting applications without<br>counterweight and especially in applications with a cone-motor<br>where the start is clockwise, followed by rotation in the reference<br>direction.|

<span id="page-113"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[4]|Horizontal operation|Only possible with VVC+. For obtaining the function described<br>in parameter1-74 Start Speed [RPM]and parameter1-76 Start<br>Current during the start delay time. The motor rotates in the<br>reference direction. If the reference signal equals 0, parameter<br>1-74 Start Speed [RPM]is ignored and the output speed equals 0.<br>The output current corresponds to the setting of the start current<br>in parameter1-76 Start Current.|
|[5]|VVC+/flux clockwise|For the function described in parameter1-74 Start Speed [RPM]<br>only. The start current is calculated automatically. This function<br>uses the start speed in the start delay time only. Regardless of<br>the value set by the reference signal, the output speed equals the<br>setting of the start speed in parameter1-74 Start Speed [RPM].<br>[3] Start speed/current clockwiseand[5] VVC+/Flux clockwise<br>are typically used in hoisting applications.[4] Start speed/current<br>in reference direction is particularly used in applications with<br>counterweight and horizontal movement.|
|[6]|Hoist mech. brake rel|For utilizing mechanical brake control functions (parameter2-24<br>Stop Delayto parameter2-28 Gain Boost Factor). This parameter<br>is only active in flux control principle, in a mode with motor<br>feedback or sensorless mode.|
|[7]|VVC+/flux counter-cw|Same function as in[5] VVC+/flux clockwisebut running in the<br>opposite direction.|

### Flying start function

When flying start is enabled, parameter 1-71 Start Delay and parameter 1-72 Start Function have no function. When options [1] Enableand [2] Enabled always  are enabled, parameter 1-58 Flying Start Test Pulses Current and 1-59 Flying Start Test Pulses Frequency are used to specify conditions for flying start. For flying start version 2, option [11] to [14]are specific to asynchronous motor (induction motor) in VVC+ up to 132 Hz output frequency. These options provide a faster, more reliable, and robust flying start. When parameter 1-73 Flying Start is enabled, parameter 1-71 Start Delay has no function.

### 1-73 Flying Start

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|

NOTE: This function is not recommended for hoisting applications. For power levels above 55 kW, flux mode must be used to achieve the best performance.

NOTE: To obtain the best flying start performance, the advanced motor data, parameter 1-30 Stator Resistance (Rs) to parameter 1-35 Main Reactance (Xh), must be correct.

This function makes it possible to catch a freely spinning motor, for example, coasted because of mains dropout. When parameter 1-73 Flying Start is enabled, parameter 1-71 Start Delay has no function. Search direction for flying start is linked to the setting in parameter 4-10 Motor Speed Direction. [0] Clockwise: Flying start searches in clockwise direction. If not successful, a DC brake is carried out. [2] Both

<span id="page-114"></span>

Directions: The flying start first searches in the direction determined by the last reference (direction). If the speed is not found, flying start searches in the other direction. If not successful, a DC brake activates in the time set in parameter 2-02 DC Braking Time. Start then takes place from 0 Hz.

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

### 1-74 Start Speed [RPM]

|**Default value:**|Size related|**Parameter type:**|Range, 0 - 600 RPM|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|67|
|**Data type:**|Uint16|**Change during operation:**|True|

Set a motor start speed. After the start signal, the output speed leaps to set value. Set the start function in parameter 1-72 Start Function to [3] Start speed cw, [4] Horizontal operation, or [5] VVC+ /Flux clockwise, and set a start delay time in parameter 1-71 Start Delay.

### 1-75 Start Speed [HZ]

|**Default value:**|Size related|**Parameter type:**|Range, 0 - 500.0 Hz|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Uint16|**Change during operation:**|True|

This parameter can be used for hoist applications (cone rotor). Set a motor start speed. After the start signal, the output speed leaps to the set value. Set the start function in parameter 1-72 Start Function to [3] Start speed cw, [4] Horizontal operation, or [5] VVC+/Flux clockwise, and set a start delay time in parameter 1-71 Start Delay.

### 1-76 Start Current

|**Default value:**|0 A|**Parameter type:**|Range, 0 - par. 1-24 A|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint32|**Change during operation:**|True|

Some motors, for example cone rotor motors, need extra current/starting speed to disengage the rotor. To obtain this boost, set the required current in parameter 1-76 Start Current. Set parameter 1-74 Start Speed [RPM]. Set parameter 1-72 Start Function to [3] Start speed cw or [4] Horizontal operation, and set a start delay time in parameter 1-71 Start Delay. This parameter can be used for hoist applications (cone rotor).

<span id="page-115"></span>
