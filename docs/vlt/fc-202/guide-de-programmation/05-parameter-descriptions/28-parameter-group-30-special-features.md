# 5.28 Parameter Group 30- Special Features

## 5.28.1 30-2* Adv. Start Adjust

### 30-20 High Starting Torque Time [s]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 s</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 60 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Define for how long the increased high starting torque current defined in parameter 30-21 High Starting Torque Current should be applied.

### 30-21 High Starting Torque Current [%]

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

### 30-22 Locked Rotor Protection

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Off</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setup</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Available for PM motors only, in flux sensorless mode and VVC+ open-loop mode.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Off</td><td></td></tr>
<tr><td>[1]</td><td>On</td><td>Protects the motor from the locked rotor condition. The control algorithm detects a possible locked rotor condition in the motor and trips the drive to protect the motor.</td></tr>
</table>
</div>

### 30-23 Locked Rotor Detection Time [s]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0.10 s</td><td><strong>Parameter type:</strong></td><td>Range, 0.05 - 1 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Time period for detecting the locked rotor condition. A low parameter value leads to faster detection.

<span id="page-593"></span>

### 30-24 Locked Rotor Detection Speed Error [%]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>25%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 100%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Detects locked rotor condition for SPMSM at high speed.

## 5.28.2 30-5* Unit Configuration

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

## 5.28.3 30-8* Compatibility (I)

### 30-81 Brake Resistor (ohm)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 5 - 65535.00 Ohm</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the brake resistor value in Ω. This value is used for monitoring the power to the brake resistor in parameter 2-13 Brake Power Monitoring. This parameter is only active in drives with an integral dynamic brake.

### 30-85 Motor Frequency

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 5.0 - 1000.0 Hz</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

**NOTE:** Changing this parameter affects the settings of other parameters.

Enter the motor frequency from the motor nameplate data.
