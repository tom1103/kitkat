# 6.3.5 1-3* Adv. Motor Data

NOTE:

The following parameters are only available in FC 302:

- Parameter 1-37 d-axis Inductance (Ld)

- Parameter 1-38 q-axis Inductance (Lq)

- Parameter 1-40 Back EMF at 1000 RPM

- Parameter 1-44 d-axis Inductance Sat. (LdSat)

- Parameter 1-45 q-axis Inductance Sat. (LqSat)

- Parameter 1-45 q-axis Inductance Sat. (LqSat)

This parameter group contains parameters related to:

- Motor nameplate load compensations.

- Application load type.

- Electronic brake function for quick stop/hold of the motor.

Ensure that the motor data in parameter 1-30 Stator Resistance (Rs) to parameter 1-39 Motor Poles matches the motor. The default settings are based on standard motor values. If the motor parameters are not set correctly, a malfunction of the drive system may occur. If the motor data is unknown, running an AMA (automatic motor adaptation) is recommended. See parameter 1-29 Automatic Motor Adaptation (AMA).

Parameter groups 1-3* Adv. Motor Data and 1-4* Adv. Motor Data II cannot be adjusted while the motor is running.

- NOTE: A simple check of the X1+Xh sum value is to divide the line-to-line motor voltage by the √3 and divide this value by the motor no-load current. [VL-L/√3]/INL = X1+Xh. To magnetize the motor properly, these values are important. For highpole motors, it is highly recommended to perform this check.

![](../../_img/p0096-18.png){width=682px}

**Figure 32: Motor Equivalent Diagram of an Induction Motor**

### 1-30 Stator Resistance (Rs)

**Default value:** Size related **Parameter type:**

<span id="page-97"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-4</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Set the line-to-common stator resistance value. Enter the value from a motor datasheet or perform an AMA on a cold motor.

NOTE: This parameter cannot be adjusted while the motor is running.

NOTE: The parameter value is updated after each torque calibration if option [3] 1st start with store or option [4] Every start with store is selected in parameter 1-47 Torque Calibration.

### 1-31 Rotor Resistance (Rr)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0.0100 - 100.0000 Ohm</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-4</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

NOTE: Parameter 1-31 Rotor Resistance (Rr) has no effect when parameter 1-10 Motor Construction is set to [1] PM, nonsalient SPM, [2] PM, salient IPM, [5] SynRM, and [6] PMaSynRM.

Set the rotor resistance value Rr to improve shaft performance using 1 of these methods:

- Run an AMA on a cold motor. The drive measures the value from the motor. All compensations are reset to 100%.

- Enter the Rr value manually. Obtain the value from the motor supplier.

- Use the Rr default setting. The drive establishes the setting based on the motor nameplate data.

### 1-33 Stator Leakage Reactance (X1)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0.0400 - 400.0000 Ohm</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-4</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

NOTE: This parameter is only relevant for induction motors.

Set the stator leakage reactance of the motor using 1 of these methods:

- Run an AMA on a cold motor. The drive measures the value from the motor.

- Enter the X1 value manually. Obtain the value from the motor supplier.

- Use the X1 default setting. The drive establishes the setting based on the motor nameplate data.

NOTE: The parameter value is updated after each torque calibration if option [3] 1st start with store or option [4] Every start with store is selected in parameter 1-47 Torque Calibration.

### 1-34 Rotor Leakage Reactance (X2)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0.0400 - 400.0000 Ohm</td></tr>
</table>
</div>

<span id="page-98"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-4</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

NOTE: This parameter is only relevant for induction motors.

Set the rotor leakage reactance of the motor using 1 of these methods:

- Run an AMA on a cold motor. The drive measures the value from the motor.

- Enter the X2 value manually. Obtain the value from the motor supplier.

- Use the X2 default setting. The drive establishes the setting based on the motor nameplate data.

NOTE: The parameter value is updated after each torque calibration if option [3] 1st start with store or option [4] Every start with store is selected in parameter 1-47 Torque Calibration.

### 1-35 Main Reactance (Xh)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 1.0000 - 10000.0000 [Ohm]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-4</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

NOTE: This parameter cannot be adjusted while the motor is running.

NOTE: Parameter 1-35 Main Reactance (Xh) has no effect when parameter 1-10 Motor Construction is set to [1] PM, nonsalient SPM.

Set the main reactance of the motor using 1 of these methods:

- Run an AMA on a cold motor. The drive measures the value from the motor.

- Enter the Xh value manually. Obtain the value from the motor supplier.

- Use the Xh default setting. The drive establishes the setting based on the motor nameplate data.

NOTE: The parameter value is updated after each torque calibration if option [3] 1st start with store or option [4] Every start with store is selected in parameter 1-47 Torque Calibration.

### 1-36 Iron Loss Resistance (Rfe)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 10000.000 Ohm</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

<span id="page-99"></span>

Enter the equivalent iron loss resistance (RFe) value to compensate for iron loss in the motor. The RFe value cannot be found by performing an AMA. The RFe value is especially important in torque control applications. If RFe is unknown, leave parameter 1-36 Iron Loss Resistance (Rfe) on default setting.

### 1-37 d-axis Inductance (Ld)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0.1 mH</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 1000.0 mH</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

NOTE: This parameter is only active when parameter 1-10 Motor Construction is set to [1] PM, non-salient SPM.

Enter line-to-common direct axis inductance of the permanent magnet motor. Obtain the value from the permanent magnet motor datasheet.

For induction motors, stator resistance and d-axis inductance values are normally described in technical specifications as between line and common (star point). For PM motors, they are typically described in technical specifications as between line to line. PM motors are typically built for star connection.

**Table 14: Parameters Related to PM Motors**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter</strong></th><th><strong>Function</strong></th></tr>
<tr><td>Parameter 1-30 Stator Resistance (Rs) (line to common)</td><td>This parameter gives stator winding resistance (Rs) similar to in-duction motor stator resistance. The stator resistance is defined for line-to-common measurement. For line-to-line data, where sta-tor resistance is measured between any 2 lines, divide by 2.</td></tr>
<tr><td>Parameter 1-37 d-axis Inductance (Ld) (line to common)</td><td>This parameter gives direct axis inductance of the permanent magnet motor. The d-axis inductance is defined for phase-to-com-mon measurement. For line-to-line data, where stator resistance is measured between any 2 lines, divide by 2.</td></tr>
<tr><td>Parameter 1-40 Back EMF at 1000 RPM RMS (line-to-line value)</td><td>This parameter gives back EMF across the stator terminal of the permanent magnet motor at 1000 RPM mechanical speed specif-ically. It is defined between line-to-line and expressed in RMS value.</td></tr>
</table>
</div>

- NOTE: Motor manufacturers provide values for stator resistance (parameter 1-30 Stator Resistance (Rs)) and d-axis inductance (parameter 1-37 d-axis Inductance (Ld)) in technical specifications as between line and common (star point) or line between line. There is no general standard. The different setups of stator winding resistance and induction are shown in _illustration Stator Winding Setups_ . Danfoss AC drives always require the line-to-common value. The back EMF of a permanent magnet motor is defined as induced EMF developed across any of 2 phases of stator winding of a freerunning motor. Danfoss AC drives always require the line-to-line RMS value measured at 1000 RPM, mechanical speed of rotation, see _illustration Machine Parameter Definitions of Back EMF of PM Motors_ .

<span id="page-100"></span>

![](../../_img/p0100-01.png){width=682px}

*Figure 33: Stator Winding Setups*

![](../../_img/p0100-02.png){width=682px}

**Figure 34: Machine Parameter Definitions of Back EMF of PM Motors**

### 1-38 q-axis Inductance (Lq)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0.001 - 1000 mH</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-6</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Set the value of the q-axis inductance. See the motor datasheet.

### 1-39 Motor Poles

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 2 - 255</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Enter the number of motor poles. The number of motor poles is always an even number as it refers to the total number of poles, not pairs of poles.

<span id="page-101"></span>

**Table 15: Pole Number for Normal Speed Ranges**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Poles</strong></th><th><strong>~nn@50 Hz</strong></th><th><strong>~nn@60 Hz</strong></th></tr>
<tr><td>2</td><td>2700–2880</td><td>3520–3460</td></tr>
<tr><td>4</td><td>1350–1450</td><td>1625–1730</td></tr>
<tr><td>6</td><td>700–960</td><td>840–1153</td></tr>
</table>
</div>

<u>Table 15 shows the pole number for normal speed ranges of various motor types. Define motors designed for other frequencies</u> separately. The motor pole value is always an even number because it refers to the total pole number, nor pairs of poles. The drive created the initial setting of parameter 1-39 Motor Poles based on parameter 1-23 Motor Frequency and parameter 1-25 Motor Nominal Speed.

## 1-40 Back EMF at 1000 RPM

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 1 - 9000 V</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Conversion index:</strong></td><td>False</td></tr>
</table>
</div>

NOTE: This parameter is only active when parameter 1-10 Motor Construction is set to options that enable permanent magnet motors.

Set the nominal back EMF for the motor when running at 1000 RPM. Back EMF is the voltage generated by a permanent magnet motor when no drive is connected and the shaft is turned externally. Back EMF is normally specified for nominal motor speed or for 1000 RPM measured between 2 lines. If the value is not available for a motor speed of 1000 RPM, calculate the correct value as follows:

In an example where the voltage is 320 V and RPM is 1800, the back EMF at 1000 RPM is:

## 1-41 Motor Angle Offset

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Range, -32768 - 32767</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: This parameter is only active when parameter 1-10 Motor Construction is set to [1] PM, non-salient SPM (permanent magnet motor).

Enter the correct offset angle between the PM motor and the index position (single-turn) of the attached encoder or resolver. The value range of 0-32768 corresponds to 0–2 x pi (radians). To obtain the offset angle value: After drive start-up, apply DC hold and enter the value of parameter 16-20 Motor Angle into this parameter.

## 1-44 d-axis Inductance Sat. (LdSat)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0.001 - 1000 mH</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-6</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

<span id="page-102"></span>

This parameter corresponds to the inductance saturation of Ld. Ideally, this parameter has the same value as parameter 1-37 d-axis Inductance (Ld). If the motor supplier provides an induction curve, enter the induction value at 200% of the nominal value.

## 1-45 q-axis Inductance Sat. (LqSat)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0.001 - 1000 mH</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-6</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

This parameter corresponds to the inductance saturation of Lq. Ideally, this parameter has the same value as parameter 1-38 q-axis Inductance (Lq). If the motor supplier provides an induction curve, enter the induction value at 200% of the nominal value.

## 1-46 Position Detection Gain

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 20 - 200%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Adjusts the amplitude of the test pulse during position detection at start. Adjust this parameter to improve the position measurement.

## 1-47 Torque Calibration

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Use this parameter to optimize the torque estimate in the full speed range. The estimated torque is based on the shaft power, Pshaft = Pm - Rs x I<sup>2</sup> . Make sure that the Rs value is correct. The Rs value in this formula is equal to the power loss in the motor, the cable, and the drive. When this parameter is active, the drive calculates the Rs value during power-up, ensuring the optimal torque estimate and optimal performance. Use this feature in cases when it is not possible to adjust parameter 1-30 Stator Resistance (Rs) on each drive to compensate for the cable length, drive losses, and the temperature deviation on the motor.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Off</td><td></td></tr>
<tr><td>[1]</td><td>1st start after pwr-up</td><td>Calibrates at the 1st start-up after power-up and keeps this value until reset by a power cycle.</td></tr>
<tr><td>[2]</td><td>Every start</td><td>Calibrates at every start-up, compensating for a possible change in motor temperature since last start-up. The value is reset after a power cycle.</td></tr>
<tr><td>[3]</td><td>1st start with store</td><td>The drive calibrates the torque at the 1st start-up after power-up. This option is used to update motor parameters:<br>• Parameter 1-30 Stator Resistance (Rs).<br>• Parameter 1-33 Stator Leakage Reactance (X1).<br>• Parameter 1-34 Rotor Leakage Reactance (X2).<br>• Parameter 1-37 d-axis Inductance (Ld).</td></tr>
</table>
</div>

<span id="page-103"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[4]</td><td>Every start with store</td><td>The drive calibrates the torque at every start-up, compensating for a possible change in motor temperature since last start-up. This option is used to update motor parameters:<br>• Parameter 1-30 Stator Resistance (Rs).<br>• Parameter 1-33 Stator Leakage Reactance (X1).<br>• Parameter 1-34 Rotor Leakage Reactance (X2).<br>• Parameter 1-37 d-axis Inductance (Ld).</td></tr>
<tr><td>[5]</td><td>1st start check motor</td><td>NOTE: This option is only available for FC 302.</td></tr>
<tr><td>[6]</td><td>Every st. check motor</td><td>NOTE: This option is only available for FC 302.</td></tr>
</table>
</div>

## 1-48 d-axis Inductance Sat. Point

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 1 - 500%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: Run an AMA to set the value of this parameter. Edit the value manually only when the application requires a value other than determined by AMA.

Select the d-axis inductance saturation point. The drive uses this value to optimize the performance of SynRM motors. Select the value that matches the point where the inductance equals the mean value of parameter 1-37 d-axis Inductance (Ld) and parameter 1-44 d-axis Inductance Sat. (LdSat), as percentage of nominal current.

## 1-49 q-axis Inductance Sat. Point

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 1 - 500%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

NOTE: Run an AMA to set the value of this parameter. Edit the value manually only when the application requires a value other than determined by AMA.

Enter the q-axis inductance saturation point. The drive uses this value to optimize the performance of IPM motors. Select the value that matches the point where the inductance equals the average value of parameter 1-38 q-axis Inductance (Lq) and parameter 1-45 q-axis Inductance Sat. (LqSat), as a percentage of nominal current.
