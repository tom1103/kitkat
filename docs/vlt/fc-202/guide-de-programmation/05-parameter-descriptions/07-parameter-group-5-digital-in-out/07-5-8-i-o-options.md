# 5.7.7 5-8* I/O Options

## AHF capacitor connect output function for digital and relay outputs

Functional description:

- Connect capacitors at 20% nominal power.

- Hysteresis ±50% of 20% nominal power (=minimum 10% and maximum 30% nominal power).

- Off delay timer = 10 s. The nominal power must be below 10% for 10 s to disconnect the capacitors. If the nominal power exceeds 10% during the 10 s delay, the timer (10 s) restarts.

<span id="page-183"></span>

- The capacitor reconnect delay (default = 25 s with a range of 1–120 s, see parameter 5-80 AHF Cap Reconnect Delay) is used for the minimum off-time for the AHF capacitor output function.

- If there is a power loss, the drive guarantees that the minimum off-time is respected when power is restored.

![](../../_img/p0183-03.png){width=682px}

**Figure 62: Example of the Output Function**

t1 shows the off delay timer (10 s).

t2 shows the capacitor reconnect delay (parameter 5-80 AHF Cap Reconnect Delay).

When the nominal power of the drive exceeds 20%, the output function turns on. When the power goes below 10%, and off delay timer has to expire before the output goes low. This is represented by t1. After the output goes low, the capacitor reconnect delay timer has to expire before the output is allowed to be on again, shown by t2. When t2 expires, the nominal power is above 30% and the relay does not turn on.

## 5-80 AHF Cap Reconnect Delay

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>25 s</td><td><strong>Parameter type:</strong></td><td>Range, 1 - 120 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Guarantees a minimum off-time for the capacitors. The timer starts once the AHF capacitor disconnects and has to expire before the output is allowed to be on again. It only turns on again if the drive power is 20–30%.
