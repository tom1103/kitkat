# 8.7.16 Group 5.16 Master

## 8.7.16.1 Group 5.16.1 Master Status

### P 5.16.1.1 Master Position

Shows the actual position of the master in position units.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (-2147483648 — 2147483647)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>350</td><td><strong>Unit:</strong></td><td>CustomPositionUnit</td></tr>
<tr><td><strong>Data Type:</strong></td><td>DINT</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

### P 5.16.1.2 Master Speed

Shows the actual speed of the master after the gear box.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>352</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

### P 5.16.1.3 Virtual Master Status

Shows the status of the Virtual Master profile.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1175</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Idle</td><td></td></tr>
<tr><td>1</td><td>Active</td><td></td></tr>
<tr><td>2</td><td>Done</td><td>FeatureStatusDoneText.</td></tr>
<tr><td>3</td><td>Error</td><td>FeatureStatusErrorText.</td></tr>
<tr><td>4</td><td>Aborted</td><td>FeatureStatusAbortedText.</td></tr>
<tr><td>6</td><td>At Reference</td><td>FeatureStatusAtReferenceText.</td></tr>
</table>
</div>

<span id="page-291"></span>

## 8.7.16.2 Group 5.16.2 Configuration

### P 5.16.2.1 Master Source Selection

Select a source that provides the master signal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Disabled)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>351</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>USINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Disabled</td><td></td></tr>
<tr><td>2</td><td>Feedback Device 1</td><td>Source is device 1 of Encoder/Resolver Option OC7M0.</td></tr>
<tr><td>3</td><td>Feedback Device 2</td><td>Source is device 2 of Encoder/Resolver Option OC7M0.</td></tr>
<tr><td>4</td><td>Virtual Master</td><td>Source is the virtual master.</td></tr>
<tr><td>5</td><td>Basic I/O Feedback</td><td>The source is basic I/O feedback.</td></tr>
</table>
</div>

### P 5.16.2.2 Master Home Input

Select a digital input for activating homing of the master. The actual master position is set to the value of the master home position.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>354</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.16.2.3 Master Home Position

Set the master home position.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (-2147483648 — 2147483647)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>355</td><td><strong>Unit:</strong></td><td>CustomPositionUnit</td></tr>
<tr><td><strong>Data Type:</strong></td><td>DINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.16.2.4 Virtual Output Source Selection

Select the source for the virtual output of Encoder/Resolver Option OC7M0.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Disabled)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4109</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

<span id="page-292"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Disabled</td><td>Disables the function.</td></tr>
<tr><td>1</td><td>Actual Position</td><td>Uses the actual position as the source for the virtual output of Encoder/Resolver Option OC7M0.</td></tr>
<tr><td>2</td><td>Position Demanded</td><td>Uses the demanded position as source for the virtual output of Encoder/Resolver Option OC7M0.</td></tr>
<tr><td>3</td><td>Virtual Master</td><td>Uses the virtual master as the source for the virtual output of Encoder/Resolver Option OC7M0.</td></tr>
</table>
</div>

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.16.2.5 Virtual Master Start Input

Select a digital input for starting the configured virtual master.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1172</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.16.2.6 Virtual Master Speed Reference Source

Select the speed reference source for the virtual master.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>5 (Preset reference)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1173</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>2</td><td>Fieldbus reference</td><td>Use reference from the fieldbus.</td></tr>
<tr><td>3</td><td>Reference 1 input</td><td>Use the reference from I/O reference 1.</td></tr>
<tr><td>4</td><td>Reference 2 input</td><td>Use the reference from I/O reference 2.</td></tr>
<tr><td>5</td><td>Preset reference</td><td>Use reference from the preset reference.</td></tr>
</table>
</div>

### P 5.16.2.7 Virtual Master Ramp Selection

Select the set of ramp type and ramp times for the virtual master.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Ramp 1)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1174</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

<span id="page-293"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>4</td><td>Bit Selection</td><td>Use digital inputs to select ramp.</td></tr>
<tr><td>0</td><td>Ramp 1</td><td>Use ramp 1.</td></tr>
<tr><td>1</td><td>Ramp 2</td><td>Use ramp 2.</td></tr>
<tr><td>2</td><td>Ramp 3</td><td>Use ramp 3.</td></tr>
<tr><td>3</td><td>Ramp 4</td><td>Use ramp 4.</td></tr>
<tr><td>5</td><td>Variable Ramp.</td><td></td></tr>
</table>
</div>

### P 5.16.2.8 Virtual Master Ramp Reference

Set the ramp reference for the virtual master.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0.00</td><td><strong>Parameter Type:</strong></td><td>Range (0.00 — 0.00)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1176</td><td><strong>Unit:</strong></td><td>RpmWithoutPolePair</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.16.2.9 Virtual Master Reversing Input

Select an input for inverting the reference of the virtual master. The reverse command does not provide a start signal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1177</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>
