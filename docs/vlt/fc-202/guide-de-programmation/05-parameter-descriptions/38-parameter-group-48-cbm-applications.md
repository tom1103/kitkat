# 5.38 Parameter Group 48- CBM Applications

## 5.38.1 48-0* Cavitation Control

### 48-00 Function

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Disabled</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Use cavitation control to lower the pump speed if a cavitation warning appears. For standalone operation, set the parameter manually. For remote operation, set the parameter via fieldbus.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Disabled</td><td>This selection disables cavitation control.</td></tr>
<tr><td>[1]</td><td>Enabled</td><td>This selection enables cavitation control.</td></tr>
</table>
</div>

![](../_img/p0694-11.png){width=362px}

### 48-01 Status

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Disabled - local</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

This parameter shows the status of the cavitation controller.

**Table 85: Parameter Index**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>ID</strong></th><th><strong>Status value</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Disabled - local</td><td>The cavitation control is disabled by a local command via the LCP or MCT 10.</td></tr>
<tr><td>[1]</td><td>Disabled - remote</td><td>The cavitation control is disabled by a remote command via field-bus.</td></tr>
<tr><td>[2]</td><td>Enabled - local ref.</td><td>The cavitation control is enabled. The drive in hand-on mode and follows the local speed reference as there is no cavitation detected yet.</td></tr>
<tr><td>[3]</td><td>Enabled - remote ref.</td><td>The cavitation control is enabled. The drive is in auto-on mode and follows the remote speed reference as there is no cavitation detected yet.</td></tr>
<tr><td>[5]</td><td>Standby - drive coasted</td><td>The cavitation control is on standby as the drive is coasted. The al-gorithm re-enables itself automatically when the drive is back in normal operation.</td></tr>
</table>
</div>

![](../_img/p0694-17.png){width=702px}

<span id="page-695"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>ID</strong></th><th><strong>Status value</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[6]</td><td>Standby - drive standby</td><td>The cavitation control is on standby as the drive is in standby state. The algorithm re-enables itself automatically when the drive is back in normal operation.</td></tr>
<tr><td>[7]</td><td>Standby - drive off</td><td>The cavitation control is on standby as the drive is in off state. The algorithm re-enables itself automatically when the drive is back in normal operation.</td></tr>
<tr><td>[8]</td><td>Standby - drive alarm</td><td>The cavitation control is on standby due to various alarms. The al-gorithm re-enables itself automatically when the drive is back in normal operation.</td></tr>
<tr><td>[9]</td><td>Standby - BL running</td><td>The cavitation control is disabled for the entire duration of the baseline. Allow baseline to finish correctly and perform a proper threshold generation for cavitation. The cavitation control re-en-ables itself automatically when the drive is back in normal opera-tion.</td></tr>
<tr><td>[10]</td><td>Standby - not in cavit ctrl range</td><td>The actual speed is outside the range allowed for cavitation con-trol, which puts the cavitation control in standby.<br>Resolution: The algorithm re-enables itself automatically when the actual speed returns to its baseline range.<br>Alternatively, check if the limits in the following parameters are set correctly:<br>• Parameter 48-05 Minimum Speed [RPM]/parameter 48-06 Minimum Speed [Hz].<br>• Parameter 4-11 Motor Speed Low Limit [RPM]/parameter 4-12 Motor Speed Low Limit [Hz].<br>• Parameter 3-02 Minimum Reference.<br>• Parameter 45-26 CBM Baseline Min Speed.</td></tr>
<tr><td>[11]</td><td>Standby - not in BL speed range</td><td>The actual speed is outside of the baseline speed range, which puts cavitation control on standby due to lack of cavitation data. Resolution: The algorithm re-enables itself automatically when the actual speed returns into its baseline range.<br>Alternatively, check if the limits in the following parameters are set correctly:<br>• Parameter 48-05 Minimum Speed [RPM]/parameter 48-06 Minimum Speed [Hz].<br>• Parameter 4-11 Motor Speed Low Limit [RPM]/parameter 4-12 Motor Speed Low Limit [Hz].<br>• Parameter 3-02 Minimum Reference.<br>• Parameter 45-26 CBM Baseline Min Speed.</td></tr>
<tr><td>[12]</td><td>Standby - other priority task</td><td>The application is under an operating condition which requires another function of a higher priority to take control of the pump, for example, jogging, deragging, and dry run. This forces the cavi-tation control into standby mode. The algorithm re-enables itself automatically when the drive returns to normal operation.</td></tr>
</table>
</div>

<span id="page-696"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>ID</strong></th><th><strong>Status value</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[13]</td><td>Ramp down - cavit. detected</td><td>Cavitation control lowers the speed because of detecting cavi-tation. The speed decreases according to parameter48-02 Step Change in Speed. The LCP indicates that the speed reference is controlled by cavitation control.<br>Resolution: Verify the reasons for cavitation warnings.</td></tr>
<tr><td>[14]</td><td>Ramp up - no cavit.</td><td>Cavitation control sets the speed towards the actual speed refer-ence since cavitation is no longer present. The actual speed refer-ence can be local or remote. The speed increases according to pa-rameter 48-02 Step Change in Speed. The LCP indicates that the speed reference is still controlled by cavitation control. Resolution: Allow sufficient time for cavitation control to reach its actual speed reference.</td></tr>
<tr><td>[15]</td><td>At min speed - cavit. detected</td><td>Cavitation control reached its minimum allowed speed while cav-itation is still present. The cavitation remains at this value for the time that cavitation persists. The LCP indicates that the speed ref-erence is controlled by cavitation control.<br>Resolution: Verify the reasons for cavitation warnings. Alterna-tively, check if the speed limit is set correctly.</td></tr>
<tr><td>[16]</td><td>At no return speed</td><td>Cavitation control avoided cavitation by lowering the speed and stays at the actual speed because parameter 48-04 Return to Reference is set to [0] No. The LCP indicates that the speed refer-ence is controlled by cavitation control.<br>Resolution: Verify the reasons for cavitation warnings. Alterna-tively, check if the parameter is set correctly.</td></tr>
</table>
</div>

### 48-02 Step Change in Speed

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>3%</td><td><strong>Parameter type:</strong></td><td>Range, 0.1 - 20%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the value of the speed change which the cavitation control performs at each step time. The value is defined in percent of the motor nominal speed set in parameter 1-25 Motor Nominal Speed.

### 48-03 Step Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>15 s</td><td><strong>Parameter type:</strong></td><td>Range, 1 - 600 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the discrete periodical control time of the cavitation control. The value must be equal to or greater than any of the timers defined in parameter 46-12.6 Warning S1 Time or parameter 46-11.6 Warning S2 Time.

### 48-04 Return to Reference

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[1] Yes</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
</table>
</div>

![](../_img/p0696-11.png){width=701px}

<span id="page-697"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select if the cavitation control should remain at the last speed reference that avoided the cavitation, or if it should gradually return to the actual speed reference while continuously checking that the cavitation has disappeared.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>No</td><td>With this selection, cavitation control does not return to the actual speed reference, but remains at the last speed reference that avoided the cavitation.</td></tr>
<tr><td>[1]*</td><td>Yes</td><td>This selection, the cavitation control gradually returns to the actual speed reference.</td></tr>
</table>
</div>

### 48-05 Minimum Speed [RPM]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, par. 4-11 - par. 4-13 RPM</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>67</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Specify the minimum RPM limit for cavitation control to regulate the speed reference. This value must not be lower than any of the following:

- Parameter 4-11 Motor Speed Low Limit [RPM]

- Parameter 3-02 Minimum Reference

- Parameter 45-26 CBM Baseline Min Speed

### 48-06 Minimum Speed [Hz]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, Par. 4-12 - par. 4-14</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Specify the minimum Hz limit for cavitation control to regulate the speed reference. This value must not be lower than any of the following:

- Parameter 4-12 Motor Speed Low Limit [Hz]

- Parameter 3-02 Minimum Reference

- Parameter 45-26 CBM Baseline Min Speed
