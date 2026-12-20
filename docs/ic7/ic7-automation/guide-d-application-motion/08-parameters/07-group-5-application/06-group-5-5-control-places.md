# 8.7.6 Group 5.5 Control Places

## 8.7.6.1 Control Places Overview

The parameters of parameter group 5.5 Control Places are used to configure the source from where the drive receives its commands and references.

Drive commands and references can come from different sources, selected in 5 different control places:

- **PC control** - MyDrive® Insight.

- **Local control** - The control panel.

- **Fieldbus control** - Commands are sent in the control word, reference sources are configured in parameter group 5.5.4 Fieldbus Control.

- **I/O control** - Commands and reference sources are configured in parameter group 5.5.5 I/O Control. Commands are sent only through digital inputs.

- **Combined control** - Commands and reference sources are configured in parameter group 5.5.6 Combined Control. Commands are sent through digital inputs and/or the fieldbus control word. Combined control allows the logical combination of 2 command sources.

The active control place is selected with parameter 5.5.2.1 Control Place Selection. An alternative control place, selected with parameter 5.5.2.9 Alternative Control Place Selection, can be activated by digital input or a fieldbus control word bit. The following illustration shows how control places function in the iC7 drive:

<span id="page-202"></span>

![](../../_img/p0202-01.png){width=682px}

(The gray background of a parameter denotes a read-only parameter.)

**Figure 117: Control Places**

It is always possible to take control in the control panel (with the _REM/LOC_ button) and MyDrive® Insight (by clicking _PC control_ ) regardless of the control place selection, and they both have same priority: the one activated last has the control. When local or PC control is released, control switches to the control place selected in parameter 5.5.2.1 Control Place Selection.

Reference sources are selected for each operation mode separately. Operation mode can be selected with parameter 5.4.2.16 Operation Mode. When multiple references are selected, they are summarized into 1 reference. See the description of the respective operation mode for further details.

## 8.7.6.2 Group 5.5.1 Control Places Status

### P 5.5.1.1 Active Control Place

Shows the control place that is currently controlling the drive.

|**Default Value:**|NA|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|113|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read Only|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|PC control|The drive is controlled by a software tool.|
|1|Local Control|The drive is controlled by a connected control panel.|
|2|Fieldbus control|The drive is controlled via a fieldbus.|
|3|I/O control|The drive is controlled via I/O.|
|4|Combined control|The drive is controlled via a combination of I/O and fieldbus.|

### P 5.5.1.2 Control Panel Active Output

Select an output terminal for indicating that the drive is controlled by a connected control panel.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>5178|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

<span id="page-203"></span>

### P 5.5.1.3 Fieldbus Control Active Output

Select an output terminal for indicating that the drive is in fieldbus control.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>5197|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.5.1.4 I/O Control Active Output

Select an output terminal for indicating that the drive is in I/O control.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>5177|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.5.1.5 Combined Control Active Output

Select an output terminal for indicating that the drive is in combined control.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|4727|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

## 8.7.6.3 Group 5.5.2 Control Place Settings

### P 5.5.2.1 Control Place Selection

Select the control place. The control places allows multiple definitions of basic commands and reference selections.

|**Default Value:**|4 (Combined control)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|114|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

<span id="page-204"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|1|Local Control|The drive is controlled by a connected control panel.|
|2|Fieldbus control|The drive is controlled via a fieldbus.|
|3|I/O control|The drive is controlled via I/O.|
|4|Combined control|The drive is controlled via a combination of I/O and fieldbus.|

### P 5.5.2.7 Control Place Independent Reset

Enable faults to be reset from all sources - Fieldbus, I/O and Control Panel.

|**Default Value:**|1 (Enabled)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|109|**Unit:**|–|
|**Data Type:**|BOOL|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Disabled|Disables the function.|
|1|Enabled|Enables the function.|

### P 5.5.2.9 Alternative Control Place Selection

Select the alternative control place. The alternative control place can be triggered via a digital input terminal.

|**Default Value:**|4 (Combined control)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|115|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|1|Local Control|The drive is controlled by a connected control panel.|
|2|Fieldbus control|The drive is controlled via a fieldbus.|
|3|I/O control|The drive is controlled via I/O.|
|4|Combined control|The drive is controlled via a combination of I/O and fieldbus.|

### P 5.5.2.10 Alternative Control Place Input

Select the digital input terminal for activating the alternative control place.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>111|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

<span id="page-205"></span>

## 8.7.6.4 Group 5.5.3 Control Panel

### P 5.5.3.1 Allow Control Panel Force Stop

Select whether the control panel stop button always stops the drive, regardless of the selected control place. Pressing the stop button also puts the control panel in control of the drive.

|**Default Value:**|1 (Enabled)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|106|**Unit:**|–|
|**Data Type:**|BOOL|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Disabled|Disables the function.|
|1|Enabled|Enables the function.|

### P 5.5.3.2 Control Panel Mode

Select restrictions to local control by the control panel.

|**Default Value:**|0 (Allow Control Panel)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|107|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Allow Control Panel|Local control from the control panel is enabled.|
|1|Deny Control Panel Start|Start from the control panel is disabled.|
|2|Deny Control Panel|Local control from the control panel is disabled.|

### P 5.5.3.3 Continue Operation in Control Panel

When enabled, drive will maintain its running state, when changing to local control.

|**Default Value:**|1 (Enabled)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|108|**Unit:**|–|
|**Data Type:**|BOOL|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Disabled|Disables the function.|
|1|Enabled|Enables the function.|

### P 5.5.3.4 Control Panel Stop Button Action

Select the action of the stop button in the control panel. Selecting 'Stop, Hold to Coast' will stop and coast if the stop button is pressed for 2 s.

|**Default Value:**<br>2 (Stop, Hold to Coast)|**Parameter Type:**|Selection|
|---|---|---|

<span id="page-206"></span>

|**Parameter Number:**|110|**Unit:**<br>–|
|---|---|---|
|**Data Type:**|UINT|**Access Type:**<br>Read/Write|
|he following are the s<br>**Selection Number**|elections for the parameter.<br>**Selection Name**|**Selection Description**|
|0|Stop|Push stop button to stop the motor.|
|1|Coast Stop|Push stop button to coast the motor.|
|2|Stop, Hold to Coast|Push stop button to stop. If pressed for 2 s, motor coasts.|

The following are the selections for the parameter.

### P 5.5.3.10 Control Panel Speed Reference Source

Select the speed reference sources for when the drive is in local control. Select multiple sources to summarize them into 1 reference value.

|**Default Value:**|2 (Fieldbus reference)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|1912|**Unit:**|–|
|**Data Type:**|WORD|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Bit Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|1|Control Panel reference|Use the reference from the control panel.|
|2|Fieldbus reference|Use reference from the fieldbus.|
|3|Reference 1 input|Use the reference from I/O reference 1.|
|4|Reference 2 input|Use the reference from I/O reference 2.|
|5|Preset reference|Use reference from the preset reference.|
|9|Logic Reference|Use reference from Logic.|

Each bit represents a reference source, and the value represented by the selected bits is used when reading or writing the parameter by fieldbus. An example with Fieldbus Reference (bit 2), Preset Reference (bit 5) and Logic Reference (bit 9) selected: Bin 0000 0010 0010 0100 = Hex 224.

### P 5.5.3.11 Control Panel Torque Reference Source

Select the torque reference sources for when the drive is in local control. Select multiple sources to summarize them into 1 reference value.

|**Default Value:**|2 (Fieldbus reference)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|1925|**Unit:**|–|
|**Data Type:**|WORD|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Bit Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|1|Control Panel reference|Use the reference from the control panel.|
|2|Fieldbus reference|Use reference from the fieldbus.|
|3|Reference 1 input|Use the reference from I/O reference 1.|

![](../../_img/p0206-14.png){width=701px}

<span id="page-207"></span>

|**Bit Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|4|Reference 2 input|Use the reference from I/O reference 2.|
|5|Preset reference|Use reference from the preset reference.|
|9|Logic Reference|Use reference from Logic.|

Each bit represents a reference source, and the value represented by the selected bits is used when reading or writing the parameter by fieldbus. An example with Fieldbus Reference (bit 2), Preset Reference (bit 5) and Logic Reference (bit 9) selected: Bin 0000 0010 0010 0100 = Hex 224.

### P 5.5.3.13 Local Position Reference Source

Select the position reference sources for when the drive operates in local control. Select multiple sources to summarize them into 1 reference value.

|**Default Value:**|2 (Fieldbus reference)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|1948|**Unit:**|–|
|**Data Type:**|WORD|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Bit Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|1|Control Panel reference|Use the reference from the control panel.|
|2|Fieldbus reference|Use reference from the fieldbus.|
|3|Reference 1 input|Use the reference from I/O reference 1.|
|4|Reference 2 input|Use the reference from I/O reference 2.|
|5|Preset reference|Use reference from the preset reference.|
|9|Logic Reference|Use reference from Logic.|

Each bit represents a reference source, and the value represented by the selected bits is used when reading or writing the parameter by fieldbus. An example with Fieldbus Reference (bit 2), Preset Reference (bit 5) and Logic Reference (bit 9) selected: Bin 0000 0010 0010 0100 = Hex 224.

## 8.7.6.5 Group 5.5.4 Fieldbus control

### P 5.5.4.1 Fieldbus Speed Reference Source

Select the speed reference sources for when the drive operates in fieldbus control. Select multiple sources to summarize them into 1 reference value.

|**Default Value:**|548|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|1914|**Unit:**|–|
|**Data Type:**|WORD|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Bit Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|2|Fieldbus reference|Use reference from the fieldbus.|
|3|Reference 1 input|Use the reference from I/O reference 1.|
|4|Reference 2 input|Use the reference from I/O reference 2.|

![](../../_img/p0207-15.png){width=720px}

<span id="page-208"></span>

|**Bit Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|5|Preset reference|Use reference from the preset reference.|
|9|Logic Reference|Use reference from Logic.|

Each bit represents a reference source, and the value represented by the selected bits is used when reading or writing the parameter by fieldbus. An example with Fieldbus Reference (bit 2), Preset Reference (bit 5) and Logic Reference (bit 9) selected: Bin 0000 0010 0010 0100 = Hex 224.

### P 5.5.4.2 Fieldbus Torque Reference Source

Select the torque reference sources for when the drive operates in fieldbus control. Select multiple sources to summarize them into 1 reference value.

|**Default Value:**|548|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|1928|**Unit:**|–|
|**Data Type:**|WORD|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Bit Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|2|Fieldbus reference|Use reference from the fieldbus.|
|3|Reference 1 input|Use the reference from I/O reference 1.|
|4|Reference 2 input|Use the reference from I/O reference 2.|
|5|Preset reference|Use reference from the preset reference.|
|9|Logic Reference|Use reference from Logic.|

Each bit represents a reference source, and the value represented by the selected bits is used when reading or writing the parameter by fieldbus. An example with Fieldbus Reference (bit 2), Preset Reference (bit 5) and Logic Reference (bit 9) selected: Bin 0000 0010 0010 0100 = Hex 224.

### P 5.5.4.4 Fieldbus Position Reference Source

Select the position reference sources for when the drive operates in fieldbus control. Select multiple sources to summarize them into 1 reference value.

|**Default Value:**|548|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|1944|**Unit:**|–|
|**Data Type:**|WORD|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Bit Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|2|Fieldbus reference|Use reference from the fieldbus.|
|3|Reference 1 input|Use the reference from I/O reference 1.|
|4|Reference 2 input|Use the reference from I/O reference 2.|
|5|Preset reference|Use reference from the preset reference.|
|9|Logic Reference|Use reference from Logic.|

<span id="page-209"></span>

Each bit represents a reference source, and the value represented by the selected bits is used when reading or writing the parameter by fieldbus. An example with Fieldbus Reference (bit 2), Preset Reference (bit 5) and Logic Reference (bit 9) selected: Bin 0000 0010 0010 0100 = Hex 224.

## 8.7.6.6 Group 5.5.5 I/O Control

### P 5.5.5.1 Start Input

Select the digital input for the start command.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>200|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.5.5.2 Start Backward Input

Select the digital input for the start command in the backward direction.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>210|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.5.5.3 Stop Inverse Input

Select the digital input for the inverted stop command. Command is inverted to ensure stop in case of broken wire.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|201|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.5.5.4 Coast Inverse Input

Select the digital input for the inverted coast command. Command is inverted to ensure coast in case of broken wire.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>202|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

### P 5.5.5.5 Reversing Input

<span id="page-210"></span>

Select the digital input for inverting the reference signal. The reverse command does not provide a start signal.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>204|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.5.5.6 Reset Input

Select the digital input for resetting faults.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>203|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.5.5.7 Start Signal Mode

Select the mode of the start signal. State High Start, will generate a start command as long as terminal is activated. Rising Edge Start, will generate a start command as long as terminal is activated, but if overruled by a deactivating command, like stop or coast, it requires a new rising flank to restart. High Pulse Start, will generate a start command on rising flank, that remains active until a deactivating command like stop or coast is given.

|**Default Value:**|0 (State High Start)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|211|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|State High Start|Start command remains as long as input is true.|
|1|Rising Edge Start|Start command is set when input becomes true and remains<br>latched until a stop command is given.|
|2|High Pulse Start|Start command is set when input becomes true and remains|
|||latched until stop command is given.|

### P 5.5.5.10 I/O Speed Reference Source

Select the speed reference sources for when the drive operates in I/O control. Select multiple sources to summarize them into 1 reference value.

|**Default Value:**|552|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|1913|**Unit:**|–|
|**Data Type:**|WORD|**Access Type:**|Read/Write|

<span id="page-211"></span>

|**Bit Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|2|Fieldbus reference|Use reference from the fieldbus.|
|3|Reference 1 input|Use the reference from I/O reference 1.|
|4|Reference 2 input|Use the reference from I/O reference 2.|
|5|Preset reference|Use reference from the preset reference.|
|9|Logic Reference|Use reference from Logic.|

Each bit represents a reference source, and the value represented by the selected bits is used when reading or writing the parameter by fieldbus. An example with Fieldbus Reference (bit 2), Preset Reference (bit 5) and Logic Reference (bit 9) selected: Bin 0000 0010 0010 0100 = Hex 224.

### P 5.5.5.11 I/O Torque Reference Source

Select the torque reference sources for when the drive operates in I/O control. Select multiple sources to summarize them into 1 reference value.

|**Default Value:**|552|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|1927|**Unit:**|–|
|**Data Type:**|WORD|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Bit Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|2|Fieldbus reference|Use reference from the fieldbus.|
|3|Reference 1 input|Use the reference from I/O reference 1.|
|4|Reference 2 input|Use the reference from I/O reference 2.|
|5|Preset reference|Use reference from the preset reference.|
|9|Logic Reference|Use reference from Logic.|

Each bit represents a reference source, and the value represented by the selected bits is used when reading or writing the parameter by fieldbus. An example with Fieldbus Reference (bit 2), Preset Reference (bit 5) and Logic Reference (bit 9) selected: Bin 0000 0010 0010 0100 = Hex 224.

### P 5.5.5.13 I/O Position Reference Source

Select the position reference sources for when the drive operates in I/O control. Define multiple entries for combining several sources into 1 reference value.

|**Default Value:**|544|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|1947|**Unit:**|–|
|**Data Type:**|WORD|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Bit Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|2|Fieldbus reference|Use reference from the fieldbus.|
|3|Reference 1 input|Use the reference from I/O reference 1.|
|4|Reference 2 input|Use the reference from I/O reference 2.|

![](../../_img/p0211-14.png){width=720px}

<span id="page-212"></span>

|**Bit Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|5|Preset reference|Use reference from the preset reference.|
|9|Logic Reference|Use reference from Logic.|

Each bit represents a reference source, and the value represented by the selected bits is used when reading or writing the parameter by fieldbus. An example with Fieldbus Reference (bit 2), Preset Reference (bit 5) and Logic Reference (bit 9) selected: Bin 0000 0010 0010 0100 = Hex 224.

## 8.7.6.7 Group 5.5.6 Combined control

### P 5.5.6.1 Combined Start Input A

Select the inputs for starting in the forward direction when operating in combined control.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|4722|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.5.6.2 Combined Start Input B

Select the inputs for starting in the forward direction when operating in combined control.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>4742|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.5.6.3 Combined Start Logic

Select the combination logic for the start command of combined control.

|**Default Value:**|3 (OR)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|1933|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|2|AND|Logically AND source 1 and 2.|
|3|OR|Logically OR source 1 and 2.|

### P 5.5.6.4 Combined Start Backward Input A

Select the inputs for starting in the backward direction when operating in combined control.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|

<span id="page-213"></span>

|**Parameter Number:**|4725|**Unit:**|–|
|---|---|---|---|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.5.6.5 Combined Start Backward Input B

Select the inputs for starting in the backward direction when operating in combined control.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|4745|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.5.6.6 Combined Start Backward Logic

Select the combination logic for the start-backward command of combined control.

|**Default Value:**|3 (OR)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|1934|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|2|AND|Logically AND source 1 and 2.|
|3|OR|Logically OR source 1 and 2.|

### P 5.5.6.7 Combined Stop Inverse Input

Select the inputs for stopping when operating in combined control. False means the drive is stopped. Command is inverted to ensure stop in case of broken wire.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>4723|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.5.6.9 Combined Coast Inverse Input A

Select the inputs for coasting when operating in combined control. False means the drive is coasted. Command is inverted to ensure coast in case of broken wire.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>4724|**Unit:**|–|

![](../../_img/p0213-19.png){width=720px}

<span id="page-214"></span>

|**Data Type:**<br>UINT|**Access Type:**|Read/Write|
|---|---|---|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see

#### <u>8.2.5 I/O Addressing.</u>

### P 5.5.6.10 Combined Coast Inverse Input B

Select the inputs for coasting when operating in combined control. False means the drive is coasted. Command is inverted to ensure coast in case of broken wire.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>4744|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.5.6.11 Combined Reversing Input

Select the inputs for inverting the reference signal when operating in combined control. The reverse command does not provide a start signal.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>4730|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.5.6.13 Combined Reset Input A

Select the inputs for resetting faults when operating in combined control.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>4731|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.5.6.14 Combined Reset Input B

Select the inputs for resetting faults when operating in combined control.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>4751|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

<span id="page-215"></span>

### P 5.5.6.15 Combined Start Mode

Select the mode of the start signal. State High Start, will generate a start command as long as terminal is activated. Rising Edge Start, will generate a start command as long as terminal is activated, but if overruled by a deactivating command, like stop or coast, it requires a new rising flank to restart. High Pulse Start, will generate a start command on rising flank, that remains active until a deactivating command like stop or coast is given.

|**Default Value:**|0 (State High Start)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|4726|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|State High Start|Start command remains as long as input is true.|
|1|Rising Edge Start|Start command is set when input becomes true and remains<br>latched until a stop command is given.|
|2|High Pulse Start|Start command is set when input becomes true and remains|
|||latched until stop command is given.|

### P 5.5.6.16 Fieldbus CTW Feature Bits

Enables non-control-place-dependent control word bits to be active in combined control place. In combined control place, commands like Start, Reset and Coast are always used from fieldbus control word. Feature specific bits, like Q-Stop, Jog and Preset selection, can optionally be disabled with this setting.

|**Default Value:**|1 (Enabled)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|4627|**Unit:**|–|
|**Data Type:**|BOOL|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Disabled|Disables the function.|
|1|Enabled|Enables the function.|

### P 5.5.6.20 Cmb. Speed Reference Source

Select the speed reference sources for when the drive operates in combined control. Select multiple sources to summarize them into 1 reference value.

|**Default Value:**|556|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|1915|**Unit:**|–|
|**Data Type:**|WORD|**Access Type:**|Read/Write|

<span id="page-216"></span>

|**Bit Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|2|Fieldbus reference|Use reference from the fieldbus.|
|3|Reference 1 input|Use the reference from I/O reference 1.|
|4|Reference 2 input|Use the reference from I/O reference 2.|
|5|Preset reference|Use reference from the preset reference.|
|9|Logic Reference|Use reference from Logic.|

Each bit represents a reference source, and the value represented by the selected bits is used when reading or writing the parameter by fieldbus. An example with Fieldbus Reference (bit 2), Preset Reference (bit 5) and Logic Reference (bit 9) selected: Bin 0000 0010 0010 0100 = Hex 224.

### P 5.5.6.21 Cmb. Torque Reference Source

Select the torque reference sources for when the drive operates in combined control. Select multiple sources to summarize them into 1 reference value.

|**Default Value:**|556|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|1929|**Unit:**|–|
|**Data Type:**|WORD|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Bit Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|2|Fieldbus reference|Use reference from the fieldbus.|
|3|Reference 1 input|Use the reference from I/O reference 1.|
|4|Reference 2 input|Use the reference from I/O reference 2.|
|5|Preset reference|Use reference from the preset reference.|
|9|Logic Reference|Use reference from Logic.|

Each bit represents a reference source, and the value represented by the selected bits is used when reading or writing the parameter by fieldbus. An example with Fieldbus Reference (bit 2), Preset Reference (bit 5) and Logic Reference (bit 9) selected: Bin 0000 0010 0010 0100 = Hex 224.

### P 5.5.6.23 Cmb. Position Reference Source

Select the position reference sources for when the drive operates in combined control. Select multiple sources to summarize them into 1 reference value.

|**Default Value:**|548|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|1976|**Unit:**|–|
|**Data Type:**|WORD|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Bit Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|2|Fieldbus reference|Use reference from the fieldbus.|
|3|Reference 1 input|Use the reference from I/O reference 1.|
|4|Reference 2 input|Use the reference from I/O reference 2.|

![](../../_img/p0216-14.png){width=701px}

<span id="page-217"></span>

|**Bit Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|5|Preset reference|Use reference from the preset reference.|
|9|Logic Reference|Use reference from Logic.|

Each bit represents a reference source, and the value represented by the selected bits is used when reading or writing the parameter by fieldbus. An example with Fieldbus Reference (bit 2), Preset Reference (bit 5) and Logic Reference (bit 9) selected: Bin 0000 0010 0010 0100 = Hex 224.
