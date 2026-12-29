# 6.3.7 1-6* Load Depend. Setting

NOTE:

The following parameters are only available in FC 302:

- Parameter 1-66 Min. Current at Low Speed l Parameter 1-67 Load Type

- Parameter 1-68 Motor Inertia

- Parameter 1-69 System Inertia

### 1-60 Low Speed Load Compensation

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>100%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 300%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the % value to compensate voltage in relation to load when the motor is running at low speed and obtain the optimum U/f characteristic. The motor size determines the frequency range within which this parameter is active.

![](../../_img/p0108-11.png){width=703px}

**Figure 39: Changeover**

<span id="page-109"></span>

### 1-61 High Speed Load Compensation

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>100%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 300%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: Parameter 1-61 High Speed Load Compensation only has effect when parameter 1-10 Motor Construction = [0] Asynchron.

Enter the % value to compensate voltage in relation to load when the motor is running at high speed and obtain the optimum U/f characteristic. The motor size determines the frequency range within which this parameter is active.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Motor size</strong></th><th><strong>Changeover</strong></th></tr>
<tr><td>0.25–7.5 kW</td><td>&gt;10 Hz</td></tr>
<tr><td>11–45 kW</td><td>&gt;5 Hz</td></tr>
<tr><td>55–maximum powerHz size kW</td><td>&gt;3–4</td></tr>
</table>
</div>

### 1-62 Slip Compensation

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, -500 - 500%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the % value for slip compensation to compensate for tolerances in the value of nM,N. Slip compensation is calculated automatically, that is on the basis of the nominal motor speed nM,N. This function is not active when parameter 1-00 Configuration Mode is set to [1] Speed closed loop or [2] Torque torque control with speed feedback or when parameter 1-01 Motor Control Principle is set to [0] U/f.

### 1-63 Slip Compensation Time Constant

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0.05 - 5 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: Parameter 1-63 Slip Compensation Time Constant only has effect when parameter 1-10 Motor Construction = [0] Asynchron.

Enter the slip compensation reaction speed. A high value results in slow reaction, and a low value results in quick reaction. If lowfrequency resonance problems arise, use a longer time setting.

### 1-64 Resonance Damping

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 1000%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<span id="page-110"></span>

NOTE: Parameter 1-64 Resonance Damping has no effect when parameter 1-10 Motor Construction = [1] PM, nonsalient SPM.

Enter the resonance damping value. Set parameter 1-64 Resonance Damping and parameter 1-65 Resonance Damping Time Constant to help eliminate high-frequency resonance problems. To reduce resonance oscillation, increase the value of parameter 1-64 Resonance Damping.

### 1-65 Resonance Damping Time Constant

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>5 ms</td><td><strong>Parameter type:</strong></td><td>Range, 1 - 50 ms</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: Parameter 1-65 Resonance Damping Time Constant only has effect when parameter 1-10 Motor Construction = [0] Asynchron.

Set parameter 1-64 Resonance Damping and parameter 1-65 Resonance Damping Time Constant to help eliminate high-frequency resonance problems. Enter the time constant that provides the best dampening.

### 1-66 Min. Current at Low Speed

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 1 - 200%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: If parameter 40-50 Flux Sensorless Model Shift is set to [0] Off, this parameter is ignored.

Enter the minimum motor current at low speed, see parameter 1-53 Model Shift Frequency. Increasing this current improves motor torque at low speed. Parameter 1-66 Min. Current at Low Speed is enabled when parameter 1-00 Configuration Mode is set to [0] Speed open loop only. The drive runs with constant current through motor for speeds below 10 Hz. For speeds above 10 Hz, the motor flux model in the drive controls the motor. Parameter 4-16 Torque Limit Motor Mode and/or parameter 4-17 Torque Limit Generator Mode automatically adjust parameter 1-66 Min. Current at Low Speed. The parameter with the highest value adjusts parameter 1-66 Min. Current at Low Speed. The current setting in parameter 1-66 Min. Current at Low Speed is composed of the torque generating current and the magnetizing current. **Example:** Set parameter 4-16 Torque Limit Motor Mode to 100% and set parameter 4-17 Torque Limit Generator Mode to 60%. Parameter 1-66 Min. Current at Low Speed automatically adjusts to about 127%, depending on the motor size.

### 1-67 Load Type

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default setting:</strong></td><td>[0] Passive load</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<span id="page-111"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Passive load</td><td>For conveyors, fans, and pump applications.</td></tr>
<tr><td>[1]</td><td>Active load</td><td>For hoisting applications. This option allows the drive to ramp<br>up at 0 RPM. When [1] Active Load is selected, set parameter<br>1-66 Min. Current at Low Speed to a level which corresponds to maximum torque.</td></tr>
</table>
</div>

### 1-68 Motor Inertia

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 kgm</td><td><strong>Parameter type:</strong></td><td>Range, 0.0000 - 10000.0000 kgm<sup>2</sup></td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-4</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Enter the motor inertia to obtain an improved torque readout and therefore a better estimate of the mechanical torque on the shaft. Available in flux control principle only.

### 1-69 System Inertia

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0000 - 10000.0000 kgm<sup>2</sup></td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-4</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

NOTE: This parameter cannot be adjusted while the motor is running.

The system inertia and parameter 7-08 Speed PID Feed Forward Factor are used to calculate acceleration feed forward for the speed PID controller. Automatic measurement of system inertia and setting of this parameter are activated by setting the parameter to 0. System inertia is calculated after the 1st running cycle with sufficient data and the parameter is automatically set after stop. The function is only active when parameter 1-01 Motor Control Principle is set to [2] Flux Sensorless or [3] Flux w/motor feedb. Accelerate to at least model shift frequency (parameter 1-53 Model Shift Frequency) + 10 Hz and decelerate to produce a result. Measurement is possible in both speed, position, or synchronization mode.
