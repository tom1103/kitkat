# 8.7.20 Group 5.26 Additional Status Outputs

## 8.7.20.1 Group 5.26.1 General Digital Outputs

### P 5.26.1.1 Ready Output

Select an output to indicate that the unit is in ready mode.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>205</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.26.1.2 Run Output

<span id="page-314"></span>

Select an output to indicate that the unit is in run mode.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>206</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.26.1.3 On Reference Output

Select an output to indicate that the unit is on reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>207</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.26.1.4 Fault Event Output

Select an output to indicate that a fault has occurred.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>208</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.26.1.5 Warning Event Output

Select an output to indicate that a warning has occurred.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>209</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.26.1.26 Motor Disconnected Output

Select an output to indicate that the motor is disconnected. Motor check must be enabled in disconnected motor response.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>216</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

<span id="page-315"></span>

## 8.7.20.2 Group 5.26.5 Scalable Analog Output

### 8.7.20.2.1 Group 5.26.5.1 Scalable Analog Signal 1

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
<tr><td>1718</td><td>Speed Reference</td><td></td></tr>
<tr><td>729</td><td>Actual Position</td><td>Shows the actual position in position units.</td></tr>
<tr><td>737</td><td>Actual Position Error</td><td>Shows the position error (difference between actual position and demanded position).</td></tr>
<tr><td>881</td><td>Touch Probe 1 Recorded Position</td><td>Shows the recorded actual position at the latest touch probe 1 event.</td></tr>
<tr><td>882</td><td>Touch Probe 1 Counter</td><td>Shows the number of detected touch probe 1 events since the counter was reset.</td></tr>
<tr><td>894</td><td>Touch Probe 2 Recorded Position</td><td>Shows the recorded actual position at the latest touch probe 2 event.</td></tr>
<tr><td>895</td><td>Touch Probe 2 Counter</td><td>Shows the number of detected touch probe 2 events since the counter was reset.</td></tr>
<tr><td>896</td><td>Touch Probe Distance</td><td>Shows the distance between the events at source B and source A. The value is updated at the event of source B.</td></tr>
</table>
</div>

<span id="page-316"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>897</td><td>Distance Measurement Counter</td><td>Shows a continuous counter which is incremented with each event of a distance calculation. The counter starts from 0 and wraps around when exceeding 65535. The counter is reset to 0 when a source selection is set to Disabled.</td></tr>
<tr><td>9013</td><td>Superimposed Actual Distance</td><td>Shows the actual covered distance of an active superimposed movement. The value is reset a every start of a superimposed movement.</td></tr>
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

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.26.5.1.3 Analog Signal 1 Scale Minimum

Set the minimum value used for the scaling of analog signal 1.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>-1500</td><td><strong>Parameter Type:</strong></td><td>Range (-30000 — 30000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2382</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.26.5.1.4 Analog Signal 1 Scale Maximum

Set the maximum value used for the scaling of analog signal 1.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1500</td><td><strong>Parameter Type:</strong></td><td>Range (-30000 — 30000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2383</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.26.5.1.5 Analog Signal 1 Filter time

Set the filter time for the scaling of analog signal 1.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0.005</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 50)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2384</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### 8.7.20.2.2 Group 5.26.5.2 Scalable Analog Signal 2

### P 5.26.5.2.1 Analog Signal 2 Signal Selection

Select a signal for the analog output with custom scaling.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (None)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2385</td><td><strong>Unit:</strong></td><td>–</td></tr>
</table>
</div>

![](../../_img/p0316-19.png){width=701px}

<span id="page-317"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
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
<tr><td>1718</td><td>Speed Reference</td><td></td></tr>
<tr><td>729</td><td>Actual Position</td><td>Shows the actual position in position units.</td></tr>
<tr><td>737</td><td>Actual Position Error</td><td>Shows the position error (difference between actual position and demanded position).</td></tr>
<tr><td>881</td><td>Touch Probe 1 Recorded Position</td><td>Shows the recorded actual position at the latest touch probe 1 event.</td></tr>
<tr><td>882</td><td>Touch Probe 1 Counter</td><td>Shows the number of detected touch probe 1 events since the counter was reset.</td></tr>
<tr><td>894</td><td>Touch Probe 2 Recorded Position</td><td>Shows the recorded actual position at the latest touch probe 2 event.</td></tr>
<tr><td>895</td><td>Touch Probe 2 Counter</td><td>Shows the number of detected touch probe 2 events since the counter was reset.</td></tr>
<tr><td>896</td><td>Touch Probe Distance</td><td>Shows the distance between the events at source B and source A. The value is updated at the event of source B.</td></tr>
<tr><td>897</td><td>Distance Measurement Counter</td><td>Shows a continuous counter which is incremented with each event of a distance calculation. The counter starts from 0 and wraps around when exceeding 65535. The counter is reset to 0 when a source selection is set to Disabled.</td></tr>
<tr><td>9013</td><td>Superimposed Actual Distance</td><td>Shows the actual covered distance of an active superimposed movement. The value is reset a every start of a superimposed movement.</td></tr>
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

<span id="page-318"></span>

### P 5.26.5.2.3 Analog Signal 2 Scale Minimum

Set the minimum value used for the scaling of analog signal 2.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>-1500</td><td><strong>Parameter Type:</strong></td><td>Range (-30000 — 30000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2387</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.26.5.2.4 Analog Signal 2 Scale Maximum

Set the maximum value used for the scaling of analog signal 2.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1500</td><td><strong>Parameter Type:</strong></td><td>Range (-30000 — 30000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2388</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.26.5.2.5 Analog Signal 2 Filter time

Set the filter time for the scaling of analog signal 2.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0.005</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 50)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2389</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### 8.7.20.2.3 Group 5.26.5.3 Scalable Analog Signal 3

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
</table>
</div>

![](../../_img/p0318-17.png){width=701px}

<span id="page-319"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>1718</td><td>Speed Reference</td><td></td></tr>
<tr><td>729</td><td>Actual Position</td><td>Shows the actual position in position units.</td></tr>
<tr><td>737</td><td>Actual Position Error</td><td>Shows the position error (difference between actual position and demanded position).</td></tr>
<tr><td>881</td><td>Touch Probe 1 Recorded Position</td><td>Shows the recorded actual position at the latest touch probe 1 event.</td></tr>
<tr><td>882</td><td>Touch Probe 1 Counter</td><td>Shows the number of detected touch probe 1 events since the counter was reset.</td></tr>
<tr><td>894</td><td>Touch Probe 2 Recorded Position</td><td>Shows the recorded actual position at the latest touch probe 2 event.</td></tr>
<tr><td>895</td><td>Touch Probe 2 Counter</td><td>Shows the number of detected touch probe 2 events since the counter was reset.</td></tr>
<tr><td>896</td><td>Touch Probe Distance</td><td>Shows the distance between the events at source B and source A. The value is updated at the event of source B.</td></tr>
<tr><td>897</td><td>Distance Measurement Counter</td><td>Shows a continuous counter which is incremented with each event of a distance calculation. The counter starts from 0 and wraps around when exceeding 65535. The counter is reset to 0 when a source selection is set to Disabled.</td></tr>
<tr><td>9013</td><td>Superimposed Actual Distance</td><td>Shows the actual covered distance of an active superimposed movement. The value is reset a every start of a superimposed movement.</td></tr>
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

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.26.5.3.3 Analog Signal 3 Scale Minimum

Set the minimum value used for the scaling of analog signal 3.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>-1500</td><td><strong>Parameter Type:</strong></td><td>Range (-30000 — 30000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2392</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.26.5.3.4 Analog Signal 3 Scale Maximum

Set the maximum value used for the scaling of analog signal 3.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1500</td><td><strong>Parameter Type:</strong></td><td>Range (-30000 — 30000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2393</td><td><strong>Unit:</strong></td><td>–</td></tr>
</table>
</div>

![](../../_img/p0319-12.png){width=720px}

<span id="page-320"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.26.5.3.5 Analog Signal 3 Filter time

Set the filter time for the scaling of analog signal 3.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0.005</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 50)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2394</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### 8.7.20.2.4 Group 5.26.5.4 Scalable Analog Signal 4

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
<tr><td>1718</td><td>Speed Reference</td><td></td></tr>
<tr><td>729</td><td>Actual Position</td><td>Shows the actual position in position units.</td></tr>
<tr><td>737</td><td>Actual Position Error</td><td>Shows the position error (difference between actual position and demanded position).</td></tr>
<tr><td>881</td><td>Touch Probe 1 Recorded Position</td><td>Shows the recorded actual position at the latest touch probe 1 event.</td></tr>
<tr><td>882</td><td>Touch Probe 1 Counter</td><td>Shows the number of detected touch probe 1 events since the counter was reset.</td></tr>
<tr><td>894</td><td>Touch Probe 2 Recorded Position</td><td>Shows the recorded actual position at the latest touch probe 2 event.</td></tr>
<tr><td>895</td><td>Touch Probe 2 Counter</td><td>Shows the number of detected touch probe 2 events since the counter was reset.</td></tr>
<tr><td>896</td><td>Touch Probe Distance</td><td>Shows the distance between the events at source B and source A. The value is updated at the event of source B.</td></tr>
</table>
</div>

![](../../_img/p0320-10.png){width=701px}

<span id="page-321"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>897</td><td>Distance Measurement Counter</td><td>Shows a continuous counter which is incremented with each event of a distance calculation. The counter starts from 0 and wraps around when exceeding 65535. The counter is reset to 0 when a source selection is set to Disabled.</td></tr>
<tr><td>9013</td><td>Superimposed Actual Distance</td><td>Shows the actual covered distance of an active superimposed movement. The value is reset a every start of a superimposed movement.</td></tr>
</table>
</div>

### P 5.26.5.4.2 Analog Signal 4 Terminal Output

Select an output for analog signal 4.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2396</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.26.5.4.3 Analog Signal 4 Scale Minimum

Set the minimum value used for the scaling of analog signal 4.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>-1500</td><td><strong>Parameter Type:</strong></td><td>Range (-30000 — 30000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2397</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.26.5.4.4 Analog Signal 4 Scale Maximum

Set the maximum value used for the scaling of analog signal 4.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1500</td><td><strong>Parameter Type:</strong></td><td>Range (-30000 — 30000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2398</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.26.5.4.5 Analog Signal 4 Filter time

Set the filter time for the scaling of analog signal 4.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0.005</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 50)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2399</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>
