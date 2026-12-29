# 6.2.6 0-4* LCP Keypad

Enable, disable, and password protect individual keys on the LCP.

## 0-40 [Hand On] Key on LCP

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Disabled</td><td>No effect when [Hand On] is pressed. Select [0] Disabled to avoid accidental start of the drive in hand-on mode.</td></tr>
<tr><td>[1]</td><td>Enabled</td><td>The LCP switches to hand-on mode directly when [Hand On] is pressed.</td></tr>
<tr><td>[2]</td><td>Password</td><td>After pressing [Hand On] a password is required. If parameter 0-40 [Hand on] Key on LCP is included in My Personal Menu, define the password in parameter 0-65 Personal Menu Password. Otherwise define the password in parameter 0-60 Main Menu Password.</td></tr>
<tr><td>[3]</td><td>Hand Off/On</td><td>When [Hand On] is pressed once, the LCP switches to Off mode. When pressed again, the LCP switches to hand-on mode.</td></tr>
<tr><td>[4]</td><td>Hand Off/On w. Passw.</td><td>Same as option [3] Hand Off/On but a password is required (see option [2] Password).</td></tr>
<tr><td>[9]</td><td>Enabled, ref=0</td><td>When switching to [Hand On], the reference is set to 0.</td></tr>
</table>
</div>

## 0-41 [Off] Key on LCP

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<span id="page-66"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Disabled</td><td>Avoids accidental stop of the drive.</td></tr>
<tr><td>[1]</td><td>Enabled</td><td></td></tr>
<tr><td>[2]</td><td>Password</td><td>Avoids unauthorized stop. If parameter 0-41 [Off] Key on LCP<br>is included in the Quick Menu, then define the password in parameter 0-65 Personal Menu Password.</td></tr>
</table>
</div>

## 0-42 [Auto On] Key on LCP

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Disabled</td><td>Avoids accidental stop of the drive in auto-on mode.</td></tr>
<tr><td>[1]</td><td>Enabled</td><td></td></tr>
<tr><td>[2]</td><td>Password</td><td>Avoids unauthorized start in auto-on mode. If parameter 0-42 [Auto on] Key on LCP is included in the Quick Menu, then define the password in parameter 0-65 Personal Menu Password.</td></tr>
</table>
</div>

## 0-43 [Reset] Key on LCP

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Disabled</td><td>No effect when [Reset] is pressed. Avoids accidental alarm reset.</td></tr>
<tr><td>[1]</td><td>Enabled</td><td></td></tr>
<tr><td>[2]</td><td>Password</td><td>Avoids unauthorized start in auto-on mode. If parameter 0-43 [Reset] Key on LCP is included in the Quick Menu, define the password in parameter 0-65 Personal Menu Password.</td></tr>
<tr><td>[7]</td><td>Enabled without OFF</td><td>Resets the drive without setting it in Off mode.</td></tr>
<tr><td>[8]</td><td>Password without OFF</td><td>Resets the drive without setting it in Off mode. A password is required when pressing [Reset] (see option [2] Password).</td></tr>
</table>
</div>

## 0-44 [Off/Reset] Key on LCP

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[1] Enabled</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: This parameter is only available when a VLT® Bypass Option MCB 104 is installed in the drive.

<span id="page-67"></span>

Enable or disable the [ _Off/Reset_ ] key.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Disabled</td><td>No effect when [Reset] is pressed. Avoids accidental alarm reset.</td></tr>
<tr><td>[1]*</td><td>Enabled</td><td></td></tr>
<tr><td>[2]</td><td>Password</td><td>Avoids unauthorized start in auto-on mode. If parameter 0-43 [Reset] Key on LCP is included in the Quick Menu, define the password in parameter 0-65 Personal Menu Password.</td></tr>
</table>
</div>

## 0-45 [Drive Bypass] Key on LCP

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[1] Enabled</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: This parameter is only available when a VLT® Bypass Option MCB 114 is installed in the drive.

Press [ _Off_ ] and select [0] Disabled to avoid unintended stop of the drive. Press [ _Off_ ] and select [2] Password to avoid unauthorized bypass of the drive. If parameter 0-45 [Drive Bypass] Key on LCP is included in the Quick Menu, define the password in parameter 0-65 Personal Menu Password.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Disabled</td><td>Disables the key.</td></tr>
<tr><td>[1]*</td><td>Enabled</td><td></td></tr>
<tr><td>[2]</td><td>Password</td><td></td></tr>
</table>
</div>
