# 6.7.7 5-7* 24 V Encoder Input

Connect the 24 V encoder to terminal 12 (24 V DC supply), terminal 32 (channel A), terminal 33 (channel B), and terminal 20 (GND). The digital inputs 32/33 are active for encoder inputs when [1] 24 V encoder is selected in parameter 1-02 Flux Motor Feedback Source and parameter 7-00 Speed PID Feedback Source. The encoder used is a dual-channel (A and B) 24 V type. Maximum input frequency: 110 kHz.

## Encoder connection to the drive

24 V incremental encoder. Maximum cable length is 5 m (16.4 ft).

<span id="page-265"></span>

![](../../_img/p0265-01.png){width=392px}

**Figure 71: Encoder Connection**

![](../../_img/p0265-04.png){width=682px}

**Figure 72: Encoder Rotation Direction**

<span id="page-266"></span>

## 5-70 Term 32/33 Pulses Per Revolution

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>1024</td><td><strong>Parameter type:</strong></td><td>Range, 1 - 4096 (with IMC, 1 -16384)</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Set the resolution of the encoder connected to terminal 32/33 in pulses per revolution.

## 5-71 Term 32/33 Encoder Direction

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Clockwise</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

NOTE: This parameter cannot be adjusted while the motor is running.

Change the detected encoder rotation direction without changing the wiring to the encoder.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Clockwise</td><td>Sets channel A 90° (electrical degrees) behind channel B upon clockwise rotation of the encoder shaft.</td></tr>
<tr><td>[1]</td><td>Counter clockwise</td><td>Sets channel A 90° (electrical degrees) ahead of channel B upon clockwise rotation of the encoder shaft.</td></tr>
</table>
</div>

## 5-72 Term 32/33 Encoder Type

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Quadrature A/B format</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

NOTE: This parameter is only available in FC 302 with IMC software version 48.0X or newer.

Select the signal type of the encoder connected to terminals 32, 33.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Quadrature A/B format</td><td>Encoder with 2 tracks: A and B, displaced 90° for detecting the rotational direction.</td></tr>
<tr><td>[1]</td><td>Single channel 33</td><td>Encoder with 1 track connected to terminal 33.</td></tr>
<tr><td>[2]</td><td>Single channel w/dir.</td><td>Encoder with 1 track connected to terminal 33. The direction is set with a signal on terminal 32: 0 V = forward/clockwise, 24 V = reverse/counterclockwise.</td></tr>
</table>
</div>

## 5-75 Term 27/29 Pulses Per Revolution

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>1024</td><td><strong>Parameter type:</strong></td><td>Range, 1 - 16384</td></tr>
</table>
</div>

<span id="page-267"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

NOTE: This parameter is only available in FC 302 with IMC software version 48.3X or newer.

Set the resolution of the encoder connected to terminal 27/29 in pulses per revolution.

## 5-76 Term 27/29 Encoder Direction

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Clockwise</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

NOTE: This parameter cannot be adjusted while the motor is running.

NOTE: This parameter is only available in FC 302 with IMC software version 48.3X or newer.

Change the detected encoder rotation direction without changing the wiring to the encoder.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Clockwise</td><td>Sets channel A 90° (electrical degrees) behind channel B upon clockwise rotation of the encoder shaft.</td></tr>
<tr><td>[1]</td><td>Counter clockwise</td><td>Sets channel A 90° (electrical degrees) ahead of channel B upon clockwise rotation of the encoder shaft.</td></tr>
</table>
</div>

## 5-77 Term 27/29 Encoder Type

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Quadrature A/B format</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

NOTE: This parameter is only available in FC 302 with IMC software version 48.3X or newer.

Select the signal type of the encoder connected to terminals 27, 29.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Quadrature A/B format</td><td>Encoder with 2 tracks: A and B, displaced 90° for detecting the rotational direction.</td></tr>
<tr><td>[1]</td><td>Single channel 33</td><td>Encoder with 1 track connected to terminal 29.</td></tr>
<tr><td>[2]</td><td>Single channel w/dir.</td><td>Encoder with 1 track connected to terminal 29. The direction is set with a signal on terminal 32: 0 V = forward/clockwise, 24 V = reverse/counterclockwise.</td></tr>
</table>
</div>

<span id="page-268"></span>

## 5-78 Term 27/29 Encoder Sim

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[1] Actual position</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

NOTE: This parameter is only available in FC 302 with IMC software version 48.3X or newer.

Select the source for generation of the encoder simulation output. To enable 24 V encoder simulation on terminal 27/29, set parameter 5-30 Terminal 27 Digital Output and parameter 5-31 Terminal 29 Digital Output to [54] 24V Encoder Sim.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[1]*</td><td>Actual position</td><td>The encoder simulation is a mirror of the actual position. The output is scaled by parameter 5-75 Term 27/29 Pulses Per Revolution related to 1 motor revolution. One motor revolution is represented by the number of pulses set in parameter 5-75 Term 27/29 Pulses Per Revolution. This means that 1 motor revolution is represented by the number of pulses set in parameter 5-75 Term 27/29 Pulses Per Revolution.</td></tr>
<tr><td>[2]</td><td>Commanded position</td><td>The encoder simulation is a mirror of the commanded position (position setpoint for the position PI controller). The output is scaled by parameter 5-75 Term 27/29 Pulses Per Revolution related to 1 motor revolution. This means that 1 motor revolution is represented by the number of pulses set in parameter 5-75 Term 27/29 Pulses Per Revolution.</td></tr>
<tr><td>[3]</td><td>Vir. master position</td><td>The encoder simulation is generated by the virtual master function. The output is scaled by parameter 5-75 Term 27/29 Pulses Per Revolution. Virtual master speed reference can be<br>set by fieldbus REF 1 or the source selected in parameter 3-16 Reference Resource 2 relative to parameter 3-27 Virtual Master Max Ref. Example: With parameter 3-27 Virtual Master Max Ref = 50 Hz and a reference of 50% the output corresponds to a master speed of 50 Hz x 60/min x 50% =1500 RPM. The pulse frequency will be parameter 5-75 Term 27/29 Pulses Per Revolution, for example, 1024 x 1500 RPM / 60 = 25.6 kHz. Speed of the individual followers is determined by their scaling in parameter 3-22 Master Scale Numerator, parameter 3-23 Master Scale Denominator, parameter 17-72 Position Unit Numerator, and parameter 17-73 Position Unit Denominator.</td></tr>
<tr><td>[4]</td><td>24V encoder 32/33</td><td>The encoder simulation is a mirror of the encoder signal on terminal 32/33. The drive can be used as repeater.</td></tr>
</table>
</div>
