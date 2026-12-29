# 6.21 Parameter Group 22- Appl. Functions

## 6.21.1 22-0* Miscellaneous

### 22-00 External Interlock Delay

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 s</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 600 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the delay time for the external interlock command.

### 22-03 Start Command Delay

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 ms</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 100 ms</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter is suited for lift applications and can be set to suppress contact bounce or delay the start command. Start will only be activated when the signal has been stable for the time set in this parameter. The function is active on digital input, FC port, and fieldbus options.
