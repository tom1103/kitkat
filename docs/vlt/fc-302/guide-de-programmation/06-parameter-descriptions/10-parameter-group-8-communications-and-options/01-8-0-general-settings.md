# 6.10.1 8-0* General Settings

## 8-01 Control Site

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Digital and ctrl. word</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The setting in this parameter overrides the settings in parameter 8-50 Coasting Select to parameter 8-56 Preset Reference Select.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Digital and ctrl.word</td><td>Use both digital input and control word.</td></tr>
<tr><td>[1]</td><td>Digital only</td><td>Use digital inputs only.</td></tr>
<tr><td>[2]</td><td>Controlword only</td><td>Use control word only.</td></tr>
</table>
</div>

## 8-02 Control Word Source

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the source of the control word: 1 of 2 serial interfaces or 4 installed options. During initial power-up, the drive automatically sets this parameter to [3] Option A if it detects a valid fieldbus option installed in slot A. When the option is removed, the drive detects a configuration change, sets parameter 8-02 Control Word Source to default setting [1] FC RS485, and trips. If an option is installed after initial power-up, the setting of parameter 8-02 Control Word Source does not change, but the drive trips and shows: _Alarm 67, Option Changed_ . When retrofitting a bus option into a drive that did not have a bus option installed earlier, change the control to bus-based. This change is required for safety reasons to avoid an unintended change.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>None</td><td>Control via serial communication is disabled.</td></tr>
<tr><td>[1]</td><td>FC RS485</td><td>Control via RS-485 terminals 68/69 on the control card.</td></tr>
<tr><td>[2]</td><td>FC USB</td><td>Control via USB on the control card.</td></tr>
<tr><td>[3]</td><td>Option A</td><td>Control via option A.</td></tr>
</table>
</div>

<span id="page-312"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[4]</td><td>Option B</td><td>Control via option B.</td></tr>
<tr><td>[5]</td><td>Option C0</td><td>Control via option C0.</td></tr>
<tr><td>[6]</td><td>Option C1</td><td>Control via option C1.</td></tr>
<tr><td>[30]</td><td>External Can</td><td>Internal</td></tr>
<tr><td>[35]</td><td>Option A fast</td><td>NOTE: This option is only available in FC 302.<br>Same as option [3] Option A. The reference is transferred faster and without jitter, which ensures more stability and dynamic control. Moreover, all other references are ignored, which means that the drive is controlled by the A-option reference only.</td></tr>
<tr><td>[37]</td><td>Option C0 fast</td><td>NOTE: This option is only available in FC 302.<br>Same as option [5] Option C0. The reference is transferred faster and without jitter, which ensures more stability and dynamic control. Moreover, all other references are ignored, which means that the drive is controlled by the C-option reference only.</td></tr>
</table>
</div>

## 8-03 Control Word Timeout Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0.1 - 18000 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the maximum time expected to pass between the reception of 2 consecutive telegrams. If this time is exceeded, it indicates that the serial communication has stopped. The function selected in parameter 8-04 Control Word Timeout Function is then carried out. A valid control word triggers the timeout counter.

## 8-04 Control Word Timeout Function

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the timeout function. The timeout function activates when the control word is not updated within the time period specified in parameter 8-03 Control Word Timeout Time.

### NOTE:

To change the setup after a timeout, configure as follows:

1. Set parameter 0-10 Active Set-up to [9] Multi setup.

2. Select the relevant link in parameter 0-12 This Set-up Linked to.

<span id="page-313"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Off</td><td>Resumes control via fieldbus (fieldbus or standard), using the most recent control word.</td></tr>
<tr><td>[1]</td><td>Freeze output</td><td>Freezes output frequency until communication resumes.</td></tr>
<tr><td>[2]</td><td>Stop</td><td>Stops with auto restart when communication resumes.</td></tr>
<tr><td>[3]</td><td>Jogging</td><td>Runs the motor at jog frequency until communication resumes.</td></tr>
<tr><td>[4]</td><td>Max. speed</td><td>Runs the motor at maximum frequency until communication resumes.</td></tr>
<tr><td>[5]</td><td>Stop and trip</td><td>Stops the motor, then resets the drive to restart:<br>• Via the fieldbus.<br>• Via [Reset].<br>• Via a digital input.</td></tr>
<tr><td>[6]</td><td>Qstop and trip</td><td>Stops the motor with the quick stop ramp (parameter 3-81 Quick Stop Ramp Time). Perform a reset to restart the drive.</td></tr>
<tr><td>[7]</td><td>Select setup 1</td><td>Changes the setup after a control word timeout. If communication resumes after a timeout, parameter 8-05 End-of-Timeout Function either resumes the setup used before the timeout, or retains the setup endorsed by the timeout function.</td></tr>
<tr><td>[8]</td><td>Select setup 2</td><td>See [7] Select set-up 1.</td></tr>
<tr><td>[9]</td><td>Select setup 3</td><td>See [7] Select set-up 1.</td></tr>
<tr><td>[10]</td><td>Select setup 4</td><td>See [7] Select set-up 1.</td></tr>
<tr><td>[26]</td><td>Trip</td><td>Only available with VLT® Motion Controller Option MCO 302.</td></tr>
</table>
</div>

## 8-05 End-of-Timeout Function

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[1] Resume set-up</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the action after receiving a valid control word following a timeout. This parameter is active only when parameter 8-04 Control Word Timeout Function is set to:

l [7] Setup 1

l [8] Setup 2

l [9] Setup 3

- [10] Setup 4

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Hold set-up</td><td>Retains the setup selected in parameter 8-04 Control Word Timeout Function and shows a warning until parameter 8-06 Reset Control Word Timeout toggles. Then the drive resumes its original setup.</td></tr>
<tr><td>[1]*</td><td>Resume setup</td><td>Resumes the setup that was active before the timeout.</td></tr>
</table>
</div>

<span id="page-314"></span>

## 8-06 Reset Control Word Timeout

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Do not reset</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter is active only when [0] Hold set-up has been selected in parameter 8-05 End-of-Timeout Function.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Do not reset</td><td>Retains the setup specified in parameter 8-04 Control Word Timeout Function, following a control word timeout.</td></tr>
<tr><td>[1]</td><td>Do reset</td><td>Restores the drive to the original setup following a control word timeout. The drive resets and then immediately reverts to the [0] Do not reset setting.</td></tr>
</table>
</div>

## 8-07 Diagnosis Trigger

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Disable</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter has no function for DeviceNet.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Disable</td><td></td></tr>
<tr><td>[1]</td><td>Trigger on alarms</td><td></td></tr>
<tr><td>[2]</td><td>Trigger alarm/warn.</td><td></td></tr>
</table>
</div>

## 8-08 Readout Filtering

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option, Array [1]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Use this function if the speed feedback value readouts on the fieldbus fluctuate. Select [1] Motor Data LP-Filter if the function is required. A power cycle is required for changes to take effect.

<span id="page-315"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Motor data Std-Filt.|Normal fieldbus readouts.|
|[1]|Motor data LP-Filter|Filtered fieldbus readouts of the following parameters:<br>l<br>Parameter16-10 Power [kW]|
|||l<br>Parameter16-11 Power [hp]<br>l<br>Parameter16-12 Motor Voltage|
|||l<br>Parameter16-14 Motor current|
|||l<br>Parameter16-16 Torque [Nm]|
|||l<br>Parameter16-17 Speed [RPM]|
|||l<br>Parameter16-22 Torque [%]|
|||l<br>Parameter16-25 Torque [Nm] High|
