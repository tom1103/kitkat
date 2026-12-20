# 6.3.7 1-6* Load Depend. Setting

NOTE:

The following parameters are only available in FC 302:

- Parameter 1-66 Min. Current at Low Speed l Parameter 1-67 Load Type

- Parameter 1-68 Motor Inertia

- Parameter 1-69 System Inertia

### 1-60 Low Speed Load Compensation

|**Default value:**|100%|**Parameter type:**|Range, 0 - 300%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int16|**Change during operation:**|True|

Enter the % value to compensate voltage in relation to load when the motor is running at low speed and obtain the optimum U/f characteristic. The motor size determines the frequency range within which this parameter is active.

![](../../_img/p0108-11.png){width=703px}

**Figure 39: Changeover**

<span id="page-109"></span>

### 1-61 High Speed Load Compensation

|**Default value:**|100%|**Parameter type:**|Range, 0 - 300%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int16|**Change during operation:**|True|

NOTE: Parameter 1-61 High Speed Load Compensation only has effect when parameter 1-10 Motor Construction = [0] Asynchron.

Enter the % value to compensate voltage in relation to load when the motor is running at high speed and obtain the optimum U/f characteristic. The motor size determines the frequency range within which this parameter is active.

|**Motor size**|**Changeover**|
|---|---|
|0.25–7.5 kW|>10 Hz|
|11–45 kW|>5 Hz|
|55–maximum powerHz size kW|>3–4|

### 1-62 Slip Compensation

|**Default value:**|Size related|**Parameter type:**|Range, -500 - 500%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int16|**Change during operation:**|True|

Enter the % value for slip compensation to compensate for tolerances in the value of nM,N. Slip compensation is calculated automatically, that is on the basis of the nominal motor speed nM,N. This function is not active when parameter 1-00 Configuration Mode is set to [1] Speed closed loop or [2] Torque torque control with speed feedback or when parameter 1-01 Motor Control Principle is set to [0] U/f.

### 1-63 Slip Compensation Time Constant

|**Default value:**|Size related|**Parameter type:**|Range, 0.05 - 5 s|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|True|

NOTE: Parameter 1-63 Slip Compensation Time Constant only has effect when parameter 1-10 Motor Construction = [0] Asynchron.

Enter the slip compensation reaction speed. A high value results in slow reaction, and a low value results in quick reaction. If lowfrequency resonance problems arise, use a longer time setting.

### 1-64 Resonance Damping

|**Default value:**|Size related|**Parameter type:**|Range, 0 - 1000%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

<span id="page-110"></span>

NOTE: Parameter 1-64 Resonance Damping has no effect when parameter 1-10 Motor Construction = [1] PM, nonsalient SPM.

Enter the resonance damping value. Set parameter 1-64 Resonance Damping and parameter 1-65 Resonance Damping Time Constant to help eliminate high-frequency resonance problems. To reduce resonance oscillation, increase the value of parameter 1-64 Resonance Damping.

### 1-65 Resonance Damping Time Constant

|**Default value:**|5 ms|**Parameter type:**|Range,|1 - 50 ms|
|---|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-3||
|**Data type:**|Uint8|**Change during operation:**|True||

NOTE: Parameter 1-65 Resonance Damping Time Constant only has effect when parameter 1-10 Motor Construction = [0] Asynchron.

Set parameter 1-64 Resonance Damping and parameter 1-65 Resonance Damping Time Constant to help eliminate high-frequency resonance problems. Enter the time constant that provides the best dampening.

### 1-66 Min. Current at Low Speed

|**Default value:**|Size related|**Parameter type:**|Range, 1 - 200%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

NOTE: If parameter 40-50 Flux Sensorless Model Shift is set to [0] Off, this parameter is ignored.

Enter the minimum motor current at low speed, see parameter 1-53 Model Shift Frequency. Increasing this current improves motor torque at low speed. Parameter 1-66 Min. Current at Low Speed is enabled when parameter 1-00 Configuration Mode is set to [0] Speed open loop only. The drive runs with constant current through motor for speeds below 10 Hz. For speeds above 10 Hz, the motor flux model in the drive controls the motor. Parameter 4-16 Torque Limit Motor Mode and/or parameter 4-17 Torque Limit Generator Mode automatically adjust parameter 1-66 Min. Current at Low Speed. The parameter with the highest value adjusts parameter 1-66 Min. Current at Low Speed. The current setting in parameter 1-66 Min. Current at Low Speed is composed of the torque generating current and the magnetizing current. **Example:** Set parameter 4-16 Torque Limit Motor Mode to 100% and set parameter 4-17 Torque Limit Generator Mode to 60%. Parameter 1-66 Min. Current at Low Speed automatically adjusts to about 127%, depending on the motor size.

### 1-67 Load Type

|**Default setting:**|[0] Passive load|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

<span id="page-111"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Passive load|For conveyors, fans, and pump applications.|
|[1]|Active load|For hoisting applications. This option allows the drive to ramp<br>up at 0 RPM. When[1] Active Loadis selected, set parameter<br>1-66 Min. Current at Low Speedto a level which corresponds to<br>maximum torque.|

### 1-68 Motor Inertia

|**Default value:**|0 kgm|**Parameter type:**|Range, 0.0000 - 10000.0000|
|---|---|---|---|
||||kgm<sup>2</sup>|
|**Setup:**|All setups|**Conversion index:**|-4|
|**Data type:**|Uint32|**Change during operation:**|False|

Enter the motor inertia to obtain an improved torque readout and therefore a better estimate of the mechanical torque on the shaft. Available in flux control principle only.

### 1-69 System Inertia

|**Default value:**|Size related|**Parameter type:**|Range, 0000 - 10000.0000 kgm<sup>2</sup>|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-4|
|**Data type:**|Uint32|**Change during operation:**|False|

NOTE: This parameter cannot be adjusted while the motor is running.

The system inertia and parameter 7-08 Speed PID Feed Forward Factor are used to calculate acceleration feed forward for the speed PID controller. Automatic measurement of system inertia and setting of this parameter are activated by setting the parameter to 0. System inertia is calculated after the 1st running cycle with sufficient data and the parameter is automatically set after stop. The function is only active when parameter 1-01 Motor Control Principle is set to [2] Flux Sensorless or [3] Flux w/motor feedb. Accelerate to at least model shift frequency (parameter 1-53 Model Shift Frequency) + 10 Hz and decelerate to produce a result. Measurement is possible in both speed, position, or synchronization mode.
