# Group 5.37 Emergency Mode

## Group 5.37.1 Emergency Mode Status

### P 5.37.1.1 Emergency Mode Active

Shows whether emergency mode is currently active.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6810</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>BOOL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Inactive</td><td></td></tr>
<tr><td>1</td><td>Active</td><td></td></tr>
</table>
</div>

### P 5.37.1.2 Emergency Mode Active Output

Select an output for indicating that Emergency Mode is active.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6809</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.37.1.3 Test Mode Active

Shows the state of Test Mode. Once Test Mode is activated this parameter remains active until the Test Mode Timeout has passed.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4634</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>BOOL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Inactive</td><td></td></tr>
<tr><td>1</td><td>Active</td><td></td></tr>
</table>
</div>

## Group 5.37.2 General Settings

### P 5.37.2.1 Enable Emergency Mode

Enable or disable all Emergency Mode activation logic.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Disabled)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
</table>
</div>

<span id="page-254"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Parameter Number:</strong></td><td>6811</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>BOOL</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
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

### P 5.37.2.2 Fault Suppression

Select the level of fault suppression.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>2 (All Faults)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4635</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>2</td><td>All Faults</td><td>Continue to run for as long as possible. Using this setting can put the drive in a state that voids the warranty.</td></tr>
<tr><td>1</td><td>Non Drive Critical Only</td><td>Select this to only suppress faults that do not void the warranty of the drive. This option can cause the drive to stop before the 'All Faults' option.</td></tr>
</table>
</div>

### P 5.37.2.3 Configuration

Select how the drive is controlled during Emergency Mode.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>False</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6860</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>BOOL</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Emergency Mode Control</td><td>Use all Emergency Mode specific references and limits. Selecting this will automatically apply a start signal, which cannot be removed until Emergency Mode is disabled.</td></tr>
<tr><td>1</td><td>Normal Control Places</td><td>Continue to run with the current active control place. This will not apply a start signal automatically, this setting will use the normal start signal in the active control place.</td></tr>
</table>
</div>

### P 5.37.2.4 Activation Input 1

Select the input used to activate emergency mode.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6813</td><td><strong>Unit:</strong></td><td>–</td></tr>
</table>
</div>

![](../../_img/p0254-16.png){width=701px}

<span id="page-255"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

### P 5.37.2.5 Activation Input 2

Select the input used to activate emergency mode.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6814</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

### P 5.37.2.6 Activation Logic

Select the logic used to combine the activation inputs for enabling emergency mode.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>3 (OR)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6816</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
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

### P 5.37.2.7 Rotational Direction Limit

Sets the limit for directional rotation of the motor.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1 (Positive Direction)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6857</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>USINT</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Both Directions</td><td>Allow the motor to spin both clockwise and counterclockwise.</td></tr>
<tr><td>1</td><td>Positive Direction</td><td></td></tr>
<tr><td>2</td><td>Negative Direction</td><td></td></tr>
</table>
</div>

### P 5.37.2.8 Maximum Speed Limit

Set the maximum speed in both positive and negative directions.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>50</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 590)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6858</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

### P 5.37.2.9 Minimum Speed Limit

Set the minimum speed for positive and negative direction.

<span id="page-256"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 590)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6859</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

### P 5.37.2.10 Ramp Accel. Time

Set the acceleration time from 0 to nominal motor speed.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>\*</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 10000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6121</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

### P 5.37.2.11 Ramp Decel. Time

Set the deceleration time from nominal motor speed to 0.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>\*</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 10000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6122</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

### P 5.37.2.12 Operation Mode

Select the drive operation mode.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Speed control)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4577</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Speed control</td><td>The drive controls the motor speed.</td></tr>
<tr><td>21</td><td>Process control</td><td>The drive controls a process variable based on feedback to the process controller.</td></tr>
</table>
</div>

### P 5.37.2.13 Reference Loss Response

Select the response for reference loss during Emergency Mode. The response will be activated if a Live Zero or Process Data Timeout has been detected.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Disabled)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5125</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Disabled</td><td>Response is disabled.</td></tr>
<tr><td>1</td><td>Fixed Speed</td><td>Use a fixed speed reference.</td></tr>
<tr><td>2</td><td>Last On Reference Speed</td><td>Use the last on reference speed.</td></tr>
</table>
</div>

![](../../_img/p0256-18.png){width=701px}

<span id="page-257"></span>

### P 5.37.2.14 Ref. Loss Response Fixed Speed Reference

Set the fixed speed reference. This will be used when parameter Reference Loss Response is set to Fixed Speed.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (-590 — 590)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5124</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

## Group 5.37.3 Speed Reference

### P 5.37.3.1 Reference Source

Select the speed reference sources for when the drive operates in emergency mode. Select multiple sources to summarize them into 1 reference value.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6852</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>WORD</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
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

### P 5.37.3.2 Speed Reference 1 Input

Select the input terminal or a predefined fixed value for the speed reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6848</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

### P 5.37.3.3 Speed Reference 1 Max.

Set the maximum value of the reference. It defines the upper point for the scaling of the reference input.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>50</td><td><strong>Parameter Type:</strong></td><td>Range (-1000 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6846</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

### P 5.37.3.4 Speed Reference 1 Min.

Set the minimum value of the reference. It defines the lower point for the scaling of the reference input.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (-1000 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6847</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

![](../../_img/p0257-19.png){width=720px}

<span id="page-258"></span>

### P 5.37.3.5 Speed Reference 2 Input

Select the input terminal or a predefined fixed value for the speed reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6851</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

### P 5.37.3.6 Speed Reference 2 Max.

Set the maximum value of the reference. It defines the upper point for the scaling of the reference input.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>50</td><td><strong>Parameter Type:</strong></td><td>Range (-1000 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6849</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

### P 5.37.3.7 Speed Reference 2 Min.

Set the minimum value of the reference. It defines the lower point for the scaling of the reference input.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (-1000 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6850</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

### P 5.37.3.8 Preset Speed Reference Selector

Select the preset reference. The preset reference can be selected as a fixed value or by 3 digital inputs.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1 (Preset 1)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6845</td><td><strong>Unit:</strong></td><td>–</td></tr>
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

### P 5.37.3.9 Preset Speed 1

Set the value of the preset reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (-1000 — 1000)</td></tr>
</table>
</div>

<span id="page-259"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Parameter Number:</strong></td><td>6834</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

### P 5.37.3.10 Preset Speed 2

Set the value of the preset reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (-1000 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6835</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

### P 5.37.3.11 Preset Speed 3

Set the value of the preset reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (-1000 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6836</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

### P 5.37.3.12 Preset Speed 4

Set the value of the preset reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (-1000 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6837</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

### P 5.37.3.13 Preset Speed 5

Set the value of the preset reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (-1000 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6838</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

### P 5.37.3.14 Preset Speed 6

Set the value of the preset reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (-1000 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6839</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

### P 5.37.3.15 Preset Speed 7

Set the value of the preset reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (-1000 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6840</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

P 5.37.3.16 Preset Speed 8

<span id="page-260"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (-1000 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6841</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

### P 5.37.3.17 Preset Speed Reference Bit 0 Input

Select the digital input used as bit 0 addressing the preset reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6842</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

### P 5.37.3.18 Preset Speed Reference Bit 1 Input

Select the digital input used as bit 1 addressing the preset reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6843</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

### P 5.37.3.19 Preset Speed Reference Bit 2 Input

Select the digital input used as bit 2 addressing the preset reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6844</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

## Group 5.37.4 Process Controller Reference

### P 5.37.4.1 Reference Source

Select the process control reference sources for when the drive operates in emergency mode. Select multiple sources to summarize them into 1 reference value.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6827</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>WORD</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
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

### P 5.37.4.2 Process Reference 1 Input

<span id="page-261"></span>

Select the input terminal or a predefined fixed value for the process reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6830</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

### P 5.37.4.3 Process Reference 1 Max.

Set the maximum process reference for the input.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>10</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6828</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

### P 5.37.4.4 Process Reference 1 Min.

Set the minimum process reference for the input.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6829</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

### P 5.37.4.5 Process Reference 2 Input

Select the input terminal or a predefined fixed value for the the process reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6833</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

### P 5.37.4.6 Process Reference 2 Max.

Set the maximum process reference for the input.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>10</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6831</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

### P 5.37.4.7 Process Reference 2 Min.

Set the minimum process reference for the input.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6832</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

### P 5.37.4.8 Input Norm. Max

Set the maximum value used for the normalization of emergency mode process controller reference and feedback.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>10</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6817</td><td><strong>Unit:</strong></td><td>–</td></tr>
</table>
</div>

![](../../_img/p0261-21.png){width=720px}

<span id="page-262"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

### P 5.37.4.9 Input Norm. Min

Set the minimum value used for the normalization of emergency mode process controller reference and feedback.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6818</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

### P 5.37.4.10 Preset Process Reference Selector

Select the preset reference. The preset reference can be selected as a fixed value or by 3 digital inputs.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1 (Preset 1)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6856</td><td><strong>Unit:</strong></td><td>–</td></tr>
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

### P 5.37.4.11 Preset Process Ref. 1

Set the value of the preset reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6819</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

### P 5.37.4.12 Preset Process Ref. 2

Set the value of the preset reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6820</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

### P 5.37.4.13 Preset Process Ref. 3

<span id="page-263"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6821</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

### P 5.37.4.14 Preset Process Ref. 4

Set the value of the preset reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6822</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

### P 5.37.4.15 Preset Process Ref. 5

Set the value of the preset reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6823</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

### P 5.37.4.16 Preset Process Ref. 6

Set the value of the preset reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6824</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

### P 5.37.4.17 Preset Process Ref. 7

Set the value of the preset reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6825</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

### P 5.37.4.18 Preset Process Ref. 8

Set the value of the preset reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6826</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

### P 5.37.4.19 Preset Process Ref. Bit 0 Input

Select the digital input used as bit 0 addressing the preset reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6853</td><td><strong>Unit:</strong></td><td>–</td></tr>
</table>
</div>

![](../../_img/p0263-20.png){width=720px}

<span id="page-264"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

### P 5.37.4.20 Preset Process Ref. Bit 1 Input

Select the digital input used as bit 1 addressing the preset reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6854</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

### P 5.37.4.21 Preset Process Ref. Bit 2 Input

Select the digital input used as bit 2 addressing the preset reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6855</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

## Group 5.37.5 Process Controller Feedback

### P 5.37.5.1 Feedback Mode

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Feedback 1)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6871</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Feedback 1</td><td>Use value from feedback source 1 only.</td></tr>
<tr><td>1</td><td>Feedback 2</td><td>Use value from feedback source 2 only.</td></tr>
<tr><td>3</td><td>Sum (All Active Feedbacks)</td><td></td></tr>
<tr><td>4</td><td>Difference (Feedback 1 - Feedback 2)</td><td></td></tr>
<tr><td>5</td><td>Minimum (All active feedbacks)</td><td></td></tr>
<tr><td>6</td><td>Maximum (All active feedbacks)</td><td></td></tr>
<tr><td>7</td><td>Average (All active feedbacks)</td><td></td></tr>
</table>
</div>

### P 5.37.5.2 Feedback 1 Type

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1 (Analog Feedback Terminal)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6872</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

<span id="page-265"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Feedback disabled</td><td></td></tr>
<tr><td>1</td><td>Analog Feedback Terminal</td><td>Use feedback value from the analog input.</td></tr>
<tr><td>2</td><td>Fieldbus Feedback</td><td>Use feedback value from the fieldbus.</td></tr>
</table>
</div>

### P 5.37.5.3 Feedback 1 Maximum Scaling

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>10</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6873</td><td><strong>Unit:</strong></td><td>CustomProcessUnit</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

P 5.37.5.4 Feedback 1 Minimum Scaling

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6874</td><td><strong>Unit:</strong></td><td>CustomProcessUnit</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

### P 5.37.5.5 Analog Input Feedback 1

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6875</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

### P 5.37.5.6 Feedback 2 Type

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Feedback disabled)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6876</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Feedback disabled</td><td></td></tr>
<tr><td>1</td><td>Analog Feedback Terminal</td><td>Use feedback value from the analog input.</td></tr>
<tr><td>2</td><td>Fieldbus Feedback</td><td>Use feedback value from the fieldbus.</td></tr>
</table>
</div>

P 5.37.5.7 Feedback 2 Maximum Scaling

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>10</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6877</td><td><strong>Unit:</strong></td><td>CustomProcessUnit</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

P 5.37.5.8 Feedback 2 Minimum Scaling

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6878</td><td><strong>Unit:</strong></td><td>CustomProcessUnit</td></tr>
</table>
</div>

![](../../_img/p0265-14.png){width=720px}

<span id="page-266"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

### P 5.37.5.9 Analog Input Feedback 2

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6879</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

P 5.37.5.10 Feedback Filter Tc

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>100.00</td><td><strong>Parameter Type:</strong></td><td>Range (0.00 — 30000.00)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6884</td><td><strong>Unit:</strong></td><td>ms</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

## Group 5.37.6 Test Mode

### P 5.37.6.1 Test Mode Activation Input

Select the input to activate test mode for Emergency Mode. When the signal goes high, the next Emergency Mode activation runs in test mode. Test mode is automatically disabled after a timeout.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6815</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.37.6.2 Test Mode Timeout

Set the time that Test Mode Activation is valid.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>600000</td><td><strong>Parameter Type:</strong></td><td>Range (60000 — 3600000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4633</td><td><strong>Unit:</strong></td><td>min</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UDINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>
