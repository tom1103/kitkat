# 6.3.9 1-8* Stop Adjustments

The following parameter is only valid for FC 302:

l Parameter 1-83 Precise stop function

### 1-80 Function at Stop

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Coast</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the drive function after a stop command or after the speed is ramped down to the settings in parameter 1-81 Min Speed for Function at Stop [RPM].

**Table 16: Options Depending on Control**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th></th><th></th><th><strong>ASM</strong></th><th><strong>SPM</strong></th><th><strong>IPM</strong></th><th><strong>SynRM</strong></th></tr>
<tr><td>VVC+</td><td>Speed OL</td><td>All options</td><td>[0],[1],[5]</td><td>[0],[1],[5]</td><td>[0],[1],[5]</td></tr>
<tr><td>Flux OL</td><td>Speed OL</td><td>[0],[1],[2],[3],[5],[6]</td><td>[0],[1],[5]</td><td>[0],[1],[5]</td><td>–</td></tr>
<tr><td>Flux CL</td><td>Speed CL</td><td>All options</td><td>[0],[1],[5],[8]</td><td>[0],[1],[5],[8]</td><td>–</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Coast</td><td>Leaves the motor in free mode. The motor is disconnected from the drive.</td></tr>
<tr><td>[1]</td><td>DC hold</td><td>Energizes the motor with a DC hold current (see parameter 2-00 DC Hold Current).</td></tr>
<tr><td>[2]</td><td>Motor check</td><td>Checks if a motor has been connected. The interval for checking the motor can be defined in parameter 4-49 Motor Check Time Interval.</td></tr>
</table>
</div>

<span id="page-116"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[3]</td><td>Premagnetizing</td><td>Builds up a magnetic field while the motor is stopped. This magnetic field allows the motor to produce torque quickly<br>at subsequent start commands (induction motors only). This premagnetizing function does not help the 1st start command. Two different solutions are available to premagnetize the device for the 1st start command:<br>• Start the drive with a 0 RPM reference and wait 2–4 rotor time constants before increasing the speed reference.<br>• Use the start delay with DC hold:<br>Set parameter 1-71 Start Delay to the required premagnetizing time (2–4 rotor time constants). See the time constants description further in this section. Set parameter 1-72 Start Function to either [0] DC hold or [1] DC Brake. Set the DC hold or DC brake current magnitude (parameter 2-00 DC Hold Current or parameter 2-01 DC Brake Current) to be equal to Ipre-mag = Unom/(1.73 x Xh).<br>Sample rotor time constants = (Xh+X2)/(6.3 x Freqnom x Rr)<br>• 1 kW = 0.2 s<br>• 10 kW = 0.5 s<br>• 100 kW = 1.7 s<br>• 1000 kW = 2.5 s</td></tr>
<tr><td>[4]</td><td>DC voltage U0</td><td>When the motor is stopped, parameter 1-55 U/f Characteristic - U [0] defines the voltage at 0 Hz.</td></tr>
<tr><td>[5]</td><td>Coast at low reference</td><td>When the reference is below parameter 1-81 Min Speed for Function at Stop [RPM], the drive coasts the motor.</td></tr>
<tr><td>[6]</td><td>Motor check, alarm</td><td>The drive issues an alarm if 1 or more motor phases are missing.</td></tr>
<tr><td>[8]</td><td>Torque ramp to zero</td><td>NOTE: This option is only available in FC 302.<br>When the motor reaches the speed defined in parameter 1-81 Min Speed for Function at Stop [RPM], the drive ramps the torque down to 0 torque (for example, for extruder applications where a high torque is present at low speed). The torque ramp time can be set in parameter 1-89 Stop Func Torque Ramp Time.</td></tr>
<tr><td>[10]</td><td>Motor Preheat</td><td></td></tr>
</table>
</div>

1-81 Min Speed for Function at Stop [RPM]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 600 RPM</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>67</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the speed at which to activate parameter 1-80 Function at Stop.

### 1-82 Min Speed for Function at Stop [Hz]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 500.0 Hz</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
</table>
</div>

![](../../_img/p0116-07.png){width=701px}

<span id="page-117"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

|Set the output frequency at which to activate parameter1-80|Function at Stop.||
|---|---|---|
|1-83 Precise Stop Function|||
|**Default value:**<br>[0] Precise ramp stop|**Parameter type:**|Option|
|**Setup:**<br>All seutps|**Conversion index:**|–|
|**Data type:**<br>Uint8|**Change during operation:**|False|
|NOTE: This parameter is valid for FC 302 only.|||
|NOTE: This parameter cannot be adjusted while the|motor is running.||

Precise-stop functions are advantageous in applications where high precision is required. If using a standard stop command, the accuracy is determined by the internal task time. That is not the case when using the precise-stop function. It eliminates the task-time dependence and increases the accuracy substantially. The drive tolerance is normally given by its task time. However, by using its special precise-stop function, the tolerance is independent of the task time because the stop signal immediately interrupts the execution of the drive program. The precise-stop function gives a highly reproducible delay from the stop signal is given until the ramping down starts. Run a test to find this delay as it is a sum of sensor, PLC, and mechanical parts.

To ensure optimum accuracy, there should be at least 10 cycles during ramp down, see:

- Parameter 3-42 Ramp 1 Ramp Down Time

- Parameter 3-52 Ramp 2 Ramp Down Time

- Parameter 3-62 Ramp 3 Ramp Down Time

- Parameter 3-72 Ramp 4 Ramp Down Time

The precise-stop function is set up here and enabled from a digital input on terminal 29 or terminal 33.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Precise ramp stop</td><td>Only optimal when the operational speed, for example, the operational speed of a conveyor belt, is constant. This is an open-loop control. Achieves high repetitive precision at the stop point.</td></tr>
<tr><td>[1]</td><td>Cnt stop with reset</td><td>Counts the number of pulses, typically from an encoder, and generates a stop signal after a preprogrammed number of pulses, defined in parameter 1-84 Precise Stop Counter Value, has been received at terminal 29 or terminal 33. This is direct feedback with one-way closed-loop control. The counter function is activated (starts timing) at the edge of the start signal (when it changes from stop to start). After each precise stop, the number of pulses counted during ramp-down to 0 RPM are reset.</td></tr>
<tr><td>[2]</td><td>Cnt stop w/o reset</td><td>Same as [2] Cnt stop with reset but the number of pulses counted during ramp down to 0 RPM are deducted from the counter value entered in parameter 1-84 Precise Stop Counter Value. This reset function can be used to compensate for the extra distance done during ramping down and to reduce the impacts of gradual wear of mechanical parts.</td></tr>
</table>
</div>

![](../../_img/p0117-11.png){width=720px}

<span id="page-118"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[3]</td><td>Speed comp stop</td><td>Stops at precisely the same point, regardless of the present speed. The stop signal is delayed internally when the present speed<br>is lower than the maximum speed (set in parameter 4-19 Max Output Frequency). The delay is calculated on the basis of the reference speed of the drive and not on the basis of the actual speed. Make sure that the drive has ramped up before activating the speed-compensated stop.</td></tr>
<tr><td>[4]</td><td>Com cnt stop w/rst</td><td>Same as [3] Speed comp stop but after each precise stop, the number of pulses counted during ramp down to 0 RPM is reset.</td></tr>
<tr><td>[5]</td><td>Comp cnt stop w/o r</td><td>Same as [3] Speed comp stop but the number of pulses counted during ramp down to 0 RPM is deducted from the counter value entered in parameter 1-84 Precise Stop Counter Value. This reset function can be used to compensate for the extra distance done during ramping down and to reduce the impacts of gradual wear of mechanical parts.</td></tr>
</table>
</div>

### 1-84 Precise Stop Counter Value

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>100000</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 999999999</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the counter value to be used in the integrated precise stop function, parameter 1-83 Precise Stop Function. The maximum permissible frequency at terminal 29 or 33 is 110 kHz.

NOTE: Not used for selections [0] Precise ramp stop and [3] Speed comp stop in parameter 1-83 Precise Stop Function.

### 1-85 Precise Stop Speed Compensation Delay

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>10 ms</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 100 ms</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the delay time for sensors, PLCs, and so on for use in parameter 1-83 Precise Stop Function. In speed–compensated stop mode, the delay time at different frequencies has a major influence on the stop function.

NOTE: Not used for selections [0] Precise ramp stop, [1] Cnt stop with reset, and [2] Cnt stop w/o reset in parameter 1-83 Precise Stop Function.

### 1-89 Stop Func Torque Ramp Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0.01 s</td><td><strong>Parameter type:</strong></td><td>Range, 0.01 - 3600.00 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<span id="page-119"></span>

Configure the time in seconds during which the torque is ramped to 0, after the motor speed is ramped down to the minimum speed as specified in parameter 1-81 Min Speed for Function at Stop [RPM].
