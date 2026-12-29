# Group 5.5 Control Places

## Control Places Overview

The parameters of parameter group 5.5 Control Places are used to configure the source from where the drive receives its commands and references.

Drive commands and references can come from different sources, selected in 5 different control places:

- **PC control** - MyDrive® Insight.

- **Local control** - The control panel.

- **Fieldbus control** - Commands are sent in the control word, reference sources are configured in parameter group 5.5.4 Fieldbus Control.

- **I/O control** - Commands and reference sources are configured in parameter group 5.5.5 I/O Control. Commands are sent only through digital inputs.

- **Combined control** - Commands and reference sources are configured in parameter group 5.5.6 Combined Control. Commands are sent through digital inputs and/or the fieldbus control word. Combined control allows the logical combination of 2 command sources.

The active control place is selected with parameter 5.5.2.1 Control Place Selection. An alternative control place, selected with parameter 5.5.2.9 Alternative Control Place Selection, can be activated by digital input or a fieldbus control word bit. The following illustration shows how control places function in the iC7 drive:

![](../../_img/p0153-11.png){width=682px}

(The gray background of a parameter denotes a read-only parameter.)

**Figure 79: Control Places**

It is always possible to take control in the control panel (with the _REM/LOC_ button) and MyDrive® Insight (by clicking _PC control_ ) regardless of the control place selection, and they both have same priority: the one activated last has the control. When local or PC control is released, control switches to the control place selected in parameter 5.5.2.1 Control Place Selection.

Reference sources are selected for each operation mode separately. Operation mode can be selected with parameter 5.4.2.16 Operation Mode. When multiple references are selected, they are summarized into 1 reference. See the description of the respective operation mode for further details.

## Group 5.5.1 Control Places Status

### P 5.5.1.1 Active Control Place

Shows the control place that is currently controlling the drive.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>113</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

![](../../_img/p0153-20.png){width=720px}

<span id="page-154"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>PC control</td><td>The drive is controlled by a software tool.</td></tr>
<tr><td>1</td><td>Local Control</td><td>The drive is controlled by a connected control panel.</td></tr>
<tr><td>2</td><td>Fieldbus Control</td><td>The drive is controlled via a fieldbus.</td></tr>
<tr><td>3</td><td>I/O control</td><td>The drive is controlled via I/O.</td></tr>
<tr><td>4</td><td>Combined Control</td><td>The drive is controlled via a combination of I/O and fieldbus.</td></tr>
</table>
</div>

### P 5.5.1.2 Control Panel Active Output

Select an output terminal for indicating that the drive is controlled by a connected control panel.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5178</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.5.1.3 Fieldbus Control Active Output

Select an output terminal for indicating that the drive is in fieldbus control.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5197</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.5.1.4 I/O Control Active Output

Select an output terminal for indicating that the drive is in I/O control.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5177</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.5.1.5 Combined Control Active Output

Select an output terminal for indicating that the drive is in combined control.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4727</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## Group 5.5.2 Control Place Settings

### P 5.5.2.1 Control Place Selection

Select the control place. The control places allow multiple definitions of basic commands and reference selections.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>4 (Combined Control)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>114</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

<span id="page-155"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>1</td><td>Local Control</td><td>The drive is controlled by a connected control panel.</td></tr>
<tr><td>2</td><td>Fieldbus Control</td><td>The drive is controlled via a fieldbus.</td></tr>
<tr><td>3</td><td>I/O control</td><td>The drive is controlled via I/O.</td></tr>
<tr><td>4</td><td>Combined Control</td><td>The drive is controlled via a combination of I/O and fieldbus.</td></tr>
</table>
</div>

### P 5.5.2.7 Control Place Independent Reset

Enable faults to be reset from all sources: fieldbus, I/O, and control panel.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1 (Enabled)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>109</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>BOOL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Disabled</td><td>Disables the function.</td></tr>
<tr><td>1</td><td>Enabled</td><td>Enables the function.</td></tr>
</table>
</div>

### P 5.5.2.9 Alternative Control Place Selection

Select the alternative control place. The alternative control place can be triggered via a digital input terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>4 (Combined Control)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>115</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>1</td><td>Local Control</td><td>The drive is controlled by a connected control panel.</td></tr>
<tr><td>2</td><td>Fieldbus Control</td><td>The drive is controlled via a fieldbus.</td></tr>
<tr><td>3</td><td>I/O control</td><td>The drive is controlled via I/O.</td></tr>
<tr><td>4</td><td>Combined Control</td><td>The drive is controlled via a combination of I/O and fieldbus.</td></tr>
</table>
</div>

### P 5.5.2.10 Alternative Control Place Input

Select the digital input terminal for activating the alternative control place.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>111</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## Group 5.5.3 Control Panel

P 5.5.3.1 Allow Control Panel Force Stop

<span id="page-156"></span>

Select whether the control panel stop button always stops the drive, regardless of the selected control place. Pressing the stop button also puts the control panel in control of the drive.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1 (Enabled)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>106</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>BOOL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Disabled</td><td>Disables the function.</td></tr>
<tr><td>1</td><td>Enabled</td><td>Enables the function.</td></tr>
</table>
</div>

### P 5.5.3.2 Control Panel Mode

Select restrictions to local control by the control panel.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Allow Control Panel)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>107</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Allow Control Panel</td><td>Local control from the control panel is enabled.</td></tr>
<tr><td>1</td><td>Deny Control Panel Start</td><td>Start from the control panel is disabled.</td></tr>
<tr><td>2</td><td>Deny Control Panel</td><td>Local control from the control panel is disabled.</td></tr>
</table>
</div>

### P 5.5.3.3 Continue Operation in Control Panel

When enabled, the drive maintains its running state when changing to local control.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1 (Enabled)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>108</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>BOOL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Disabled</td><td>Disables the function.</td></tr>
<tr><td>1</td><td>Enabled</td><td>Enables the function.</td></tr>
</table>
</div>

### P 5.5.3.4 Control Panel Stop Button Action

Select the action of the stop button in the control panel. Selecting 'Stop, Hold to Coast' stops and coasts if the stop button is pressed for 2 s.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>2 (Stop, Hold to Coast)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>110</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

![](../../_img/p0156-18.png){width=701px}

<span id="page-157"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Stop</td><td>Push stop button to stop the motor.</td></tr>
<tr><td>1</td><td>Coast Stop</td><td>Push stop button to coast the motor.</td></tr>
<tr><td>2</td><td>Stop, Hold to Coast</td><td>Push stop button to stop. If pressed for 2 s, motor coasts.</td></tr>
</table>
</div>

### P 5.5.3.5 Operation Mode in Local Control

Select operation mode while in local control. Normally local control is in speed controller operation mode. With this parameter is possible to continue process controller operation while in local control.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>False</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5422</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>BOOL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Switch to Speed Control</td><td>When switching into local mode, the drive operates in speed control.</td></tr>
<tr><td>1</td><td>Keep Operation Mode</td><td>In local mode, the drive continues to run in the selected operation mode (speed or process control).</td></tr>
</table>
</div>

### P 5.5.3.10 Control Panel Speed Reference Source

Select the speed reference sources for when the drive is in local control. Select multiple sources to summarize them into 1 reference value.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>2 (Fieldbus Reference)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1912</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>WORD</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>1</td><td>Control Panel Reference</td><td>Use the reference from the control panel.</td></tr>
<tr><td>2</td><td>Fieldbus Reference</td><td>Use reference from the fieldbus.</td></tr>
<tr><td>3</td><td>Reference 1 Input</td><td>Use the reference from I/O reference 1.</td></tr>
<tr><td>4</td><td>Reference 2 Input</td><td>Use the reference from I/O reference 2.</td></tr>
<tr><td>5</td><td>Preset Reference</td><td>Use reference from the preset reference.</td></tr>
<tr><td>9</td><td>Logic Reference</td><td>Use reference from Logic.</td></tr>
</table>
</div>

### P 5.5.3.12 Control Panel Process Reference Source

Select the process control reference sources for when the drive is in local control. Select multiple sources to summarize them into 1 reference value.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>2 (Fieldbus Reference)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
</table>
</div>

<span id="page-158"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Parameter Number:</strong></td><td>6051</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>WORD</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>1</td><td>Control Panel Reference</td><td>Use the reference from the control panel.</td></tr>
<tr><td>2</td><td>Fieldbus Reference</td><td>Use reference from the fieldbus.</td></tr>
<tr><td>3</td><td>Reference 1 Input</td><td>Use the reference from I/O reference 1.</td></tr>
<tr><td>4</td><td>Reference 2 Input</td><td>Use the reference from I/O reference 2.</td></tr>
<tr><td>5</td><td>Preset Reference</td><td>Use reference from the preset reference.</td></tr>
<tr><td>6</td><td>Wet Bulb Temperature Setpoint</td><td>Use the reference from the Wet Bulb Temperature and approach calculation.</td></tr>
<tr><td>9</td><td>Logic Reference</td><td>Use reference from Logic.</td></tr>
</table>
</div>

## Group 5.5.4 Fieldbus Control

### P 5.5.4.1 Fieldbus Stop Inverse Input

Select the inputs for stopping when operating in fieldbus control. False means the drive is stopped.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1942</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.5.4.2 Fieldbus Reversing Input

Select inputs for inverting the reference signal when operating in fieldbus control.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1943</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.5.4.10 Fieldbus Speed Reference Source

Select the speed reference sources for when the drive operates in fieldbus control. Select multiple sources to summarize them into 1 reference value.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>548</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1914</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>WORD</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>2</td><td>Fieldbus Reference</td><td>Use reference from the fieldbus.</td></tr>
<tr><td>3</td><td>Reference 1 Input</td><td>Use the reference from I/O reference 1.</td></tr>
<tr><td>4</td><td>Reference 2 Input</td><td>Use the reference from I/O reference 2.</td></tr>
</table>
</div>

![](../../_img/p0158-16.png){width=701px}

<span id="page-159"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>5</td><td>Preset Reference</td><td>Use reference from the preset reference.</td></tr>
<tr><td>9</td><td>Logic Reference</td><td>Use reference from Logic.</td></tr>
</table>
</div>

### P 5.5.4.12 Fieldbus Process Reference Source

Select the process control reference sources for when the drive operates in fieldbus control. Select multiple sources to summarize them into 1 reference value.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>548</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6052</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>WORD</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>2</td><td>Fieldbus Reference</td><td>Use reference from the fieldbus.</td></tr>
<tr><td>3</td><td>Reference 1 Input</td><td>Use the reference from I/O reference 1.</td></tr>
<tr><td>4</td><td>Reference 2 Input</td><td>Use the reference from I/O reference 2.</td></tr>
<tr><td>5</td><td>Preset Reference</td><td>Use reference from the preset reference.</td></tr>
<tr><td>6</td><td>Wet Bulb Temperature Setpoint</td><td>Use the reference from the Wet Bulb Temperature and approach calculation.</td></tr>
<tr><td>9</td><td>Logic Reference</td><td>Use reference from Logic.</td></tr>
</table>
</div>

## Group 5.5.5 I/O Control

### P 5.5.5.1 Start Input

Select the digital input for the start command.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>200</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.5.5.2 Start Backward Input

Select the digital input for the start command in the backward direction.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>210</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.5.5.3 Stop Inverse Input

Select the digital input for the inverted stop command. The command is inverted to ensure a stop in case of a broken wire.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>210</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

![](../../_img/p0159-17.png){width=720px}

<span id="page-160"></span>

### P 5.5.5.4 Coast Inverse Input

Select the digital input for the inverted coast command. The command is inverted to ensure coasting in case of a broken wire.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>202</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.5.5.5 Reversing Input

Select the digital input for inverting the reference signal. The reverse command does not provide a start signal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>204</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.5.5.6 Reset Input

Select the digital input for resetting faults.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>203</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.5.5.7 Start Signal Mode

Select the mode of the start signal. State High Start generates a start command as long as the terminal is activated. Rising Edge Start generates a start command as long as the terminal is activated, but if overruled by a deactivating command, like stop or coast, it requires a new rising flank to restart. High Pulse Start generates a start command on the rising flank that remains active until a deactivating command like stop or coast is given.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (State High Start)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>211</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>State High Start</td><td>Start command remains as long as input is true.</td></tr>
<tr><td>1</td><td>Rising Edge Start</td><td>Start command is set when input becomes true and remains latched until a stop command is given.</td></tr>
<tr><td>2</td><td>High Pulse Start</td><td>Start command is set when input becomes true and remains latched until stop command is given.</td></tr>
</table>
</div>

### P 5.5.5.10 I/O Speed Reference Source

Select the speed reference sources for when the drive operates in I/O control. Select multiple sources to summarize them into 1 reference value.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>552</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1913</td><td><strong>Unit:</strong></td><td>–</td></tr>
</table>
</div>

![](../../_img/p0160-18.png){width=701px}

<span id="page-161"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data Type:</strong></td><td>WORD</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>2</td><td>Fieldbus Reference</td><td>Use reference from the fieldbus.</td></tr>
<tr><td>3</td><td>Reference 1 Input</td><td>Use the reference from I/O reference 1.</td></tr>
<tr><td>4</td><td>Reference 2 Input</td><td>Use the reference from I/O reference 2.</td></tr>
<tr><td>5</td><td>Preset Reference</td><td>Use reference from the preset reference.</td></tr>
<tr><td>9</td><td>Logic Reference</td><td>Use reference from Logic.</td></tr>
</table>
</div>

### P 5.5.5.12 I/O Process Reference Source

Select the process control reference sources for when the drive operates in I/O control. Select multiple sources to summarize them into 1 reference value.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>552</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6055</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>WORD</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>2</td><td>Fieldbus Reference</td><td>Use reference from the fieldbus.</td></tr>
<tr><td>3</td><td>Reference 1 Input</td><td>Use the reference from I/O reference 1.</td></tr>
<tr><td>4</td><td>Reference 2 Input</td><td>Use the reference from I/O reference 2.</td></tr>
<tr><td>5</td><td>Preset Reference</td><td>Use reference from the preset reference.</td></tr>
<tr><td>6</td><td>Wet Bulb Temperature Setpoint</td><td>Use the reference from the Wet Bulb Temperature and approach calculation.</td></tr>
<tr><td>9</td><td>Logic Reference</td><td>Use reference from Logic.</td></tr>
</table>
</div>

## Group 5.5.6 Combined Control

### P 5.5.6.1 Combined Start Input A

Select the inputs for starting in the forward direction when operating in combined control.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4722</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.5.6.2 Combined Start Input B

Select the inputs for starting in the forward direction when operating in combined control.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4742</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

![](../../_img/p0161-15.png){width=720px}

<span id="page-162"></span>

### P 5.5.6.3 Combined Start Logic

Select the combination logic for the start command of combined control.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>3 (OR)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1933</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>2</td><td>AND</td><td>Logically AND source 1 and 2.</td></tr>
<tr><td>3</td><td>OR</td><td>Logically OR source 1 and 2.</td></tr>
</table>
</div>

### P 5.5.6.4 Combined Start Backward Input A

Select the inputs for starting in the backward direction when operating in combined control.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4725</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.5.6.5 Combined Start Backward Input B

Select the inputs for starting in the backward direction when operating in combined control.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4745</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.5.6.6 Combined Start Backward Logic

Select the combination logic for the start-backward command of combined control.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>3 (OR)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1934</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>2</td><td>AND</td><td>Logically AND source 1 and 2.</td></tr>
<tr><td>3</td><td>OR</td><td>Logically OR source 1 and 2.</td></tr>
</table>
</div>

### P 5.5.6.7 Combined Stop Inverse Input A

Select the inputs for stopping when operating in combined control. False means the drive is stopped. The command is inverted to ensure a stop in case of a broken wire.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4723</td><td><strong>Unit:</strong></td><td>–</td></tr>
</table>
</div>

![](../../_img/p0162-20.png){width=701px}

<span id="page-163"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.5.6.8 Combined Stop Inverse Input B

Select the inputs for stopping when operating in combined control. False means the drive is stopped. Command is inverted to ensure stop in case of broken wire.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4743</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.5.6.9 Combined Coast Inverse Input A

Select the inputs for coasting when operating in combined control. False means the drive is coasted. The command is inverted to ensure coasting in case of a broken wire.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4724</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.5.6.10 Combined Coast Inverse Input B

Select the inputs for coasting when operating in combined control. False means the drive is coasted. The command is inverted to ensure coasting in case of a broken wire.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4744</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.5.6.11 Combined Reversing Input A

Select inputs for inverting the reference signal when operating in combined control. The reverse command does not provide a start signal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4730</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.5.6.12 Combined Reversing Input B

Select inputs for inverting the reference signal when operating in combined control. The reverse command does not provide a start signal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4750</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.5.6.13 Combined Reset Input A

Select the inputs for resetting faults when operating in combined control.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
</table>
</div>

<span id="page-164"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Parameter Number:</strong></td><td>4731</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.5.6.14 Combined Reset Input B

Select the inputs for resetting faults when operating in combined control.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4751</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.5.6.15 Combined Start Mode

Select the mode of the start signal. State High Start generates a start command as long as the terminal is activated. Rising Edge Start generates a start command as long as the terminal is activated, but if overruled by a deactivating command, like stop or coast, it requires a new rising flank to restart. High Pulse Start generates a start command on the rising flank that remains active until a deactivating command like stop or coast is given.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (State High Start)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4726</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>State High Start</td><td>Start command remains as long as input is true.</td></tr>
<tr><td>1</td><td>Rising Edge Start</td><td>Start command is set when input becomes true and remains latched until a stop command is given.</td></tr>
<tr><td>2</td><td>High Pulse Start</td><td>Start command is set when input becomes true and remains latched until stop command is given.</td></tr>
</table>
</div>

### P 5.5.6.16 Fieldbus CTW Feature Bits

Enable non-control-place-dependent control word bits to be active in the combined control place. In the combined control place commands like Start, Reset, and Coast are always used from the fieldbus control word. Feature specific bits, like Q-Stop, Jog, and Preset selection, can optionally be disabled with this setting.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1 (Enabled)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4627</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>BOOL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Disabled</td><td>Disables the function.</td></tr>
<tr><td>1</td><td>Enabled</td><td>Enables the function.</td></tr>
</table>
</div>

### P 5.5.6.20 Cmb. Speed Reference Source

<span id="page-165"></span>

Select the speed reference sources for when the drive operates in combined control. Select multiple sources to summarize them into 1 reference value.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>556</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1915</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>WORD</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>2</td><td>Fieldbus Reference</td><td>Use reference from the fieldbus.</td></tr>
<tr><td>3</td><td>Reference 1 Input</td><td>Use the reference from I/O reference 1.</td></tr>
<tr><td>4</td><td>Reference 2 Input</td><td>Use the reference from I/O reference 2.</td></tr>
<tr><td>5</td><td>Preset Reference</td><td>Use reference from the preset reference.</td></tr>
<tr><td>9</td><td>Logic Reference</td><td>Use reference from Logic.</td></tr>
</table>
</div>

### P 5.5.6.22 Cmb. Process Reference Source

Select the process control reference sources for when the drive operates in combined control. Select multiple sources to summarize them into 1 reference value.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>556</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6054</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>WORD</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>2</td><td>Fieldbus Reference</td><td>Use reference from the fieldbus.</td></tr>
<tr><td>3</td><td>Reference 1 Input</td><td>Use the reference from I/O reference 1.</td></tr>
<tr><td>4</td><td>Reference 2 Input</td><td>Use the reference from I/O reference 2.</td></tr>
<tr><td>5</td><td>Preset Reference</td><td>Use reference from the preset reference.</td></tr>
<tr><td>6</td><td>Wet Bulb Temperature Setpoint</td><td>Use the reference from the Wet Bulb Temperature and approach calculation.</td></tr>
<tr><td>9</td><td>Logic Reference</td><td>Use reference from Logic.</td></tr>
</table>
</div>
