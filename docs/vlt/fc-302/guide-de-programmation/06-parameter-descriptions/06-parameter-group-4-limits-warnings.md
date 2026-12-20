# 6.6 Parameter Group 4- Limits/Warnings

## 6.6.1 4-1* Motor Limits

Define torque, current, and speed limits for the motor, and the reaction of the drive when the limits are exceeded. A limit may generate a message in the display. A warning always generates a message in the display or in the fieldbus. A monitoring function may initiate a warning or a trip after which the drive stops and generates an alarm message.

### 4-10 Motor Speed Direction

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|

NOTE: This parameter cannot be adjusted while the motor is running.

Select the motor speed directions required. Use this parameter to prevent unwanted reversing. When parameter 1-00 Configuration Mode is set to [3] Process, parameter 4-10 Motor Speed Direction is set to [0] Clockwise as default. The setting in parameter 4-10 Motor Speed Direction does not limit options for setting parameter 4-13 Motor Speed High Limit [RPM].

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Clockwise|The reference is set to CW rotation. Reversing input (default|
|||terminal 19) must be open.|
|[1]|Counterclockwise|The reference is set to CCW rotation. Reversing input (default|
|||terminal 19) must be closed. If reversing is required with reverse|
|||input open, the motor direction can be changed by parameter|
|||1-06 Clockwise Direction.|
|[2]|Both directions|Allows the motor to rotate in both directions.|

### 4-11 Motor Speed Low Limit [RPM]

|**Default value:**|Size related|**Parameter type:**|Range, 0 - setting in par. 4-13|
|---|---|---|---|
||||RPM|
|**Setup:**|All setups|**Conversion index:**|67|
|**Data type:**|Uint16|**Change during operation:**|True|

Enter the minimum limit for motor speed. The motor speed low limit can be set to correspond to the manufacturer’s recommended minimum motor speed. The motor speed low limit must not exceed the setting in parameter 4-13 Motor Speed High Limit [RPM].

### 4-12 Motor Speed Low Limit [Hz]

|**Default value:**|Size related|**Parameter type:**|Range, 0 - setting in par. 4-14 Hz|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Uint16|**Change during operation:**|True|

Enter the minimum limit for motor speed. The motor speed low limit can be set to correspond to the minimum output frequency of the motor shaft. The motor speed low limit must not exceed the setting in parameter 4-14 Motor Speed High Limit [Hz].

<span id="page-177"></span>

### 4-13 Motor Speed High Limit [RPM]

|**Default value:**|Size related|**Parameter type:**|Range, 0 - 60000 RPM|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|67|
|**Data type:**|Uint16|**Change during operation:**|True|

Enter the maximum limit for motor speed. The motor speed high limit can be set to correspond to the manufacturer’s maximum nominal motor speed. The motor speed high limit must exceed the setting in parameter 4-11 Motor Speed Low Limit [RPM].

### 4-14 Motor Speed High Limit [Hz]

|**Default value:**|Size related|**Parameter type:**|Range, 0 - 1000.0 Hz|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Uint16|**Change during operation:**|True|

Enter the maximum limit for motor speed in Hz. Parameter 4-14 Motor Speed High Limit [Hz] can be set to correspond to the manufacturer's recommended maximum motor speed. The motor speed high limit must exceed the value in parameter 4-12 Motor Speed Low Limit [Hz]. The output frequency must not exceed 10% of the switching frequency (parameter 14-01 Switching Frequency).

### 4-16 Torque Limit Motor Mode

|**Default value:**|Size related|**Parameter type:**|Range, 0 - 1000.0%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Uint16|**Change during operation:**|True|

NOTE: If changing parameter 4-16 Torque Limit Motor Mode when parameter 1 -00 Configuration Mode is set to [0] Speed open loop, parameter 1-66 Min. Current at Low Speed is automatically readjusted.

NOTE: When parameter 1-00 Configuration Mode is set to [0] Speed open loop, parameter 1-66 Min. Current at Low Speed is automatically readjusted.

NOTE: The torque limit reacts to the actual, non-filtered torque, including torque spikes. This is not the torque that is seen from the LCP or the fieldbus as the torque is filtered.

This function limits the torque on the shaft to protect the mechanical installation.

### 4-17 Torque Limit Generator Mode

|**Default value:**|Size related|**Parameter type:**|Range, 0 - 1000.0%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Uint16|**Change during operation:**|True|

This function limits the torque on the shaft to protect the mechanical installation.

### 4-18 Current Limit

|**Default value:**<br>Size related|**Parameter type:**<br>Range, 1.0 - 1000.0%|
|---|---|

<span id="page-178"></span>

|**Setup:**|All setups|**Conversion index:**|-1|
|---|---|---|---|
|**Data type:**|Uint32|**Change during operation:**|True|

NOTE: If [20] ATEX ETR is selected in parameter 1-90 Motor Thermal Protection, set parameter 4-18 Current Limit current limit to 150%.

This is a true current limit function that continues in the oversynchronous range. However, due to field weakening the motor torque at current limit will drop accordingly when the voltage increase stops above the synchronized speed of the motor.

### 4-19 Max Output Frequency

|**Default value:**|Size related|**Parameter type:**|Range, 1|- 590 Hz|
|---|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1||
|**Data type:**|Uint16|**Change during operation:**|False||

NOTE: This parameter cannot be adjusted while the motor is running.

NOTE: Maximum output frequency cannot exceed 10% of the inverter switching frequency (parameter 14-01 Switching Frequency).

Provides a final limit on the output frequency for improved safety in applications where overspeeding is to be avoided. This limit is final in all configurations (independent of the setting in parameter 1-00 Configuration Mode).

## 6.6.2 4-2* Limit Factors

NOTE:

The following parameters are only available in FC 302:

- Parameter 4-25 Power Limit Motor Factor Source

- Parameter 4-26 Power Limit Gener. Factor Source

### 4-20 Torque Limit Factor Source

|**Default value:**|[0] No function|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select an analog input for scaling the settings in parameter 4-16 Torque Limit Motor Mode and parameter 4-17 Torque Limit Generator Mode 0–100% (or inverse). The signal levels corresponding to 0% and 100% are defined in the analog input scaling, for example parameter group 6-1* Analog Input 1. This parameter is only active when parameter 1-00 Configuration Mode is in [0] Speed Open Loop or [1] Speed Closed Loop.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|No function||
|[2]|Analog in 53||

![](../_img/p0178-18.png){width=701px}

<span id="page-179"></span>

|**Option**|**Name**|**Description**||
|---|---|---|---|
|[4]|Analog in 53 inv|||
|[6]|Analog in 54|||
|[8]|Analog in 54 inv|||
|[10]|Analog in X30-11|||
|[12]|Analog in X30-11 inv|||
|[14]|Analog in X30-12|||
|[16]<br>-21 Speed Limit F|Analog in X30-12 inv<br>actor Source|||
|**Default value:**|[0] No function|**Parameter type:**|Option|
|**Setup:**|All setups|**Conversion index:**|–|
|**Parameter type:**|Uint8|**Change during operation:**|True|

### 4-21 Speed Limit Factor Source

Select an analog input for scaling the settings in parameter 4-19 Max Output Frequency 0–100% (or the other way around). The signal levels corresponding to 0% and 100% are defined in the analog input scaling, for example parameter group 6-1* Analog Input 1. This parameter is only active when parameter 1-00 Configuration Mode is in [4] Torque Open Loop.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|No function||
|[2]|Analog in 53||
|[4]|Analog in 53 inv||
|[6]|Analog in 54||
|[8]|Analog in 54 inv||
|[10]|Analog in X30-11||
|[12]|Analog in X30-11 inv||
|[14]|Analog in X30-12||
|[16]|Analog in X30-12 inv||

### 4-23 Brake Check Limit Factor Source

|**Default value:**|[0] DC-link voltage|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the input source for the function in parameter 2-15 Brake Check. If several drives are carrying out a brake check simultaneously, the resistance in the grid leads to a voltage drop on the mains or DC link and a false brake check can occur. Use an external current sensor on every brake resistor. If an application requires a 100% valid brake check, connect the sensor to an analog input.

<span id="page-180"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|DC-link voltage|The drive performs the brake check by monitoring the DC-link<br>voltage. The drive injects current in the brake resistor, which<br>lowers the DC-link voltage.|
|[1]|Analog input 53|Select to use an external current sensor for brake monitoring.|
|[2]|Analog input 54|Select to use an external current sensor for brake monitoring|

### 4-24 Brake Check Limit Factor

|**Default value:**|98%|**Parameter type:**|Range, 0 - 100%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Uint8|**Change during operation:**|True|

Enter the limit factor that parameter 2-15 Brake Check uses when performing the brake check. The drive uses the limit factor depending on the selection in parameter 4-23 Brake Check Limit Factor Source: [0] DC-link voltage - the drive applies the factor to the EEPROM data in the DC link. [1] Analog Input 53 or [2] Analog Input 54 - the brake check fails if the input current on the analog input is lower than the maximum input current multiplied by the limit factor. For example, in the following configuration the brake check fails if the input current is lower than 16 mA:

- A current transducer with a range of 4–20 mA is connected to analog input 53.

- Parameter 4-24 Brake Check Limit Factor is set to 80%.

### 4-25 Power Limit Motor Factor Source

|**Default value:**|[0] No function|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the input that scales the value in parameter 4-82 Power Limit Motor Mode from 0% to 100%.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|No function||
|[2]|Analog in 53||
|[4]|Analog in 53 inv||
|[6]|Analog in 54||
|[8]|Analog in 54 inv||
|[10]|Analog in X30-11||
|[12]|Analog in X30-11 inv||
|[14]|Analog in X30-12||
|[16]|Analog in X30-12 inv||

### 4-26 Power Limit Gener. Factor Source

|**Default value:**|[0] No function|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

![](../_img/p0180-13.png){width=701px}

<span id="page-181"></span>

Select the input that scales the value in parameter 4-83 Power Limit Generator Mode from 0% to 100%.

|**Option**|**Name**|**Description**||
|---|---|---|---|
|[0]*|No function|||
|[2]|Analog in 53|||
|[4]|Analog in 53 inv|||
|[6]|Analog in 54|||
|[8]|Analog in 54 inv|||
|[10]|Analog in X30-11|||
|[12]|Analog in X30-11 inv|||
|[14]|Analog in X30-12|||
|[16]|Analog in X30-12 inv|||
|-29 Speed Low L<br>**Default value:**|imit Factor Source<br>[0] No function|**Parameter type:**|Option|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

### 4-29 Speed Low Limit Factor Source

Select the input that scales the limit set in parameter 4-11 Motor Speed Low Limit [RPM] or parameter 4-12 Motor Speed Low Limit [Hz] from 0% to 100%.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|No function||
|[2]|Analog in 53||
|[4]|Analog in 53 inv||
|[6]|Analog in 54||
|[8]|Analog in 54 inv||
|[10]|Analog in X30-11||
|[12]|Analog in X30-11 inv||
|[14]|Analog in X30-12||
|[16]|Analog in X30-12 inv||

## 6.6.3 4-3* Motor Feedback Monitoring

This parameter group includes monitoring and handling of motor feedback devices, such as encoders and resolvers.

### 4-30 Motor Feedback Loss Function

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

<span id="page-182"></span>

This function is used to monitor consistency in the feedback signal, that is if the feedback signal is available. Select which action the drive should take if a feedback fault is detected. The selected action is to take place when the feedback signal differs from the output speed by the value set in parameter 4-31 Motor Feedback Speed Error for longer than the value set in parameter 4-32 Motor Feedback Loss Timeout.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Disabled||
|[1]|Warning||
|[2]|Trip||
|[3]|Jog||
|[4]|Freeze output||
|[5]|Max speed||
|[6]|Switch to open loop||
|[7]|Select setup 1||
|[8]|Select setup 2||
|[9]|Select setup 3||
|[10]|Select setup 4||
|[11]|Stop & trip||

### 4-31 Motor Feedback Speed Error

|**Default value:**|300 RPM|**Parameter type:**|Range, 1|- 600 RPM|
|---|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|67||
|**Data type:**|Uint16|**Change during operation:**|True||

Select the minimum allowed error in speed (output speed vs. feedback).

![](../_img/p0182-06.png){width=682px}

**Figure 61: Motor Feedback Speed Error**

### 4-32 Motor Feedback Loss Timeout

|**Default value:**|Size related|**Parameter type:**|Range, 0 - 60 s|
|---|---|---|---|

<span id="page-183"></span>

|**Setup:**|All setups|**Conversion index:**|-2|
|---|---|---|---|
|**Data type:**|Uint16|**Change during operation:**|True|

Set the timeout value allowing the speed error set in parameter 4-31 Motor Feedback Speed Error to be exceeded before enabling the function selected in parameter 4-30 Motor Feedback Loss Function.

### 4-34 Tracking Error Function

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

This function is used to monitor that the application follows the expected speed profile. In closed loop, the speed reference to the PID is compared to the encoder feedback (filtered). In open loop, the speed reference to the PID is compensated for slip and compared to the frequency that is sent to the motor (parameter 16-13 Frequency). The reaction is activated if the measured difference is more than the value specified in parameter 4-35 Tracking Error for the time specified in parameter 4-36 Tracking Error Timeout. A tracking error in closed loop does not imply that there is a problem with the feedback signal. A tracking error can be the result of torque limit at too heavy loads.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Disable||
|[1]|Warning||
|[2]|Trip||
|[3]|Trip after stop||

### 4-35 Tracking Error

|**Default value:**|10 RPM|**Parameter type:**|Range, 1|- 600 RPM|
|---|---|---|---|---|
|**Setups:**|All setups|**Conversion index:**|67||
|**Data type:**|Uint16|**Change during operation:**|True||

Enter the maximum allowed speed error between the motor speed and the output of the ramp when not ramping. In open loop, the motor speed is estimated and in closed loop, it is the feedback from encoder/resolver.

### 4-36 Tracking Error Timeout

|**Default value:**|1 s|**Parameter type:**|Range, 0 - 60 s|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|True|

Enter the timeout period during which an error greater than the value set in parameter 4-35 Tracking Error is allowed.

### 4-37 Tracking Error Ramping

|**Default value:**|100 RPM|**Parameter type:**|Range, 1|- 600 RPM|
|---|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|67||
|**Data type:**|Uint16|**Change during operation:**|True||

<span id="page-184"></span>

Enter the maximum allowed speed error between the motor speed and the output of the ramp when ramping. In open loop, the motor speed is estimated and in closed loop, the encoder measures the speed.

### 4-38 Tracking Error Ramping Timeout

|**Default value:**|1 s|**Parameter type:**|Range, 0 - 60 s|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|True|

Enter the timeout period during which an error greater than the value set in parameter 4-37 Tracking Error Ramping while ramping is allowed.

### 4-39 Tracking Error After Ramping Timeout

|**Default value:**|5 s|**Parameter type:**|Range, 0 - 60 s|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|True|

Enter the timeout period after ramping where parameter 4-37 Tracking Error Ramping and parameter 4-38 Tracking Error Ramping Timeout are still active.

## 6.6.4 4-4* Speed Monitor

### 4-43 Motor Speed Monitor Function

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

NOTE: This parameter is only available in the flux control principle.

Select how the drive reacts when the motor speed monitor-function detects overspeed or wrong rotation direction. When the motor speed monitor is active, the drive detects an error if the following conditions are true for a time period specified in parameter 4-45 Motor Speed Monitor Timeout:

- The actual speed differs from the reference speed in parameter 16-48 Speed Ref. After Ramp [RPM].

- The difference between the speeds exceeds the value in parameter 4-44 Motor Speed Monitor Max.

In speed closed loop, the actual speed is the feedback from the encoder measured during the time defined in parameter 7-06 Speed PID Lowpass Filter Time. In open loop, the actual speed is the estimated motor speed.

![](../_img/p0184-16.png){width=682px}

**Figure 62: Speed Reference and Maximum Allowed Speed Difference**

<span id="page-185"></span>

|Solid line|Parameter16-48 Speed Ref.<br>After Ramp [RPM]|Dotted line<br>Parameter4-44 Motor Speed<br>Monitor Max|
|---|---|---|
|**Option**|**Name**|**Description**|
|[0]|Disabled||
|[1]|Warning|The drive reports_warning 101, Speed monitor_when the speed is<br>outside the limit.|
|[2]|Trip|The drive trips and reports_alarm 101, Speed monitor_.|
|[3]|Jog||
|[4]|Freeze output||
|[5]|Max speed||
|[6]|Switch to open loop||
|[7]|Select setup 1||
|[8]|Select setup 2||
|[9]|Select setup 3||
|[10]|Select setup 4||
|[11]|Stop & trip||
|[12]|Trip/warning|The drive reports_alarm 101, Speed monitor_in running mode and<br>_warning 101, Speed monitor_in stop or coast mode. This option is<br>only available in closed-loop operation.|
|[13]|Trip/catch|Select when there is a need to catch a load, for example when<br>mechanical braking fails. This option is available in closed loop<br>only. The drive trips and reports_alarm 101, Speed monitor_in<br>running mode. In stop mode, the drive catches the flying load<br>and reports_warning 101, Speed monitor_. In catch mode, the drive<br>applies holding torque to control the 0 speed on a potentially<br>malfunctioning brake (closed loop). To exit this mode, send a new<br>start signal to the drive. A coast or Safe Torque Off also terminates<br>the function.|

### 4-44 Motor Speed Monitor Max

|**Default value:**|300 RPM|**Parameter type:**|Range, 10 - 500 RPM|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|67|
|**Data type:**|Uint16|**Change during operation:**|True|

NOTE: Only available in flux control principle.

Enter the maximum allowable speed deviation between the actual mechanical shaft speed and the value in parameter 16-48 Speed Ref. After Ramp [RPM].

### 4-45 Motor Speed Monitor Timeout

|**Default value:**<br>0.1 s|**Parameter type:**|Range, 0 - 60 s|
|---|---|---|

<span id="page-186"></span>

|**Setup:**|All setups|**Conversion index:**|-2|
|---|---|---|---|
|**Data type:**|Uint16|**Change during operation:**|True|

NOTE: Only available in flux control principle.

Enter the timeout period during which a deviation defined in parameter 4-44 Motor Speed Monitor Max is allowable. The timer for this parameter is reset if the deviation stops exceeding the value in parameter 4-44 Motor Speed Monitor Max.

### 4-46 Motor Protection Current Limit

|**Default value:**|0 A|**Parameter type:**|Range, 0 - 10000.00 A|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint32|**Change during operation:**|False|

Set the peak motor current at which the drive disables the PWM to protect the motor.

### 4-47 Motor Protection Reaction Time

|**Default value:**|10 us|**Parameter type:**|Range, 0.1 - 100 us|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-7|
|**Data type:**|Uint16|**Change during operation:**|False|

The maximum time the peak motor current can exceed the motor protection current limit before the drive disables the PWM to protect the motor.

### 4-49 Motor Check Time Interval

|**Default value:**|[0] As fast as possible|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the time interval at which the connections between the motor and the drive are checked, when the motor is stopped. The motor check is performed at a specified interval, unless the motor is started in between.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|As fast as possible|The motor time constant (x10) is used as the time interval to check|
|||the motor.|
|[5]|Every 1 hour||
|[10]|Every 2 hours||
|[15]|Every 12 hours||
|[20]|Every 24 hours||

## 6.6.5 4-5* Adjustable Warnings

Use these parameters for adjustable warning limits for current, speed, reference, and feedback. Warnings are shown on the LCP and can be programmed to be outputs or to be read out via fieldbus in the extended status word.

<span id="page-187"></span>

![](../_img/p0187-01.png){width=682px}

**Figure 63: Adjustable Warnings**

### 4-50 Warning Current Low

|**Default value:**|0 A|**Parameter type:**|Range, 0 - setting in par. 4-51|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint32|**Change during operation:**|True|

Enter the ILOW value. When the motor current drops below this limit, the display reads _Current Low_ . The signal outputs can be programmed to produce a status signal on terminal 27 or 29 (FC 302 only) and on relay output 01 or 02 (FC 302 only). Refer to <u>Figure 63.</u>

### 4-51 Warning Current High

|**Default value:**|Size related|**Parameter type:**|Range, setting in par. 4-50 -|
|---|---|---|---|
||||setting in par. 16-37|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint32|**Change during operation:**|True|

Enter the IHIGH value. When the motor current exceeds this limit, the display reads _Current High_ . The signal outputs can be programmed to produce a status signal on terminal 27 or 29 (FC 302 only) and on relay output 01 or 02 (FC 302 only). Refer to <u>Figure 63.</u>

### 4-52 Warning Speed Low

|**Default value:**|0 RPM|**Parameter type:**|Range, 0 - setting in par. 4-53|
|---|---|---|---|
||||RPM|
|**Setup:**|All setups|**Conversion index:**|67|
|**Data type:**|Uint16|**Change during operation:**|True|

Enter the nLOW value. When the motor speed exceeds this limit, the display reads _Speed low_ . The signal outputs can be programmed to produce a status signal on terminal 27 or 29 (FC 302 only) and on relay output 01 or 02 (FC 302 only). Refer to Figure 63.

<span id="page-188"></span>

### 4-53 Warning Speed High

|**Default value:**|Size related|**Parameter type:**|Range, setting in par. 4-53 -|
|---|---|---|---|
||||60000 RPM|
|**Setup:**|All setups|**Conversion index:**|67|
|**Data type:**|Uint16|**Change during operation:**|True|

Enter the nHIGH value. When the motor speed exceeds this value, the display reads _Speed high_ . The signal outputs can be programmed to produce a status signal on terminals 27 or 29 (FC 302 only) and on relay outputs 01 or 02 (FC 302 only). Refer to Figure 63.

### 4-54 Warning Reference Low

|**Default value:**|-999999.999|**Parameter type:**|Range, -999999.999 - setting in|
|---|---|---|---|
||||par. 4-55|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Int32|**Change during operation:**|True|

Enter the lower reference limit. When the actual reference drops below this limit, the display indicates RefLOW. The signal outputs can be programmed to produce a status signal on terminal 27 or 29 (FC 302 only) and on relay output 01 or 02 (FC 302 only).

### 4-55 Warning Reference High

|**Default value:**|999999.999|**Parameter type:**|Range, setting in par. 4-54 -|
|---|---|---|---|
||||999999.999|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Int32|**Change during operation:**|True|

Enter the upper reference limit. When the actual reference exceeds this limit, the display reads Refhigh. The signal outputs can be programmed to produce a status signal on terminal 27 or 29 (FC 302 only) and on relay output 01 or 02 (FC 302 only).

### 4-56 Warning Feedback Low

|**Default value:**|Size related|**Parameter type:**|Range, -999999.999 - setting in|
|---|---|---|---|
||||par. 4-57|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Int32|**Change during operation:**|True|

Enter the lower feedback limit. When the feedback drops below this limit, the display reads FeedbLow. The signal outputs can be programmed to produce a status signal on terminal 27 or 29 (FC 302 only) and on relay output 01 or 02 (FC 302 only).

### 4-57 Warning Feedback High

|**Default value:**|Size related|**Parameter type:**|Range, par. 4-56 - 999999.99|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Int32|**Change during operation:**|True|

Enter the upper feedback limit. When the feedback exceeds this limit, the display reads FeedbHigh. The signal outputs can be programmed to produce a status signal on terminal 27 or 29 (FC 302 only) and on relay output 01 or 02 (FC 302 only).

<span id="page-189"></span>

### 4-58 Missing Motor Phase Function

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

The function detects missing motor phase while the motor is running. Shows alarms 30, 31, 32 if a motor phase is missing. Enable this function to protect the application and motor from malfunctioning if a motor phase is missing.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Disabled|The drive does not issue a missing motor phase alarm.|
|[1]|Trip 100 ms|The drive performs a scan for 100 ms to detect missing motor<br>phase. When a missing motor phase is detected, the drive trips.<br>This selection is recommended when the motor is running at a<br>speed of 10 Hz and above.|
|[2]|Trip 1000 ms|The drive performs a scan for 1000 ms to detect missing motor<br>phase. When a missing motor phase is detected, the drive trips.<br>This selection is recommended when the motor is running at a<br>low speed of 1 Hz and above.|
|[3]|Trip 100 ms 3ph detec.|NOTE:Only available in in flux closed loop. To activate for U/f and<br>VVC+. set parameter4-59 Motor Check at Startto[0] On.<br>This option is relevant for applications where the motor load and<br>motor currents are very low, such as lowering a lift. Selecting this<br>option allows to prevent false motor phase detection due to low<br>currents. The drive performs a scan for 100 ms to detect missing<br>motor phases.|
|[5]|Motor check|NOTE:This option is only available in FC 302.|
|||NOTE:The motor automatically resumes operation when the<br>motor is reconnected.|
|||This option allows disconnection of the motor with a service<br>switch without issuing an alarm. The drive coasts and<br>automatically resumes operation when the motor is reconnected.|

The following table details the detection of missing motor phase function for different motor control principles:

**Table 21: Missing Motor Phase for Different Motor Control Principles**

|**Option**|**Missing motor**<br>**phase function**|**U/f**|**VVC+**|**Flux open loop**|**Flux closed loop**|
|---|---|---|---|---|---|
|[0]|Disabled|No function.||||
|[1]|Trip 100 ms|Detects missing 1<br>phase.|Detects missing 1<br>phase.|Detects 1–3 phases.|Detects 1–3 phases.|
|[2]|Trip 1000 ms|Detects missing 1<br>phase.|Detects missing 1<br>phase.|Detects missing 1<br>phase.|N/A|

<span id="page-190"></span>

**Table 21: Missing Motor Phase for Different Motor Control Principles -** (continued)

|**Option**|**Missing motor**<br>**phase function**|**U/f**<br>**VVC+**|**Flux open loop**|**Flux closed loop**|
|---|---|---|---|---|
|[3]|Trip 100 ms 3 phase<br>limit|N/A<sup>(1)</sup>|||
|[5]|Motor check (service<br>switch)|Coasts if the motor is disconnected o|r auto started when the mot|or is reconnected.|

_1) When parameter 4-59 Motor Check at Start is set to [1] On, 3-phase detection is enabled for U/f and VVC+ motor control._

### 4-59 Motor Check at Start

|**Default value:**|[0] Off|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

NOTE: Adjusting this parameter while the motor is running will not have effect until the next motor start.

This function detects missing motor phase before each start. Shows _alarm 30_ , _alarm 31_ , _alarm 32_ if motor phases are missing. In these cases, the drive trips and an alarm is issued. The function has been developed to avoid disengaging a mechanical brake if motor phases are missing, for example, in lift applications.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Off|**CAUTION**|
|||RISK OF MOTOR DAMAGE|
|||Using this option may lead to motor damage.|
|||l Select[1] Onto make the drive check that all 3 motor<br>phases are present.|
|||The drive does not issue a missing motor phase alarm.|
|[1]|On|Before each start, the drive checks if all 3 motor phases are<br>present. The check is performed without any shaft movement. The<br>function also enables 3-phase detection in U/f and VVC+ mode.<br>See description in parameter4-58 Missing Motor Phase Function.|

The following table details the motor check at start for different motor control principles:

**Table 22: Motor Check at Start for Different Motor Control Principles**

|**Option**|**Motor check at start**|**U/f**|**VVC+**|**Flux open loop**|**Flux closed loop**|
|---|---|---|---|---|---|
|[0]|Off|No function.|N/A|||
|[1]|On|||||

## 6.6.6 4-6* Speed Bypass

Some systems require that certain output frequencies of speeds are avoided due to resonance problems in the system. A maximum of 4 frequency or speed ranges can be avoided.

<span id="page-191"></span>

### 4-60 Bypass Speed From [RPM]

|**Default value:**|Size related|**Parameter type:**|Array [4]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|67|
|**Data type:**|Uint16|**Change during operation:**|True|

Some systems call for avoiding certain output speeds due to resonance problems in the system. Enter the lower limits of the speeds to be avoided.

### 4-61 Bypass Speed From [Hz]

|**Default value:**|Size related|**Parameter type:**|Array [4]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Uint16|**Change during operation:**|True|

Some systems require that certain output frequencies or speeds are avoided due to resonance problems in the system. Enter the lower limits of the speeds to be avoided.

### 4-62 Bypass Speed To [RPM]

|**Default value:**|Size related|**Parameter type:**|Array [4]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|67|
|**Data type:**|Uint16|**Change during operation:**|True|

Some systems call for avoiding certain output speeds due to resonance problems in the system. Enter the upper limits of the speeds to be avoided.

### 4-63 Bypass Speed To [Hz]

|**Default value:**|Size related|**Parameter type:**|Array [4]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Uint16|**Change during operation:**|True|

Some systems require that certain output frequencies or speeds are avoided due to resonance problems in the system. Enter the upper limits of the speeds to be avoided.

## 6.6.7 4-7* Position Monitor

### 4-70 Position Error Function

|**Default value:**|[0] Disabled|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the function which is activated when the position error exceeds the maximum allowed value. Position error is the difference between the actual position and the commanded position. The position error is the input for the position PI controller.

<span id="page-192"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Disabled|The drive does not monitor the position error.|
|[1]|Warning|The drive issues a warning when the maximum allowed position<br>error is exceeded. The drive continues operation.|
|[2]|Trip|The drive trips when the maximum allowed position error is<br>exceeded.|
|[4]|Stop & Trip||
|[6]|Qstop & trip||

### 4-71 Maximum Position Error

|**Default value:**|1000 AbsolutionPositionUnit|**Parameter type:**|Range, 0 - 2147483647|
|---|---|---|---|
||||AbsolutionPositionUnit|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int32|**Change during operation:**|True|

NOTE: This parameter is only available in FC 302 with IMC software version 48.0X or newer.

Enter the maximum allowed position tracking error in position units defined in parameter group 17-7* Position Scaling. If this value is exceeded during the time set in parameter 4-72 Position Error Timeout, the position error function in parameter 4-70 Position Error Function is activated.

### 4-72 Position Error Timeout

|**Default value:**|0.100 s|**Parameter type:**|Range, 0.000 - 60.000 s|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Uint16|**Change during operation:**|True|

NOTE: This parameter is only available in FC 302 with IMC software version 48.0X or newer.

If the error defined in parameter 4-71 Maximum Position Error is present longer than the time in this parameter, the drive activates the function selected in parameter 4-70 Position Error Function.

### 4-73 Position Limit Function

|**Default value:**|[3] Abs. pos. mode stop|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the function which is activated when the position is outside the limits defined in parameter 3-06 Minimum Position and parameter 3-07 Maximum Position.

<span id="page-193"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Disabled|The drive does not monitor the position limits.|
|[1]|Warning|The drive issues a warning when the position is outside the limits.|
|[2]|Warning & Trip|The drive issues a warning when the set target is outside the<br>position limits. The drive starts the positioning and then trips<br>when the position limit is reached.|
|[3]*|Abs. Pos. Mode Stop|The drive monitors position limits only in absolute positioning<br>mode. The drive issues a warning and stops at the position limit<br>when the target position is outside the position limits.|
|[4]|Abs. Pos. Md. Stop & Trip|The drive monitors position limits only in absolute positioning<br>mode. The drive stops at the position limit and trips when the<br>target position is outside the position limits.|
|[5]|Position Stop|When the set target is outside the position limits, the drive uses<br>the position limit as target. This option works in all modes of<br>operation including speed and torque control. The drive issues a<br>warning when at limit position.|
|[6]|Position Stop & Trip|When the set target is outside the position limits, the drive uses<br>the position limit as target. This option works in all modes of<br>operation including speed and torque control. The drive trips<br>when at limit position.|
|[7]|Speed Stop|When the set target is outside the position limits, the drive<br>performs a ramp down and stops at the limit position. This option<br>works in all modes of operation. The drive issues a warning stop.|
|[8]|Speed Stop & Trip|When the set target is outside the position limits, the drive<br>performs a ramp down and stops at the limit position. This option<br>works in all modes of operation. The drive trips at stop.|

4-74 Start Fwd/Rev Function

|**Default value:**|[0] Stop|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

NOTE: This parameter is only available in FC 302 with IMC software version 48.2X or newer.

Select the action that the drive executes when there is an active signal on a digital input with options [12] Enable Start Forward or [13] Enable Start Reverse selected. The drive executes the function selected in this parameter when running into an end limit switch and then the motion is only allowed in the opposite direction. When an option with trip is selected, the drive can resume motion only after reset.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Stop|The drive stops the motor.|
|[1]|Stop & Warning|The drive stops the motor and shows_warning 215, Start Fwd/Rev_.|
|[2]|Stop & Trip|The drive stops the motor and trips with_alarm 215, Start Fwd/Rev_.|
|[3]|Qstop|The drive performs the quick stop.|

<span id="page-194"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[4]|Qstop & Warning|The drive performs the quick stop and shows_warning 215, Start_<br>_Fwd/Rev_.|
|[5]|Qstop & Trip|The drive performs the quick stop and trips with_alarm 215, Start_<br>_Fwd/Rev_.|
|[6]|Coast|The drive coasts the motor.|
|[7]|Coast & Warning|The drive coasts the motor and trips with_warning 215, Start Fwd/_<br>_Rev_.|
|[8]|Coast & Trip|The drive coasts the motor and trips with_alarm 215, Start Fwd/Rev_.|
|[9]|Zero Speed Ref|The drive ramps down and keeps the motor magnetized at 0<br>speed. In the positioning and the synchronization modes, the<br>position controller stays active and retains the actual position.|
|[10]|Zero Sp. Ref. & War.|Same as option[9] Zero Speed Refand shows_warning 215, Start_<br>_Fwd/Rev_.|

### 4-75 Touch Timeout

|**Default value:**|6000.0 s|**Parameter type:**|Range, 0.1 - 6000.0 s|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Uint16|**Change during operation:**|True|

NOTE: This parameter is only available in FC 302 with IMC software version 48.2X or newer.

Enter the timeout for the touch probe positioning. If the drive does not detect the touch probe sensor before the timeout when the touch probe positioning is active, the drive trips with _alarm 216, Touch Timeout_ . The value 6000 equals Off.

## 6.6.8 4-8* Power Limit

NOTE: This parameter group is only available in FC 302.

### 4-80 Power Limit Func. Motor Mode

|**Default value:**|[0] Disabled|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select whether the power limit function is enabled. Define the power limit motor mode in parameter 4-82 Power Limit Motor Mode.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Disabled||
|[1]|Enabled||
|[2]|When activated|Activation via a digital input or a fieldbus.|

<span id="page-195"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[3]|Calculate speed limit|Calculates the maximum possible speed. The value can be read in<br>18-64 Power Based Speed Limitor via PCD data.|
|[4]|Calculate and limit speed|Calculates and limits the maximum possible speed. The value can<br>be read in parameter4-13 Motor Speed High Limit [RPM]or via<br>PCD data.|

### 4-81 Power Limit Func. Generator Mode

|**Default value:**|[0] Disabled|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select whether the power limit function is enabled in generating mode. Define the power limit motor mode in parameter 4-83 Power Limit Generator Mode.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Disabled||
|[1]|Enabled||
|[2]|When activated|Activation via a digital input or a fieldbus.|
|[3]|Calculate speed limit|Calculates the maximum possible speed which can be read in<br>parameter18-64 Power Based Speed Limitor via PCD data.|
|[4]|Calculate and limit speed|Calculates and limits the maximum possible speed. The value can<br>be read in parameter4-13 Motor Speed High Limit [RPM]or via<br>PCD data.|

### 4-82 Power Limit Motor Mode

|**Default value:**|100.0%|**Parameter type:**|Range, 0.0 - 200.0%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Uint16|**Change during operation:**|True|

Enter the maximum output power when the power limit function is active. Related parameters: parameter 1-20 Motor Power [kW], parameter 1-21 Motor Power [HP].

### 4-83 Power Limit Generator Mode

|**Default value:**|100.0%|**Parameter type:**|Range, 0.0 - 200.0%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Uint16|**Changing during operation:**|True|

Enter the maximum generating power when the power limit function is active. Related parameters: parameter 1-20 Motor Power [kW], parameter 1-21 Motor Power [HP].

<span id="page-196"></span>

## 6.6.9 4-9* Directional Limits

The directional limits functionality allows specifying different torque and speed limits for different combinations of torque application direction and rotation direction. In <u>Figure 64, quadrants 1–4 show different combinations of rotation direction and torque application,</u> and the parameters that act in different quadrants.

![](../_img/p0196-03.png){width=682px}

**Figure 64: Example of Directional Limits**

A speed limit value cannot exceed the value of parameter 4-13 Motor Speed High Limit [RPM] or parameter 4-14 Motor Speed High Limit [Hz]. A torque limit value cannot exceed the value of parameter 4-16 Torque Limit Motor Mode or parameter 4-17 Torque Limit Generator Mode.

### 4-90 Directional Limit Mode

|**Default value:**|[0] Disabled|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select whether the directional limits are enabled. With directional limits enabled, it is possible to specify different speed and torque limits for clockwise and counterclockwise rotation directions.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Disabled|Directional limits are disabled.|
|[1]|Enabled|Directional limits are active for the speed values.|
|[2]|Torque|Directional limits are active for the torque values.|
|[3]|Speed and torque|Directional limits are active for both torque and speed values.|

### 4-91 Positive Speed Limit [RPM]

|**Default value:**|Size related|**Parameter type:**|Range, 0 - par. 4-13 RPM|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|67|
|**Data type:**|Uint16|**Change during operation:**|True|

<span id="page-197"></span>

Enter the limit for the motor speed when the rotation direction is clockwise.

### 4-92 Positive Speed Limit [Hz]

|**Default value:**|Size related|**Parameter type:**|Range, 0 - par. 4-14 Hz|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Uint16|**Change during operation:**|True|

Enter the limit for the motor speed when the rotation direction is clockwise.

### 4-93 Negative Speed Limit [RPM]

|**Default value:**|Size related|**Parameter type:**|Range, 0 - par. 4-13 RPM|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|67|
|**Data type:**|Uint16|**Change during operation:**|True|

Enter the limit for the motor speed when the rotation direction is counterclockwise.

### 4-94 Negative Speed Limit [Hz]

|**Default value:**|Size related|**Parameter type:**|Range, 0 - par. 4-14 Hz|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Uint16|**Change during operation:**|True|

Enter the limit for the motor speed when the rotation direction is counterclockwise.

### 4-95 Positive Torque Limit

|**Default value:**|Size related|**Parameter type:**|Range, 0 - 160.0%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Uint16|**Change during operation:**|True|

Enter the limit for the motor torque when the rotation direction is clockwise.

### 4-96 Negative Torque Limit

|**Default value:**|Size related|**Parameter type:**|Range, 0 - 160.0%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Uint16|**Change during operation:**|True|

Enter the limit for the motor torque when the rotation direction is counterclockwise.
