# 6.7.8 5-8* I/O Options

NOTE: This parameter group is only available in FC 302.

<span id="page-269"></span>

## 5-80 AHF Cap Reconnect Delay

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>25 s</td><td><strong>Parameter type:</strong></td><td>Range, 1 - 120 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Guarantees a minimum off-time for the capacitors. The timer starts once the AHF capacitor disconnects and has to expire before the output is allowed to be on again. It only turns on again if the drive power is 20–30%.
