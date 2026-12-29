# 8.7.14 Group 5.14 Positioning Mode

## 8.7.14.1 Group 5.14.1 Positioning Mode Status

### P 5.14.1.1 Positioning Status

Shows the status of positioning.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>730</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Idle</td><td></td></tr>
<tr><td>1</td><td>Active</td><td></td></tr>
</table>
</div>

![](../../_img/p0278-17.png){width=701px}

<span id="page-279"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>2</td><td>Done</td><td>FeatureStatusDoneText.</td></tr>
<tr><td>3</td><td>Error</td><td>FeatureStatusErrorText.</td></tr>
<tr><td>4</td><td>Aborted</td><td>FeatureStatusAbortedText.</td></tr>
</table>
</div>

### P 5.14.1.2 Positioning Active Output

Select a digital output to signal that positioning is active.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>731</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.14.1.3 Positioning Target Reached Output

Select a digital output to signal that target is reached.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>732</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.14.1.4 Positioning Aborted Output

Select a digital output to signal that positioning was interrupted before the target was reached.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>733</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.14.1.5 Positioning Error Output

Select a digital output to signal that positioning was interrupted by an error before target was reached.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>734</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

<span id="page-280"></span>

### P 5.14.1.6 Target Position

Shows the target position in position units.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (-2147483648 — 2147483647)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>742</td><td><strong>Unit:</strong></td><td>CustomPositionUnit</td></tr>
<tr><td><strong>Data Type:</strong></td><td>DINT</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

### P 5.14.1.7 Reference Position

Shows the reference position in position units.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (-2147483648 — 2147483647)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>736</td><td><strong>Unit:</strong></td><td>CustomPositionUnit</td></tr>
<tr><td><strong>Data Type:</strong></td><td>DINT</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

### P 5.14.1.8 Control Panel Position Reference

Shows the value of the position reference given from the control panel.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>759</td><td><strong>Unit:</strong></td><td>CustomPositionUnit</td></tr>
<tr><td><strong>Data Type:</strong></td><td>DINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.14.1.9 Logic Position Reference

Shows Logic position reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (-2147483648 — 2147483647)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>21113</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>DINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## 8.7.14.2 Group 5.14.2 Reference

### P 5.14.2.1 Enable Reference Input

Select a digtal input for the enable reference signal which activates the next position reference/target. The signal is level-triggered for absolute positioning and edge-triggered for relative positioning.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>780</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see

#### <u>8.2.5 I/O Addressing.</u>

### P 5.14.2.2 Preset Position Selector

Select an external preset selector or a specific preset position reference/target.

<span id="page-281"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1 (Preset 1)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>786</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Bit Selection</td><td>Use digital inputs to select the preset reference number.</td></tr>
<tr><td>1</td><td>Preset 1</td><td>Use preset 1.</td></tr>
<tr><td>2</td><td>Preset 2</td><td>Use preset 2.</td></tr>
<tr><td>3</td><td>Preset 3</td><td>Use preset 3.</td></tr>
<tr><td>4</td><td>Preset 4</td><td>Use preset 4.</td></tr>
<tr><td>5</td><td>Preset 5</td><td>Use preset 5.</td></tr>
<tr><td>6</td><td>Preset 6</td><td>Use preset 6.</td></tr>
<tr><td>7</td><td>Preset 7</td><td>Use preset 7.</td></tr>
<tr><td>8</td><td>Preset 8</td><td>Use preset 8.</td></tr>
</table>
</div>

### P 5.14.2.3 Preset Position Ref. 1

Set the value for preset position reference/target 1.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (-2147483648 — 2147483647)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>750</td><td><strong>Unit:</strong></td><td>CustomPositionUnit</td></tr>
<tr><td><strong>Data Type:</strong></td><td>DINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.14.2.4 Preset Position Ref. 2

Set the value for preset position reference/target 2.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>2000</td><td><strong>Parameter Type:</strong></td><td>Range (-2147483648 — 2147483647)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>751</td><td><strong>Unit:</strong></td><td>CustomPositionUnit</td></tr>
<tr><td><strong>Data Type:</strong></td><td>DINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.14.2.5 Preset Position Ref. 3

Set the value for preset position reference/target 3.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>3000</td><td><strong>Parameter Type:</strong></td><td>Range (-2147483648 — 2147483647)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>752</td><td><strong>Unit:</strong></td><td>CustomPositionUnit</td></tr>
<tr><td><strong>Data Type:</strong></td><td>DINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.14.2.6 Preset Position Ref. 4

Set the value for preset position reference/target 4.

<span id="page-282"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>4000</td><td><strong>Parameter Type:</strong></td><td>Range (-2147483648 — 2147483647)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>753</td><td><strong>Unit:</strong></td><td>CustomPositionUnit</td></tr>
<tr><td><strong>Data Type:</strong></td><td>DINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.14.2.7 Preset Position Ref. 5

Set the value for preset position reference/target 5.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>5000</td><td><strong>Parameter Type:</strong></td><td>Range (-2147483648 — 2147483647)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>754</td><td><strong>Unit:</strong></td><td>CustomPositionUnit</td></tr>
<tr><td><strong>Data Type:</strong></td><td>DINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.14.2.8 Preset Position Ref. 6

Set the value for preset position reference/target 6.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>6000</td><td><strong>Parameter Type:</strong></td><td>Range (-2147483648 — 2147483647)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>755</td><td><strong>Unit:</strong></td><td>CustomPositionUnit</td></tr>
<tr><td><strong>Data Type:</strong></td><td>DINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.14.2.9 Preset Position Ref. 7

Set the value for preset position reference/target 7.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>7000</td><td><strong>Parameter Type:</strong></td><td>Range (-2147483648 — 2147483647)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>756</td><td><strong>Unit:</strong></td><td>CustomPositionUnit</td></tr>
<tr><td><strong>Data Type:</strong></td><td>DINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.14.2.10 Preset Position Ref. 8

Set the value for preset position reference/target 8.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>8000</td><td><strong>Parameter Type:</strong></td><td>Range (-2147483648 — 2147483647)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>757</td><td><strong>Unit:</strong></td><td>CustomPositionUnit</td></tr>
<tr><td><strong>Data Type:</strong></td><td>DINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.14.2.11 Preset Position Bit 0 Input

Select a digital input for bit 0 of the preset position selector.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>783</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

<span id="page-283"></span>

### P 5.14.2.12 Preset Position Bit 1 Input

Select a digital input for bit 1 of the preset position selector.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>784</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.14.2.13 Preset Position Bit 2 Input

Select a digital input for bit 2 of the preset position selector.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>785</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.14.2.14 Relative Positioning Input

Select a digital input for selecting between absolute or relative positioning.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>776</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.14.2.15 Relative Positioning Mode

Select the reference/starting point for calculating the relative positioning target.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1 (Relative to Position Demanded)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>768</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

<span id="page-284"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Additive</td><td>The selected position reference is added to the current target even if the target has not been reached. The selected position reference is added at every triggering of Enable Reference.</td></tr>
<tr><td>1</td><td>Relative to Position Demanded</td><td>The selected position reference is added to the demanded position (reference for the position controller) when Enable Reference is activated.</td></tr>
<tr><td>2</td><td>Relative to Actual Position</td><td>The selected position reference is added to the actual position when Enable Reference is activated.</td></tr>
<tr><td>3</td><td>Relative to Touch Probe 1</td><td>The selected position reference is added to the position of the latest Touch Probe 1.</td></tr>
<tr><td>4</td><td>Relative to Touch Probe 2</td><td>The selected position reference is added to the position of the latest Touch Probe 2.</td></tr>
</table>
</div>

### P 5.14.2.16 Touch Probe Positioning Enable Input

Select a digital input to enable touch probe positioning.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>789</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.14.2.17 Touch Probe Position Ref.

Set the relative distance to a detected touch probe event. Used for touch probe positioning.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (-2147483648 — 2147483647)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>758</td><td><strong>Unit:</strong></td><td>CustomPositionUnit</td></tr>
<tr><td><strong>Data Type:</strong></td><td>DINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.14.2.18 Absolute Positioning Direction

Select the direction of movement for absolute positioning in rotary mode.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Disable Direction Selection)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>775</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Disable Direction Selection</td><td>Absolute positioning within the rotary range similar to linear axis, no crossing of minimum and maximum positions.</td></tr>
<tr><td>1</td><td>Positive Direction</td><td>Movement always in the positive direction, even if it means crossing the minimum or maximum position.</td></tr>
</table>
</div>

![](../../_img/p0284-14.png){width=701px}

<span id="page-285"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>2</td><td>Shortest Way</td><td>Always takes the shortest way, even if it means crossing the minimum or maximum position.</td></tr>
<tr><td>3</td><td>Negative Direction</td><td>Movement always in the negative direction, even if it means crossing the minimum or maximum position.</td></tr>
</table>
</div>

### P 5.14.2.19 On-target Window

Set a position window for activating the on-target position signal. The on-target signal is set when the actual position has been within +/- the on-target window for the time set by on-target delay.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>5</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 2147483647)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>790</td><td><strong>Unit:</strong></td><td>CustomPositionUnit</td></tr>
<tr><td><strong>Data Type:</strong></td><td>DINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.14.2.20 On-target Delay

Set a delay for the on-target signal. Relates to the on-target window.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1.00</td><td><strong>Parameter Type:</strong></td><td>Range (0.00 — 16777216000.00)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>791</td><td><strong>Unit:</strong></td><td>ms</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.14.2.21 Position Reference 1 Input

Select the input (terminal or as a percentage) for position reference 1.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>781</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.14.2.22 Position Reference 2 Input

Select the input (terminal or as a percentage) for position reference 2.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>782</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

<span id="page-286"></span>
