# 6.2.8 0-6* Password

NOTE: When a security file in enabled, the password settings in parameter group 0-6* Password are disabled.

<span id="page-69"></span>

## 0-60 Main Menu Password

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, -9999 - 9999</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Define the password for access to the Main Menu via the [ _Main Menu_ ] key. If parameter 0-61 Access to Main Menu w/o Password is set to [0] Full access, this parameter is ignored. When a valid password is entered, this unlocks the drive for 30 minutes.

## 0-61 Access to Main Menu w/o Password

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

If [0] Full access is selected, parameter 0-60 Main Menu Password, parameter 0-65 Personal Menu Password, and parameter 0-66 Access to Personal Menu w/o Password are ignored.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Full access</td><td>Disables password defined in parameter 0-60 Main Menu Password.</td></tr>
<tr><td>[1]</td><td>LCP: Read only</td><td>Prevent unauthorized editing of Main Menu parameters.</td></tr>
<tr><td>[2]</td><td>LCP: No access</td><td>Prevent unauthorized viewing and editing of Main Menu parameters.</td></tr>
<tr><td>[3]</td><td>Bus: Read only</td><td>Read-only functions for parameters on fieldbus and/or FC standard bus.</td></tr>
<tr><td>[4]</td><td>Bus: No access</td><td>No access to parameters is allowed via fieldbus and/or FC standard bus.</td></tr>
<tr><td>[5]</td><td>All: Read only</td><td>Read-only function for parameters on LCP, fieldbus, or FC standard bus.</td></tr>
<tr><td>[6]</td><td>All: No access</td><td>No access from LCP, fieldbus, or FC standard bus is allowed.</td></tr>
<tr><td>[7]</td><td>Secure configuration</td><td>Security file is applied.</td></tr>
</table>
</div>

## 0-65 Personal Menu Password

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>200</td><td><strong>Parameter type:</strong></td><td>Range, -9999 - 9999</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Define the password for access to the Quick Menu via the [ _Quick Menu_ ] key. If parameter 0-66 Access to Personal Menu w/o Password is set to [0] Full access, this parameter is ignored.

## 0-66 Access to Personal Menu w/o Password

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

![](../../_img/p0069-13.png){width=720px}

<span id="page-70"></span>

If parameter 0-61 Access to Main Menu w/o Password is set to [0] Full access, this parameter is ignored.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Full access</td><td>Disables password defined in parameter 0-65 Personal Menu Password.</td></tr>
<tr><td>[1]</td><td>LCP: Read only</td><td>Prevent unauthorized editing of Quick Menu parameters.</td></tr>
<tr><td>[3]</td><td>Bus: Read only</td><td>Read-only functions for Quick Menu parameters on fieldbus and/or FC standard bus.</td></tr>
<tr><td>[5]</td><td>All: Read only</td><td>Read-only function for Quick Menu parameters on LCP, fieldbus, or FC standard bus.</td></tr>
<tr><td>[7]</td><td>Secure configuration</td><td>Security file is applied.</td></tr>
</table>
</div>

## 0-67 Bus Password Access

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 9999</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Use this parameter to unlock the drive via fieldbus or VLT® Motion Control Tool MCT 10.

When a valid password is entered, the drives is unlocked for 30 minutes.

## 0-68 Safety Parameters Password

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>300</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 9999</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the password for the safety parameters access. If parameter 0-69 Password Protection of Safety Parameters is set to [0] Disabled, this parameter is ignored.

## 0-69 Password Protection of Safety Parameters

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Disabled</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Disabled</td><td></td></tr>
<tr><td>[1]</td><td>Enabled</td><td></td></tr>
</table>
</div>
