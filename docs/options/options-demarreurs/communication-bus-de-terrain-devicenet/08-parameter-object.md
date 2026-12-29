# 8. Parameter Object

The DeviceNet Module supports parameter objects through explicit messaging.  Soft starter parameters can be uploaded (written) and downloaded (read) using DeviceNet management software.  When the DeviceNet Module is powered up, it automatically obtains parameter information from the soft starter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Detail</strong></th><th><strong>Value (Hex)</strong></th><th><strong>Comment</strong></th></tr>
<tr><td>Class</td><td>0F</td><td>Parameter object address</td></tr>
<tr><td>Instance</td><td>1 ~ xxx</td><td>xxx = maximum soft starter parameter number</td></tr>
<tr><td>Attribute ID</td><td>01</td><td>Always 0x01</td></tr>
<tr><td>Get Service</td><td>0E</td><td>Read single soft starter parameter value</td></tr>
<tr><td>Set Service</td><td>10</td><td>Write single soft starter parameter value</td></tr>
</table>
</div>

#### N.B.!:

Only available on MCD 500 soft starters.  For parameter details, see the soft starter User Manual.

<span id="page-8"></span>
