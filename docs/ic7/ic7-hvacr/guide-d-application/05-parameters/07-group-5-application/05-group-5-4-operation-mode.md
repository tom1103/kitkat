# Group 5.4 Operation Mode

## Group 5.4.2 Settings

### P 5.4.2.16 Operation Mode

Select the drive operation mode.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Speed control)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2500</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Speed control</td><td>The drive controls the motor speed.</td></tr>
<tr><td>21</td><td>Process control</td><td>The drive controls a process variable based on feedback to the process controller.</td></tr>
<tr><td>22</td><td>Multi pump control</td><td>The drive controls a system where multiple pumps contribute to generating flow and pressure in the system. A process controller is used to control the process variable based on feedback.</td></tr>
</table>
</div>

### P 5.4.2.20 Rotational Direction Limit

Sets the limit for directional rotation of the motor.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1 (Positive Direction)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2501</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Both Directions</td><td>Allow the motor to spin both clockwise and counterclockwise.</td></tr>
<tr><td>1</td><td>Positive Direction</td><td></td></tr>
</table>
</div>

<span id="page-153"></span>
