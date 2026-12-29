# 6.5.10 3-9* Digital Pot.Meter

The digital potentiometer enables increase or decrease of the actual reference by adjusting the setup of the digital inputs using the functions increase, decrease, or clear. To activate the function, set at least 1 digital input to increase or decrease.

![](../../_img/p0174-07.png){width=682px}

*Figure 59: Increase Actual Reference*

**Figure 60: Increase/Decrease Actual Reference**

## 3-90 Step Size

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0.10%</td><td><strong>Parameter type:</strong></td><td>Range, 0.01 - 200%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the increment size required for increase/decrease as a percentage of the synchronous motor speed, ns. If increase/decrease is activated, the resulting reference is increased or decreased by the value set in this parameter.

## 3-91 Ramp Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>1 s</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 3600 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

![](../../_img/p0174-14.png){width=701px}

<span id="page-175"></span>

Enter the ramp time, that is the time for adjustment of the reference 0–100% of the specified digital potentiometer function (increase, decrease, or clear). If increase/decrease is activated for longer than the ramp delay period specified in parameter 3-95 Ramp Delay, the actual reference is ramped up/down according to this ramp time. The ramp time is defined as the time used to adjust the reference by the step size specified in parameter 3-90 Step Size.

## 3-92 Power Restore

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
<tr><td>[0]*</td><td>Off</td><td>Resets the digital potentiometer reference to 0% after power-up.</td></tr>
<tr><td>[1]</td><td>On</td><td>Restores the most recent digital potentiometer reference at power-up.</td></tr>
</table>
</div>

## 3-93 Maximum Limit

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>100%</td><td><strong>Parameter type:</strong></td><td>Range, -200 - 200%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the maximum allowed value for the resulting reference. This is recommended if the digital potentiometer is used for fine-tuning of the resulting reference.

## 3-94 Minimum Limit

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>100%</td><td><strong>Parameter type:</strong></td><td>Range, -200 - 200%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the minimum allowed value for the resulting reference. This is recommended if the digital potentiometer is used for fine-tuning of the resulting reference.

## 3-95 Ramp Delay

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 0</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>TimD</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the delay required from activation of the digital potentiometer function until the drive starts to ramp the reference. With a delay of 0 ms, the reference starts to ramp when increase/decrease is activated. See also parameter 3-91 Ramp Time.

<span id="page-176"></span>
