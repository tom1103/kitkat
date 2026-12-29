# Group 5.11 Jog

The jogging feature can temporarily override the reference settings of the drive and run it in speed control at a fixed speed. This way the drive can be made to respond to special situations, such as slow down when the service door is opened or run at maximum speed for cleaning purposes, for example.

Jogging has 2 channels. The channels can be used separately or simultaneously. When both channels are used, channel 2 has priority.

When the jogging feature is activated, the drive is automatically given a start command.

NOTE: Jogging has its own ramping time, which overrides the set speed ramp times.

### P 5.11.3 Jog Ramp Time

Set the ramp time for jog.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>\*</td><td><strong>Parameter Type:</strong></td><td>Range (0.01 — 3600)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1083</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

<span id="page-207"></span>

### P 5.11.4 Jog Reference 1

Set speed reference 1 for jog.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>15</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1082</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.11.5 Jog Activate Input 1

Select the terminal for jog activation with reference 1.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1084</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.11.6 Jog Reference 2

Set speed reference 2 for jog.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>30</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1085</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.11.7 Jog Activate Input 2

Select the terminal for jog activation with reference 2.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1086</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.11.8 Jogging Active Output

Select the output terminal or status bit indicating that jogging is active.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1087</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>
