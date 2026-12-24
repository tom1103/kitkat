# Step 4: Operation Mode

The iC7-HVACR application supports 2 different operation modes: speed control and process control.

![](../../_img/p0053-08.png){width=682px}

**Figure 49: Speed Control vs. Process Control**

### Speed control (open loop)

A built-in speed controller provides accurate control of the rotational speed of the motor without requiring a feedback signal. Motor speed is determined by applying a speed reference or by setting the speed when in local mode. Open loop is also used if the frequency converter is part of a closed-loop control system based on an external PID controller providing a speed reference signal for the drive.

The operation mode Speed Control is used in applications when the drive is used for controlling the speed of the motor according to a given reference. The operation mode Speed Control is also used if the frequency converter is part of a closed-loop control system based on an external controller providing the speed reference signal as output.

### Process control (closed loop)

The process controller controls a process in a system where a constant pressure, flow, or temperature is needed, for example. A feedback signal from the application is connected to the drive, providing the actual process value. By controlling the motor speed, the controller ensures that the output matches the reference provided. The reference source and the feedback signals are converted and scaled to the actual values controlled.

The operation mode of the drive is selected with parameter 5.4.2.16 Operation Mode.

## Step 4a: Speed Control/Ramp Settings

#### Prerequisites:

Configuration steps 1 through 3 have been performed.

The basic configuration for speed control in open loop is shown here. See _Configuration Examples_ for more configurations.

<span id="page-54"></span>

![](../../_img/p0054-01.png){width=682px}

**Figure 50: Wiring Diagram Example - Speed Control with Integrated I/O**

1. Configure the operation mode for speed control.

|**Index**|**Parameter name**|**Example setting**|**Parameter num-**|
|---|---|---|---|
||||**ber**|
|5.4.2.16|Operation Mode|Speed control|2500|

2. Configure speed limit settings.

|**Index**|**Parameter name**|**Example setting**|**Parameter num-**|
|---|---|---|---|
||||**ber**|
|5.8.3.1|Positive Speed Limit|50 Hz|1729|
|5.8.3.3|Minimum Speed Limit|0 Hz|1722|

3. Configure the type and source of the speed reference.

This example assumes that advanced control place is selected in parameter 5.5.2.1 Control Place Selection (see also configuration step 2: <u>Step 2: Control Place Settings).</u>

|**Index**|**Parameter name**|**Example setting**|**Parameter num-**|
|---|---|---|---|
||||**ber**|
|5.5.6.20|Cmb. Speed Reference Source|Fieldbus reference, Reference 1 input|1915|

<span id="page-55"></span>

|**Index**|**Parameter name**|**Example setting**|**Parameter num-**<br>**ber**|
|---|---|---|---|
|5.8.4.1|Speed Reference 1 Input|Integrated I/O T33|501|
|5.8.4.3|Speed Reference 1 Maximum|50.0 Hz|1724|
|5.8.4.4|Speed Reference 1 Minimum|0.0 Hz|1725|
|**Index**|**Parameter name**|**Example setting**|**Parameter num-**<br>**ber**|
|9.5.2.1|T33 Terminal Mode|Analog input|2020|
|9.5.2.2|T33 Terminal Type|Voltage|2273|
|9.5.2.3|T33 Minimum Value|0 V|2272|
|9.5.2.4|T33 Maximum Value|10 V|2271|

4. Configure digital inputs for commands Coast and Start.

This example assumes that combined control place is selected in parameter 5.5.2.1 Control Place Selection (see also configuration step 2: <u>Step 2: Control Place Settings).</u>

|**Index**|**Parameter name**|**Example setting**|**Parameter num-**|
|---|---|---|---|
||||**ber**|
|5.5.6.1|Combined Start Input A|Fieldbus start|4722|
|5.5.6.2|Combined Start Input B|Integrated I/O T13 digital input|4742|
|5.5.6.9|Combined Coast Inverse Input A|Fieldbus coast|4724|
|5.5.6.10|Combined Coast Inverse Input B|Integrated I/O T16 digital input|4744|

5. Configure the ramp settings (acceleration and deceleration)

   - a. Configure linear ramps and ramp selection, see <u>Linear Ramps and Ramp Selection.</u>

   - b. Configure initial, final, and check valve ramps, see <u>Initial, Final, and Check Valve Ramps.</u>

6. Perform a rotation check.

It is recommended to perform a rotation check to verify the direction of motor rotation and to change it when needed.

|**Index**|**Parameter name**|**Example setting**|**Parameter num-**|
|---|---|---|---|
||||**ber**|
|4.2.1.7|Motor Rotation Check|ON|7050|

## Linear Ramps and Ramp Selection

Ramps specify the acceleration and deceleration times of the drive. Reaching the desired speed references in a controlled manner is key for application protection and performance.

The ramp acceleration and deceleration times can be programmed separately. All ramps are linear, providing constant acceleration at the specified intervals.

This diagram illustrates the basic normal ramp behavior:

<span id="page-56"></span>

![](../../_img/p0056-01.png){width=682px}

**Figure 51: Acceleration and Deceleration Ramps**

#### Prerequisites:

Motor data is programmed, in particular parameter 4.2.2.3 Motor Nominal Speed.

Configure linear ramps by these steps:

1. For simple acceleration and deceleration ramps, configure the following parameters:

|**Index**|**Name**|**Number**|**Impact**|
|---|---|---|---|
|5.8.6.2.2|Ramp 1 Accel. Time|1101|Specifies the acceleration time from 0 to motor<br>nominal speed, configured with parameter4.2.2.3<br>Motor Nominal Speed.|
|5.8.6.2.3|Ramp 1 Decel. Time|1105|Specifies the acceleration time from motor nomi-<br>nal speed, configured with parameter4.2.2.3 Motor<br>Nominal Speed, to 0.|

Example:

|**Index**|**Parameter name**|**Example setting**|**Parameter number**|
|---|---|---|---|
|5.8.6.1.1|Ramp Selector|Ramp 1|1100|
|5.8.6.2.2|Ramp 1 Accel. Time|5 s.|1101|
|5.8.6.2.3|Ramp 1 Decel. Time|5 s.|1105|

2. It is possible to configure up to 4 different sets of acceleration and deceleration ramps. This can be useful if the application needs to have different acceleration and deceleration times depending on conditions.

The active ramp can be set directly or be set through a 2 bit pattern in the form of digital inputs or CTW bits (fieldbus). Configure the logic that decides how to select between ramps 1, 2, 3, and 4.

|**Index**|**Name**|**Number**|**Impact**|
|---|---|---|---|
|5.8.6.1.1|Ramp Selector|1100|Select which ramp to use (1, 2, 3, or 4) or selectBit<br>Selectionto use a 2-bit pattern.|
|5.8.6.1.2|Ramp Selection Bit 0 Input|1130|Only relevant if parameter5.8.6.1.1 Ramp Selectoris<br>set toBit Selection. Select the source that represents<br>bit 0 in the 2-bit pattern.|
|5.8.6.1.3|Ramp Selection Bit 1 Input|1131|Only relevant if parameter5.8.6.1.1 Ramp Selectoris<br>set toBit Selection. Select the source that represents<br>bit 1 in the 2-bit pattern.|

<span id="page-57"></span>

Specify additional ramp times (2, 3, and 4) as per application needs.

|**Index**|**Name**|**Impact**|
|---|---|---|
|5.8.6.*.2|Ramp * Accel. Time|Specifies the acceleration time from 0 to motor nominal<br>speed, configured with parameter4.2.2.3 Motor Nominal<br>Speed.|
|5.8.6.*.3|Ramp * Decel. Time|Specifies the acceleration time from motor nominal speed,<br>configured with parameter4.2.2.3 Motor Nominal Speed, to 0.|

## Initial, Final, and Check Valve Ramps

Beside normal ramps, the drive supports special ramps that can be useful in pump or compressor applications, for example. These ramps are all optional, and are available in parameter group 5.8 Pump Ramps. Their function is illustrated in the following image

![](../../_img/p0057-05.png){width=682px}

**Figure 52: Special Ramps**

- Initial ramp: Useful in applications where a separate (fast) acceleration is needed to avoid running below a minimum speed for too long.

- Check valve ramp: Useful in pumping applications that require a specific (slow, soft) closure of the check valve.

- Final ramp: Useful in applications where a separate (fast) deceleration is needed to avoid running below a minimum speed for too long.

#### Prerequisites:

Normal ramps have been configured.

Special ramp configuring steps:

1. Configure the following parameters to enable the ramps desired.

<span id="page-58"></span>

|**Index**|**Name**|**Number**|**Impact**|
|---|---|---|---|
|5.8.6.7.1|Initial Ramp Time|1460|Specifies the ramp time from 0 to the minimum<br>speed limit, configured with parameter5.8.3.3<br>Minimum Speed Limit. 0 means that the initial ramp<br>is disabled.|
|5.8.6.7.2|Final Ramp Time|1461|Specifies the ramp time from the check valve speed<br>limit, configured with parameter5.8.6.7.4 Check<br>Valve Speed Limit, to 0.|
||||IMPORTANT: If a check valve ramp is not configured,<br>the final ramp defines the ramp time from the minimum<br>speed limit, configured with5.8.3.3 Minimum Speed<br>Limit, to 0.|
|5.8.3.3|Minimum Speed Limit|1722|Defines the minimum speed limit of the application.<br>The application must not run slower than this limit<br>under normal circumstances.|
|5.8.6.7.3|Check Valve Ramp Time|1462|Specifies the ramp time from the minimum speed<br>limit, configured with parameter5.8.3.3 Minimum<br>Speed Limit, to a specific check valve speed,<br>configured with parameter5.8.6.7.4 Check Valve<br>Speed Limit. 0 means that the final ramp is disabled.|
|5.8.6.7.4|Check Valve Speed Limit|1463|The speed limit at which the check valve ramp is de-<br>activated.|

## Step 4b: Process Control Settings

The built-in process controller is used to control processes based on the feedback sensor signal. Examples of controlled process variables are flow, pressure, and temperature.

The auto-tuning feature ensures accurate PID control adjustment. In addition, the built-in controller supports inverse control for applications such as level control or the control of a vacuum pump. In such applications, increasing the drive speed decreases the feedback value.

The example in this section describes the extra configurations required to set up a pressure control loop with a single feedback signal, according to the following illustration and wiring diagram.

NOTE: The HVACR software supports up to 3 independent feedback signals for calculating 1 resulting feedback value to be used for the process control, or as individual feedback signals for multi-zone control. The required parameters are in parameter group 5.10.4 Feedback and parameter group 5.10.8 Multi Zone.

<span id="page-59"></span>

![](../../_img/p0059-01.png){width=682px}

**Figure 53: Process Controller**

This configuration setup contains the following features:

- A pressure transducer to measure the pressure of the system. This data is used as feedback. The sensor is supplied power by the 24 V supply of the drive.

- A potentiometer to adjust the setpoint, and a switch for the start signal which is connected to digital input 1 (terminal 13) on the Integrated I/O. See the following wiring drawing example.

![](../../_img/p0059-06.png){width=682px}

**Figure 54: Wiring Diagram Example - Process Control with Integrated I/O**

To set up the drive for process control according to the preceding illustration, perform the following steps:

1. Perform the configuration steps 1–3.

2. Configure the speed limits and the ramp as described in <u>Step 4a: Speed Control/Ramp Settings.</u>

3. Set the operation mode to process control and select the process unit.

<span id="page-60"></span>

|**Index**|**Parameter name**|**Recommended settings**|**Parameter num-**|
|---|---|---|---|
||||**ber**|
|5.4.2.16|Operation Mode|Process Control|2500|
|5.10.2.3|Process Unit|Bar|6628|

4. Configure the reference in the settings for the control place. See <u>Step 2: Control Place Settings.</u>

|**Index**|**Parameter name**|**Recommended settings**|**Parameter num-**|
|---|---|---|---|
||||**ber**|
|5.5.6.20|Cmb. Process Reference Source|Fieldbus reference/Reference 1 input|6054|

5. Adjust settings for the process reference and for the feedback according to the application. In this example, the operating range is 0–4 bar.

|**Index**|**Parameter name**|**Example setting**|**Parameter num-**<br>**ber**|
|---|---|---|---|
|5.10.2.4|Process Input Max Limit.|4 bar|6013|
|5.10.2.5|Process Input Min Limit.|0 bar|6014|
|5.10.3.3|Process Reference 1 Input|Integrated I/O T33 Analog Input|6025|
|5.10.4.1|Feedback Mode|Feedback 1|6008|
|5.10.4.2|Feedback 1 Type|Analog Feedback Terminal|6021|
|5.10.4.3|Feedback 1 Maximum Scaling|4 bar|6015|
|5.10.4.4|Feedback 1 Minimum Scaling|0 bar|6016|
|5.10.4.5|Analog Input Feedback 1|Integrated I/O T34 Analog Input|6027|

6. Configure the electrical characteristics of the analog input terminals 33 and 34 for reference and feedback.

**Table 12: Terminal 33 Settings**

|**Index**|**Parameter name**|**Example setting**|**Parameter num-**|
|---|---|---|---|
||||**ber**|
|9.5.2.2|T33 Terminal Type|Voltage|2273|
|9.5.2.3|T33 Minimum Value|0 V|2272|
|9.5.2.4|T33 Maximum Value|10 V|2271|

**Table 13: Terminal 34 Settings**

|**Index**|**Parameter name**|**Example setting**|**Parameter num-**|
|---|---|---|---|
||||**ber**|
|9.5.3.2|T34 Terminal Type|Current|2279|
|9.5.3.3|T34 Minimum Value|4 mA|2278|
|9.5.3.4|T34 Maximum Value|20 mA|2277|

7. To ensure optimum control performance for the system, perform auto-tuning of the process controller. The optimization of the settings is for the reference or a typical reference of the system.

<span id="page-61"></span>

iC7 Series HVACR > Application Guide > Configuring the Drive

|**Index**|**Parameter name**|**Example setting**|**Parameter num-**|
|---|---|---|---|
||||**ber**|
|5.10.7.1|Process Controller Auto Tuning|Enabled|6901|
|5.10.7.2|Auto Tuning Reference|2.3 bar|6902|

IMPORTANT: Default settings do not require modification before performing auto tuning.

IMPORTANT: Parameter 5.10.7.1 Process Controller Auto Tuning is disabled automatically after auto tuning is completed.

8. To start auto-tuning, apply a start signal to terminal 13 of the Integrated I/O.

IMPORTANT: If the start signal has been removed after completing auto-tuning, a new start signal is required to start the application.

9. In applications like pressure control with centrifugal fans or pumps, additional energy savings can be achieved by using the Automatic Energy Optimization (AEO) function. To use this feature, configure the following parameters:

|**Index**|**Parameter name**|**Example setting**|**Parameter num-**|
|---|---|---|---|
||||**ber**|
|5.3.3.1|Torque Characteristic|Automatic Energy Optimization (AEO)|2809|
|5.3.3.2|AEO Minimum Speed|10 Hz|2810|
|5.3.3.3|AEO Minimum Magnetization|40%|2811|
