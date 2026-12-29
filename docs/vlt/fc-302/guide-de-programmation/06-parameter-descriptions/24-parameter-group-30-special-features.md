# 6.24 Parameter Group 30- Special Features

## 6.24.1 30-0* Wobble Function

The wobble function is primarily used for synthetic yarn winding applications. The wobble option is installed in the drive controlling the traverse drive. The yarn moves back and forth in a diamond pattern across the surface of the yarn package. To prevent a build-up of yarn at the same points at the surface, this pattern must be altered. The wobble option can accomplish this by continuously varying the traverse velocity in a programmable cycle. The wobble function is created by superimposing a delta frequency around a center frequency. To compensate for the inertia in the system, a quick frequency jump can be included. Suitable for elastic yarn applications, the option features a randomized wobble ratio.

![](../_img/p0627-13.png){width=682px}

**Figure 100: Wobble Function**

<span id="page-628"></span>

### 30-00 Wobble Mode

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Abs. freq., abs. time</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

NOTE: This parameter cannot be changed while the motor is running.

The standard speed open-loop mode in parameter 1-00 Configuration Mode is extended with a wobble function. In this parameter, it is possible to select which method to be used for the wobbler. Set the parameters as absolute values (direct frequencies) or as relative values (percentage of other parameter). Set the wobble cycle time as an absolute value or as independent up and down times. When using an absolute cycle time, the up and down times are configured through the wobble ratio.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Abs. freq., abs. time</td><td></td></tr>
<tr><td>[1]</td><td>Abs. freq., up/down time</td><td></td></tr>
<tr><td>[2]</td><td>Rel. freq., abs. time</td><td></td></tr>
<tr><td>[3]</td><td>Rel. freq., up/down time</td><td></td></tr>
</table>
</div>

### 30-01 Wobble Delta Frequency [Hz]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>5 Hz</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 25 Hz</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The delta frequency determines the magnitude of the wobble frequency. The delta frequency is superimposed on the center frequency. Parameter 30-01 Wobble Delta Frequency [Hz] contains both the positive and negative delta frequency. The setting of parameter 30-01 Wobble Delta Frequency [Hz] must thus not exceed the setting of the center frequency. The initial ramp-up time from standstill until the wobble sequence runs is determined in parameter group _3-1* References_ .

### 30-02 Wobble Delta Freqeuncy [%]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>25%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 100%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The delta frequency can also be expressed as a percentage of the center frequency and can thus be maximum 100%. The function is the same as for parameter 30-01 Wobble Delta Frequency [Hz].

### 30-03 Wobble Delta Freq. Scaling Resource

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] No function</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the drive input to be used for scaling the delta frequency setting.

<span id="page-629"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>No function</td><td></td></tr>
<tr><td>[1]</td><td>Analog input 53</td><td></td></tr>
<tr><td>[2]</td><td>Analog input 54</td><td></td></tr>
<tr><td>[3]</td><td>Frequency input 29</td><td>NOTE: This option is only available in FC 302.</td></tr>
<tr><td>[4]</td><td>Frequency input 33</td><td></td></tr>
<tr><td>[7]</td><td>Analog input X30/11</td><td></td></tr>
<tr><td>[8]</td><td>Analog input X30/12</td><td></td></tr>
<tr><td>[15]</td><td>Analog input X48/2</td><td></td></tr>
<tr><td>[16]</td><td>Analog input X49/1</td><td></td></tr>
<tr><td>[17]</td><td>Analog input X49/3</td><td></td></tr>
<tr><td>[18]</td><td>Analog input X49/5</td><td></td></tr>
<tr><td>[99]</td><td>Normal feedback</td><td></td></tr>
</table>
</div>

### 30-04 Wobble Jump Frequency [Hz]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 Hz</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 20.0 Hz</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The jump frequency is used to compensate for the inertia in the traverse system. If a jump in the output frequency is required at the boundaries of the wobble sequence, the frequency jump is set in this parameter. If the traverse system has a very high inertia, a high jump frequency may create a torque limit warning or trip or an overvoltage warning or trip. This parameter can only be changed in stop mode.

### 30-05 Wobble Jump Frequency [%]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 100%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The jump frequency can also be expressed as a percentage of the center frequency. The function is the same as for parameter 30-04 Wobble Jump Frequency [Hz].

### 30-06 Wobble Jump Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0.001</td><td><strong>Parameter type:</strong></td><td>Range, 0.001 - 5.000 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter determines the slope of the jump ramp at the maximum and minimum wobble frequency.

<span id="page-630"></span>

### 30-07 Wobble Sequence Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>10 s</td><td><strong>Parameter type:</strong></td><td>Range, 1 - 1000 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter determines the wobble sequence period. This parameter can only be changed in stop mode.

### 30-08 Wobble Up/Down Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>5 s</td><td><strong>Parameter type:</strong></td><td>Array [2]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Defines the individual up and down times for each wobble cycle.

### 30-09 Wobble Random Function

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Off</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Off</td><td></td></tr>
<tr><td>[1]</td><td>On</td><td></td></tr>
</table>
</div>

### 30-10 Wobble Ratio

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>1</td><td><strong>Parameter type:</strong></td><td>Range, 0.1 - 10</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

If the ratio 0.1 is selected: tdown is 10 times greater than tup. If the ratio 10 is selected: tup is 10 times greater than tdown.

### 30-11 Wobble Random Ratio Max.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>10</td><td><strong>Parameter type:</strong></td><td>Range, par. 17-53 - 10</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the maximum allowed wobble ratio.

### 30-12 Wobble Random Ratio Min.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0.1</td><td><strong>Parameter type:</strong></td><td>Range, 0.1 - par. 30-11</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

![](../_img/p0630-17.png){width=701px}

<span id="page-631"></span>

Enter the minimum allowed wobble ratio.

### 30-19 Wobble Delta Freq. Scaled

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 Hz</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Readout parameter. View the actual wobble delta frequency after scaling has been applied.

## 6.24.2 30-2* Adv. Start Adjust

NOTE: This parameter group is only available in FC 302.

### 30-20 High Starting Torque Time [s]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 60 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Define for how long the increased high starting torque current defined in parameter 30-21 High Starting Torque Current should be applied.

30-21 High Starting Torque Current [%]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 200.0%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the high starting current that should be applied for the time specified in parameter 30-20 High Starting Torque Time. The increased current will improve the starting torque and starting performance in demanding applications. The high starting torque current is valid for VVC+ and flux in speed open loop. The parameter can be used with the following motors:

- SPM

- IPM

- SynRM

- PMaSynRM

30-22 Locked Rotor Protection

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setupe:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Available for PM motors only, in flux sensorless mode and VVC+ open-loop mode.

<span id="page-632"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Off</td><td></td></tr>
<tr><td>[1]</td><td>On</td><td>Protects the motor from the locked rotor condition. The control algorithm detects a possible locked rotor condition in the motor and trips the drive to protect the motor.</td></tr>
</table>
</div>

### 30-23 Locked Rotor Detection Time [s]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0.05 - 1 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion size</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Time period for detecting the locked rotor condition. A low parameter value leads to faster detection.

### 30-24 Locked Rotor Detection Speed Error [%]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>25%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 100%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Detects locked rotor condition for SPMSM at high speed.

## 6.24.3 30-2* Light Load Detection

### 30-25 Measurement Duration

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value.</strong></td><td>0.000 s</td><td><strong>Parameter type:</strong></td><td>Range, 0.000 - 10.000 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Duration of current integration measurement. The measurement is done in both directions. The direction with the lowest measurement value is selected by the drive.

### 30-26 Delay Before Measurements

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0.000 s</td><td><strong>Parameter type:</strong></td><td>Range, 0.000 - 10.000 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Delay before current measurement. Allows to avoid mismatch in measurements caused by mechanical friction during opening of mechanical brakes.

### 30-27 Light Load Speed [%]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 100%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<span id="page-633"></span>

Use this parameter when the light-load detection is active to define the speed during current measurement. Enter the reference speed during the light-load detection. The value is a percentage of nominal motor speed in parameter 1-25 Motor Nominal Speed. For standard asynchronous motors, the synchronous speed is used instead of parameter 1-25 Motor Nominal Speed due to slip.

### 30-28 Evacuation Speed [%]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 100%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Speed for evacuation after detection of light-load direction.

### 30-29 Ramp Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0.01 - 3600 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Ramp times during evacuation and measurement sequences.

## 6.24.4 30-5* Unit Configuration

NOTE: The following parameter is only available in FC 302:

l Parameter 30-50 Heat Sink Fan Mode

This parameter group contains parameters for configuring the operation of internal units that communicate with the drive. The settings affect the behavior of hardware components inside the drive.

### 30-50 Heat Sink Fan Mode

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select how the heat sink fan responds to operating conditions. Use parameter 14-52 Fan Control to control the minimum fan speed.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Simple profile</td><td>The simple profile is a passive fan control based on the current temperature state of the drive. This option represents the classic operating behavior of fans.</td></tr>
<tr><td>[1]</td><td>Reduced acoustics</td><td></td></tr>
<tr><td>[2]</td><td>Standard</td><td></td></tr>
<tr><td>[3]</td><td>Cooler operation</td><td></td></tr>
</table>
</div>

## 6.24.5 30-7* Power Low Monitor Protection

### 30-70 Power Low Monitoring

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Disabled</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
</table>
</div>

<span id="page-634"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Disabled</td><td>Disables the power-low monitoring feature.</td></tr>
<tr><td>[1]</td><td>Enabled</td><td>Enables the power-low monitoring feature.</td></tr>
</table>
</div>

### 30-71 PLM Detection Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>10 s</td><td><strong>Parameter type:</strong></td><td>Range, 4 - 100 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the detection time window for power integration.

### 30-72 PLM Min. Speed

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>25%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 100%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter shows the minimum detection speed above which the PLM algorithm is allowed to act. The speed is given in % relative to parameter 1-25 Motor Nominal Speed.

### 30-73 PLM Detection Factor

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>5</td><td><strong>Parameter type:</strong></td><td>Range, 2 - 100</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter gives a detection sensitivity factor for the PLM feature - a copper loss multiplier. The PLM flags a blocked motor when the monitored energy throughout the time window is lower than the copper loss energy multiplied by this sensitivity parameter.

## 6.24.6 30-8* Compatibility (I)

NOTE: The following parameter is only available in FC 302:

l Parameter 30-80 d-axis Inductance

### 30-80 d-axis Inductance (Ld)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0.001 - 1000.000 mH</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-6</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Enter the value of the d-axis inductance. Obtain the value from the permanent magnet motor datasheet. The d-axis inductance cannot be found by performing an AMA.

<span id="page-635"></span>

### 30-81 Brake Resistor (ohm)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0.01 - 65535.00 ohm</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the brake resistor value in Ω. This value is used for monitoring the power to the brake resistor in parameter 2-13 Brake Power Monitoring. This parameter is only active in drives with an integral dynamic brake.

### 30-83 Speed PID Proportional Gain

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 1</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-4</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the speed controller proportional gain. Quick control is obtained at high amplification. However, if amplification is too great, the process may become unstable.

30-84 Process PID Proportional Gain

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 10</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the process controller proportional gain. Quick control is obtained at high amplification. However, if amplification is too great, the process may become unstable.

### 30-85 Motor Frequency

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 5.0 - 1000.0 Hz</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

NOTE: Changing this parameter affects the settings of other parameters.

Enter the motor frequency from the motor nameplate data.

Parameter 30-88 System Inertia

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0.000000 - 2000.000000 kgm<sup>2</sup></td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-6</td></tr>
<tr><td><strong>Data value:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

NOTE: This parameter is only available with software version 48.82 and newer.

Enables setting the system inertia with 6 decimals for small motors (parameter 1-69 System Inertia only has 4 decimals).

<span id="page-636"></span>

### 30-89 Trip Delay at Current Limit

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>60.00 s</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 60.00 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

When the output current reaches the current limit set in parameter 4-18 Current Limit, a warning is triggered. If the current limit warning is continuously present for the time specified in this parameter, the drive trips. Enter 60 s to disable the feature.
