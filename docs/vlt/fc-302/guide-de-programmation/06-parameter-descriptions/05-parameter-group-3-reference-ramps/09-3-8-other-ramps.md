# 6.5.9 3-8* Other Ramps

## 3-80 Jog/Homing Ramp Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0.01 - 3600 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the jog ramp time, that is the acceleration/deceleration time between 0 RPM and the rated motor frequency ns. Ensure that the resulting output current required for the given jog ramp time does not exceed the current limit in parameter 4-18 Current Limit. The jog ramp time starts after activation of a jog signal via the LCP, a selected digital input, or the serial communication port. When jog state is disabled, then the normal ramping times are valid.

![](../../_img/p0172-05.png){width=682px}

**Figure 57: Jog Ramp Time**

## 3-81 Quick Stop Ramp Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0.01 - 3600 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the quick-stop ramp-down time, that is the deceleration time from the synchronous motor speed to 0 RPM. Ensure that no resulting overvoltage occurs in the inverter due to regenerative operation of the motor required to achieve the given ramp-down time. Ensure also that the generated current required to achieve the given ramp-down time does not exceed the current limit (set in parameter 4-18 Current Limit). Quick stop is activated with a signal on a selected digital input, or via the serial communication port.

<span id="page-173"></span>

![](../../_img/p0173-01.png){width=682px}

**Figure 58: Quick Stop Ramp Time**

## 3-82 Quick Stop Ramp Type

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[1] Linear</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the ramp type, depending on requirements for acceleration/deceleration. A linear ramp gives constant acceleration during ramping. An S-ramp gives non-linear acceleration, compensating for jerk in the application.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Linear</td><td></td></tr>
<tr><td>[1]</td><td>S-ramp Const Jerk</td><td>Acceleration with the lowest possible jerk.</td></tr>
<tr><td>[2]</td><td>S-ramp Const Time</td><td>S-ramp based on the values set in parameter 3-83 Quick Stop S-ramp Ratio at Decel. Start and parameter 3-84 Quick Stop S-ramp Ratio at Decel. End.</td></tr>
</table>
</div>

## 3-83 Quick Stop S-ramp Ratio at Decel. Start

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>50%</td><td><strong>Parameter type:</strong></td><td>Range, 1 - 99%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the proportion of the total ramp-up time (parameter 3-41 Ramp 1 Ramp Up Time) where the deceleration torque increases. The larger the percentage value, the greater the jerk compensation achieved, and thus the lower the torque jerks in the application.

## 3-84 Quick Stop S-ramp at Decel. End

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>50%</td><td><strong>Parameter type:</strong></td><td>Range, 1 - 99%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

![](../../_img/p0173-12.png){width=720px}

<span id="page-174"></span>

## 3-89 Ramp Lowpass Filter Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>1 ms</td><td><strong>Parameter type:</strong></td><td>Range, 1 - 200 ms</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-4</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Use this parameter to set how smoothly the speed changes.
