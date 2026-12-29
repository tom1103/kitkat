# 5.21 Parameter Group 22- Application Functions

## 5.21.1 22-0* Miscellaneous

This parameter group contains parameters used for monitoring water/wastewater applications.

### 22-00 External Interlock Delay

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 s</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 600 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the delay time for the external interlock command.

### 22-01 Power Filter Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0.50 s</td><td><strong>Parameter type:</strong></td><td>Range, 0.02 - 10 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<span id="page-462"></span>

Set the time constant for the filtered power readout. A higher value will give a more steady readout but a slower system response to changes.

## 5.21.2 22-2* No-flow Detection

![](../_img/p0462-03.png){width=683px}

**Figure 95: Signal Flow Chart**

The VLT® AQUA Drive FC 202 includes functions that detect if the load conditions in the system allow the motor to be stopped:

- Low-power detection

- Low-speed detection

One of these 2 signals must be active for a set time (parameter 22-24 No-Flow Delay) before the selected action takes place. Possible actions to select (in parameter 22-23 No-Flow Function) are:

- No action

- Warning

- Alarm

- Sleep mode

### No-flow detection

This function is used to detect a no-flow situation in pump systems where all valves can be closed. It can be used both when controlled by the integrated PI controller in the drive or by an external PI controller. Program the actual configuration in parameter 1-00 Configuration Mode. The configuration modes for the PI controllers are as follows:

- Integrated PI controller: Closed loop

- External PI controller: Open loop

**NOTE:** Carry out no-flow tuning before setting the PI controller parameters.

<span id="page-463"></span>

![](../_img/p0463-01.png){width=682px}

*Figure 96: No-flow Detection Scheme*

**Figure 97: No-flow Detection Graph**

No-flow detection is based on the measurement of speed and power. For a certain speed, the drive calculates the power at no flow. The coherence is based on the adjustment of 2 sets of speed and associated power at no flow. By monitoring the power, it is possible to detect no-flow conditions in systems with fluctuating suction pressure, or if the pump has a flat characteristic towards low speed. Base the 2 sets of data on measurement of power at approximately 50% and 85% of maximum speed with the valve closed. The data

<span id="page-464"></span>

is programmed in parameter group 22-3* No-flow Power Tuning. It is also possible to run a parameter 22-20 Low Power Auto Set-up, automatically stepping through the commissioning process, and also automatically storing the data measured. Set the drive for open loop in parameter 1-00 Configuration Mode when carrying out the auto setup (see parameter group 22-3* No-flow Power Tuning).

**NOTE:** When using the integrated PI controller, carry out no-flow tuning before setting the PI controller parameters.

### Low-speed detection

Low-speed detection gives a signal if the motor operates with minimum speed as set in parameter 4-11 Motor Speed Low Limit [RPM] or parameter 4-12 Motor Speed Low Limit [Hz]. Actions are common with no-flow detection (individual selection not possible). The use of low-speed detection is not limited to systems with a no-flow situation. It can be used in any system where operation at minimum speed allows for a stop of the motor until the load calls for a speed higher than minimum speed. An example is systems with fans and compressors.

**NOTE:** In pump systems, ensure that the minimum speed in parameter 4-11 Motor Speed Low Limit [RPM] or parameter 4-12 Motor Speed Low Limit [Hz] has been set high enough for detection as the pump can run with a rather high speed, even with valves closed.

### Dry-pump detection

No-flow detection can also be used to detect if the pump has run dry (low power consumption and high speed). It can be used with both the integrated PI controller and an external PI controller. The conditions for dry-pump signal are:

- Power consumption below no-flow level.

- Pump running at maximum speed or maximum reference open loop, whichever is lowest.

The signal must be active for a set time (parameter 22-27 Dry Pump Delay) before the selected action takes place. Possible actions to select (in parameter 22-26 Dry Pump Function) are:

- Warning

- Alarm

Enable the low-power detection in parameter 22-21 Low Power Detection. Perform the tuning using parameter group 22-3* No-Flow Power Tuning.

In a dry-pump detection setup, select [0] Off in parameter 22-23 No-Flow Function. Otherwise, make sure that the options in that parameter do not prevent the dry-pump detection.

### 22-20 Low Power Auto Set-up

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Off</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Start of auto setup of power data for no-flow power tuning.

<span id="page-465"></span>

**Option Name Description** [0*] Off [1] Enabled **NOTE:** Do the auto setup when the system has reached normal operating temperature. **NOTE:** It is important that parameter 4-13 Motor Speed High Limit [RPM] or parameter 4-14 Motor Speed High Limit [Hz] is set to the maximum operational speed of the motor. **NOTE:** Do the auto setup before configuring the integrated PI controller as the settings are reset when changing from closed loop to open loop in parameter 1-00 Configuration Mode. **NOTE:** Carry out the tuning with the same settings in parameter 1-03 Torque Characteristics as for operation after the tuning.

An auto setup sequence is activated, automatically setting the speed to approximately 50% and 85% of nominal motor speed (parameter 4-13 Motor Speed High Limit [RPM] and parameter 4-14 Motor Speed High Limit [Hz]). At those 2 speeds, the power consumption is automatically measured and stored. Before enabling auto setup: l Close valves to create a no-flow condition. l Set the drive to open loop (parameter 1-00 Configuration Mode). It is important also to set parameter 1-03 Torque Characteristics.

### 22-21 Low Power Detection

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Disabled</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Use this parameter for enabling/disabling no-flow detection based on measured motor power.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Disabled</td><td></td></tr>
<tr><td>[1]</td><td>Enabled</td><td>To set the parameters in parameter group 22-3* No-flow Power Tuning for proper operation, carry out the low-power detection commissioning.</td></tr>
</table>
</div>

### 22-22 Low Speed Detection

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Disabled</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Use this parameter for enabling/disabling no-flow detection based on operation at motor speed low limit.

<span id="page-466"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Disabled</td><td></td></tr>
<tr><td>[1]</td><td>Enabled</td><td>Detects when the motor operates at a speed as set in parameter 4-11 Motor Speed Low Limit [RPM] or parameter 4-12 Motor Speed Low Limit [Hz].</td></tr>
<tr><td>[2]</td><td>Enabled with boost</td><td>This option is available when [3] Closed loop is selected in parameter 1-00 Configuration Mode.<br>Enable this option to improve the low-speed detection for applications with at least 1 of the following characteristics:<br>• Varying inlet pressure.<br>• A pressure drop at the outlet caused by closing a non-return valve.<br>In such applications, the drive potentially does not reduce the speed to the minimum as required for the normal low-speed detection. When this option is selected, the drive creates a pressure pulse (boost of the pressure) when the feedback is within the range defined in parameter 7-39 On Reference Bandwidth for a period defined in parameter 22-40 Minimum Run Time or longer. Parameter 22-45 Setpoint Boost adjusts the height of the pulses. Parameter 22-46 Maximum Boost Time defines the maximum length of the pulse.<br><strong>NOTE:</strong> If selecting this option, ensure that the system can withstand the boost pressure.</td></tr>
</table>
</div>

<span id="page-467"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[3]|Enabled for multiple drives|For applications with multiple drives. Enable low-speed detection<br>with the following features:<br>l<br>Minimum run time<br>l<br>Minimum sleet time<br>l<br>Boost|
|[4]|Enabled multidrive boost|For applications with multiple drives. This option is available when<br>[3] Closed loopis selected in parameter1-00 Configuration Mode.<br>Enable this option to improve low-speed detection for<br>applications with at least 1 of the following characteristics:<br>l<br>Varying inlet pressure.<br>l<br>A pressure drop at the outlet caused by closing a non-return<br>valve.<br>In such applications, the drive potentially does not reduce the<br>speed to the minimum as required for the normal low-speed<br>detection. When this option is selected, the drive created a<br>pressure pulse (boost of the pressure) when the feedback is within<br>the range defined in parameter7-39 On Reference Bandwidthfor<br>a period defined in parameter22-40 Minimum Run Timeor longer.<br>Parameter22-45 Setpoint Boostadjusts the height of the pulses.<br>Parameter22-46 Maximum Boost Timedefines the maximum<br>length of the pulse.|
|||**NOTE:**If selecting this option, ensure that the system can<br>withstand the boost pressure.|
|||Refer to the Cascade Controller Options MCO 101/102 Operating<br>Instructions for more information about the cascade controller.|
|**22-23 No-flow Detection**|||
|**Default value:**|[0] Off|**Parameter type:**<br>Option|
|**Setup:**|All setups|**Conversion index:**<br>–|
|**Data type:**|Uint8|**Change during operation:**<br>True|

Common actions for low-power detection and low-speed detection (individual selections not possible).

<span id="page-468"></span>

|**Option**|**Name**|**Description**||
|---|---|---|---|
|[0*]|Off|auto reset when parameter 22-23 No-flow Function is set to [3] Alarm .<br>Doing so causes the drive to continuously cycle between running and<br>stopping when a no-flow condition is detected.<br>l<br>l|**NOTE:** Do not set parameter 14-20 Reset Mode to [13] Infinite<br>**NOTE:** Disable the automatic bypass function of the bypass if<br>the drive has a constant-speed bypass with an automatic<br>bypass function starting the bypass if a persistent alarm<br>condition occurs, AND<br>[3] Alarm is selected as the no-flow function.|
|[1]|Sleep mode|The drive enters sleep mode and stops when a no-flow<br>condition is detected. See parameter group 22-4* Sleep Mode for<br>programming options for sleep mode.||
|[2]|Warning|The drive continues to run but activates a no-flow warning<br>( warning 92, NoFlow ). A digital output or a serial communication<br>bus can communicate a warning to other equipment.||
|[3]|Alarm|The drive stops running and activates a no-flow alarm ( alarm 92,<br>NoFlow ). A drive digital output or a serial communication bus can<br>communicate an alarm to other equipment.||

### 22-24 No-flow Delay

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>10 s</td><td><strong>Parameter type:</strong></td><td>Range, 1 - 600 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the time that low power/low speed must stay detected to activate a signal for actions. If detection disappears before the time runs out, the timer is reset.

### 22-26 Dry Pump Function

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Off</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the action for dry-pump operation. To use the dry-pump detection:

- Enable low-power detection in parameter 22-21 Low Power Detection.

- Commission low-power detection using either parameter group 22-3* No-flow Power Tuning or parameter 22-20 Low Power Auto Set-up.

**NOTE:** Do not set parameter 14-20 Reset Mode to [13] Infinite auto reset when parameter 22-26 Dry Pump Function is set to [2] Trip. Doing so causes the drive to continuously cycle between running and stopping when a dry-pump condition is detected.

<span id="page-469"></span>

**NOTE:** For drives with constant-speed bypass: If an automatic bypass function starts the bypass at persistent alarm conditions, disable the automatic bypass function, if _[2] Trip_ or _[3] Manual reset trip_ is selected as the dry-pump function.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Off</td><td></td></tr>
<tr><td>[1]</td><td>Warning</td><td>The drive continues to run but activates a dry-pump warning<br>( warning 93, Dry pump). A drive digital output or a serial communication bus can communicate a warning to other equipment.</td></tr>
<tr><td>[2]</td><td>Trip</td><td>The drive trips and activates a dry-pump alarm</td></tr>
<tr><td>[3]</td><td>Manual reset trip</td><td>The drive trips and activates a no-flow alarm ( alarm 92, NoFlow). A drive digital output or a serial communication bus can communicate an alarm to other equipment.</td></tr>
<tr><td>[4]</td><td>Stop and trip</td><td></td></tr>
</table>
</div>

### 22-27 Dry Pump Delay

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>10 s</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 600 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter defines for how long the dry-pump condition must be active before activating a warning or an alarm. The drive waits for the no-flow delay time (parameter 22-24 No-flow Delay) to expire before the timer for the dry-pump delay starts.

### 22-28 No-flow Low Speed [RPM]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - par. 4-13 [RPM]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setup</td><td><strong>Conversion index:</strong></td><td>67</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the no-flow speed reference in RPM.

### 22-29 No-flow Low Speed [Hz]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - par. 4-14 [Hz]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the no-flow speed reference in Hz.

## 5.21.3 22-3* No-flow Power Tuning

**NOTE:** Set parameter 1-03 Torque Characteristics before tuning takes place.

If auto setup is disabled in parameter 22-20 Low Power Auto Set-up, the tuning sequence is as follows:

**1.** Close the main valve to stop flow.

**2.** Run the motor until the system has reached normal operating temperature.

<span id="page-470"></span>

**3.** Press [ _Hand On_ ] and adjust speed for approximately 85% of rated speed. Note the exact speed.

**4.** Read power consumption either by looking for actual power in the data line in the LCP or by viewing 1 of the following parameters in the Main Menu:

   - **a.** Parameter 16-10 Power [kW] or

   - **b.** Parameter 16-11 Power [hp]

**5.** Note the power readout.

**6.** Change speed to approximately 50% of the rated speed. Note the exact speed.

**7.** Read power consumption either by looking for actual power in the data line in the LCP or by viewing 1 of the following parameters in the Main Menu:

   - **a.** Parameter 16-10 Power [kW] or

   - **b.** Parameter 16-11 Power [hp]

**8.** Note the power readout.

**9.** Program the speeds used in:

   - **a.** parameter 22-32 Low Speed [RPM]

   - **b.** parameter 22-33 Low Speed [Hz]

   - **c.** parameter 22-36 High Speed [RPM]

   - **d.** parameter 22-37 High Speed [Hz]

**10.** Program the associated power values in:

   - **a.** parameter 22-34 Low Speed Power [kW]

   - **b.** parameter 22-35 Low Speed Power [hp]

   - **c.** parameter 22-38 High Speed Power [kW]

   - **d.** parameter 22-39 High Speed Power [hp]

**11.** Press [ _Auto On_ ] or [ _Off_ ] to complete the tuning sequence.

### 22-30 No-flow Power

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 kW</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Readout of calculated no-flow power at actual speed. If power drops to the display value, the drive considers the condition as a no-flow situation.

### 22-31 Power Correction Factor

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>100%</td><td><strong>Parameter type:</strong></td><td>Range, 1 - 400%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Make corrections to the calculated power in parameter 22-30 No-flow Power. If no-flow is detected when it should not be, decrease the setting. However, if no-flow is not detected when it should be, increase the setting to above 100%.

### 22-32 Low Speed [RPM]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - par. 22-36 [RPM]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>67</td></tr>
</table>
</div>

<span id="page-471"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during option:</strong></td><td>True</td></tr>
</table>
</div>

Use this parameter if parameter 0-02 Motor Speed Unit is set to [0] RPM (parameter is not visible if [1] Hz is selected). Set used speed at the 50% level. This function is used for storing values necessary for tuning no-flow detection.

### 22-33 Low Speed [Hz]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - par. 22-37 [Hz]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Use this parameter if parameter 0-02 Motor Speed Unit is set to [1] Hz (parameter is not visible if [0] RPM is selected). Set used speed at the 50% level. This function is used for storing values necessary for tuning no-flow detection.

### 22-34 Low Speed Power [kW]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 5.50 kW</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Use this parameter if parameter 0-03 Regional Settings is set for [0] International (parameter not visible if [1] North America is selected). Set power consumption at the 50% speed level. This function is used for storing values necessary for tuning no-flow detection.

### 22-35 Low Speed Power [hp]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 7.50 hp</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Use this parameter if parameter 0-03 Regional Settings is set for [1] North America (parameter not visible if [0] International is selected). Set power consumption at the 50% speed level. This function is used for storing values necessary for tuning no-flow detection.

### 22-36 High Speed [RPM]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - par. 4-13 [RPM]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>67</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Use this parameter if parameter 0-02 Motor Speed Unit is set to [0] RPM (parameter is not visible if [1] Hz is selected). Set used speed at the 85% level. This function is used for storing values necessary for tuning no-flow detection.

### 22-37 High Speed [Hz]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - par. 4-14 [Hz]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Use this parameter if parameter 0-02 Motor Speed Unit is set to [1] Hz (parameter is not visible if [0] RPM is selected). Set used speed at the 85% level. This function is used for storing values necessary for tuning no-flow detection.

<span id="page-472"></span>

### 22-38 High Speed Power [kW]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 5.50 kW</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Use this parameter if parameter 0-03 Regional Settings is set for [0] International (parameter not visible if [1] North America is selected). Set power consumption at the 85% speed level. This function is used for storing values necessary for tuning no-flow detection.

### 22-39 High Speed Power [hp]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 7.50 hp</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Use this parameter if parameter 0-03 Regional Settings is set for [1] North America (parameter not visible if [0] International is selected). Set power consumption at the 85% speed level. This function is used for storing values necessary for tuning no-flow detection.

## 5.21.4 22-4* Sleep Mode

If the load on the system allows the motor to stop, and the load is monitored, the motor can be stopped by activating the sleep-mode function. This is not a normal stop command, but ramps the motor down to 0 RPM and stops energizing the motor. When in sleep mode, certain conditions are monitored to find out when load has been applied to the system again.

Sleep mode can be activated either from the no-flow detection/minimum speed detection (must be programmed via parameters for no-flow detection, see the signal flow-diagram in parameter group 22-2* No-flow Detection) or via an external signal applied to 1 of the digital inputs (must be programmed via the parameters for configuration of the digital inputs, parameter group 5-1* Digital Inputs selecting [66] Sleep Mode). Sleep mode is activated only when no wake-up conditions are present. To enable use of, for example, an electro-mechanical flow switch to detect a no-flow condition and activate sleep mode, the action takes place at the rising edge of the external signal applied (otherwise the drive would stay in sleep mode as the signal would be steadily connected).

**NOTE:** If sleep mode is to be based on no-flow detection/minimum speed, select [1] Sleep Mode in parameter 22-23 Noflow Function

If parameter 25-26 Destage at No-flow is set to [1] Enabled, activating sleep mode sends a command to the cascade controller (if enabled) to start de-staging of lag pumps (fixed speed) before stopping the lead pump (variable speed).

When entering sleep mode, the lower status line in the LCP shows _Sleep Mode_ .

See also signal flow chart in parameter group 22-2* No-flow Detection. There are the following ways of using the sleep mode function.

<span id="page-473"></span>

![](../_img/p0473-01.png){width=682px}

**Figure 98: Sleep-mode Function**

**1.** Systems where the integrated PI controller is used for controlling pressure or temperature, for example, boost systems with a pressure feedback signal applied to the drive from a pressure transducer. Set parameter 1-00 Configuration Mode to _[3] Closed Loop_ and configure the PI controller configured for desired reference and feedback signals.

![](../_img/p0473-04.png){width=660px}

**Figure 99: Example with Boost System**

If no-flow is detected, the drive increases the setpoint for pressure to ensure a slight overpressure in the system (boost set in parameter 22-45 Setpoint Boost). The feedback from the pressure transducer is monitored, and then this pressure has dropped with

<span id="page-474"></span>

a set percentage below the normal setpoint for pressure (Pset). The motor ramps up again and the pressure reached the set value (Pset).

![](../_img/p0474-02.png){width=662px}

**Figure 100: Boost System**

**2.** In systems where the pressure or temperature is controlled by an external PI controller, the wake-up conditions cannot be based on feedback from the pressure/temperature transducer as the setpoint is not known. In the example with a boost system, the desired pressure, Pset, is not known. Set parameter 1-00 Configuration Mode to _[0] Open Loop_ .

![](../_img/p0474-05.png){width=662px}

**Figure 101: Example with Boost System**

When low power or low speed is detected, the motor is stopped, but the reference signal (fref) from the external controller is still monitored. Because of the the low pressure created, the controller increases the reference signal to gain pressure. When the

<span id="page-475"></span>

reference signal has reached a set value, fwake, the motor restarts. The speed is set manually by an external reference signal (remote reference). Use default settings (parameter group 22-3* No-flow Power Tuning) for tuning of the no-flow function.

**Table 47: Configuration overview**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Function</strong></th><th colspan="2"><strong>Internal PI controller (parameter</strong> 1-00 Configuration Mode: closed loop<strong>)</strong></th><th colspan="2"><strong>External PI controller or manual control (parame-ter</strong> 1-00 Configuration Mode: open loop<strong>)</strong></th></tr>
<tr><td></td><td><strong>Sleep mode</strong></td><td><strong>Wake up</strong></td><td><strong>Sleep mode</strong></td><td><strong>Wake up</strong></td></tr>
<tr><td>No-flow detection (pumps only)</td><td>Yes</td><td>–</td><td>Yes (except manual set-ting of speed)</td><td>–</td></tr>
<tr><td>Low-speed detection</td><td>Yes</td><td>–</td><td>Yes</td><td>–</td></tr>
<tr><td>External signal</td><td>Yes</td><td>–</td><td>Yes</td><td>–</td></tr>
<tr><td>Pressure/temperature (transmitted)</td><td>–</td><td>Yes</td><td>–</td><td>No</td></tr>
<tr><td>Output frequency</td><td>–</td><td>No</td><td>–</td><td>Yes</td></tr>
</table>
</div>

**NOTE:** Sleep mode is not active when local reference is active (press the navigation keys to set speed manually). See parameter 3-13 Reference Site. Sleep mode does not work in hand-on mode. Carry out auto setup in open loop before setting input/output in closed loop.

### 22-40 Minimum Run Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>60 s</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 600 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the minimum running time for the motor after a start command (digital input or fieldbus) before entering sleep mode.

### 22-41 Minimum Sleep Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>30 s</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 600 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the minimum time for staying in sleep mode. This setting overrides any wake-up conditions.

### 22-42 Wake-up Speed [RPM]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - par. 4.13 [RPM]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>67</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

To be used if parameter 0-02 Motor Speed Unit has been set to [0] RPM (parameter not visible if [1] Hz is selected). Only to be used if parameter 1-00 Configuration Mode is set to [0] Open loop and an external controller applies speed reference. Set the reference speed at which the sleep mode should be canceled.

### 22-43 Wake-up Speed [Hz]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - par. 4-14 [Hz]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
</table>
</div>

<span id="page-476"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

To be used if parameter 0-02 Motor Speed Unit has been set to [1] Hz (parameter not visible if [0] RPM is selected). Only to be used if parameter 1-00 Configuration Mode is set to [0] Open loop and speed reference is applied by an external controller controlling the pressure. Set the reference at which speed the sleep mode should be canceled.

### 22-44 Wake-up Ref./FB Difference

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>10%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 100%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

To be used if parameter 1-00 Configuration Mode is set to [3] Process Closed Loop and the integrated PI controller is used for controlling the pressure. Set the pressure drop allowed in percentage of setpoint for the pressure (Pset) before canceling the sleep mode.

### 22-45 Setpoint Boost

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Range, -100 - 100%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

To be used if parameter 1-00 Configuration Mode is set to [3] Process Closed Loop and the integrated PI controller is used. In a system with, for example, constant pressure control, it is advantageous to increase system pressure before the motor is stopped. This extends the time in which the motor is stopped and helps to avoid frequent start/stop. Set the overpressure/overtemperature in percentage of the setpoint for the pressure (Pset)/temperature before entering sleep mode. If set to 5%, the boost pressure is Pset x 1.05. The negative values can be used, for example, in cooling tower control where a negative change is needed.

### 22-46 Maximum Boost Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>60 s</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 600 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

To be used if parameter 1-00 Configuration Mode is set for [3] Process Closed Loop and the integrated PI controller is used for controlling the pressure. Set the maximum time for which boost mode is allowed. If the set time is exceeded, sleep mode is entered, not waiting for the set boost pressure to be reached.

## 5.21.5 22-5* End of Curve

The end-of-curve conditions occur when a pump is yielding too large a volume to ensure the set pressure. This situation can occur if a leakage occurs in the distribution pipe system after the pump. Such a leakage causes the pump to operate at the end of the pump characteristic valid for the maximum speed set in parameter 4-13 Motor Speed High Limit [RPM] or parameter 4-14 Motor Speed High Limit [Hz]. If the feedback is 2.5% of the programmed value in parameter 20-14 Maximum Reference/Feedb. (or numerical value of parameter 20-13 Minimum Reference/Feedb., whichever is higher) below the setpoint for the required pressure for a set time (parameter 22-51 End of Curve Delay), and the pump runs with maximum speed set in parameter 4-13 Motor Speed High Limit [RPM] or parameter 4-14 Motor Speed High Limit [Hz], the function selected in parameter 22-50 End of Curve Function takes place. It is possible to get a signal on 1 of the digital outputs by selecting [192] End of Curve in parameter group 5-3* Digital Outputs and/or parameter group 5-4* Relays. The signal is present when an end-of-curve condition occurs and the selection in parameter 22-50 End of Curve Function is different from [0] Off. The end-of-curve function can only be used when operating with the built-in PID controller ([3] Closed loop in parameter 1-00 Configuration Mode).

<span id="page-477"></span>

### 22-50 End of Curve Function

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Off</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

**NOTE:** Automatic restart resets the alarm and restarts the system.

**NOTE:** Do not set parameter 14-20 Reset Mode to [13] Infinite auto reset when parameter 22-50 End of Curve Function is set to [2] Trip. Doing so would cause the drive to cycle continuously between running and stopping when an end-ofcurve condition is detected.

**NOTE:** If the drive is equipped with a constant speed bypass with an automatic bypass function activating the bypass when persistent alarm conditions occur, disable the automatic bypass function if [2] Trip or [3] Man. reset trip is selected as the end-of-curve function.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Off</td><td>End-of-curve monitoring is not active.</td></tr>
<tr><td>[1]</td><td>Warning</td><td>The drive continues to run, but activates an end-of-curve warning (warning 94, End of Curve). A drive digital output or a fieldbus can communicate a warning to other equipment.</td></tr>
<tr><td>[2]</td><td>Trip</td><td>The drive stops running and activates an end-of-curve alarm (alarm 94, End of Curve). A drive digital output or a fieldbus can communicate an alarm to other equipment.</td></tr>
<tr><td>[3]</td><td>Man. reset trip</td><td>The drive stops running and activates an end-of-curve alarm (alarm 94, End of Curve). A drive digital output or a fieldbus can communicate an alarm to other equipment.</td></tr>
<tr><td>[4]</td><td>Stop and Trip</td><td></td></tr>
</table>
</div>

### 22-51 End of Curve Delay

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>10 s</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 600 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

When an end-of-curve condition is detected, a timer is activated. When the time set in this parameter expires, and the end-of-curve condition is steady during the entire period, the function set in parameter 22-50 End of Curve Function is activated. If the condition disappears before the timer expires, the timer is reset.

### Parameter 22-52 End of Curve Tolerance

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>2.5%</td><td><strong>Parameter type:</strong></td><td>Range, 0.5 - 20.0%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<span id="page-478"></span>

Set the required tolerance of the end-of-curve function.

## 5.21.6 22-6* Broken Belt Detection

The broken-belt detection can be used in both closed-loop systems and open-loop systems for pumps and fans. If the estimated motor torque is below the broken belt torque value (parameter 22-61 Broken Belt Torque) and the drive output frequency is above or equal to 15 Hz, the broken-belt function (parameter 22-60 Broken Belt Function) is performed.

### 22-60 Broken Belt Function

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Off</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

**NOTE:** Do not set parameter 14-20 Reset Mode to [13] Infinite auto reset when parameter 22-60 Broken Belt Function is set to [2] Trip. Doing so would cause the drive to cycle continuously between running and stopping when a broken-belt condition is detected.

**NOTE:** If the drive is equipped with a constant speed bypass with an automatic bypass function activating the bypass when persistent alarm conditions occur, disable the automatic bypass function if [2] Trip or [3] Stop and trip is selected as the broken-belt function.

**Option Name Description** [0]* Off End-of-curve monitoring is not active. [1] Warning The drive continues to run, but activates a broken-belt warning ( _warning 95, Broken Belt_ ). A drive digital output or a fieldbus can communicate a warning to other equipment. [2] Trip The drive stops running and activates a broken-belt alarm ( _alarm 95, Broken Belt_ ). A drive digital output or a fieldbus can communicate an alarm to other equipment. [3] Stop and Trip

### 22-61 Broken Belt Torque

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>10%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 100%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the broken-belt torque as a percentage of the rated motor torque.

### 22-62 Broken Belt Delay

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>10 s</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 600 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Sets the time for which the broken-belt conditions must be active before carrying out the action selected in parameter 22-60 Broken Belt Function.

<span id="page-479"></span>

## 5.21.7 22-7* Short Cycle Protection

In some applications, a need for limiting the number of starts often exists. One way to do this is to ensure a minimum run time (between a start and a stop) and a minimum interval between starts. This means that any normal stop command can be overridden by parameter 22-77 Minimum Run Time and any normal start command (start/jog/freeze) can be overridden by parameter 22-76 Interval Between Starts.

None of the 2 functions are active if hand-on mode or off mode has been activated via the LCP. If [ _Hand On_ ] or [ _Off_ ] is pressed, the 2 timers are reset to 0. The timers do not start counting until [ _Auto On_ ] is pressed, and an active start command is applied.

### 22-75 Short Cycle Protection

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Disabled</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0*]</td><td>Disabled</td><td>The timer set in parameter 22-76 Interval between Starts is disabled.</td></tr>
<tr><td>[1]</td><td>Enabled</td><td>The timer set in parameter 22-76 Interval between Starts is enabled.</td></tr>
</table>
</div>

### 22-76 Interval between Starts

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Setting in par. 22-77</td><td><strong>Parameter type:</strong></td><td>Range, par. 22-77 - 3600 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Sets the minimum time between 2 starts. Any normal start command (start/jog/freeze) is disregarded until the timer has expired.

### 22-77 Minimum Run Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 s</td><td><strong>Parameter type:</strong></td><td>Range, 0 - par. 22-76 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

**NOTE:** This parameter does not work in cascade mode.

Sets the minimum run time after a normal start command (start/jog/freeze). Any normal stop command is disregarded until the set time has expired. The timer starts counting following a normal start command (start/jog/freeze). A coast (inverse) or an external interlock command overrides the timer.

### 22-78 Minimum Run Time Override

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Disabled</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

**NOTE:** This parameter only works in systems with inverse PID control.

<span id="page-480"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Disabled|Feedback does not override the minimum run time.|
|[1]|Enabled|Feedback overrides the minimum run time.|
|**22-79 Minimum Run Time Override Value**|||

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 ProcessCtrlUnit</td><td><strong>Parameter type:</strong></td><td>Range, -999999.999 -999999.999 ProcessCtrlUnit</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the feedback value at which the minimum-run-time timer must be overridden. When the feedback drops below this value, the motor is destaged even if the minimum-run-time timer has not expired.

## 5.21.8 22-8* Flow Compensation

Sometimes it is not possible for a pressure transducer to be placed at a remote point in the system, and it can only be placed close to the fan/pump outlet. Flow compensation operates by adjusting the setpoint according to the output frequency, which is almost proportional to flow, thus compensating for higher losses at higher flow rates.

HDESIGN (required pressure) is the setpoint for closed-loop (PI) operation of the drive and is set for closed-loop operation without flow compensation.

It is recommended to use slip compensation and RPM unit.

![](../_img/p0480-08.png){width=683px}

**Figure 102: Flow Compensation**

**NOTE:** When flow compensation is used with the cascade controller (parameter group 25-** Cascade Controller), the actual setpoint does not depend on speed (flow), but on the number of pumps cut in.

<span id="page-481"></span>

![](../_img/p0481-01.png){width=682px}

**Figure 103: Flow Compensation with Cascade Controller**

There are 2 methods which can be employed, depending on whether or not the speed at system design working point is known.

**Table 48: Setpoint Defined by Number of Pumps**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter used Speed at design point KNOWN</strong></th><th><strong>Speed at design point UNKNOWN</strong></th><th><strong>Cascade controller</strong></th></tr>
<tr><td>Parameter 22-80 Flow +<br>Compensation</td><td>+</td><td>+</td></tr>
<tr><td>Parameter 22-81 Square-linear +<br>Curve Approximation</td><td>+</td><td>–</td></tr>
<tr><td>Parameter 22-82 Work Point +<br>Calculation</td><td>+</td><td>–</td></tr>
<tr><td>Parameter 22-83 Speed at No +<br>Flow [RPM]/parameter 22-84<br>Speed at No Flow [Hz]</td><td>+</td><td>–</td></tr>
<tr><td>Parameter 22-85 Speed at +<br>Design Point [RPM]/Parameter<br>22-86 Speed at Design Point<br>[Hz]</td><td>–</td><td>–</td></tr>
<tr><td>Parameter 22-87 Pressure at No- +<br>Flow Speed</td><td>+</td><td>+</td></tr>
<tr><td>Parameter 22-88 Pressure at –<br>Rated Speed</td><td>+</td><td>–</td></tr>
<tr><td>Parameter 22-89 Flow at Design –<br>Point</td><td>+</td><td>–</td></tr>
<tr><td>Parameter 22-90 Flow at Rated –<br>Speed</td><td>+</td><td>–</td></tr>
<tr><td><strong>22-80 Flow Compensation</strong></td><td></td><td></td></tr>
<tr><td><strong>Default value:</strong> [0] Disabled</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong> All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong> Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<span id="page-482"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[0*]|Disabled|Setpoint compensation is not active.|
|[1]|Enabled|Setpoint compensation is active and allows flow-compensated<br>setpoint operation.|
|**22-81 Square-Linear Curve Approximation**|||
|**Default value:**|100%|**Parameter type:**<br>Range, 0 - 100%|
|**Setup:**|All setups|**Conversion index:**<br>0|
|**Data type:**|Uint8|**Change during operation:**<br>True|

**NOTE:** This parameter is invisible in cascade mode.

**Example 1:** Adjustment of this parameter allows the shape of the control curve to be adjusted.

![](../_img/p0482-04.png){width=683px}

**Figure 104: Square-Linear Curve Approximation**

### 22-82 Work Point Calculation

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Disabled</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<span id="page-483"></span>

![](../_img/p0483-01.png){width=682px}

**Figure 105: Example 1: Speed at Known System Design Working Point**

From the datasheet showing characteristics for the specific equipment at different speeds, reading across from the HDESIGN point and the QDESIGN point allows finding point A, which is the system design working point. The pump characteristics at this point should be identified and the associated speed programmed. Closing the valves and adjusting the speed until HMIN has been achieved allows the speed at the no-flow point to be identified. Adjustment of parameter 22-81 Square-linear Curve Approximation then allows the shape of the control curve to be adjusted infinitely.

![](../_img/p0483-04.png){width=682px}

**Figure 106: Example 2: Speed at Unknown System Design Working Point**

Speed at system design working point is not known: Where the speed at system design working point is unknown, another reference point on the control curve has to be determined based on the datasheet. Looking at the curve for the rated speed and plotting the design pressure (HDESIGN, Point C), the flow at that pressure, QRATED, can be determined. Similarly, by plotting the design flow (QDESIGN, Point D), the pressure HDESIGN at that flow can be determined. Knowing these 2 points on the pump curve, along with HMIN as described, allows the drive to calculate the reference point B and thus to plot the control curve, which also includes the system design working point A.

<span id="page-484"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Disabled</td><td>Work point calculation is not active. To be used if speed at design point is known.</td></tr>
<tr><td>[1]</td><td>Enabled</td><td>Work point calculation is active. Enabling this parameter allows the calculation of the unknown system design working point at 50/60 Hz speed, from the input data set in:<br>• Parameter 22-83 Speed at No-Flow [RPM]<br>• Parameter 22-84 Speed at No-Flow [Hz]<br>• Parameter 22-87 Pressure at No-Flow Speed<br>• Parameter 22-88 Pressure at Rated Speed<br>• Parameter 22-89 Flow at Design Point<br>• Parameter 22-90 Flow at Rated Speed</td></tr>
</table>
</div>

### 22-83 Speed at No-Flow [RPM]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - par. 22-85 [RPM]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>67</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Changes during operation:</strong></td><td>True</td></tr>
</table>
</div>

Resolution 1 RPM. Enter the motor speed in RPM at which flow is 0, and minimum pressure, HMIN, is achieved. Alternatively, enter the speed in Hz in parameter 22-84 Speed at No-Flow [Hz]. If parameter 0-02 Motor Speed Unit is set to RPM, parameter 22-85 Speed at Design Point [RPM] should also be used. Closing the valves and reducing the speed until minimum pressure, HMIN, is achieved determines this value.

### 22-84 Speed at No-Flow [Hz]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - par. 22-86 [Hz]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Resolution 0.033 Hz. Enter the motor speed in Hz at which flow is 0 and minimum pressure, HMIN, is achieved Alternatively, enter the speed in RPM in parameter 22-83 Speed at No-Flow [RPM]. If parameter 0-02 Motor Speed Unit is set to Hz, parameter 22-86 Speed at Design Point [Hz] should also be used. Closing the valves and reducing the speed until minimum pressure, HMIN, is achieved determines this value.

### 22-85 Speed at Design Point [RPM]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 60000 RPM</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>67</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Resolution 1 RPM. Only visible when parameter 22-82 Work Point Calculation is set to [0] Disabled. Enter the motor speed in RPM at which the system design working point is achieved. Alternatively, enter the speed in Hz in parameter 22-86 Speed at Design Point [Hz]. If parameter 0-02 Motor Speed Unit is set to RPM, parameter 22-83 Speed at No-Flow [RPM] should also be used.

### 22-86 Speed at Design Point [Hz]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0.0 - par. 4-19 [Hz]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
</table>
</div>

<span id="page-485"></span>

#### Data type: Uint16 Change during operation: True

Resolution 0.033 Hz. Only visible when parameter 22-82 Work Point Calculation is set to [0] Disabled. Enter the motor speed in Hz at which the system design working point is achieved. Alternatively, enter the speed in RPM in parameter 22-85 Speed at Design Point [RPM]. If parameter 0-02 Motor Speed Unit is set to Hz, parameter 22-83 Speed at No-Flow [RPM] should also be used.

### 22-87 Pressure at No-Flow Speed

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Range, 0 - par. 22-88</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the pressure HMIN corresponding to speed at no-flow in reference/feedback units.

### 22-88 Pressure at Rated Speed

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>999999.999</td><td><strong>Parameter type:</strong></td><td>Range, par. 22-87 - 999999.999</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the value corresponding to the pressure at rated speed in reference/feedback units. This value can be defined using the pump datasheet.

### 22-89 Flow at Design Point

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 999999.999</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the value corresponding to the flow at design point. No units are required.

### 22-90 Flow at Rated Speed

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 999999999</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the value corresponding to the flow at rated speed. This value can be defined using the pump datasheet.
