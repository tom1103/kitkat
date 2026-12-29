# 6.2.2 0-0* Basic Settings

### 0-01 Language

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] English</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Defines the language to be used in the display. All languages are available in the drive. English cannot be erased or manipulated.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>English</td><td></td></tr>
<tr><td>[1]</td><td>Deutsch</td><td></td></tr>
<tr><td>[2]</td><td>Français</td><td></td></tr>
<tr><td>[3]</td><td>Dansk</td><td></td></tr>
<tr><td>[4]</td><td>Español</td><td></td></tr>
<tr><td>[5]</td><td>Italiano</td><td></td></tr>
<tr><td>[6]</td><td>Svenska</td><td></td></tr>
<tr><td>[7]</td><td>Nederlands</td><td></td></tr>
<tr><td>[10]</td><td>Chinese</td><td></td></tr>
<tr><td>[20]</td><td>Suomi</td><td></td></tr>
<tr><td>[22]</td><td>English US</td><td></td></tr>
<tr><td>[27]</td><td>Greek</td><td></td></tr>
<tr><td>[28]</td><td>Bras. Port</td><td></td></tr>
<tr><td>[36]</td><td>Slovenian</td><td></td></tr>
<tr><td>[39]</td><td>Korean</td><td></td></tr>
</table>
</div>

![](../../_img/p0045-14.png){width=720px}

<span id="page-46"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[40]</td><td>Japanese</td><td></td></tr>
<tr><td>[41]</td><td>Turkish</td><td></td></tr>
<tr><td>[42]</td><td>Trad.Chinese</td><td></td></tr>
<tr><td>[43]</td><td>Bulgarian</td><td></td></tr>
<tr><td>[44]</td><td>Srpski</td><td></td></tr>
<tr><td>[45]</td><td>Romanian</td><td></td></tr>
<tr><td>[46]</td><td>Magyar</td><td></td></tr>
<tr><td>[47]</td><td>Czech</td><td></td></tr>
<tr><td>[48]</td><td>Polski</td><td></td></tr>
<tr><td>[49]</td><td>Russian</td><td></td></tr>
<tr><td>[50]</td><td>Thai</td><td></td></tr>
<tr><td>[51]</td><td>Bahasa Indonesia</td><td></td></tr>
<tr><td>[52]</td><td>Hrvatski</td><td></td></tr>
</table>
</div>

### 0-02 Motor Speed Unit

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

NOTE: This parameter cannot be adjusted while the motor is running.

NOTE: Changing the motor speed unit resets certain parameters to their initial value. Select the motor speed unit before modifying other parameters.

The information shown in the display depends on the settings in parameter 0-02 Motor Speed Unit and parameter 0-03 Regional Settings. The default settings of parameter 0-02 Motor Speed Unit and parameter 0-03 Regional Settings depend on the region to which the drive is supplied.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>RPM</td><td>Select to show motor speed variables and parameters using motor speed (RPM).</td></tr>
<tr><td>[1]</td><td>Hz</td><td>Select to show motor speed variables and parameters using output frequency (Hz).</td></tr>
</table>
</div>

### 0-03 Regional Settings

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

<span id="page-47"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>International</td><td>Activate parameter 1-20 Motor Power [kW] for setting the motor power in kW and set the default value of parameter 1-23 Motor Frequency to 50 Hz.</td></tr>
<tr><td>[1]</td><td>North America</td><td>Activate parameter 1-20 Motor Power [kW] for setting the motor power in kW and set the default value of parameter 1-23 Motor Frequency to 60 Hz.</td></tr>
</table>
</div>

### 0-04 Operating State at Power-up (Hand)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[1] Forced stop, ref=old</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the operating state when reconnecting the drive to mains voltage after it has been powered down in hand-on mode.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Resume</td><td>Restart the drive, maintaining the start/stop settings (applied by [Hand On]/[Off]) selected before the power-down of the drive.</td></tr>
<tr><td>[1]*</td><td>Forced stop, ref=old</td><td>Restart the drive with a saved local reference after mains voltage reappears and after pressing [Hand On].</td></tr>
<tr><td>[2]</td><td>Forced stop, ref=0</td><td>Reset the local reference to 0 when restarting the drive.</td></tr>
</table>
</div>
