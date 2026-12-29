# 6.45 Parameter Group 50- License

### 50-00 License Installed

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout, Array [3]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>VisStr[40]</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Shows all licenses activated in the drive.

### 50-01 License Code

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 19</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>VisStr[19]</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the license code provided by the sales representative to activate licensed features in the drive. The license code comprises 16 alphanumeric characters in the format (XXXX-XXXX-XXXX-XXXX). When the license is accepted by the drive, the parameter is shown as 0000-0000-0000-0000.

NOTE: Restart the drive after entering the new license code. Parameters relevant for configuring the new feature(s) are now shown in the drive. The new type code is reflected in parameter 15-45 Actual Typecode String. The original type code of the drive can be viewed in parameter 15-44 Ordered Typecode String. The activated license is shown in parameter 50-00 License Installed.

The license code can also be set from the factory.

<span id="page-798"></span>
