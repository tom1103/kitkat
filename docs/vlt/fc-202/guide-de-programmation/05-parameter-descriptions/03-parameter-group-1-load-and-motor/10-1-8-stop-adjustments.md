# 5.3.10 1-8* Stop Adjustments

### 1-80 Function at Stop

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Coast</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the drive function after a stop command or after the speed is ramped down to the settings in parameter 1-81 Min Speed for Function at Stop [RPM]. Available selections depend on parameter 1-10 Motor Construction:

- [0] Asynchronous:

   - ¢ [0] Coast

   - ¢ [1] DC hold

   - ¢ [2] Motor check, warning

   - ¢ [6] Motor check, alarm

- [1] PM non-salient:

   - ¢ [0] Coast

<span id="page-107"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Coast</td><td>Leaves motor in free mode. The motor is disconnected from the drive.</td></tr>
<tr><td>[1]</td><td>DC hold/motor preheat</td><td>Energizes the motor with a DC hold current (see parameter 2-00 DC Hold Current).</td></tr>
<tr><td>[2]</td><td>Motor check, warning</td><td>The drive issues a warning if 1 or more motor phases are missing.</td></tr>
<tr><td>[6]</td><td>Motor check, alarm</td><td>The drive issues an alarm if 1 or more motor phases are missing.</td></tr>
</table>
</div>

### 1-81 Min Speed for Function at Stop [RPM]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 600 RPM</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>67</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the speed at which to activate parameter 1-80 Function at Stop.

### 1-82 Min Speed for Function at Stop [Hz]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 20.0 Hz</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the output frequency at which to activate parameter 1-80 Function at Stop.

### Advanced minimum speed monitoring for submersible pumps

Some pumps are sensitive to operating at low speed. Insufficient cooling or lubrication at low speed are typical reasons.

Under overload conditions, the drive protects itself using its integral protection features, which include lowering the speed. For example, the current limit controller can lower the speed. Sometimes, the speed may go lower than the speed specified in parameter 4-11 Motor Speed Low Limit [RPM] and parameter 4-12 Motor Speed Low Limit [Hz].

If the speed drops below a certain value, the advanced minimum-speed monitoring feature trips the drive. If the pump does not reach the speed specified in parameter 1-86 Trip Speed Low [RPM] within the time specified in parameter 1-79 Pump Start Max Time to Trip (ramping takes too long), the drive trips. Timers for parameter 1-71 Start Delay and parameter 1-79 Pump Start Max Time to Trip start at the same time when the start command is issued. For instance, this means that if the value in parameter 1-71 Start Delay is more than or equal to the value in parameter 1-79 Pump Start Max Time to Trip, the drive never starts.

<span id="page-108"></span>

![](../../_img/p0108-01.png){width=456px}

**Figure 37: Advanced Minimum Speed Monitoring**

![](../../_img/p0108-03.png){width=703px}

### 1-86 Trip Speed Low [RPM]

![](../../_img/p0108-05.png){width=703px}

**NOTE:** This parameter is only available if parameter 0-02 Motor Speed Unit is set to [11] RPM.

Enter the low limit for the motor speed at which the drive trips. If the value is 0, the function is not active. If the speed at any time after the start (or during a stop) drops below the value in the parameter, the drive trips with _alarm 49, Speed Limit_ .

### 1-87 Trip Speed Low [Hz]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - par. 4-14 Motor Speed High Limit [Hz]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

**NOTE:** This parameter is only available if parameter 0-02 Motor Speed Unit is set to [1] Hz.

Enter the low limit for the motor speed at which the drive trips. If the value is 0, the function is not active. If the speed at any time after the start (or during a stop) drops below the value in the parameter, the drive trips with _alarm 49, Speed Limit_ .

<span id="page-109"></span>
