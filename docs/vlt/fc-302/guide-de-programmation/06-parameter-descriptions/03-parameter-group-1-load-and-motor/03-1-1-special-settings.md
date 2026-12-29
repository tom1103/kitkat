# 6.3.3 1-1* Special Settings

NOTE:

The following parameter is only available in FC 302:

- Parameter 1-11 Motor Model

NOTE: The parameters within this parameter group cannot be adjusted while the motor is running.

### 1-10 Motor Construction

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
</table>
</div>

![](../../_img/p0087-20.png){width=720px}

<span id="page-88"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Select the motor design type.

NOTE: FC 301 only allows the selection of induction motors.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Asynchron</td><td>Use for ASM/IM motors.</td></tr>
<tr><td>[1]</td><td>PM, non salient SPM</td><td>NOTE: This option is only available in FC 302.<br>Use for SPM motors, surface-mounted magnet. PM motors are divided into 2 groups, with either surface-mounted (SPM)/non-salient magnets or interior-mounted (IPM)/ salient magnets.</td></tr>
<tr><td>[2]</td><td>PM, salient IPM</td><td>NOTE: This option is only available in FC 302.<br>Use for IPM motors, interior-mounted magnet. PM motors are divided into 2 groups, with either surface-mounted (SPM)/non-salient magnets or interior-mounted (IPM)/ salient magnets.</td></tr>
<tr><td>[5]</td><td>SynRM</td><td>Use for SynRM, synchronous reluctance motors.</td></tr>
<tr><td>[6]</td><td>PMaSynRM</td><td>Use for PMaSynRM, Permanent Magnet assisted synchronous reluctance motors.</td></tr>
<tr><td>1-11 Motor Model</td><td></td><td></td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Automatically sets the factory values for the selected motor. If the default value [1] Std. Asynchron is used, determine settings manually according to the selection in parameter 1-10 Motor Construction.

NOTE: There are no models available for SynRM motors.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[1]</td><td>Std. asynchron</td><td>Default motor model when [0] Asynchron is selected in parameter 1-10 Motor Construction.</td></tr>
<tr><td>[2]</td><td>Std. PM, non salient</td><td>Selectable when [1] PM, non-salient SPM is selected in parameter 1-10 Motor Construction.</td></tr>
<tr><td>[3]</td><td>Std. PM salient</td><td></td></tr>
<tr><td>[10]</td><td>Danfoss OGD LA10</td><td>Selectable when [1] PM, non-salient SPM is selected in parameter 1-10 Motor Construction. Only available for T5 in 1.5–3.0 kW. Settings are loaded automatically for this specific motor.</td></tr>
<tr><td>[11]</td><td>Danfoss OGD V210</td><td>Selectable when [1] PM, non-salient SPM is selected in parameter 1-10 Motor Construction. Only available for T5 in 0.75–3.0 kW. Settings are loaded automatically for this specific motor.</td></tr>
</table>
</div>

![](../../_img/p0088-09.png){width=701px}

<span id="page-89"></span>

### 1-14 Damping Gain

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 250%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The damping gain stabilizes the PM machine to run smoothly and with stability. The value of damping gain controls the dynamic performance of the PM machine. High damping gain gives high dynamic performance and low damping gain gives low dynamic performance. The dynamic performance is related to the machine data and load type. If the damping gain is too high or low, the control becomes unstable.

### 1-15 Low Speed Filter Time Const.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0.01 - 20 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The time constant is used below 10% rated speed. Obtain quick control through a short dampening time constant. However, if this value is too short, the control becomes unstable.

### 1-16 High Speed Filter Time Const.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0.01 - 20 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The time constant is used above 10% rated speed. Obtain quick control through a short dampening time constant. However, if this value is too short, the control becomes unstable.

### 1-17 Voltage Filter Time Const.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0.001 - 2 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Reduces the influence of high frequency ripple and system resonance in the calculation of supply voltage. Without this filter, the ripples in the currents can distort the calculated voltage and affect the stability of the system.

### 1-18 Min. Current at No Load

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 50%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Adjust this parameter to achieve a smoother motor operation.
