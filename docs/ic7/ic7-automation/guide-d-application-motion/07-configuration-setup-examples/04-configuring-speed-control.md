# 7.4 Configuring Speed Control

This section describes the basic configuration for speed control in open loop.

The following procedure describes the additional steps to control the speed according to the following wiring diagram.

<span id="page-88"></span>

![](../_img/p0088-01.png){width=682px}

**Figure 85: Wiring Diagram Example - Speed Control with Basic I/O**

1. Perform the steps in <u>7.2 Basic Setup of a Drive.</u>

2. Perform the steps in 7.3 <u>Configuring the Motor, Motor Control, and Motor Thermal Protection.</u>

3. Configure the operation mode for speed control.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Parameter name</strong></th><th><strong>Example setting</strong></th><th><strong>Parameter num-ber</strong></th></tr>
<tr><td>5.4.2.16</td><td>Operation Mode</td><td>Speed control</td><td>2500</td></tr>
<tr><td>4.3.1.5</td><td>Motor Feedback Mode</td><td>Open loop</td><td>2502</td></tr>
</table>
</div>

4. Configure the type of speed reference used for the Advanced Control Place.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Parameter name</strong></th><th><strong>Example setting</strong></th><th><strong>Parameter num-ber</strong></th></tr>
<tr><td>5.5.6.2.1</td><td>Adv. Speed Reference</td><td>Fieldbus reference, Reference 1 input</td><td>1915</td></tr>
<tr><td>5.5.6.2.2</td><td>Adv. Speed Reference Logic</td><td>Sum</td><td>1916</td></tr>
</table>
</div>

5. Configure speed limit settings.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Parameter name</strong></th><th><strong>Example setting</strong></th><th><strong>Parameter num-ber</strong></th></tr>
<tr><td>5.8.3.1</td><td>Positive Speed Limit</td><td>1500 RPM</td><td>1729</td></tr>
<tr><td>5.8.3.2</td><td>Negative Speed Limit</td><td>-1500 RPM</td><td>1728</td></tr>
<tr><td>5.8.3.3</td><td>Minimum Speed Limit</td><td>0 RPM</td><td>1722</td></tr>
</table>
</div>

<span id="page-89"></span>

6. Configure the ramp.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Parameter name</strong></th><th><strong>Example setting</strong></th><th><strong>Parameter num-ber</strong></th></tr>
<tr><td>5.8.6.1.1</td><td>Ramp Selector</td><td>Ramp 1</td><td>1100</td></tr>
<tr><td>5.8.6.2.1</td><td>Ramp 1 Type</td><td>Linear ramp</td><td>1125</td></tr>
<tr><td>5.8.6.2.2</td><td>Ramp 1 Accel. Time</td><td>5 s.</td><td>1101</td></tr>
<tr><td>5.8.6.2.3</td><td>Ramp 1 Decel. Time</td><td>5 s.</td><td>1105</td></tr>
</table>
</div>

7. Configure the reference and input settings according to the selected reference type.

**Table 21: Reference Settings**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Parameter name</strong></th><th><strong>Example setting</strong></th><th><strong>Parameter num-ber</strong></th></tr>
<tr><td>5.8.4.1</td><td>Speed Reference 1 Input</td><td>Basic I/O T33</td><td>501</td></tr>
<tr><td>5.8.4.3</td><td>Speed Reference 1 Maximum</td><td>1500 RPM</td><td>1724</td></tr>
<tr><td>5.8.4.4</td><td>Speed Reference 1 Minimum</td><td>0 RPM</td><td>1725</td></tr>
</table>
</div>

**Table 22: Basic I/O Settings**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Parameter name</strong></th><th><strong>Example setting</strong></th><th><strong>Parameter num-ber</strong></th></tr>
<tr><td>9.5.2.1</td><td>T33 Terminal Mode</td><td>Analog input</td><td>2020</td></tr>
<tr><td>9.5.2.2</td><td>T33 Terminal Type</td><td>Voltage</td><td>2273</td></tr>
<tr><td>9.5.2.3</td><td>T33 Minimum Value</td><td>0 V</td><td>2272</td></tr>
<tr><td>9.5.2.4</td><td>T33 Maximum Value</td><td>10 V</td><td>2271</td></tr>
</table>
</div>

8. Optional: Configure the settings for the Auto Tuning of the speed controller.

For achieving optimal motor control performance, perform an Inertia Estimation or, if the inertia is known, enter the inertia manually with parameter 5.3.2.3 System Inertia.

Also perform an Auto Tuning of the speed controller settings. Auto tuning requires an inertia estimation value. Besides the settings already described, adjust the following:

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Parameter name</strong></th><th><strong>Example setting</strong></th><th><strong>Parameter num-ber</strong></th></tr>
<tr><td>5.8.11.1</td><td>Speed Controller Auto Tuning</td><td>Enabled</td><td>4546</td></tr>
<tr><td>5.3.2.1</td><td>Inertia Estimation Mode</td><td>Without load profile</td><td>668</td></tr>
</table>
</div>

NOTE: The recommended setting for parameter 5.3.2.1 Inertia Estimation Mode depends on the torque characteristic configured with parameter 5.3.3.1 Torque Characteristic. Select Without load profile if there is a constant torque load, and With profile for a variable torque load.

9. To start the tuning process, apply a start signal to terminal 13 of the Basic I/O.

<span id="page-90"></span>
