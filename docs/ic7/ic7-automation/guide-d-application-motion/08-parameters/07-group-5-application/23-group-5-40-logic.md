# 8.7.23 Group 5.40 Logic

## 8.7.23.1 Group 5.40.1 Logic Status

### P 5.40.1.1 Logic Running Mode

Select the running mode for Logic.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>2 (Disabled)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>21091</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Running</td><td>Logic is in execution mode.</td></tr>
<tr><td>1</td><td>Programming</td><td>Logic is in programming mode.</td></tr>
<tr><td>2</td><td>Disabled</td><td>Logic is disabled.</td></tr>
</table>
</div>

### P 5.40.1.2 Logic State

Shows the current active state in Logic.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>21094</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>No State</td><td>No state active.</td></tr>
<tr><td>1</td><td>State 1</td><td>State 1 active.</td></tr>
</table>
</div>

![](../../_img/p0324-19.png){width=701px}

<span id="page-325"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>2</td><td>State 2</td><td>State 2 active.</td></tr>
<tr><td>3</td><td>State 3</td><td>State 3 active.</td></tr>
<tr><td>4</td><td>State 4</td><td>State 4 active.</td></tr>
<tr><td>5</td><td>State 5</td><td>State 5 active.</td></tr>
</table>
</div>

### P 5.40.1.3 Logic Time In Current State

Shows the time that the current state in Logic has been active.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 36000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>21095</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.40.1.10 Logic Speed Reference

Shows Logic speed reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (-1000 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>21110</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.40.1.11 Logic Torque Reference

Shows Logic torque reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (-300 — 300)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>21111</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.40.1.13 Logic Position Reference

Shows Logic position reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (-2147483648 — 2147483647)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>21113</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>DINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## 8.7.23.2 Group 5.40.2 User Parameters

### P 5.40.2.1 Logic User Parameter 1

User parameter providing user configurability for Logic. The value is retained across power cycles.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (-30000000 — 30000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>380</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

P 5.40.2.2 Logic User Parameter 2

<span id="page-326"></span>

User parameter providing user configurability for Logic. The value is retained across power cycles.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (-30000000 — 30000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>381</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 5.40.2.3 Logic User Parameter 3

User parameter providing user configurability for Logic. The value is retained across power cycles.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (-30000000 — 30000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>382</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 5.40.2.4 Logic User Parameter 4

User parameter providing user configurability for Logic. The value is retained across power cycles.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (-30000000 — 30000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>383</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 5.40.2.5 Logic User Parameter 5

User parameter providing user configurability for Logic. The value is retained across power cycles.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (-30000000 — 30000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>384</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 5.40.2.6 Logic User Parameter 6

User parameter providing user configurability for Logic. The value is retained across power cycles.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (-30000000 — 30000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>385</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 5.40.2.7 Logic User Parameter 7

User parameter providing user configurability for Logic. The value is retained across power cycles.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (-30000000 — 30000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>386</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 5.40.2.8 Logic User Parameter 8

User parameter providing user configurability for Logic. The value is retained across power cycles.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (-30000000 — 30000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>387</td><td><strong>Unit:</strong></td><td>–</td></tr>
</table>
</div>

![](../../_img/p0326-21.png){width=701px}

<span id="page-327"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 5.40.2.10 Logic Process Input 1

User parameter providing input to Logic from Fieldbus. The value is not retained across power cycles.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (-30000000 — 30000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>360</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 5.40.2.11 Logic Process Input 2

User parameter providing input to Logic from Fieldbus. The value is not retained across power cycles.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (-30000000 — 30000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>361</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 5.40.2.12 Logic Process Input 3

User parameter providing input to Logic from Fieldbus. The value is not retained across power cycles.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (-30000000 — 30000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>362</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 5.40.2.13 Logic Process Input 4

User parameter providing input to Logic from Fieldbus. The value is not retained across power cycles.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (-30000000 — 30000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>363</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 5.40.2.20 Logic Process Output 1

User parameter providing output from Logic to Fieldbus. The value is not retained across power cycles.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (-30000000 — 30000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>370</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 5.40.2.21 Logic Process Output 2

User parameter providing output from Logic to Fieldbus. The value is not retained across power cycles.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (-30000000 — 30000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>371</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 5.40.2.22 Logic Process Output 3

<span id="page-328"></span>

User parameter providing output from Logic to Fieldbus. The value is not retained across power cycles.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (-30000000 — 30000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>372</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 5.40.2.23 Logic Process Output 4

User parameter providing output from Logic to Fieldbus. The value is not retained across power cycles.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (-30000000 — 30000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>373</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>
