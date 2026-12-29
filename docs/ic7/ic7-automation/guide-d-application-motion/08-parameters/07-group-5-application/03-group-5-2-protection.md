# 8.7.3 Group 5.2 Protection

## 8.7.3.1 Group 5.2.1 Cooling Monitor

### P 5.2.1.1 Cooling Monitor Input

Select the input for the negated cooling monitor signal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2400</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see

#### <u>8.2.5 I/O Addressing.</u>

### P 5.2.1.2 Cooling Monitor Fault Delay

Set a delay before the cooling monitor issues a fault. Only valid if fault is selected.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>3</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 100)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2401</td><td><strong>Unit:</strong></td><td>s</td></tr>
</table>
</div>

![](../../_img/p0184-15.png){width=701px}

<span id="page-185"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.2.1.3 Cooling Monitor Response

Select the response to a missing cooling monitor signal. The response is selected for both stopped and running states.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>2 (Warning, Fault after Timeout while running)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2402</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Warning while running</td><td>The drive issues a warning if the drive is in running state.</td></tr>
<tr><td>1</td><td>Warning</td><td>Drive issues a warning immediately.</td></tr>
<tr><td>2</td><td>Warning, Fault after Timeout while running</td><td>Drive issues a warning immediately, and if the drive is running, the warning escalates into a fault after a timeout.</td></tr>
<tr><td>3</td><td>Warning and Fault after Timeout while running</td><td>When stopped, no response is given. When running, the drive issues a warning immediately. The warning escalates into a fault after a timeout.</td></tr>
</table>
</div>

## 8.7.3.2 Group 5.2.2 External Event

Events can be issued via an external signal with the parameters of the External Event parameter group. The event can be delayed with parameters 5.2.2.9 External Event 1 Delay and 5.2.2.10 External Event 2 Delay.

### P 5.2.2.1 External Event 1 Input

Select an input for the external event.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4557</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.2.2.3 External Event 1 Response

Select the response to an external event.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>9 (Fault, ramp to coast)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4559</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>No response</td><td>The event is ignored.</td></tr>
<tr><td>1</td><td>Info</td><td>The event is logged in the event log.</td></tr>
</table>
</div>

![](../../_img/p0185-18.png){width=720px}

<span id="page-186"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>3</td><td>Warning</td><td>The drive issues a warning.</td></tr>
<tr><td>9</td><td>Fault, ramp to coast</td><td>Issues a fault, ramps down, and coast.</td></tr>
<tr><td>10</td><td>Fault</td><td>The drive issues a fault and coasts the motor.</td></tr>
</table>
</div>

### P 5.2.2.4 External Event 2 Input

Select an input for the external event.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4560</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.2.2.6 External Event 2 Response

Select the response to an external event.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>9 (Fault, ramp to coast)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4562</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>No response</td><td>The event is ignored.</td></tr>
<tr><td>1</td><td>Info</td><td>The event is logged in the event log.</td></tr>
<tr><td>3</td><td>Warning</td><td>The drive issues a warning.</td></tr>
<tr><td>9</td><td>Fault, ramp to coast</td><td>Issues a fault, ramps down, and coast.</td></tr>
<tr><td>10</td><td>Fault</td><td>The drive issues a fault and coasts the motor.</td></tr>
</table>
</div>

### P 5.2.2.7 External Event Active Output

Select an output indicating an external event.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5184</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.2.2.9 External Event 1 Delay

Set the time delay before external event 1 is raised.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 600)</td></tr>
</table>
</div>

<span id="page-187"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Parameter Number:</strong></td><td>4592</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.2.2.10 External Event 2 Delay

Set the time delay before external event 2 is raised.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 600)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4593</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## 8.7.3.3 Group 5.2.3 Measured Temp. Protection

### 8.7.3.3.1 Group 5.2.3.1 Measured Temp. Protection Status

### P 5.2.3.1.1 Protection 1 Temp.

Shows the temperature measured for the temperature protection.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (-300 — 300)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5200</td><td><strong>Unit:</strong></td><td>°C</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

### P 5.2.3.1.2 Protection 2 Temp.

Shows the temperature measured for the temperature protection.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (-300 — 300)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5201</td><td><strong>Unit:</strong></td><td>°C</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

### P 5.2.3.1.3 Protection 3 Temp.

Shows the temperature measured for the temperature protection.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (-300 — 300)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5202</td><td><strong>Unit:</strong></td><td>°C</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

### P 5.2.3.1.4 Protection 4 Temp.

Shows the temperature measured for the temperature protection.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (-300 — 300)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5203</td><td><strong>Unit:</strong></td><td>°C</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

### P 5.2.3.1.5 Protection 5 Temp.

Shows the temperature measured for the temperature protection.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (-300 — 300)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5204</td><td><strong>Unit:</strong></td><td>°C</td></tr>
</table>
</div>

<span id="page-188"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

### P 5.2.3.1.6 Protection 6 Temp.

Shows the temperature measured for the temperature protection.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (-300 — 300)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5205</td><td><strong>Unit:</strong></td><td>°C</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

### 8.7.3.3.2 Group 5.2.3.2 Temp. 1 Protection

### P 5.2.3.2.1 Temp. 1 Input

Select the temperature sensor input for the temperature protection.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5206</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.2.3.2.2 Temp. 1 Limit 1

Set the temperature level for issuing a warning.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>120</td><td><strong>Parameter Type:</strong></td><td>Range (-300 — 300)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5207</td><td><strong>Unit:</strong></td><td>°C</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.2.3.2.3 Temp. 1 Limit 2

Set the temperature level for issuing a protection response.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>150</td><td><strong>Parameter Type:</strong></td><td>Range (-300 — 300)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5208</td><td><strong>Unit:</strong></td><td>°C</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.2.3.2.4 Temp. 1 Limit 2 Response

Select the response for exceeding the limit.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>9 (Fault, ramp to coast)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5209</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

<span id="page-189"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>3</td><td>Warning</td><td>The drive issues a warning.</td></tr>
<tr><td>9</td><td>Fault, ramp to coast</td><td>Issues a fault, ramps down, and coast.</td></tr>
<tr><td>10</td><td>Fault</td><td>The drive issues a fault and coasts the motor.</td></tr>
</table>
</div>

### 8.7.3.3.3 Group 5.2.3.3 Temp. 2 Protection

### P 5.2.3.3.1 Temp. 2 Input

Select the temperature sensor input for the temperature protection.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5210</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.2.3.3.2 Temp. 2 Limit 1

Set the temperature level for issuing a warning.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>120</td><td><strong>Parameter Type:</strong></td><td>Range (-300 — 300)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5211</td><td><strong>Unit:</strong></td><td>°C</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.2.3.3.3 Temp. 2 Limit 2

Set the temperature level for issuing a protection response.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>150</td><td><strong>Parameter Type:</strong></td><td>Range (-300 — 300)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5212</td><td><strong>Unit:</strong></td><td>°C</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

P 5.2.3.3.4 Temp. 2 Limit 2 Response

Select the response for exceeding the limit.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>9 (Fault, ramp to coast)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5213</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>3</td><td>Warning</td><td>The drive issues a warning.</td></tr>
<tr><td>9</td><td>Fault, ramp to coast</td><td>Issues a fault, ramps down, and coast.</td></tr>
<tr><td>10</td><td>Fault</td><td>The drive issues a fault and coasts the motor.</td></tr>
</table>
</div>

<span id="page-190"></span>

### 8.7.3.3.4 Group 5.2.3.4 Temp. 3 Protection

### P 5.2.3.4.1 Temp. 3 Input

Select the temperature sensor input for the temperature protection.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5214</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.2.3.4.2 Temp. 3 Limit 1

Set the temperature level for issuing a warning.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>120</td><td><strong>Parameter Type:</strong></td><td>Range (-300 — 300)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5215</td><td><strong>Unit:</strong></td><td>°C</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.2.3.4.3 Temp. 3 Limit 2

Set the temperature level for issuing a protection response.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>150</td><td><strong>Parameter Type:</strong></td><td>Range (-300 — 300)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5216</td><td><strong>Unit:</strong></td><td>°C</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.2.3.4.4 Temp. 3 Limit 2 Response

Select the response for exceeding the limit.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>9 (Fault, ramp to coast)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5217</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>3</td><td>Warning</td><td>The drive issues a warning.</td></tr>
<tr><td>9</td><td>Fault, ramp to coast</td><td>Issues a fault, ramps down, and coast.</td></tr>
<tr><td>10</td><td>Fault</td><td>The drive issues a fault and coasts the motor.</td></tr>
</table>
</div>

### 8.7.3.3.5 Group 5.2.3.5 Temp. 4 Protection

### P 5.2.3.5.1 Temp. 4 Input

Select the temperature sensor input for the temperature protection.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5218</td><td><strong>Unit:</strong></td><td>–</td></tr>
</table>
</div>

![](../../_img/p0190-21.png){width=701px}

<span id="page-191"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.2.3.5.2 Temp. 4 Limit 1

Set the temperature level for issuing a warning.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>120</td><td><strong>Parameter Type:</strong></td><td>Range (-300 — 300)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5219</td><td><strong>Unit:</strong></td><td>°C</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.2.3.5.3 Temp. 4 Limit 2

Set the temperature level for issuing a protection response.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>150</td><td><strong>Parameter Type:</strong></td><td>Range (-300 — 300)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5220</td><td><strong>Unit:</strong></td><td>°C</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.2.3.5.4 Temp. 4 Limit 2 Response

Select the response for exceeding the limit.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>9 (Fault, ramp to coast)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5221</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>3</td><td>Warning</td><td>The drive issues a warning.</td></tr>
<tr><td>9</td><td>Fault, ramp to coast</td><td>Issues a fault, ramps down, and coast.</td></tr>
<tr><td>10</td><td>Fault</td><td>The drive issues a fault and coasts the motor.</td></tr>
</table>
</div>

### 8.7.3.3.6 Group 5.2.3.6 Temp. 5 Protection

### P 5.2.3.6.1 Temp. 5 Input

Select the temperature sensor input for the temperature protection.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5222</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

P 5.2.3.6.2 Temp. 5 Limit 1

<span id="page-192"></span>

Set the temperature level for issuing a warning.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>120</td><td><strong>Parameter Type:</strong></td><td>Range (-300 — 300)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5223</td><td><strong>Unit:</strong></td><td>°C</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.2.3.6.3 Temp. 5 Limit 2

Set the temperature level for issuing a protection response.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>150</td><td><strong>Parameter Type:</strong></td><td>Range (-300 — 300)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5224</td><td><strong>Unit:</strong></td><td>°C</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.2.3.6.4 Temp. 5 Limit 2 Response

Select the response for exceeding the limit.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>9 (Fault, ramp to coast)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5225</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>3</td><td>Warning</td><td>The drive issues a warning.</td></tr>
<tr><td>9</td><td>Fault, ramp to coast</td><td>Issues a fault, ramps down, and coast.</td></tr>
<tr><td>10</td><td>Fault</td><td>The drive issues a fault and coasts the motor.</td></tr>
</table>
</div>

### 8.7.3.3.7 Group 5.2.3.7 Temp. 6 Protection

### P 5.2.3.7.1 Temp. 6 Input

Select the temperature sensor input for the temperature protection.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5226</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.2.3.7.2 Temp. 6 Limit 1

Set the temperature level for issuing a warning.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>120</td><td><strong>Parameter Type:</strong></td><td>Range (-300 — 300)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5227</td><td><strong>Unit:</strong></td><td>°C</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.2.3.7.3 Temp. 6 Limit 2

<span id="page-193"></span>

Set the temperature level for issuing a protection response.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>150</td><td><strong>Parameter Type:</strong></td><td>Range (-300 — 300)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5228</td><td><strong>Unit:</strong></td><td>°C</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.2.3.7.4 Temp. 6 Limit 2 Response

Select the response for exceeding the limit.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>9 (Fault, ramp to coast)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5229</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>3</td><td>Warning</td><td>The drive issues a warning.</td></tr>
<tr><td>9</td><td>Fault, ramp to coast</td><td>Issues a fault, ramps down, and coast.</td></tr>
<tr><td>10</td><td>Fault</td><td>The drive issues a fault and coasts the motor.</td></tr>
</table>
</div>

## 8.7.3.4 Group 5.2.4 Motor Temperature Estimation

### P 5.2.4.1 Motor Temperature Estimate

Enables the estimated motor temperature calculation. The temperature is calculated by the drive’s thermal model based on motor current, speed, and the following parameters.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>false</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1015</td><td><strong>Unit:</strong></td><td>–</td></tr>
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

### P 5.2.4.2 Motor Ambient Temperature

Set the ambient temperature at the installation location of the motor. This value is used for the motor thermal model calculation.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>40</td><td><strong>Parameter Type:</strong></td><td>Range (-60 — 80)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1009</td><td><strong>Unit:</strong></td><td>°C</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.2.4.3 Motor Insulation Class

Set the insulation class of the motor. The insulation class determines the maximum permissible winding temperature of the motor.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>4 (Class F)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
</table>
</div>

<span id="page-194"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Parameter Number:</strong></td><td>1010</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>1</td><td>Class A</td><td>The fault level is set according to the requirements for insulation class A, based on the configured ambient temperature.</td></tr>
<tr><td>2</td><td>Class B</td><td>The fault level is set according to the requirements for insulation class B, based on the configured ambient temperature.</td></tr>
<tr><td>3</td><td>Class E</td><td>The fault level is set according to the requirements for insulation class E, based on the configured ambient temperature.</td></tr>
<tr><td>4</td><td>Class F</td><td>The fault level is set according to the requirements for insulation class F, based on the configured ambient temperature.</td></tr>
<tr><td>5</td><td>Class H</td><td>The fault level is set according to the requirements for insulation class H, based on the configured ambient temperature.</td></tr>
</table>
</div>

### P 5.2.4.4 Motor Duty Factor

Set the thermal duty factor of the motor. For example, if set to 130%, the motor reaches its nominal temperature at 130% of the rated motor current.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>100</td><td><strong>Parameter Type:</strong></td><td>Range (5 — 200)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1011</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.2.4.5 Zero-Speed Cooling Factor

Set the motor cooling factor at zero speed (standstill). The default value corresponds to a motor without external forced cooling. If the motor is equipped with an external cooling fan, this value must be increased accordingly.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>40</td><td><strong>Parameter Type:</strong></td><td>Range (1 — 150)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1012</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.2.4.6 Motor Thermal Time Constant

Set the motor thermal time constant. This value represents the time required for the motor temperature to reach approximately 63% of its final steady-state value following a step change in load.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>40</td><td><strong>Parameter Type:</strong></td><td>Range (1 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1013</td><td><strong>Unit:</strong></td><td>min</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.2.4.7 Estimated Motor Temperature Response

Set the drive response when the estimated motor temperature reaches the fault level. The fault level is determined by the configured motor insulation class.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (No response)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
</table>
</div>

<span id="page-195"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Parameter Number:</strong></td><td>1016</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>No response</td><td>The event is ignored.</td></tr>
<tr><td>1</td><td>Info</td><td>The event is logged in the event log.</td></tr>
<tr><td>3</td><td>Warning</td><td>The drive issues a warning.</td></tr>
<tr><td>9</td><td>Fault, ramp to coast</td><td>Issues a fault, ramps down, and coast.</td></tr>
<tr><td>10</td><td>Fault</td><td>The drive issues a fault and coasts the motor.</td></tr>
</table>
</div>

## 8.7.3.5 Group 5.2.6 Blocked Rotor Detection

Use the blocked rotor detection function to detect if the rotor is blocked by the application. This feature can protect the motor or application and identify if something is preventing the drive from ramping up the motor to the desired speed reference. If the motor is running in either torque or current limit for the set detection time, the blocked rotor function triggers an event. The function only is active in the speed range from 0 up to the set blocked rotor maximum speed.

### P 5.2.6.1 Blocked Rotor Response

Select how the drive responds when detecting a blocked rotor.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (No response)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2370</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>No response</td><td>The event is ignored.</td></tr>
<tr><td>3</td><td>Warning</td><td>The drive issues a warning.</td></tr>
<tr><td>1</td><td>Fault</td><td>The drive issues a fault and coasts the motor.</td></tr>
</table>
</div>

### P 5.2.6.2 Blocked Rotor Max. Speed

Set the maximum speed for checking for a blocked rotor.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>10</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 100)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2371</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.2.6.3 Blocked Rotor Detection Time

Set the duration that the rotor can be blocked before a response is triggered.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0.5</td><td><strong>Parameter Type:</strong></td><td>Range (0.1 — 100)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2372</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

<span id="page-196"></span>

## 8.7.3.6 Group 5.2.7 Lost Load Detection

### P 5.2.7.1 Lost-load Response

Select an action for the lost-load detection. The lost-load detection is active if the motor speed is above 15 Hz.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (No response)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>9072</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>No response</td><td>The event is ignored.</td></tr>
<tr><td>1</td><td>Info</td><td>The event is logged in the event log.</td></tr>
<tr><td>3</td><td>Warning</td><td>The drive issues a warning.</td></tr>
<tr><td>9</td><td>Fault, ramp to coast</td><td>Issues a fault, ramps down, and coast.</td></tr>
<tr><td>10</td><td>Fault</td><td>The drive issues a fault and coasts the motor.</td></tr>
</table>
</div>

### P 5.2.7.2 Lost-load Detection Torque Level

Set the minimum allowed torque level in % of nominal motor torque. The lost-load detection can be activated below the set level.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>10</td><td><strong>Parameter Type:</strong></td><td>Range (5 — 100)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>9070</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.2.7.3 Lost-load Detection Delay

Set the minimum duration that the torque has to be below the detection limit before activating the lost-load exception.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>10</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 600)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>9071</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## 8.7.3.7 Group 5.2.9 HMI Connection Loss

### P 5.2.9.1 HMI Connection Loss Response

Select the response after connection is lost to the control panel or PC tool while they are in control. The response occurs after the timeout defined with 5.2.9.2 HMI Connection Loss Delay. If Fault is selected, then the control place switches to REM when HMI connection loss happens.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>10 (Fault)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5420</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

<span id="page-197"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>No response</td><td>The event is ignored.</td></tr>
<tr><td>1</td><td>Info</td><td>The event is logged in the event log.</td></tr>
<tr><td>3</td><td>Warning</td><td>Event will raise a warning and be added to event history log.</td></tr>
<tr><td>9</td><td>Fault, ramp to coast</td><td>Issues a fault, ramps down, and coast.</td></tr>
<tr><td>10</td><td>Fault</td><td>The drive issues a fault and coasts the motor.</td></tr>
</table>
</div>

### P 5.2.9.2 HMI Connection Loss Delay

Set the delay before the selected response is triggered after the drive loses connection to control panel or PC tool.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>5</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 120)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5421</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## 8.7.3.8 Group 5.2.15 Live Zero

### P 5.2.15.2 Live Zero Response

Select the drive response to a missing input signal (live zero).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>3 (Warning)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4555</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>No Action</td><td>The event is ignored.</td></tr>
<tr><td>1</td><td>Info</td><td>The event is logged in the event log.</td></tr>
<tr><td>3</td><td>Warning</td><td>The drive issues a warning.</td></tr>
<tr><td>10</td><td>Fault</td><td>The drive issues a fault.</td></tr>
</table>
</div>

## 8.7.3.9 Group 5.2.16 Feedback Handling

### P 5.2.16.1 Failure Handling Response

Select the drive response to an encoder/resolver failure.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>10 (Coast)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4600</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

<span id="page-198"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>3</td><td>Switch to Open Loop and Continue</td><td>The drive switches to open loop operation and continues running.</td></tr>
<tr><td>9</td><td>Switch to Open Loop and Ramp to Stop</td><td>The drive switches to open loop operation and ramps down to stop.</td></tr>
<tr><td>10</td><td>Coast</td><td>The drive coasts the motor.</td></tr>
</table>
</div>
