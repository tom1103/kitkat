# 6.3.9 1-8* Stop Adjustments

The following parameter is only valid for FC 302:

l Parameter 1-83 Precise stop function

### 1-80 Function at Stop

|**Default value:**|[0] Coast|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the drive function after a stop command or after the speed is ramped down to the settings in parameter 1-81 Min Speed for Function at Stop [RPM].

**Table 16: Options Depending on Control**

|||**ASM**|**SPM**|**IPM**|**SynRM**|
|---|---|---|---|---|---|
|VVC+|Speed OL|All options|[0],[1],[5]|[0],[1],[5]|[0],[1],[5]|
|Flux OL|Speed OL|[0],[1],[2],[3],[5],[6]|[0],[1],[5]|[0],[1],[5]|–|
|Flux CL|Speed CL|All options|[0],[1],[5],[8]|[0],[1],[5],[8]|–|
|**Option**|**Name**||**Description**|||
|[0]*|Coast||Leaves the motor in<br>the drive.|free mode. The mot|or is disconnected from|
|[1]|DC hold||Energizes the motor<br>DC Hold Current).|with a DC hold curr|ent (see parameter2-00|
|[2]|Motor check||Checks if a motor ha<br>the motor can be de<br>Interval.|s been connected. T<br>fined in parameter4|he interval for checking<br>-49 Motor Check Time|

<span id="page-116"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[3]|Premagnetizing|Builds up a magnetic field while the motor is stopped. This<br>magnetic field allows the motor to produce torque quickly<br>at subsequent start commands (induction motors only). This<br>premagnetizing function does not help the 1st start command.<br>Two different solutions are available to premagnetize the device<br>for the 1st start command:<br>l<br>Start the drive with a 0 RPM reference and wait 2–4 rotor time<br>constants before increasing the speed reference.<br>l<br>Use the start delay with DC hold:<br>Set parameter1-71 Start Delayto the required premagnetizing<br>time (2–4 rotor time constants). See the time constants<br>description further in this section. Set parameter1-72 Start<br>Functionto either[0] DC holdor[1] DC Brake. Set the DC hold or<br>DC brake current magnitude (parameter2-00 DC Hold Currentor<br>parameter2-01 DC Brake Current) to be equal to Ipre-mag= Unom/<br>(1.73 x Xh).<br>Sample rotor time constants = (Xh+X2)/(6.3 x Freqnomx Rr)<br>l<br>1 kW = 0.2 s<br>l<br>10 kW = 0.5 s<br>l<br>100 kW = 1.7 s<br>l<br>1000 kW = 2.5 s|
|[4]|DC voltage U0|When the motor is stopped, parameter1-55 U/f Characteristic - U<br>[0]defines the voltage at 0 Hz.|
|[5]|Coast at low reference|When the reference is below parameter1-81 Min Speed for<br>Function at Stop [RPM], the drive coasts the motor.|
|[6]|Motor check, alarm|The drive issues an alarm if 1 or more motor phases are missing.|
|[8]|Torque ramp to zero|NOTE:This option is only available in FC 302.<br>When the motor reaches the speed defined in parameter1-81<br>Min Speed for Function at Stop [RPM], the drive ramps the torque<br>down to 0 torque (for example, for extruder applications where a<br>high torque is present at low speed). The torque ramp time can be<br>set in parameter1-89 Stop Func Torque Ramp Time.|
|[10]|Motor Preheat||

1-81 Min Speed for Function at Stop [RPM]

|**Default value:**|Size related|**Parameter type:**|Range, 0 - 600 RPM|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|67|
|**Data type:**|Uint16|**Change during operation:**|True|

Set the speed at which to activate parameter 1-80 Function at Stop.

### 1-82 Min Speed for Function at Stop [Hz]

|**Default value:**|Size related|**Parameter type:**|Range, 0 - 500.0 Hz|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|

![](../../_img/p0116-07.png){width=701px}

<span id="page-117"></span>

|**Data type:**<br>Uint16|**Change during operation:**<br>True|
|---|---|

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

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Precise ramp stop|Only optimal when the operational speed, for example, the<br>operational speed of a conveyor belt, is constant. This is an open-<br>loop control. Achieves high repetitive precision at the stop point.|
|[1]|Cnt stop with reset|Counts the number of pulses, typically from an encoder, and<br>generates a stop signal after a preprogrammed number of pulses,<br>defined in parameter1-84 Precise Stop Counter Value, has been<br>received at terminal 29 or terminal 33. This is direct feedback with<br>one-way closed-loop control. The counter function is activated<br>(starts timing) at the edge of the start signal (when it changes<br>from stop to start). After each precise stop, the number of pulses<br>counted during ramp-down to 0 RPM are reset.|
|[2]|Cnt stop w/o reset|Same as[2] Cnt stop with resetbut the number of pulses counted<br>during ramp down to 0 RPM are deducted from the counter value<br>entered in parameter1-84 Precise Stop Counter Value. This reset<br>function can be used to compensate for the extra distance done<br>during ramping down and to reduce the impacts of gradual wear<br>of mechanical parts.|

![](../../_img/p0117-11.png){width=720px}

<span id="page-118"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[3]|Speed comp stop|Stops at precisely the same point, regardless of the present speed.<br>The stop signal is delayed internally when the present speed<br>is lower than the maximum speed (set in parameter4-19 Max<br>Output Frequency). The delay is calculated on the basis of the<br>reference speed of the drive and not on the basis of the actual<br>speed. Make sure that the drive has ramped up before activating<br>the speed-compensated stop.|
|[4]|Com cnt stop w/rst|Same as[3] Speed comp stopbut after each precise stop, the<br>number of pulses counted during ramp down to 0 RPM is reset.|
|[5]|Comp cnt stop w/o r|Same as[3] Speed comp stopbut the number of pulses counted<br>during ramp down to 0 RPM is deducted from the counter value<br>entered in parameter1-84 Precise Stop Counter Value. This reset<br>function can be used to compensate for the extra distance done<br>during ramping down and to reduce the impacts of gradual wear<br>of mechanical parts.|

### 1-84 Precise Stop Counter Value

|**Default value:**|100000|**Parameter type:**|Range, 0 - 999999999|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

Enter the counter value to be used in the integrated precise stop function, parameter 1-83 Precise Stop Function. The maximum permissible frequency at terminal 29 or 33 is 110 kHz.

NOTE: Not used for selections [0] Precise ramp stop and [3] Speed comp stop in parameter 1-83 Precise Stop Function.

### 1-85 Precise Stop Speed Compensation Delay

|**Default value:**|10 ms|**Parameter type:**|Range, 0 - 100 ms|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Uint8|**Change during operation:**|True|

Enter the delay time for sensors, PLCs, and so on for use in parameter 1-83 Precise Stop Function. In speed–compensated stop mode, the delay time at different frequencies has a major influence on the stop function.

NOTE: Not used for selections [0] Precise ramp stop, [1] Cnt stop with reset, and [2] Cnt stop w/o reset in parameter 1-83 Precise Stop Function.

### 1-89 Stop Func Torque Ramp Time

|**Default value:**|0.01 s|**Parameter type:**|Range, 0.01 - 3600.00 s|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint32|**Change during operation:**|True|

<span id="page-119"></span>

Configure the time in seconds during which the torque is ramped to 0, after the motor speed is ramped down to the minimum speed as specified in parameter 1-81 Min Speed for Function at Stop [RPM].
