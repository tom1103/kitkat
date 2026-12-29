# 6.3 8-4* FC MC Protocol Set

## 8-46 BTM Transaction Status

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Off</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Off</td><td></td></tr>
<tr><td>[1]</td><td>Transaction started</td><td></td></tr>
<tr><td>[2]</td><td>Commit transaction</td><td></td></tr>
<tr><td>[3]</td><td>Transaction timeout</td><td></td></tr>
<tr><td>[4]</td><td>Err. non-existing par.</td><td></td></tr>
<tr><td>[5]</td><td>Err. par. out of range</td><td></td></tr>
<tr><td>[6]</td><td>Transaction failed</td><td></td></tr>
<tr><td>[7]</td><td>SO config check</td><td>NOTE: This option is only available in VLT® AutomationDrive FC 302.</td></tr>
<tr><td>[8]</td><td>SO config check done</td><td>NOTE: This option is only available in VLT® AutomationDrive FC 302.</td></tr>
</table>
</div>

<span id="page-62"></span>

## 8-47 BTM Timeout

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>60 s</td><td><strong>Parameter type:</strong></td><td>Range, 1 - 360 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Select the BTM timeout after a BTM transaction has been started. Timeout is between each acyclic write of parameters.

## 8-48 BTM Maximum Errors

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>21</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 21</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the maximum allowed number of bulk transfer mode errors before aborting. If it is set to maximum, there is no abort.

## 8-49 BTM Error Log

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Defaul value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Array [22]</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

List of parameters that failed during bulk transfer mode. The value after the decimal break is the fault code (255 stands for no error).
