# 7.5 Configuring Torque Control

While the drive is in torque control, the motor speed is monitored but not controlled. Therefore, motor speed can reach the speed limits, when the load, application, or upper system are not within the speed limits. For this reason, it is important to set the limits of the output frequency as described in 7.4 <u>Configuring Speed Control. Since speed ramps can also be used as limiting factor, check the ramp settings</u> in step 6 of <u>7.4 Configuring Speed Control. Torque control is only available with the motor control principle FVC+.</u>

The procedure is described according to the following wiring diagram.

![](../_img/p0090-04.png){width=682px}

**Figure 86: Wiring Diagram Example - Torque Control with Basic I/O**

1. Perform the steps in <u>7.2 Basic Setup of a Drive.</u>

2. Perform the steps in 7.3 <u>Configuring the Motor, Motor Control, and Motor Thermal Protection.</u>

3. Configure the operation mode for torque control.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Parameter name</strong></th><th><strong>Example setting</strong></th><th><strong>Parameter num-ber</strong></th></tr>
<tr><td>5.4.2.16</td><td>Operation Mode</td><td>Torque control</td><td>2500</td></tr>
</table>
</div>

4. Configure the type of torque reference used for the Advanced Control Place.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Parameter name</strong></th><th><strong>Example setting</strong></th><th><strong>Parameter num-ber</strong></th></tr>
<tr><td>5.5.6.2.4</td><td>Adv. Torque Reference</td><td>Fieldbus reference, Reference 1 input</td><td>1929</td></tr>
<tr><td>5.5.6.2.5</td><td>Adv. Torque Reference Logic</td><td>Sum</td><td>1919</td></tr>
</table>
</div>

5. Configure the torque limit settings. The torque limits are active in all operation modes.

<span id="page-91"></span>

- ¢ For simple torque limit settings regardless of what quadrant is used, set the overall maximum allowed torque.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Parameter name</strong></th><th><strong>Parameter number</strong></th></tr>
<tr><td>5.9.2.1</td><td>Maximum Torque Limit</td><td>1823</td></tr>
</table>
</div>

- ¢ For more advanced torque limits, set each quadrant individually with the following parameters.

NOTE: If 4 quadrant torque adjustments are needed, the maximum torque limit parameter must be set to the maximum value.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Parameter name</strong></th><th><strong>Example setting</strong></th><th><strong>Parameter num-ber</strong></th></tr>
<tr><td>5.9.2.2</td><td>Positive Torque Limit</td><td>150%</td><td>1810</td></tr>
<tr><td>5.9.2.3</td><td>Negative Torque Limit</td><td>-150%</td><td>1811</td></tr>
<tr><td>5.9.2.4</td><td>Motoring Torque Limit</td><td>100%</td><td>1321</td></tr>
<tr><td>5.9.2.5</td><td>Regenerative Torque Limit</td><td>100%</td><td>1323</td></tr>
<tr><td>5.9.2.6</td><td>Speed Limit Mode Torque Ctrl.</td><td>Pos./Neg. speed limit</td><td>2332</td></tr>
</table>
</div>

See more information about flexible limit modes in 6.6.9.3 Limits (Menu Index 5.9.2).

![](../_img/p0091-07.png){width=638px}

**Figure 87: Torque Control Limits**

6. Configure the reference settings and terminals used for the reference signal.

**Table 23: Reference Settings**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Parameter name</strong></th><th><strong>Example setting</strong></th><th><strong>Parameter num-ber</strong></th></tr>
<tr><td>5.9.3.1</td><td>Torque Reference 1 Input</td><td>Basic I/O T33</td><td>4534</td></tr>
<tr><td>5.9.3.3</td><td>Torque Reference 1 Maximum</td><td>100%</td><td>4530</td></tr>
<tr><td>5.9.3.4</td><td>Torque Reference 1 Minimum</td><td>0%</td><td>4531</td></tr>
<tr><td>5.9.3.14</td><td>Torque Reference Ramp Time</td><td>10 s.</td><td>2330</td></tr>
</table>
</div>

<span id="page-92"></span>

**Table 24: Basic I/O Settings**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Parameter name</strong></th><th><strong>Example setting</strong></th><th><strong>Parameter num-ber</strong></th></tr>
<tr><td>9.5.2.1</td><td>T33 Terminal Mode</td><td>Analog input</td><td>2020</td></tr>
<tr><td>9.5.2.2</td><td>T33 Terminal Type</td><td>Voltage</td><td>2273</td></tr>
<tr><td>9.5.2.3</td><td>T33 Minimum Value</td><td>0 V</td><td>2272</td></tr>
<tr><td>9.5.2.4</td><td>T33 Maximum Value</td><td>10 V</td><td>2271</td></tr>
</table>
</div>
