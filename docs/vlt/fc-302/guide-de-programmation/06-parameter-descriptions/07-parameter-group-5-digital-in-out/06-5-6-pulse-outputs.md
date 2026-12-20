# 6.7.6 5-6* Pulse Outputs

NOTE: These parameters cannot be adjusted while the motor is running.

<span id="page-260"></span>

NOTE: The following parameters are only available in FC 302.

This parameter group contains parameters for configuring pulse outputs with their functions and scaling. Terminals 27 and 29 area allocated to pulse output via parameter 5-01 Terminal 27 Mode and parameter 5-02 Terminal 29 Mode, respectively.

![](../../_img/p0260-03.png){width=682px}

**Figure 70: Configuration of Pulse Outputs**

**Table 37: Options for Readout Output Variables**

|**Option**|**Name**|**Description**|
|---|---|---|
|||Parameters for configuring the scaling and output functions of<br>pulse outputs. The pulse outputs are designated to terminals 27 or<br>29. Select terminal 27 output in parameter5-01 Terminal 27 Mode<br>and terminal 29 output in parameter5-02 Terminal 29 Mode.|
|[0]|No operation||
|[45]|Bus control|Control digital output via bus. The state of the output is set in<br>parameter5-90 Digital & Relay Bus Control. The output state is<br>retained if a bus timeout occurs.|
|[48]|Bus control timeout||
|[51]|MCO-controlled||
|[97]|Reference after ramp|NOTE:This option is only available in FC 302 with IMC software<br>version 48.1X or newer.<br>Actual speed reference after the ramp. Use this output as master<br>signal for speed synchronization of follower drives. The reference<br>is set in parameter_16-48 Speed Ref. After Ramp [RPM]_.|
|[99]|Virtual master speed|NOTE:This option is only available in FC 302 with IMC software<br>version 48.1X or newer.|
|||Virtual master signal for controlling the speed or position the fol-<br>lowers.|
|[100]|Output frequency||
|[101]|Reference||
|[102]|Feedback||
|[103]|Motor current||

<span id="page-261"></span>

**Table 37: Options for Readout Output Variables -** (continued)

|**Option**|**Name**|**Description**|
|---|---|---|
|[104]|Torque relative to limit||
|[105]|Torque relative to rated||
|[106]|Power||
|[107]|Speed||
|[108]|Torque||
|[109]|Max. out freq||
|[119]|Torque % lim||

## 5-60 Terminal 27 Pulse Output Variable

|**Default value:**|–|**Parameter type:**<br>Option|
|---|---|---|
|**Setup:**|All setups|**Conversion index:**<br>–|
|**Data type:**|Uint8|**Change during operation:**<br>True|
|**Option**|**Name**|**Description**|
|[0]|No operation|Select the display output for terminal 27.|
|[45]|Bus ctrl.||
|[48]|Bus ctrl., timeout||
|[51]|MCO controlled||
|[97]|Reference after ramp|NOTE:This option is only available with software version 48.1X or<br>newer.|
|||Actual speed reference after the ramp. Use this output as master<br>signal for speed synchronization of follower drives. The reference<br>is set in parameter16-48 Speed Ref. After Ramp [RPM].|
|[99]|Virtual master speed|NOTE:This option is only available with software version 48.1X or<br>newer.|
|||Virtual master signal for controlling the speed or position of the<br>followers.|
|[100]|Output frequency||
|[101]|Reference||
|[102]|Feedback||
|[103]|Motor current||
|[104]|Torque rel to limit||
|[105]|Torque related to rated||
|[106]|Power||
|[107]|Speed||
|[108]|Torque||

![](../../_img/p0261-05.png){width=720px}

<span id="page-262"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[109]|Max out freq||
|[119]|Torque % lim||

## 5-62 Pulse Output Max Freq #27

|**Default value:**|Size related|**Parameter type:**|Range, 0 - 32000 Hz (0 - 110000|
|---|---|---|---|
||||Hz in IMC software)|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

Set the maximum frequency for terminal 27 corresponding to the output variable selected in parameter 5-60 Terminal 27 Pulse Output Variable.

5-63 Terminal 29 Pulse Output Variable

|**Default value:**|–|**Parameter type:**<br>Option|
|---|---|---|
|**Setup:**|All setups|**Conversion index:**<br>–|
|**Data type:**|Uint8|**Change during operation:**<br>True|
|**Option**|**Name**|**Description**|
|[0]|No operation|Select the display output for terminal 29.|
|[45]|Bus ctrl.|Control digital output via bus. The state of the output is set in<br>parameter5-90 Digital & Relay Bus Control. The output state is<br>retained if a bus timeout occurs.|
|[48]|Bus ctrl., timeout||
|[51]|MCO controlled||
|[97]|Reference after ramp||
|||NOTE:This option is only available with software version 48.1X or<br>newer.|
|||Actual speed reference after the ramp. Use this output as master<br>signal for speed synchronization of follower drives. The reference<br>is set in parameter16-48 Speed Ref. After Ramp [RPM].|
|[99]|Virtual master speed||
|||NOTE:This option is only available with software version 48.1X or<br>newer.|
|||Virtual master signal for controlling the speed or position of the<br>followers.|
|[100]|Output frequency||
|[101]|Reference||
|[102]|Feedback||
|[103]|Motor current||
|[104]|Torque rel to limit||
|[105]|Torque related to rated||

![](../../_img/p0262-07.png){width=701px}

<span id="page-263"></span>

|**Option**|**Name**|**Description**||
|---|---|---|---|
|[106]|Power|||
|[107]|Speed|||
|[108]|Torque|||
|[109]|Max out freq|||
|[119]|Torque % lim|||
|-65 Pulse Outpu<br>**Default value**|t Max Freq #29<br>Size related|**Parameter type:**|Range, 0 - 32000 Hz (0 - 110000<br>Hz in IMC software)|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

5-65 Pulse Output Max Freq #29

Set the maximum frequency for terminal 29 corresponding to the output variable selected in parameter 5-63 Terminal 29 Pulse Output Variable.

## 5-66 Terminal X30/6 Pulse Output Variable

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the variable for readout on terminal X30/6. This parameter is active when VLT® General Purpose I/O MCB 101 is installed in the drive. The options and functions are the same as in parameter group 5-6* Pulse Outputs.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|No operation|Select the display output for terminal X30/6.|
|[45]|Bus ctrl.|Control digital output via bus. The state of the output is set in<br>parameter5-90 Digital & Relay Bus Control. The output state is<br>retained if a bus timeout occurs.|
|[48]|Bus ctrl., timeout||
|[51]|MCO controlled||
|[97]|Reference after ramp|NOTE:This option is only available in FC 302 with IMC software<br>version 48.1X or newer.|
|||Actual speed reference after the ramp. Use this output as master<br>signal for speed synchronization of follower drives. The reference<br>is set in parameter16-48 Speed Ref. After Ramp [RPM].|
|[99]|Virtual master speed|NOTE:This option is only available in FC 302 with IMC software<br>version 48.1X or newer.|
|||Virtual master signal for controlling the speed or position of the<br>followers.|
|[100]|Output frequency||
|[101]|Reference||

<span id="page-264"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[102]|Feedback||
|[103]|Motor current||
|[104]|Torque rel to limit||
|[105]|Torque related to rated||
|[106]|Power||
|[107]|Speed||
|[108]|Torque||
|[109]|Max out freq||
|[119]|Torque % lim||

5-68 Pulse Output Max Freq #30/6

|**Default value:**|Size related|**Parameter type:**|Range, 0 - 32000 Hz (0 - 110000|
|---|---|---|---|
||||Hz in IMC software)|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

NOTE: This parameter cannot be changed while the motor is running.

Set the maximum frequency on terminal X30/6 referring to the output variable selected in parameter 5-66 Terminal X30/6 Pulse Output Variable. This parameter is active when VLT® General Purpose I/O MCB 101 is installed in the drive.
