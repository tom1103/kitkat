# 6.7.6 5-6* Pulse Outputs

NOTE: These parameters cannot be adjusted while the motor is running.

<span id="page-260"></span>

NOTE: The following parameters are only available in FC 302.

This parameter group contains parameters for configuring pulse outputs with their functions and scaling. Terminals 27 and 29 area allocated to pulse output via parameter 5-01 Terminal 27 Mode and parameter 5-02 Terminal 29 Mode, respectively.

![](../../_img/p0260-03.png){width=682px}

**Figure 70: Configuration of Pulse Outputs**

**Table 37: Options for Readout Output Variables**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td></td><td></td><td>Parameters for configuring the scaling and output functions of pulse outputs. The pulse outputs are designated to terminals 27 or 29. Select terminal 27 output in parameter 5-01 Terminal 27 Mode and terminal 29 output in parameter 5-02 Terminal 29 Mode.</td></tr>
<tr><td>[0]</td><td>No operation</td><td></td></tr>
<tr><td>[45]</td><td>Bus control</td><td>Control digital output via bus. The state of the output is set in parameter 5-90 Digital &amp; Relay Bus Control. The output state is retained if a bus timeout occurs.</td></tr>
<tr><td>[48]</td><td>Bus control timeout</td><td></td></tr>
<tr><td>[51]</td><td>MCO-controlled</td><td></td></tr>
<tr><td>[97]</td><td>Reference after ramp</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.1X or newer.<br>Actual speed reference after the ramp. Use this output as master signal for speed synchronization of follower drives. The reference is set in parameter 16-48 Speed Ref. After Ramp [RPM].</td></tr>
<tr><td>[99]</td><td>Virtual master speed</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.1X or newer.<br>Virtual master signal for controlling the speed or position the fol-lowers.</td></tr>
<tr><td>[100]</td><td>Output frequency</td><td></td></tr>
<tr><td>[101]</td><td>Reference</td><td></td></tr>
<tr><td>[102]</td><td>Feedback</td><td></td></tr>
<tr><td>[103]</td><td>Motor current</td><td></td></tr>
</table>
</div>

<span id="page-261"></span>

**Table 37: Options for Readout Output Variables -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[104]</td><td>Torque relative to limit</td><td></td></tr>
<tr><td>[105]</td><td>Torque relative to rated</td><td></td></tr>
<tr><td>[106]</td><td>Power</td><td></td></tr>
<tr><td>[107]</td><td>Speed</td><td></td></tr>
<tr><td>[108]</td><td>Torque</td><td></td></tr>
<tr><td>[109]</td><td>Max. out freq</td><td></td></tr>
<tr><td>[119]</td><td>Torque % lim</td><td></td></tr>
</table>
</div>

## 5-60 Terminal 27 Pulse Output Variable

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
<tr><td>[0]</td><td>No operation</td><td>Select the display output for terminal 27.</td></tr>
<tr><td>[45]</td><td>Bus ctrl.</td><td></td></tr>
<tr><td>[48]</td><td>Bus ctrl., timeout</td><td></td></tr>
<tr><td>[51]</td><td>MCO controlled</td><td></td></tr>
<tr><td>[97]</td><td>Reference after ramp</td><td>NOTE: This option is only available with software version 48.1X or newer.<br>Actual speed reference after the ramp. Use this output as master signal for speed synchronization of follower drives. The reference is set in parameter 16-48 Speed Ref. After Ramp [RPM].</td></tr>
<tr><td>[99]</td><td>Virtual master speed</td><td>NOTE: This option is only available with software version 48.1X or newer.<br>Virtual master signal for controlling the speed or position of the followers.</td></tr>
<tr><td>[100]</td><td>Output frequency</td><td></td></tr>
<tr><td>[101]</td><td>Reference</td><td></td></tr>
<tr><td>[102]</td><td>Feedback</td><td></td></tr>
<tr><td>[103]</td><td>Motor current</td><td></td></tr>
<tr><td>[104]</td><td>Torque rel to limit</td><td></td></tr>
<tr><td>[105]</td><td>Torque related to rated</td><td></td></tr>
<tr><td>[106]</td><td>Power</td><td></td></tr>
<tr><td>[107]</td><td>Speed</td><td></td></tr>
<tr><td>[108]</td><td>Torque</td><td></td></tr>
</table>
</div>

![](../../_img/p0261-05.png){width=720px}

<span id="page-262"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[109]</td><td>Max out freq</td><td></td></tr>
<tr><td>[119]</td><td>Torque % lim</td><td></td></tr>
</table>
</div>

## 5-62 Pulse Output Max Freq #27

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 32000 Hz (0 - 110000 Hz in IMC software)</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the maximum frequency for terminal 27 corresponding to the output variable selected in parameter 5-60 Terminal 27 Pulse Output Variable.

5-63 Terminal 29 Pulse Output Variable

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
<tr><td>[0]</td><td>No operation</td><td>Select the display output for terminal 29.</td></tr>
<tr><td>[45]</td><td>Bus ctrl.</td><td>Control digital output via bus. The state of the output is set in parameter 5-90 Digital &amp; Relay Bus Control. The output state is retained if a bus timeout occurs.</td></tr>
<tr><td>[48]</td><td>Bus ctrl., timeout</td><td></td></tr>
<tr><td>[51]</td><td>MCO controlled</td><td></td></tr>
<tr><td>[97]</td><td>Reference after ramp</td><td>NOTE: This option is only available with software version 48.1X or newer.<br>Actual speed reference after the ramp. Use this output as master signal for speed synchronization of follower drives. The reference is set in parameter 16-48 Speed Ref. After Ramp [RPM].</td></tr>
<tr><td>[99]</td><td>Virtual master speed</td><td>NOTE: This option is only available with software version 48.1X or newer.<br>Virtual master signal for controlling the speed or position of the followers.</td></tr>
<tr><td>[100]</td><td>Output frequency</td><td></td></tr>
<tr><td>[101]</td><td>Reference</td><td></td></tr>
<tr><td>[102]</td><td>Feedback</td><td></td></tr>
<tr><td>[103]</td><td>Motor current</td><td></td></tr>
<tr><td>[104]</td><td>Torque rel to limit</td><td></td></tr>
<tr><td>[105]</td><td>Torque related to rated</td><td></td></tr>
</table>
</div>

![](../../_img/p0262-07.png){width=701px}

<span id="page-263"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[106]</td><td>Power</td><td></td></tr>
<tr><td>[107]</td><td>Speed</td><td></td></tr>
<tr><td>[108]</td><td>Torque</td><td></td></tr>
<tr><td>[109]</td><td>Max out freq</td><td></td></tr>
<tr><td>[119]</td><td>Torque % lim</td><td></td></tr>
</table>
</div>

5-65 Pulse Output Max Freq #29

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 32000 Hz (0 - 110000 Hz in IMC software)</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the maximum frequency for terminal 29 corresponding to the output variable selected in parameter 5-63 Terminal 29 Pulse Output Variable.

## 5-66 Terminal X30/6 Pulse Output Variable

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the variable for readout on terminal X30/6. This parameter is active when VLT® General Purpose I/O MCB 101 is installed in the drive. The options and functions are the same as in parameter group 5-6* Pulse Outputs.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>No operation</td><td>Select the display output for terminal X30/6.</td></tr>
<tr><td>[45]</td><td>Bus ctrl.</td><td>Control digital output via bus. The state of the output is set in parameter 5-90 Digital &amp; Relay Bus Control. The output state is retained if a bus timeout occurs.</td></tr>
<tr><td>[48]</td><td>Bus ctrl., timeout</td><td></td></tr>
<tr><td>[51]</td><td>MCO controlled</td><td></td></tr>
<tr><td>[97]</td><td>Reference after ramp</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.1X or newer.<br>Actual speed reference after the ramp. Use this output as master signal for speed synchronization of follower drives. The reference is set in parameter 16-48 Speed Ref. After Ramp [RPM].</td></tr>
<tr><td>[99]</td><td>Virtual master speed</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.1X or newer.<br>Virtual master signal for controlling the speed or position of the followers.</td></tr>
<tr><td>[100]</td><td>Output frequency</td><td></td></tr>
<tr><td>[101]</td><td>Reference</td><td></td></tr>
</table>
</div>

<span id="page-264"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[102]</td><td>Feedback</td><td></td></tr>
<tr><td>[103]</td><td>Motor current</td><td></td></tr>
<tr><td>[104]</td><td>Torque rel to limit</td><td></td></tr>
<tr><td>[105]</td><td>Torque related to rated</td><td></td></tr>
<tr><td>[106]</td><td>Power</td><td></td></tr>
<tr><td>[107]</td><td>Speed</td><td></td></tr>
<tr><td>[108]</td><td>Torque</td><td></td></tr>
<tr><td>[109]</td><td>Max out freq</td><td></td></tr>
<tr><td>[119]</td><td>Torque % lim</td><td></td></tr>
</table>
</div>

5-68 Pulse Output Max Freq #30/6

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 32000 Hz (0 - 110000 Hz in IMC software)</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: This parameter cannot be changed while the motor is running.

Set the maximum frequency on terminal X30/6 referring to the output variable selected in parameter 5-66 Terminal X30/6 Pulse Output Variable. This parameter is active when VLT® General Purpose I/O MCB 101 is installed in the drive.
