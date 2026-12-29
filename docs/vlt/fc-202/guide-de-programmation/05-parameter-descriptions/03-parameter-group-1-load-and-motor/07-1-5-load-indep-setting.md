# 5.3.7 1-5* Load Indep. Setting

### 1-50 Motor Magnetization at Zero Speed

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>100%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 300%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
</table>
</div>

![](../../_img/p0096-12.png){width=701px}

<span id="page-97"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

**NOTE:** Parameter 1-50 Motor Magnetization at Zero Speed has no effect when parameter 1-10 Motor Construction = [1] PM, nonsalient SPM.

Use this parameter along with parameter 1-51 Min Speed Normal Magnetizing [RPM] to obtain a different thermal load on the motor when running at low speed. Enter a value which is a percentage of the rated magnetizing current. If the setting is too low, the torque on the motor shaft may be reduced.

![](../../_img/p0097-04.png){width=682px}

**Figure 33: Motor Magnetization**

### 1-51 Min Speed Normal Magnetising [RPM]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 10 - 300 RPM</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>67</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

**NOTE:** Parameter 1-51 Min Speed Normal Magnetising [RPM] has no effect when parameter 1-10 Motor Construction = [1] PM, non-salient SPM.

Set the required speed for normal magnetizing current. If the speed is set lower than the motor slip speed, parameter 1-50 Motor Magnetisation at Zero Speed and parameter 1-51 Min Speed Normal Magnetising [RPM] are of no significance. Use this parameter along with parameter 1-50 Motor Magnetisation at Zero Speed.

### 1-52 Min Speed Normal Magnetising [Hz]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0.3 - 10.0 Hz</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

**NOTE:** Parameter 1-52 Min Speed Normal Magnetising [Hz] has no effect when parameter 1-10 Motor Construction = [1] PM, non-salient SPM.

Set the required frequency for normal magnetizing current. If the frequency is set lower than the motor slip frequency, parameter 1-50 Motor Magnetisation at Zero Speed is inactive. Use this parameter along with parameter 1-50 Motor Magnetisation at Zero Speed.

### 1-53 Model Shift Frequency

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 4 - 45 Hz</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

![](../../_img/p0097-16.png){width=701px}

<span id="page-98"></span>

**Flux model shift:** Enter the frequency value for shifting between 2 models for determining motor speed. Select the value based on settings in parameter 1-00 Configuration Mode and parameter 1-01 Motor Control Principle. There are the following options:

- Shift between variable current mode and flux model 2.

- No shift between models at low speed if parameter 40-50 Flux Sensorless Model Shift is set to option _[0] Off_ .

**Variable current - flux model - sensorless:** This model is used when parameter 1-00 Configuration Mode is set to _[0] Speed open loop_ and parameter 1-01 Motor Control Principle is set to _[2] Flux sensorless_ . In speed open loop in flux mode, the speed is determined from the current measurement. Below fnorm x 0.1, the drive runs on a variable current model. Above fnorm x 0.125 the drive runs on a flux model.

![](../../_img/p0098-06.png){width=683px}

**Figure 34: Parameter 1-00 Configuration Mode = [0] Speed Open Loop, Parameter 1-01 Motor Control Principle = [2] Flux Sensorless**

### 1-54 Voltage Reduction in Fieldweakening

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 V</td><td><strong>Parameter type:</strong></td><td>Range, -50 - 100 V</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The value of this parameter reduces the maximum voltage available for the flux of the motor in field weakening, providing more voltage for torque. Increasing the value increases the risk of stalling at high speed. When reducing the voltage below 0, the output voltage is increased and at some point the current controller is forced into "Voltage Limit".

### 1-55 U/f Characteristic - U

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Array [6]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the voltage at each frequency point to manually form a U/f characteristic matching the motor. The frequency points are defined in parameter 1-56 U/f Characteristic - F. This parameter is an array parameter [0-5] and is only accessible when parameter 1-01 Motor Control Principle is set to [0] U/f.

### 1-56 U/f Characteristic - F

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Array [6]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<span id="page-99"></span>

Enter the frequency points to form a U/f characteristic manually matching the motor. The voltage at each point is defined in parameter 1-55 U/f Characteristic - U. This parameter is an array parameter [0–5] and is only accessible when parameter 1-01 Motor Control Principle is set to [0] U/f.

![](../../_img/p0099-02.png){width=682px}

**Figure 35: U/f Characteristic**

### 1-58 Flying Start Test Pulses Current

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 200%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

**NOTE:** This parameter is only available in VVC+.

**NOTE:** This parameter is active when parameter 1-73 Flying Start is enabled.

Sets the current level for the flying start test pulses that are used to detect the motor direction. 100% means Im,n. Adjust the value to be high enough to avoid noise influence, but low enough to avoid affecting the accuracy (current must be able to drop to 0 before the next pulse). Reduce the value to reduce the generated torque. Default is 30% for asynchronous motors. For permanent magnet motors, the default may vary, but a general setting of 20% is recommended. For adjusting permanent magnet motors, the value tunes for back EMF and d-axis inductance of the motor.

### 1-59 Flying Start Test Pulses

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 500%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

The parameter is active when parameter 1-73 Flying Start is enabled. The value range and function depend on parameter 1-10 Motor Construction: [0] Asynchron: [0-500%] Control the percentage of the frequency for the pulses used to detect the motor direction. Increasing this value reduces the generated torque. In this mode, 100% means 2 times the slip frequency. [1] PM non salient and [2] PM, salient IPM: [0-10%] This parameter defines the motor speed (in % of nominal motor speed) below which the parking function (see parameter 2-06 Parking Current and parameter 2-07 Parking Time) becomes active. This parameter is only active when parameter 1-70 Start Mode is set to [1] Parking and only after starting the motor.

<span id="page-100"></span>
