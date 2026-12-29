# 5.10 Parameter Group 8- Comm. and Options

## 5.10.1 8-0* General Settings

### 8-01 Control Site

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

### 8-02 Control Word Source

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

**NOTE:** This parameter cannot be adjusted while the motor is running.

Select the source of the control word: 1 of 2 serial interfaces or 4 installed options. During initial power-up, the drive automatically sets this parameter to [3] Option A if it detects a valid fieldbus option installed in slot A. When the option is removed, the drive detects a configuration change, sets parameter 8-02 Control Word Source to default setting [1] FC port, and trips. If an option is installed after initial power-up, the setting of parameter 8-02 Control Word Source does not change, but the drive trips and shows: _Alarm 67, Option Changed_ . When retrofitting a bus option into a drive that did not have a bus option installed earlier, change the control to bus-based. This change is required for safety reasons to avoid an unintended change.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>None</td><td>Control via serial communication is disabled.</td></tr>
<tr><td>[1]</td><td>FC port</td><td></td></tr>
<tr><td>[2]</td><td>USB port</td><td>Control via USB on the control card.</td></tr>
<tr><td>[3]</td><td>Option A</td><td>Control via option A.</td></tr>
<tr><td>[4]</td><td>Option B</td><td>Control via option B.</td></tr>
<tr><td>[5]</td><td>Option C0</td><td>Control via option C.</td></tr>
<tr><td>[6]</td><td>Option C1</td><td>Control via option D.</td></tr>
<tr><td>[30]</td><td>External can</td><td>Internal</td></tr>
</table>
</div>

![](../_img/p0212-12.png){width=362px}

### 8-03 Control Word Timeout Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 1 - 18000 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
</table>
</div>

![](../_img/p0212-15.png){width=701px}

<span id="page-213"></span>

#### Data type: Uint32 Change during operation: True

Enter the maximum time expected to pass between the reception of 2 consecutive telegrams. If this time is exceeded, it indicates that the serial communication has stopped. The function selected in parameter 8-04 Control Word Timeout Function is then carried out. A valid control word triggers the timeout counter.

### 8-04 Control Word Timeout Function

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Off</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the timeout function. The timeout function activates when the control word and reference fails to be updated within the time period specified in parameter 8-03 Control Word Timeout Time.

To change the setup after a timeout, configure as follows:

**1.** Set parameter 0-10 Active Set-up to [9] Multi setup.

**2.** Select the relevant link in parameter 0-12 This Set-up Linked to.

|**Option**|**Name**|**Description**||
|---|---|---|---|
|[0]*|Off|Resumes control via fieldbus (fieldbus or standard), using the<br>most recent control word.||
|[1]|Freeze output|Freezes output frequency until communication resumes.||
|[2]|Stop|Stops with auto restart when communication resumes.||
|[3]|Jogging|Runs the motor at jog frequency until communication resumes.||
|[4]|Max. speed|Runs the motor at maximum frequency until communication<br>resumes.||
|[5]|Stop and trip|Stops the motor, then resets the drive to restart:<br>l<br>l<br>l|Via the fieldbus.<br>Via [ Reset ].<br>Via a digital input.|
|[7]|Select setup 1|Changes the setup after a control word timeout. If communication<br>resumes after a timeout, parameter 8-05 End-of-Timeout Function<br>either resumes the setup used before the timeout, or retains the<br>setup endorsed by the timeout function.||
|[8]|Select setup 2|See [7] Select set-up 1 .||
|[9]|Select setup 3|See [7] Select set-up 1 .||
|[10]|Select setup 4|See [7] Select set-up 1 .||
|[20]|N2 Override release|||
|[27]|Forced stop and trip|||
|[30]|Warning only|||

### 8-05 End-of-Timeout Function

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[1] Resume set-up</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
</table>
</div>

<span id="page-214"></span>

Select the action after receiving a valid control word following a timeout. This parameter is active only when parameter 8-04 Control Word Timeout Function is set to:

- [7] Setup 1

- [8] Setup 2

- [9] Setup 3

- [10] Setup 4

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Hold set-up</td><td>Retains the setup selected in parameter 8-04 Control Word Timeout Function and shows a warning until parameter 8-06 Reset Control Word Timeout toggles. Then the drive resumes its original setup.</td></tr>
<tr><td>[1]*</td><td>Resume setup</td><td>Resumes the setup that was active before the timeout.</td></tr>
</table>
</div>

### 8-06 Reset Control Word Timeout

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Do not reset</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter is active only when [0] Hold set-up has been selected in parameter 8-05 End-of-Timeout Function.

**Option Name Description** [0]* Do not reset Retains the setup specified in parameter 8-04 Control Word Timeout Function, following a control word timeout. [1] Do reset Restores the drive to the original setup following a control word timeout. The drive resets and then immediately reverts to the [0] Do not reset setting.

### 8-07 Diagnosis Trigger

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Disable</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

![](../_img/p0214-13.png){width=362px}

This parameter has no function for DeviceNet.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Disable</td><td></td></tr>
<tr><td>[1]</td><td>Trigger on alarms</td><td></td></tr>
<tr><td>[2]</td><td>Trigger alarm/warn.</td><td></td></tr>
</table>
</div>

![](../_img/p0214-16.png){width=362px}

### 8-08 Readout Filtering

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option, Array [1]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
</table>
</div>

![](../_img/p0214-19.png){width=701px}

<span id="page-215"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Use this function if the speed feedback value readouts on the fieldbus fluctuate. Select [1] Motor Data LP-Filter if the function is required. A power cycle is required for changes to take effect.

|**Option**|**Name**|**Description**||
|---|---|---|---|
|[0]|Motor data Std-Filt.|Normal fieldbus readouts.||
|[1]|Motor data LP-Filter|Filtered fieldbus readouts of the following parameters:<br>l<br>l<br>l<br>l<br>l<br>l<br>l<br>l|Parameter 16-10 Power [kW]<br>Parameter 16-11 Power [hp]<br>Parameter 16-12 Motor Voltage<br>Parameter 16-14 Motor current<br>Parameter 16-16 Torque [Nm]<br>Parameter 16-17 Speed [RPM]<br>Parameter 16-22 Torque [%]<br>Parameter 16-25 Torque [Nm] High|

### 8-09 Communication Charset

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

![](../_img/p0215-05.png){width=362px}

Select the communication character set to be supported.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>ISO 8859-1</td><td></td></tr>
<tr><td>[1]</td><td>ANSI X3.4</td><td></td></tr>
<tr><td>[2]</td><td>UTF-8</td><td></td></tr>
</table>
</div>

## 5.10.2 8-1* Ctrl. Word Settings

### 8-10 Control Word Profile

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] FC profile</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the interpretation of the control and status words corresponding to the installed fieldbus. Only the selections valid for the fieldbus installed in slot A are visible in the LCP display. For guidelines in selection of [0] FC profile and [1] PROFIdrive profile, refer to the productspecific design guide. For more guidelines in the selection of [1] PROFIdrive profile, refer to the installation guide for the installed fieldbus.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>FC profile</td><td></td></tr>
<tr><td>[1]</td><td>PROFIdrive profile</td><td></td></tr>
<tr><td>[5]</td><td>ODVA</td><td>Available only with VLT® DeviceNet MCA 104 and VLT® EtherNet/IP MCA 121.</td></tr>
</table>
</div>

![](../_img/p0215-13.png){width=702px}

<span id="page-216"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[7]</td><td>CANopen DSP 402</td><td></td></tr>
<tr><td>[22]</td><td>PROFIdrive v4_2 profile</td><td></td></tr>
<tr><td>[24]</td><td>VIK-NAMUR</td><td></td></tr>
</table>
</div>

![](../_img/p0216-02.png){width=362px}

### 8–13 Configurable Status Word STW

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[1] Profile default</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the interpretation of the control and status words corresponding to the installed fieldbus. Only the selections valid for the fieldbus installed in slot A are visible in the LCP display. For more guidelines in the selection of [1] PROFIdrive profile, refer to the installation guide for the installed fieldbus.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>No function</td><td>The input is always low.</td></tr>
<tr><td>[1]*</td><td>Profile default</td><td>Dependent on the profile set in parameter 8–10 Control Profile.</td></tr>
<tr><td>[2]</td><td>Alarm 68 Only</td><td>The input goes high whenever Alarm 68 Safe Stop Activated is active and goes low whenever Alarm 68 Safe Stop Activated is not activated.</td></tr>
<tr><td>[3]</td><td>Trip excl Alarm 68</td><td>Set if a trip occurs, unless alarm 68, Safe Torque Off is set to execute the trip.</td></tr>
<tr><td>[9]</td><td>Vir. master on ref.</td><td></td></tr>
<tr><td>[10]</td><td>T18DI status</td><td>The bit indicates the status of terminal 18. 0 indicates that the terminal is low. 1 indicates that the terminal is high.</td></tr>
<tr><td>[11]</td><td>T19DI status</td><td>The bit indicates the status of terminal 19. 0 indicates that the terminal is low. 1 indicates that the terminal is high.</td></tr>
<tr><td>[12]</td><td>T27DI status</td><td>The bit indicates the status of terminal 27. 0 indicates that the terminal is low. 1 indicates that the terminal is high.</td></tr>
<tr><td>[13]</td><td>T29DI status</td><td>The bit indicates the status of terminal 29. 0 indicates that the terminal is low. 1 indicates that the terminal is high.</td></tr>
<tr><td>[14]</td><td>T32DI status</td><td>The bit indicates the status of terminal 32. 0 indicates that the terminal is low. 1 indicates that the terminal is high.</td></tr>
<tr><td>[15]</td><td>T33DI status</td><td>The bit indicates the status of terminal 33. 0 indicates that the terminal is low. 1 indicates that the terminal is high.</td></tr>
<tr><td>[16]</td><td>T37DI status</td><td>The input goes high whenever T37 has 0 V and goes low whenever T37 has 24 V.</td></tr>
<tr><td>[17]</td><td>X30/2 DI status</td><td></td></tr>
<tr><td>[18]</td><td>X30/3 DI status</td><td></td></tr>
<tr><td>[19]</td><td>X30/4 DI status</td><td></td></tr>
<tr><td>[20]</td><td>CTW timeout toggle inverse</td><td></td></tr>
<tr><td>[21]</td><td>Thermal warning</td><td>The thermal warning turns on when the temperature exceeds the limit in the motor, drive, brake resistor, or thermistor.</td></tr>
</table>
</div>

<span id="page-217"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[30]</td><td>Brake fault (IGBT)</td><td>Output is logic 1 when the brake IGBT is short-circuited. Use<br>this function to protect the drive if there is a fault on the brake modules. Use the output/ relay to cut out the main voltage from the drive.</td></tr>
<tr><td>[40]</td><td>Out of ref range</td><td></td></tr>
<tr><td>[54]</td><td>Running</td><td></td></tr>
<tr><td>[59]</td><td>On reference</td><td></td></tr>
<tr><td>[60]</td><td>Comparator 0</td><td>See parameter group 13-1* Comparators. If comparator 0 is evaluated as true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[61]</td><td>Comparator 1</td><td>See parameter group 13-1* Comparators. If comparator 1 is evaluated as true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[62]</td><td>Comparator 2</td><td>See parameter group 13-1* Comparators. If comparator 2 is evaluated as true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[63]</td><td>Comparator 3</td><td>See parameter group 13-1* Comparators. If comparator 3 is evaluated as true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[64]</td><td>Comparator 4</td><td>See parameter group 13-1* Comparators. If comparator 4 is evaluated as true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[65]</td><td>Comparator 5</td><td>See parameter group 13-1* Comparators. If comparator 5 is evaluated as true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[66]</td><td>Comparator 6</td><td>See parameter group 13-1* Comparators. If comparator 6 is evaluated as true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[67]</td><td>Comparator 7</td><td>See parameter group 13-1* Comparators. If comparator 7 is evaluated as true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[68]</td><td>Comparator 8</td><td>See parameter group 13-1* Comparators. If comparator 8 is evaluated as true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[69]</td><td>Comparator 9</td><td>See parameter group 13-1* Comparators. If comparator 9 is evaluated as true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[70]</td><td>Logic rule 0</td><td>See parameter group 13-4* Logic Rules. If logic rule 0 is evaluated as true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[71]</td><td>Logic rule 1</td><td>See parameter group 13-4* Logic Rules. If logic rule 1 is evaluated as true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[72]</td><td>Logic rule 2</td><td>See parameter group 13-4* Logic Rules. If logic rule 2 is evaluated as true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[73]</td><td>Logic rule 3</td><td>See parameter group 13-4* Logic Rules. If logic rule 3 is evaluated as true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[74]</td><td>Logic rule 4</td><td>See parameter group 13-4* Logic Rules. If logic rule 4 is evaluated as true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[75]</td><td>Logic rule 5</td><td>See parameter group 13-4* Logic Rules. If logic rule 5 is evaluated as true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[76]</td><td>Logic rule 6</td><td>See parameter group 13-4* Logic Rules. If logic rule 6 is evaluated as true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[77]</td><td>Logic rule 7</td><td>See parameter group 13-4* Logic Rules. If logic rule 7 is evaluated as true, the output goes high. Otherwise, it is low.</td></tr>
</table>
</div>

<span id="page-218"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[78]</td><td>Logic rule 8</td><td>See parameter group 13-4* Logic Rules. If logic rule 8 is evaluated as true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[79]</td><td>Logic rule 9</td><td>See parameter group 13-4* Logic Rules. If logic rule 8 is evaluated as true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[80]</td><td>SL digital out A</td><td>See parameter 13-52 SL Controller Action. The output goes high whenever the smart logic action [38] Set digital out A high is executed. The output goes low whenever the smart logic action [32] Set digital out A low is executed.</td></tr>
<tr><td>[81]</td><td>SL digital out B</td><td>See parameter 13-52 SL Controller Action. The output goes high whenever the smart logic action [39] Set digital out B high is executed. The output goes low whenever the smart logic action [33] Set digital out B low is executed.</td></tr>
<tr><td>[82]</td><td>SL digital out C</td><td>See parameter 13-52 SL Controller Action. The output goes high whenever the smart logic action [40] Set digital out C high is executed. The output goes low whenever the smart logic action [34] Set digital out C low is executed.</td></tr>
<tr><td>[83]</td><td>SL digital out D</td><td>See parameter 13-52 SL Controller Action. The output goes high whenever the smart logic action [41] Set digital out D high is executed. The output goes low whenever the smart logic action [35] Set digital out D low is executed.</td></tr>
<tr><td>[84]</td><td>SL digital out E</td><td>See parameter 13-52 SL Controller Action. The output goes high whenever the smart logic action [42] Set digital out E high is executed. The output goes low whenever the smart logic action [36] Set digital out E low is executed.</td></tr>
<tr><td>[85]</td><td>SL digital out F</td><td>See parameter 13-52 SL Controller Action. The output goes high whenever the smart logic action [43] Set digital out F high is executed. The output goes low whenever the smart logic action [37] Set digital out F low is executed.</td></tr>
<tr><td>[86]</td><td>ATEX ETR cur. alarm</td><td></td></tr>
<tr><td>[87]</td><td>ATEX ETR freq. alarm</td><td></td></tr>
<tr><td>[88]</td><td>ATEX ETR cur. warning</td><td></td></tr>
<tr><td>[89]</td><td>ATEX ETR freq. warning</td><td></td></tr>
<tr><td>[121]</td><td>Cavitation</td><td></td></tr>
<tr><td>[122]</td><td>Cavitation S2</td><td></td></tr>
<tr><td>[123]</td><td>Cavitation thld at min/max</td><td></td></tr>
<tr><td>[181]</td><td>Prev. maintenance</td><td></td></tr>
<tr><td>[182]</td><td>Deragging</td><td></td></tr>
<tr><td>[183]</td><td>Port/pre lube</td><td></td></tr>
<tr><td>[190]</td><td>No-flow</td><td></td></tr>
<tr><td>[191]</td><td>Dry pump</td><td></td></tr>
<tr><td>[192]</td><td>End of curve</td><td></td></tr>
<tr><td>[193]</td><td>Sleep mode</td><td></td></tr>
</table>
</div>

<span id="page-219"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[194]</td><td>Broken belt</td><td></td></tr>
<tr><td>[196]</td><td>Emcy mode is active</td><td></td></tr>
<tr><td>[197]</td><td>Emcy mode was active</td><td></td></tr>
<tr><td>[198]</td><td>Emcy mode limits</td><td></td></tr>
<tr><td>[199]</td><td>Pipe filling</td><td></td></tr>
<tr><td>[200]</td><td>User defined alerts</td><td></td></tr>
<tr><td>[234]</td><td>Emcy M. OPR unexpected</td><td></td></tr>
<tr><td>[254]</td><td>Testing emcy mode</td><td></td></tr>
</table>
</div>

### 8-14 Configurable Control Word CTW

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[1] Profile default</td><td><strong>Parameter type:</strong></td><td>Option, Array [16]</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This is an array parameter with 16 elements, 1 element for each bit in range 0–15. Each of the bits can be configured to any of the following options.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>None</td><td>The drive ignores the information in this bit.</td></tr>
<tr><td>[1]*</td><td>Profile default</td><td>Dependent on the profile set in parameter 8–10 Control Profile.</td></tr>
<tr><td>[2]</td><td>CTW valid, active low</td><td>If set to 1, the drive ignores the remaining bits of the control word.</td></tr>
<tr><td>[7]</td><td>External interlock</td><td></td></tr>
<tr><td>[10]</td><td>Bit 10=0 &gt;CTW timeout</td><td></td></tr>
<tr><td>[15]</td><td>Relay 1</td><td></td></tr>
<tr><td>[16]</td><td>Relay 2</td><td></td></tr>
<tr><td>[20]</td><td>Control word toggle command</td><td>Changes the sign of the set target position. For example, if the set target is to 1000, the activation of this option changes the value to -1000.</td></tr>
<tr><td>[22]</td><td>Digital out 27</td><td></td></tr>
<tr><td>[23]</td><td>Digital out 29</td><td></td></tr>
<tr><td>[24]</td><td>Digital out X30/6</td><td></td></tr>
<tr><td>[25]</td><td>Digital out X39/7</td><td></td></tr>
<tr><td>[33]</td><td>Bit 10=0 &gt;CTW TO always</td><td></td></tr>
<tr><td>[66]</td><td>Sleep mode</td><td></td></tr>
<tr><td>[78]</td><td>Reset preventive maintenance word</td><td></td></tr>
<tr><td>[85]</td><td>Latched pump derag</td><td></td></tr>
<tr><td>[86]</td><td>Flow confirmation</td><td></td></tr>
<tr><td>[189]</td><td>Emergency mode</td><td></td></tr>
<tr><td>[190]</td><td>Emcy mode ref bit 0</td><td>Enables a choice between 1 of the 8 preset references.</td></tr>
</table>
</div>

<span id="page-220"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[191]</td><td>Emcy mode ref bit 1</td><td>Enables a choice between 1 of the 8 preset references.</td></tr>
<tr><td>[192]</td><td>Emcy mode ref bit 2</td><td>Enables a choice between 1 of the 8 preset references.</td></tr>
<tr><td>[193]</td><td>Emergency setup bit 0</td><td></td></tr>
<tr><td>[194]</td><td>Emergency setup bit 1</td><td></td></tr>
<tr><td>[195]</td><td>Test emcy mode</td><td>Emergency mode is activated in a special test mode where the drive stops on all alarms.</td></tr>
<tr><td>[235]</td><td>Setup bit 0</td><td></td></tr>
<tr><td>[236]</td><td>Setup bit 1</td><td></td></tr>
</table>
</div>

### 8-17 Configurable Alarm and Warning Word

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option, Array [16]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This is an array parameter with 16 elements, 1 element for each bit in range 0–15. Each of the bits can be configured to any of the following options.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Off</td><td></td></tr>
<tr><td>[1]</td><td>10 Volts low warning</td><td></td></tr>
<tr><td>[2]</td><td>Live zero warning</td><td></td></tr>
<tr><td>[3]</td><td>No motor warning</td><td></td></tr>
<tr><td>[4]</td><td>Mains phase loss warning</td><td></td></tr>
<tr><td>[5]</td><td>DC link voltage high warning</td><td></td></tr>
<tr><td>[6]</td><td>DC link voltage low warning</td><td></td></tr>
<tr><td>[7]</td><td>DC overvoltage warning</td><td></td></tr>
<tr><td>[8]</td><td>DC undervoltage warning</td><td></td></tr>
<tr><td>[9]</td><td>Inverter overloaded warning</td><td></td></tr>
<tr><td>[10]</td><td>Motor ETR overtemp warning</td><td></td></tr>
<tr><td>[11]</td><td>Motor thermistor overtemp warning</td><td></td></tr>
<tr><td>[12]</td><td>Torque limit warning</td><td></td></tr>
<tr><td>[13]</td><td>Over current warning</td><td></td></tr>
<tr><td>[14]</td><td>Earth fault warning</td><td></td></tr>
<tr><td>[17]</td><td>Controlword timeout warning</td><td></td></tr>
<tr><td>[19]</td><td>Discharge temp high warning</td><td></td></tr>
<tr><td>[23]</td><td>Internal fans warning</td><td></td></tr>
<tr><td>[24]</td><td>External fans warning</td><td></td></tr>
<tr><td>[25]</td><td>Brake resistor short circuit warning</td><td></td></tr>
<tr><td>[26]</td><td>Brake powerlimit warning</td><td></td></tr>
</table>
</div>

![](../_img/p0220-05.png){width=701px}

<span id="page-221"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[27]</td><td>Brake chopper short circuit warning</td><td></td></tr>
<tr><td>[28]</td><td>Brake check warning</td><td></td></tr>
<tr><td>[29]</td><td>Heatsink temperature warning</td><td></td></tr>
<tr><td>[30]</td><td>Motor phase U warning</td><td></td></tr>
<tr><td>[31]</td><td>Motor phase V warning</td><td></td></tr>
<tr><td>[32]</td><td>Motor phase W warning</td><td></td></tr>
<tr><td>[34]</td><td>Fieldbus communication warning</td><td></td></tr>
<tr><td>[36]</td><td>Mains failure warning</td><td></td></tr>
<tr><td>[40]</td><td>T27 overload warning</td><td></td></tr>
<tr><td>[41]</td><td>T29 overload warning</td><td></td></tr>
<tr><td>[45]</td><td>Earth fault 2 warning</td><td></td></tr>
<tr><td>[47]</td><td>24V supply low warning</td><td></td></tr>
<tr><td>[58]</td><td>AMA internal fault warning</td><td></td></tr>
<tr><td>[59]</td><td>Current limit warning</td><td></td></tr>
<tr><td>[60]</td><td>External interlock warning</td><td></td></tr>
<tr><td>[61]</td><td>Feedback error warning</td><td></td></tr>
<tr><td>[62]</td><td>Frequency max warning</td><td></td></tr>
<tr><td>[64]</td><td>Voltage limit warning</td><td></td></tr>
<tr><td>[65]</td><td>Controlboard overtemp warning</td><td></td></tr>
<tr><td>[66]</td><td>Heatsink temp low warning</td><td></td></tr>
<tr><td>[68]</td><td>Safe stop warning</td><td></td></tr>
<tr><td>[73]</td><td>Safe stop autorestart warning</td><td></td></tr>
<tr><td>[76]</td><td>Power unit setup warning</td><td></td></tr>
<tr><td>[77]</td><td>Reduced powermode warning</td><td></td></tr>
<tr><td>[163]</td><td>ATEX ETR cur limit warning</td><td></td></tr>
<tr><td>[165]</td><td>ATEX ETR freq limit warning</td><td></td></tr>
<tr><td>[10002]</td><td>Live zero error alarm</td><td></td></tr>
<tr><td>[10003]</td><td>No motor alarm</td><td></td></tr>
<tr><td>[10004]</td><td>Mains phase loss alarm</td><td></td></tr>
<tr><td>[10007]</td><td>DC overvoltage alarm</td><td></td></tr>
<tr><td>[10008]</td><td>DC undervoltage alarm</td><td></td></tr>
<tr><td>[10009]</td><td>Inverter overload alarm</td><td></td></tr>
<tr><td>[10010]</td><td>ETR overtemperature alarm</td><td></td></tr>
<tr><td>[10011]</td><td>Thermistor overtemp alarm</td><td></td></tr>
<tr><td>[10012]</td><td>Torque limit alarm</td><td></td></tr>
<tr><td>[10013]</td><td>Overcurrent alarm</td><td></td></tr>
<tr><td>[10014]</td><td>Earth fault alarm</td><td></td></tr>
</table>
</div>

![](../_img/p0221-02.png){width=702px}

<span id="page-222"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[10016]</td><td>Short circuit alarm</td><td></td></tr>
<tr><td>[10017]</td><td>CTW timeout alarm</td><td></td></tr>
<tr><td>[10026]</td><td>Brake powerlimit alarm</td><td></td></tr>
<tr><td>[10027]</td><td>Brakechopper shortcircuit alarm</td><td></td></tr>
<tr><td>[10028]</td><td>Brake check alarm</td><td></td></tr>
<tr><td>[10029]</td><td>Heatsink temp alarm</td><td></td></tr>
<tr><td>[10030]</td><td>Phase U missing alarm</td><td></td></tr>
<tr><td>[10031]</td><td>Phase V missing alarm</td><td></td></tr>
<tr><td>[10032]</td><td>Phase W missing alarm</td><td></td></tr>
<tr><td>[10033]</td><td>Inrush fault alarm</td><td></td></tr>
<tr><td>[10034]</td><td>Fieldbus com faul alarm</td><td></td></tr>
<tr><td>[10036]</td><td>Mains failure alarm</td><td></td></tr>
<tr><td>[10037]</td><td>Phase imbalance alarm</td><td></td></tr>
<tr><td>[10038]</td><td>Internal fault</td><td></td></tr>
<tr><td>[10039]</td><td>Heatsink sensor alarm</td><td></td></tr>
<tr><td>[10045]</td><td>Earth fault 2 alarm</td><td></td></tr>
<tr><td>[10046]</td><td>Powercard supply alarm</td><td></td></tr>
<tr><td>[10047]</td><td>24V supply low alarm</td><td></td></tr>
<tr><td>[10048]</td><td>1.8V supply low alarm</td><td></td></tr>
<tr><td>[10049]</td><td>Speed limit alarm</td><td></td></tr>
<tr><td>[10060]</td><td>Ext interlock alarm</td><td></td></tr>
<tr><td>[10061]</td><td>Feedback error alarm</td><td></td></tr>
<tr><td>[10063]</td><td>Mech brake low alarm</td><td></td></tr>
<tr><td>[10065]</td><td>Controlboard overtemp alarm</td><td></td></tr>
<tr><td>[10067]</td><td>Option config changed alarm</td><td></td></tr>
<tr><td>[10068]</td><td>Safe stop alarm</td><td></td></tr>
<tr><td>[10069]</td><td>Power card temp alarm</td><td></td></tr>
<tr><td>[10073]</td><td>Safestop auto restart alarm</td><td></td></tr>
<tr><td>[10074]</td><td>PTC thermistor alarm</td><td></td></tr>
<tr><td>[10079]</td><td>Illegal PS config alarm</td><td></td></tr>
<tr><td>[10081]</td><td>CSIV corrupt alarm</td><td></td></tr>
<tr><td>[10082]</td><td>CSIV param error alarm</td><td></td></tr>
<tr><td>[10090]</td><td>Feedback monitor alarm</td><td></td></tr>
<tr><td>[10091]</td><td>AI54 settings alarm</td><td></td></tr>
<tr><td>[10164]</td><td>ATEX ETR current lim alarm</td><td></td></tr>
<tr><td>[10166]</td><td>ATEX ETR freq limit alarm</td><td></td></tr>
</table>
</div>

![](../_img/p0222-02.png){width=701px}

<span id="page-223"></span>

### 8-18 Add Fieldbus ref. to Reference

|Default value:|[1] Yes|Parameter<br>type:|Option|
|---|---|---|---|
|Setup:|All setups|Conversion<br>index:|–|
|Data type:|Uint8|Change<br>during op-<br>eration:|Yes|

This parameter specifies whether to use the fieldbus reference in reference calculations.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>No</td><td>The fieldbus reference is ignored, and only the fieldbus control word is used for reference calculations.</td></tr>
<tr><td>[1]*</td><td>Yes</td><td>The fieldbus reference is used for reference calculations.</td></tr>
</table>
</div>

### 8-19 Product Code

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Array [2]</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select 0 to read out the actual fieldbus product code according to the mounted fieldbus option. Select 1 to read out the actual vendor ID.

## 5.10.3 8-2* Counters

### 8-20 Invalid Memory Write Counter

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 N/A</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 65535</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The error counter is incremented each time the Ethernet-based fieldbus options writes to an invalid memory.

## 5.10.4 8-3* FC Port Settings

### 8-30 Protocol

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the protocol to be used. Changing protocol is not effective until after powering off the drive.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>FC</td><td>Communication according to the FC Protocol as described in the product-specific design guide.</td></tr>
<tr><td>[1]</td><td>FC MC</td><td>Same as [0] FC but to be used when downloading SW to the drive or uploading a DLL file (covering information regarding parameters available in the drive and their inter-dependencies) to MCT 10 Setup software.</td></tr>
</table>
</div>

<span id="page-224"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[2]</td><td>Modbus RTU</td><td>Communication according to the Modbus RTU protocol as described in the product-specific design guide.</td></tr>
<tr><td>[3]</td><td>Metasys N2</td><td>Communication protocol. The N2 software protocol is general in nature to accommodate the unique properties each device may have.</td></tr>
<tr><td>[9]</td><td>FC option</td><td>To be used when a gateway is connected to the integrated RS-485 port.</td></tr>
<tr><td>[23]</td><td>Modbus multi master</td><td></td></tr>
<tr><td><strong>8-31 Address</strong></td><td></td><td></td></tr>
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong> Range, 1 - 255</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong> 0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong> True</td></tr>
</table>
</div>

Enter the address for the drive (standard) port. Valid range: Depends on the selected protocol.

### 8-32 FC Port Baud Rate

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>2400 Baud</td><td>Baud rate selection for the FC (standard) port.</td></tr>
<tr><td>[1]</td><td>4800 Baud</td><td></td></tr>
<tr><td>[2]</td><td>9600 Baud</td><td></td></tr>
<tr><td>[3]</td><td>19200 Baud</td><td></td></tr>
<tr><td>[4]</td><td>38400 Baud</td><td></td></tr>
<tr><td>[5]</td><td>57600 Baud</td><td></td></tr>
<tr><td>[6]</td><td>76800 Baud</td><td></td></tr>
<tr><td>[7]</td><td>115200 Baud</td><td></td></tr>
</table>
</div>

![](../_img/p0224-05.png){width=362px}

### 8-33 Parity/Stop Bits

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Even parity, 1 stop bit</td><td></td></tr>
<tr><td>[1]</td><td>Odd parity, 1 stop bit</td><td></td></tr>
<tr><td>[2]</td><td>No parity, 1 stop bit</td><td></td></tr>
<tr><td>[3]</td><td>No parity, 2 stop bits</td><td></td></tr>
</table>
</div>

<span id="page-225"></span>

### 8-34 Estimated Cycle Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 ms</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 1000000 ms</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

In noisy environments, the interface may be blocked due to overload or bad frames. This parameter specifies the time between 2 consecutive frames on the network. If the interface does not detect valid frames in that time, it flushes the receive buffer.

### 8-35 Minimum Response Delay

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>10 ms</td><td><strong>Parameter type:</strong></td><td>Range, 5 - 10000 ms</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Specify the minimum delay time between receiving a request and transmitting a response. This is used for overcoming modem turnaround delays.

### 8-36 Max Response Delay

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 11 - 10001 ms</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Specify the maximum allowed delay time between transmitting a request and receiving a response. If a response from the drive exceeds the time setting, it is discarded.

### 8-37 Max Inter-Char Delay

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0.00 - 35.00 ms</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>-5</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Specify the maximum allowed time interval between receipt of 2 bytes. This parameter activates timeout if transmission is interrupted. This parameter is active only when parameter 8-30 Protocol is set to [1] FC MC protocol.

### 8-39 Protocol/Profile Firmware Version

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout, Array [8]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>VisStr [10]</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

This parameter shows the firmware revision as follows:

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th></tr>
<tr><td>[0]</td><td>FC</td></tr>
<tr><td>[1]</td><td>Modbus</td></tr>
<tr><td>[2]</td><td>Metasys N2</td></tr>
<tr><td>[3]</td><td>FLN</td></tr>
<tr><td>[4]</td><td>BACnet</td></tr>
</table>
</div>

![](../_img/p0225-17.png){width=702px}

<span id="page-226"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th></tr>
<tr><td>[5]</td><td>Future native protocol</td></tr>
<tr><td>[6]</td><td>PROFIdrive profile</td></tr>
<tr><td>[7]</td><td>DS402 profile</td></tr>
</table>
</div>

## 5.10.5 8-4* Telegram Selection

### 8-40 Telegram Selection

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[1] Standard telegram 1</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enables use of freely configurable telegrams or standard telegrams for the FC port.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[1]*</td><td>Standard telegram 1</td><td></td></tr>
<tr><td>[20]</td><td>Standard telegram 20</td><td></td></tr>
<tr><td>[100]</td><td>None</td><td></td></tr>
<tr><td>[101]</td><td>PPO 1</td><td></td></tr>
<tr><td>[102]</td><td>PPO 2</td><td></td></tr>
<tr><td>[103]</td><td>PPO 3</td><td></td></tr>
<tr><td>[104]</td><td>PPO 4</td><td></td></tr>
<tr><td>[105]</td><td>PPO 5</td><td></td></tr>
<tr><td>[106]</td><td>PPO 6</td><td></td></tr>
<tr><td>[107]</td><td>PPO 7</td><td></td></tr>
<tr><td>[108]</td><td>PPO 8</td><td></td></tr>
<tr><td>[109]</td><td>PPO 9</td><td></td></tr>
<tr><td>[200]</td><td>Custom telegram 1</td><td></td></tr>
<tr><td>[202]</td><td>Custom telegram 3</td><td></td></tr>
</table>
</div>

![](../_img/p0226-07.png){width=362px}

### 8-42 PCD Write Configuration

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Array [64]</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the parameters to be assigned to the telegrams of the PCD. The number of available PCDs depends on the telegram type. The values in the PCDs are then written to the selected parameters as data values.

### 8-43 PCD Read Configuration

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Array [64]</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

![](../_img/p0226-13.png){width=701px}

<span id="page-227"></span>

Select the parameters to be assigned to the PCDs of the telegrams. The number of available PCDs depends on the telegram type. PCDs contain the actual data values of the selected parameters.

### 8-45 BTM Transaction Command

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value.</strong></td><td>[0] Off</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

**NOTE:** This parameter cannot be adjusted while the motor is running.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Off</td><td></td></tr>
<tr><td>[1]</td><td>Write to active setup</td><td></td></tr>
<tr><td>[2]</td><td>Commit transaction</td><td>Commit all parameters that have been sent during BTM mode.</td></tr>
<tr><td>[3]</td><td>Clear error</td><td>When parameter 8-46 BTM Transaction Status shows an error (3– 8), the parameter must be cleared by setting this value.</td></tr>
<tr><td>[4]</td><td>Write to setup 1</td><td></td></tr>
<tr><td>[5]</td><td>Write to setup 2</td><td></td></tr>
<tr><td>[6]</td><td>Write to setup 3</td><td></td></tr>
<tr><td>[7]</td><td>Write to setup 4</td><td></td></tr>
<tr><td>[8]</td><td>Cancel BTM transaction</td><td>Abort any BTM activity. Parameters are not committed.</td></tr>
</table>
</div>

### 8-46 BTM Transaction Status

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
<tr><td>[2]</td><td>Transaction committing</td><td></td></tr>
<tr><td>[3]</td><td>Transaction timeout</td><td></td></tr>
<tr><td>[4]</td><td>Err. non-existing par.</td><td></td></tr>
<tr><td>[5]</td><td>Err. par. out of range</td><td></td></tr>
<tr><td>[6]</td><td>Transaction failed</td><td></td></tr>
</table>
</div>

### 8-47 BTM Timeout

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>60 s</td><td><strong>Parameter type:</strong></td><td>Range, 1 - 360 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

![](../_img/p0227-09.png){width=701px}

<span id="page-228"></span>

Select the BTM timeout after a BTM transaction has been started. Timeout is between each acyclic write of parameters.

### 8-48 BTM Maximum Errors

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>21</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 21</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the maximum allowed number of bulk transfer mode errors before aborting. If it is set to maximum, there is no abort.

### 8-49 BTM Error Log

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Defaul value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Array [22]</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

List of parameters that failed during bulk transfer mode. The value after the decimal break is the fault code (255 stands for no error).

## 5.10.6 8-5* Digital/Bus

Parameters for configuring the control word merging.

**NOTE:** These parameters are only active when parameter 8-01 Control Site is set to [0] Digital and control word.

### 8-50 Coasting Select

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[3] Logic OR</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the trigger for the coasting function.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Digital input</td><td>A digital input triggers the coasting function.</td></tr>
<tr><td>[1]</td><td>Bus</td><td>A serial communication port or the fieldbus triggers the coasting function.</td></tr>
<tr><td>[2]</td><td>Logic AND</td><td>The fieldbus/serial communication port and a digital input trigger the coasting function.</td></tr>
<tr><td>[3]*</td><td>Logic OR</td><td>The fieldbus/serial communication port or a digital input triggers the coasting function.</td></tr>
</table>
</div>

### 8-51 Quick Stop Select

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the control of the quick stop function via the terminals and/or via the bus.

<span id="page-229"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Digital input</td><td></td></tr>
<tr><td>[1]</td><td>Bus</td><td></td></tr>
<tr><td>[2]</td><td>Logic AND</td><td></td></tr>
<tr><td>[3]</td><td>Logic OR</td><td></td></tr>
<tr><td>[4]</td><td>Disabled</td><td>The quick stop function is disabled.</td></tr>
</table>
</div>

### 8-52 DC Brake Select

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select control of the DC brake via the terminals (digital input) and/or via the fieldbus.

**NOTE:** When parameter 1-10 Motor Construction is set to [1] PM non-salient SPM, only selection [0] Digital input is available.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Digital input</td><td>Activate a start command via a digital input.</td></tr>
<tr><td>[1]</td><td>Bus</td><td>Activate a start command via a serial communication port or fieldbus option.</td></tr>
<tr><td>[2]</td><td>Logic AND</td><td>Activate a start command via the fieldbus/serial communication port and also via 1 of the digital inputs.</td></tr>
<tr><td>[3]</td><td>Logic OR</td><td>Activate a start command via the fieldbus/serial communication port or via 1 of the digital inputs.</td></tr>
<tr><td><strong>8-53 Start Select</strong></td><td></td><td></td></tr>
<tr><td><strong>Default value:</strong></td><td>[3] Logic OR</td><td><strong>Parameter type:</strong> Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong> –</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong> True</td></tr>
</table>
</div>

Select the trigger for the start function.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Digital input</td><td>A digital input triggers the start function.</td></tr>
<tr><td>[1]</td><td>Bus</td><td>A serial communication port or the fieldbus triggers the start function.</td></tr>
<tr><td>[2]</td><td>Logic AND</td><td>The fieldbus/serial communication port and a digital input trigger the start function.</td></tr>
<tr><td>[3]*</td><td>Logic OR</td><td>The fieldbus/serial communication port or a digital input triggers the start function.</td></tr>
</table>
</div>

<span id="page-230"></span>

### 8-54 Reversing Select

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the trigger for the reversing function.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Digital input</td><td>A digital input triggers the reversing function.</td></tr>
<tr><td>[1]</td><td>Bus</td><td>A serial communication port or the fieldbus triggers the reversing function.</td></tr>
<tr><td>[2]</td><td>Logic AND</td><td>The fieldbus/serial communication port and a digital input trigger the reversing function.</td></tr>
<tr><td>[3]</td><td>Logic OR</td><td>The fieldbus/serial communication port or a digital input triggers the reversing function.</td></tr>
</table>
</div>

### 8-55 Set-up Select

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[3] Logic OR</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the trigger for the setup selection.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Digital input</td><td>A digital input triggers the setup selection.</td></tr>
<tr><td>[1]</td><td>Bus</td><td>A serial communication port or the fieldbus triggers the setup selection.</td></tr>
<tr><td>[2]</td><td>Logic AND</td><td>The fieldbus/serial communication port and a digital input trigger the setup selection.</td></tr>
<tr><td>[3]*</td><td>Logic OR</td><td>The fieldbus/serial communication port or a digital input triggers the setup selection.</td></tr>
</table>
</div>

### 8-56 Preset Reference Select

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[3] Logic OR</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the trigger for the preset reference selection.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Digital input</td><td>A digital input triggers the preset reference selection.</td></tr>
<tr><td>[1]</td><td>Bus</td><td>A serial communication port or the fieldbus triggers the preset reference selection.</td></tr>
</table>
</div>

<span id="page-231"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[2]</td><td>Logic AND</td><td>The fieldbus/serial communication port and a digital input trigger the preset reference selection.</td></tr>
<tr><td>[3]*</td><td>Logic OR</td><td>The fieldbus/serial communication port or a digital input triggers the preset reference selection.</td></tr>
</table>
</div>

## 5.10.7 8-7* BACnet

### 8-70 BACnet Device Instance

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>1</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 4194302</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

**NOTE:** This parameter is active only when parameter 8-30 Protocol is set to [5] BACnet or [9] FC Option.

Enter a unique ID number for the BACnet device.

### 8-72 MS/TP Max Masters

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>127</td><td><strong>Parameter type:</strong></td><td>Range, 1 - 127</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

**NOTE:** This parameter is active only when parameter 8-30 Protocol is set to [5] BACnet or [9] FC Option.

Define the address of the master which holds the highest address in this network. Decreasing this value optimizes polling for the token.

### 8-73 MS/TP Max Info Frames

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>1</td><td><strong>Parameter type:</strong></td><td>Range, 1 - 65534</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

**NOTE:** This parameter is active only when parameter 8-30 Protocol is set to [5] BACnet or [9] FC Option.

Define how many info/data frames the device is allowed to send while holding the token.

### 8-74 I-AM Service

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Send at power-up</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

**NOTE:** This parameter is active only when parameter 8-30 Protocol is set to [5] BACnet or [9] FC Option.

<span id="page-232"></span>

Choose whether the device should send the "I-Am" service message only at power-up or continuously with an interval of approximately 1 minute.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>*[0]</td><td>Send at power-up</td><td></td></tr>
<tr><td>[1]</td><td>Continuously</td><td></td></tr>
</table>
</div>

![](../_img/p0232-03.png){width=362px}

### 8-75 Initialization Password

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 1 - 20</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>VisStr [20]</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

**NOTE:** This parameter is active only when parameter 8-30 Protocol is set to [5] BACnet or [9] FC Option.

Enter the password needed for execution of Drive Re-initialization from BACnet.

## 5.10.8 8-8* FC Port Diagnostics

These parameters are used for monitoring the bus communication via the FC port.

### 8-80 Bus Message Count

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter shows the number of valid telegrams detected on the bus.

### 8-81 Bus Error Count

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout, Array [6]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter shows the number of telegrams with faults (for example, CRC fault) detected on the bus.

### Parameter 8-82 Slave Messages Rcvd

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter shows the number of valid telegrams addressed to the follower sent by the drive.

### 8-83 Slave Error Count

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

![](../_img/p0232-21.png){width=701px}

<span id="page-233"></span>

This parameter shows the number of error telegrams which are not executed by the drive.

## 5.10.9 8-9* Bus Jog

### 8-90 Bus Jog 1 Speed

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>100 RPM</td><td><strong>Parameter type:</strong></td><td>Range, 0 - Par. 4-13 RPM</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>67</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the jog speed. This is a fixed jog speed activated via the serial port or fieldbus option.

### 8-91 Bus Jog 2 Speed

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - par. 4-13 RPM</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>67</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the jog speed. Activate this fixed jog speed via the serial port or fieldbus option.

### 8-94 Bus Feedback 1

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Range, -200 - 200</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>N2</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter allows setting of a bus feedback value via the serial communication port or options. The feedback value forms part of the feedback handling. Bus feedback may be selected as feedback source.

### 8-95 Bus Feedback 2

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Range, -200 - 200</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>N2</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter allows setting of a bus feedback value via the serial communication port or options. The feedback value forms part of the feedback handling. Bus feedback may be selected as feedback source.

### 8-96 Bus Feedback 3

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Range, -200 - 200</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>N2</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter allows setting of a bus feedback value via the serial communication port or options. The feedback value forms part of the feedback handling. Bus feedback may be selected as feedback source.

### 8-97 Response Error Codes

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout, Array [10]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<span id="page-234"></span>

This parameter is a 40-bytes buffer that contains the error words.
