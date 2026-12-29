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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Parameter name</strong></th><th><strong>Example setting</strong></th><th><strong>Parameter num-ber</strong></th></tr>
<tr><td>5.4.2.16</td><td>Operation Mode</td><td>Speed control</td><td>2500</td></tr>
</table>
</div>

2. Configure speed limit settings.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Parameter name</strong></th><th><strong>Example setting</strong></th><th><strong>Parameter num-ber</strong></th></tr>
<tr><td>5.8.3.1</td><td>Positive Speed Limit</td><td>50 Hz</td><td>1729</td></tr>
<tr><td>5.8.3.3</td><td>Minimum Speed Limit</td><td>0 Hz</td><td>1722</td></tr>
</table>
</div>

3. Configure the type and source of the speed reference.

This example assumes that advanced control place is selected in parameter 5.5.2.1 Control Place Selection (see also configuration step 2: <u>Step 2: Control Place Settings).</u>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Parameter name</strong></th><th><strong>Example setting</strong></th><th><strong>Parameter num-ber</strong></th></tr>
<tr><td>5.5.6.20</td><td>Cmb. Speed Reference Source</td><td>Fieldbus reference, Reference 1 input</td><td>1915</td></tr>
</table>
</div>

<span id="page-55"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Parameter name</strong></th><th><strong>Example setting</strong></th><th><strong>Parameter num-ber</strong></th></tr>
<tr><td>5.8.4.1</td><td>Speed Reference 1 Input</td><td>Integrated I/O T33</td><td>501</td></tr>
<tr><td>5.8.4.3</td><td>Speed Reference 1 Maximum</td><td>50.0 Hz</td><td>1724</td></tr>
<tr><td>5.8.4.4</td><td>Speed Reference 1 Minimum</td><td>0.0 Hz</td><td>1725</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Parameter name</strong></th><th><strong>Example setting</strong></th><th><strong>Parameter num-ber</strong></th></tr>
<tr><td>9.5.2.1</td><td>T33 Terminal Mode</td><td>Analog input</td><td>2020</td></tr>
<tr><td>9.5.2.2</td><td>T33 Terminal Type</td><td>Voltage</td><td>2273</td></tr>
<tr><td>9.5.2.3</td><td>T33 Minimum Value</td><td>0 V</td><td>2272</td></tr>
<tr><td>9.5.2.4</td><td>T33 Maximum Value</td><td>10 V</td><td>2271</td></tr>
</table>
</div>

4. Configure digital inputs for commands Coast and Start.

This example assumes that combined control place is selected in parameter 5.5.2.1 Control Place Selection (see also configuration step 2: <u>Step 2: Control Place Settings).</u>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Parameter name</strong></th><th><strong>Example setting</strong></th><th><strong>Parameter num-ber</strong></th></tr>
<tr><td>5.5.6.1</td><td>Combined Start Input A</td><td>Fieldbus start</td><td>4722</td></tr>
<tr><td>5.5.6.2</td><td>Combined Start Input B</td><td>Integrated I/O T13 digital input</td><td>4742</td></tr>
<tr><td>5.5.6.9</td><td>Combined Coast Inverse Input A</td><td>Fieldbus coast</td><td>4724</td></tr>
<tr><td>5.5.6.10</td><td>Combined Coast Inverse Input B</td><td>Integrated I/O T16 digital input</td><td>4744</td></tr>
</table>
</div>

5. Configure the ramp settings (acceleration and deceleration)

   - a. Configure linear ramps and ramp selection, see <u>Linear Ramps and Ramp Selection.</u>

   - b. Configure initial, final, and check valve ramps, see <u>Initial, Final, and Check Valve Ramps.</u>

6. Perform a rotation check.

It is recommended to perform a rotation check to verify the direction of motor rotation and to change it when needed.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Parameter name</strong></th><th><strong>Example setting</strong></th><th><strong>Parameter num-ber</strong></th></tr>
<tr><td>4.2.1.7</td><td>Motor Rotation Check</td><td>ON</td><td>7050</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Number</strong></th><th><strong>Impact</strong></th></tr>
<tr><td>5.8.6.2.2</td><td>Ramp 1 Accel. Time</td><td>1101</td><td>Specifies the acceleration time from 0 to motor nominal speed, configured with parameter 4.2.2.3 Motor Nominal Speed.</td></tr>
<tr><td>5.8.6.2.3</td><td>Ramp 1 Decel. Time</td><td>1105</td><td>Specifies the acceleration time from motor nomi-nal speed, configured with parameter 4.2.2.3 Motor Nominal Speed, to 0.</td></tr>
</table>
</div>

Example:

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Parameter name</strong></th><th><strong>Example setting</strong></th><th><strong>Parameter number</strong></th></tr>
<tr><td>5.8.6.1.1</td><td>Ramp Selector</td><td>Ramp 1</td><td>1100</td></tr>
<tr><td>5.8.6.2.2</td><td>Ramp 1 Accel. Time</td><td>5 s.</td><td>1101</td></tr>
<tr><td>5.8.6.2.3</td><td>Ramp 1 Decel. Time</td><td>5 s.</td><td>1105</td></tr>
</table>
</div>

2. It is possible to configure up to 4 different sets of acceleration and deceleration ramps. This can be useful if the application needs to have different acceleration and deceleration times depending on conditions.

The active ramp can be set directly or be set through a 2 bit pattern in the form of digital inputs or CTW bits (fieldbus). Configure the logic that decides how to select between ramps 1, 2, 3, and 4.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Number</strong></th><th><strong>Impact</strong></th></tr>
<tr><td>5.8.6.1.1</td><td>Ramp Selector</td><td>1100</td><td>Select which ramp to use (1, 2, 3, or 4) or select Bit Selection to use a 2-bit pattern.</td></tr>
<tr><td>5.8.6.1.2</td><td>Ramp Selection Bit 0 Input</td><td>1130</td><td>Only relevant if parameter 5.8.6.1.1 Ramp Selector is set to Bit Selection. Select the source that represents bit 0 in the 2-bit pattern.</td></tr>
<tr><td>5.8.6.1.3</td><td>Ramp Selection Bit 1 Input</td><td>1131</td><td>Only relevant if parameter 5.8.6.1.1 Ramp Selector is set to Bit Selection. Select the source that represents bit 1 in the 2-bit pattern.</td></tr>
</table>
</div>

<span id="page-57"></span>

Specify additional ramp times (2, 3, and 4) as per application needs.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Impact</strong></th></tr>
<tr><td>5.8.6.*.2</td><td>Ramp * Accel. Time</td><td>Specifies the acceleration time from 0 to motor nominal speed, configured with parameter 4.2.2.3 Motor Nominal Speed.</td></tr>
<tr><td>5.8.6.*.3</td><td>Ramp * Decel. Time</td><td>Specifies the acceleration time from motor nominal speed, configured with parameter 4.2.2.3 Motor Nominal Speed, to 0.</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Number</strong></th><th><strong>Impact</strong></th></tr>
<tr><td>5.8.6.7.1</td><td>Initial Ramp Time</td><td>1460</td><td>Specifies the ramp time from 0 to the minimum speed limit, configured with parameter 5.8.3.3 Minimum Speed Limit. 0 means that the initial ramp is disabled.</td></tr>
<tr><td rowspan="3">5.8.6.7.2</td><td rowspan="3">Final Ramp Time</td><td rowspan="3">1461</td><td>Specifies the ramp time from the check valve speed limit, configured with parameter 5.8.6.7.4 Check Valve Speed Limit, to 0.</td></tr>
<tr><td>IMPORTANT: If a check valve ramp is not configured, the final ramp defines the ramp time from the minimum speed limit, configured with 5.8.3.3 Minimum Speed Limit, to 0.</td></tr>
<tr><td></td></tr>
<tr><td>5.8.3.3</td><td>Minimum Speed Limit</td><td>1722</td><td>Defines the minimum speed limit of the application. The application must not run slower than this limit under normal circumstances.</td></tr>
<tr><td>5.8.6.7.3</td><td>Check Valve Ramp Time</td><td>1462</td><td>Specifies the ramp time from the minimum speed limit, configured with parameter 5.8.3.3 Minimum Speed Limit, to a specific check valve speed, configured with parameter 5.8.6.7.4 Check Valve Speed Limit. 0 means that the final ramp is disabled.</td></tr>
<tr><td>5.8.6.7.4</td><td>Check Valve Speed Limit</td><td>1463</td><td>The speed limit at which the check valve ramp is de-activated.</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Parameter name</strong></th><th><strong>Recommended settings</strong></th><th><strong>Parameter num-ber</strong></th></tr>
<tr><td>5.4.2.16</td><td>Operation Mode</td><td>Process Control</td><td>2500</td></tr>
<tr><td>5.10.2.3</td><td>Process Unit</td><td>Bar</td><td>6628</td></tr>
</table>
</div>

4. Configure the reference in the settings for the control place. See <u>Step 2: Control Place Settings.</u>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Parameter name</strong></th><th><strong>Recommended settings</strong></th><th><strong>Parameter num-ber</strong></th></tr>
<tr><td>5.5.6.20</td><td>Cmb. Process Reference Source</td><td>Fieldbus reference/Reference 1 input</td><td>6054</td></tr>
</table>
</div>

5. Adjust settings for the process reference and for the feedback according to the application. In this example, the operating range is 0–4 bar.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Parameter name</strong></th><th><strong>Example setting</strong></th><th><strong>Parameter num-ber</strong></th></tr>
<tr><td>5.10.2.4</td><td>Process Input Max Limit.</td><td>4 bar</td><td>6013</td></tr>
<tr><td>5.10.2.5</td><td>Process Input Min Limit.</td><td>0 bar</td><td>6014</td></tr>
<tr><td>5.10.3.3</td><td>Process Reference 1 Input</td><td>Integrated I/O T33 Analog Input</td><td>6025</td></tr>
<tr><td>5.10.4.1</td><td>Feedback Mode</td><td>Feedback 1</td><td>6008</td></tr>
<tr><td>5.10.4.2</td><td>Feedback 1 Type</td><td>Analog Feedback Terminal</td><td>6021</td></tr>
<tr><td>5.10.4.3</td><td>Feedback 1 Maximum Scaling</td><td>4 bar</td><td>6015</td></tr>
<tr><td>5.10.4.4</td><td>Feedback 1 Minimum Scaling</td><td>0 bar</td><td>6016</td></tr>
<tr><td>5.10.4.5</td><td>Analog Input Feedback 1</td><td>Integrated I/O T34 Analog Input</td><td>6027</td></tr>
</table>
</div>

6. Configure the electrical characteristics of the analog input terminals 33 and 34 for reference and feedback.

**Table 12: Terminal 33 Settings**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Parameter name</strong></th><th><strong>Example setting</strong></th><th><strong>Parameter num-ber</strong></th></tr>
<tr><td>9.5.2.2</td><td>T33 Terminal Type</td><td>Voltage</td><td>2273</td></tr>
<tr><td>9.5.2.3</td><td>T33 Minimum Value</td><td>0 V</td><td>2272</td></tr>
<tr><td>9.5.2.4</td><td>T33 Maximum Value</td><td>10 V</td><td>2271</td></tr>
</table>
</div>

**Table 13: Terminal 34 Settings**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Parameter name</strong></th><th><strong>Example setting</strong></th><th><strong>Parameter num-ber</strong></th></tr>
<tr><td>9.5.3.2</td><td>T34 Terminal Type</td><td>Current</td><td>2279</td></tr>
<tr><td>9.5.3.3</td><td>T34 Minimum Value</td><td>4 mA</td><td>2278</td></tr>
<tr><td>9.5.3.4</td><td>T34 Maximum Value</td><td>20 mA</td><td>2277</td></tr>
</table>
</div>

7. To ensure optimum control performance for the system, perform auto-tuning of the process controller. The optimization of the settings is for the reference or a typical reference of the system.

<span id="page-61"></span>

iC7 Series HVACR > Application Guide > Configuring the Drive

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Parameter name</strong></th><th><strong>Example setting</strong></th><th><strong>Parameter num-ber</strong></th></tr>
<tr><td>5.10.7.1</td><td>Process Controller Auto Tuning</td><td>Enabled</td><td>6901</td></tr>
<tr><td>5.10.7.2</td><td>Auto Tuning Reference</td><td>2.3 bar</td><td>6902</td></tr>
</table>
</div>

IMPORTANT: Default settings do not require modification before performing auto tuning.

IMPORTANT: Parameter 5.10.7.1 Process Controller Auto Tuning is disabled automatically after auto tuning is completed.

8. To start auto-tuning, apply a start signal to terminal 13 of the Integrated I/O.

IMPORTANT: If the start signal has been removed after completing auto-tuning, a new start signal is required to start the application.

9. In applications like pressure control with centrifugal fans or pumps, additional energy savings can be achieved by using the Automatic Energy Optimization (AEO) function. To use this feature, configure the following parameters:

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Parameter name</strong></th><th><strong>Example setting</strong></th><th><strong>Parameter num-ber</strong></th></tr>
<tr><td>5.3.3.1</td><td>Torque Characteristic</td><td>Automatic Energy Optimization (AEO)</td><td>2809</td></tr>
<tr><td>5.3.3.2</td><td>AEO Minimum Speed</td><td>10 Hz</td><td>2810</td></tr>
<tr><td>5.3.3.3</td><td>AEO Minimum Magnetization</td><td>40%</td><td>2811</td></tr>
</table>
</div>
