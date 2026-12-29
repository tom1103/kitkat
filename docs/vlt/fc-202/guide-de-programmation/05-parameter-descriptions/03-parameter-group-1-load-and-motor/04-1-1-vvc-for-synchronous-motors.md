# 5.3.4 1-1* VVC+ for Synchronous Motors

The default control parameters for VVC+ synchronous motors are optimized for applications where inertia load in the range of 50>Jl/ Jm>5. Jl is load inertia from the application and Jm is machine inertia. For low-inertia applications (Jl/Jm<5), increase parameter 1-17 Voltage Filter Time Const., parameter 1-16 High Speed Filter Time Const., and parameter 1-14 Damping Gain to improve performance and stability.

For high-inertia at low speed (<30% of rated speed), increase parameter 1-17 Voltage Filter Time Const. due to non-linearity in the inverter at low speed.

### 1-14 Damping Gain

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>120%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 250%</td></tr>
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
</table>
</div>

![](../../_img/p0083-16.png){width=701px}

<span id="page-84"></span>

Reduces the influence of high frequency ripple and system resonance in the calculation of supply voltage. Without this filter, the ripples in the currents can distort the calculated voltage and affect the stability of the system.
