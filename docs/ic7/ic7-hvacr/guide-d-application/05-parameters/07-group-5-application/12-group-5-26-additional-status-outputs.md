# Group 5.26 Additional Status Outputs

<span id="page-208"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data Type:</strong> UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
<tr><td>Group 5.26 Additional Status Outputs</td><td></td><td></td></tr>
<tr><td>Group 5.26.1 General Digital Outputs</td><td></td><td></td></tr>
<tr><td>P 5.26.1.1 Ready Output</td><td></td><td></td></tr>
<tr><td>Select an output to indicate that the unit is in ready mode.</td><td></td><td></td></tr>
<tr><td><strong>Default Value:</strong> –</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong> 205</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong> UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.26.1.2 Run Output

Select an output to indicate that the unit is in run mode.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>206</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.26.1.3 On Reference Output

Select an output to indicate that the unit is on reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>207</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.26.1.4 Fault Event Output

Select an output to indicate that a fault has occurred.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>208</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.26.1.5 Warning Event Output

Select an output to indicate that a warning has occurred.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>209</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.26.1.26 Motor Disconnected Output

Select an output to indicate that the motor is disconnected. Motor check must be enabled in disconnected motor response.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>216</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

<span id="page-209"></span>

## Group 5.26.5 Scalable Analog Output

## Group 5.26.5.1 Scalable Analog Signal 1

### P 5.26.5.1.1 Analog Signal 1 Signal Selection

Select a signal for the analog output with custom scaling.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (None)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2380</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>None</td><td>Nothing selected.</td></tr>
<tr><td>2950</td><td>Heat Sink Temperature</td><td>Shows the temperature of the power unit heat sink.</td></tr>
<tr><td>9044</td><td>DC-link Voltage</td><td>Shows the actual DC-link voltage.</td></tr>
<tr><td>9000</td><td>Motor Current</td><td>Shows the actual motor current.</td></tr>
<tr><td>9005</td><td>Motor Voltage</td><td>Shows the actual motor voltage.</td></tr>
<tr><td>9009</td><td>Motor Torque</td><td>Shows the actual motor torque.</td></tr>
<tr><td>9008</td><td>Motor Shaft Power</td><td>Shows the actual power at the motor shaft.</td></tr>
<tr><td>9011</td><td>Motor Speed</td><td>Shows the actual motor speed.</td></tr>
<tr><td>9015</td><td>Output Frequency</td><td>Shows the output frequency.</td></tr>
<tr><td>1718</td><td>Speed Reference</td><td>Shows the speed reference.</td></tr>
</table>
</div>

### P 5.26.5.1.2 Analog Signal 1 Terminal Output

Select an output for analog signal 1.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2381</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.26.5.1.3 Analog Signal 1 Scale Minimum

Set the minimum value used for the scaling of analog signal 1.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (-30000 — 30000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2382</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.26.5.1.4 Analog Signal 1 Scale Maximum

Set the maximum value used for the scaling of analog signal 1.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>50</td><td><strong>Parameter Type:</strong></td><td>Range (-30000 — 30000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2383</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

![](../../_img/p0209-17.png){width=720px}

<span id="page-210"></span>

### P 5.26.5.1.5 Analog Signal 1 Filter time

Set the filter time for the scaling of analog signal 1.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0.01</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 50)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2384</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## Group 5.26.5.2 Scalable Analog Signal 2

### P 5.26.5.2.1 Analog Signal 2 Signal Selection

Select a signal for the analog output with custom scaling.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (None)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2385</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>None</td><td>Nothing selected.</td></tr>
<tr><td>2950</td><td>Heat Sink Temperature</td><td>Shows the temperature of the power unit heat sink.</td></tr>
<tr><td>9044</td><td>DC-link Voltage</td><td>Shows the actual DC-link voltage.</td></tr>
<tr><td>9000</td><td>Motor Current</td><td>Shows the actual motor current.</td></tr>
<tr><td>9005</td><td>Motor Voltage</td><td>Shows the actual motor voltage.</td></tr>
<tr><td>9009</td><td>Motor Torque</td><td>Shows the actual motor torque.</td></tr>
<tr><td>9008</td><td>Motor Shaft Power</td><td>Shows the actual power at the motor shaft.</td></tr>
<tr><td>9011</td><td>Motor Speed</td><td>Shows the actual motor speed.</td></tr>
<tr><td>9015</td><td>Output Frequency</td><td>Shows the output frequency.</td></tr>
<tr><td>1718</td><td>Speed Reference</td><td>Shows the speed reference.</td></tr>
</table>
</div>

### P 5.26.5.2.2 Analog Signal 2 Terminal Output

Select an output for analog signal 2.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2386</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.26.5.2.3 Analog Signal 2 Scale Minimum

Set the minimum value used for the scaling of analog signal 2.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (-30000 — 30000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2387</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

P 5.26.5.2.4 Analog Signal 2 Scale Maximum

<span id="page-211"></span>

Set the maximum value used for the scaling of analog signal 2.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>50</td><td><strong>Parameter Type:</strong></td><td>Range (-30000 — 30000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2388</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.26.5.2.5 Analog Signal 2 Filter time

Set the filter time for the scaling of analog signal 2.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0.01</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 50)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2389</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## Group 5.26.5.3 Scalable Analog Signal 3

### P 5.26.5.3.1 Analog Signal 3 Signal Selection

Select a signal for the analog output with custom scaling.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (None)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2390</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>None</td><td>Nothing selected.</td></tr>
<tr><td>2950</td><td>Heat Sink Temperature</td><td>Shows the temperature of the power unit heat sink.</td></tr>
<tr><td>9044</td><td>DC-link Voltage</td><td>Shows the actual DC-link voltage.</td></tr>
<tr><td>9000</td><td>Motor Current</td><td>Shows the actual motor current.</td></tr>
<tr><td>9005</td><td>Motor Voltage</td><td>Shows the actual motor voltage.</td></tr>
<tr><td>9009</td><td>Motor Torque</td><td>Shows the actual motor torque.</td></tr>
<tr><td>9008</td><td>Motor Shaft Power</td><td>Shows the actual power at the motor shaft.</td></tr>
<tr><td>9011</td><td>Motor Speed</td><td>Shows the actual motor speed.</td></tr>
<tr><td>9015</td><td>Output Frequency</td><td>Shows the output frequency.</td></tr>
<tr><td>1718</td><td>Speed Reference</td><td>Shows the speed reference.</td></tr>
</table>
</div>

### P 5.26.5.3.2 Analog Signal 3 Terminal Output

Select an output for analog signal 3.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2391</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.26.5.3.3 Analog Signal 3 Scale Minimum

Set the minimum value used for the scaling of analog signal 3.

<span id="page-212"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (-30000 — 30000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2392</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.26.5.3.4 Analog Signal 3 Scale Maximum

Set the maximum value used for the scaling of analog signal 3.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>50</td><td><strong>Parameter Type:</strong></td><td>Range (-30000 — 30000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2393</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.26.5.3.5 Analog Signal 3 Filter time

Set the filter time for the scaling of analog signal 3.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0.01</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 50)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2394</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## Group 5.26.5.4 Scalable Analog Signal 4

### P 5.26.5.4.1 Analog Signal 4 Signal Selection

Select a signal for the analog output with custom scaling.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (None)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2395</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>None</td><td>Nothing selected.</td></tr>
<tr><td>2950</td><td>Heat Sink Temperature</td><td>Shows the temperature of the power unit heat sink.</td></tr>
<tr><td>9044</td><td>DC-link Voltage</td><td>Shows the actual DC-link voltage.</td></tr>
<tr><td>9000</td><td>Motor Current</td><td>Shows the actual motor current.</td></tr>
<tr><td>9005</td><td>Motor Voltage</td><td>Shows the actual motor voltage.</td></tr>
<tr><td>9009</td><td>Motor Torque</td><td>Shows the actual motor torque.</td></tr>
<tr><td>9008</td><td>Motor Shaft Power</td><td>Shows the actual power at the motor shaft.</td></tr>
<tr><td>9011</td><td>Motor Speed</td><td>Shows the actual motor speed.</td></tr>
<tr><td>9015</td><td>Output Frequency</td><td>Shows the output frequency.</td></tr>
<tr><td>1718</td><td>Speed Reference</td><td>Shows the speed reference.</td></tr>
</table>
</div>

### P 5.26.5.4.2 Analog Signal 4 Terminal Output

Select an output for analog signal 4.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
</table>
</div>

<span id="page-213"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Parameter Number:</strong></td><td>2396</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.26.5.4.3 Analog Signal 4 Scale Minimum

Set the minimum value used for the scaling of analog signal 4.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (-30000 — 30000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2397</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.26.5.4.4 Analog Signal 4 Scale Maximum

Set the maximum value used for the scaling of analog signal 4.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>50</td><td><strong>Parameter Type:</strong></td><td>Range (-30000 — 30000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2398</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.26.5.4.5 Analog Signal 4 Filter time

Set the filter time for the scaling of analog signal 4.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0.01</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 50)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2399</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>
