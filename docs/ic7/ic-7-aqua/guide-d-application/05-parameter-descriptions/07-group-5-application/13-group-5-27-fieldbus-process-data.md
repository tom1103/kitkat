# Group 5.27 Fieldbus Process Data

## Group 5.27.1 Fieldbus Process Data Status

### P 5.27.1.42 Fieldbus Control Word

Shows the profile specific fieldbus control word.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1335</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>WORD</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The fieldbus control word is either the PROFIdrive control word or the iC Speed control word described in <u>Control Word. The fieldbus</u> profile is selected with parameter 10.3.1.2 Fieldbus Profile.

### P 5.27.1.43 Fieldbus Speed Reference 1

Shows the fieldbus speed reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (-32768 — 32767)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1339</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>INT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.27.1.50 Fieldbus Status Word

Shows the profile specific fieldbus status word.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1307</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>WORD</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

The fieldbus status word is either the PROFIdrive status word or the iC Speed status word described in <u>Status Word. The fieldbus profile</u> is selected with parameter 10.3.1.2 Fieldbus Profile.

### P 5.27.1.51 Actual Motor Speed

Shows the actual motor speed.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (-32768 — 32767)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1308</td><td><strong>Unit:</strong></td><td>–</td></tr>
</table>
</div>

![](../../_img/p0213-22.png){width=720px}

<span id="page-214"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data Type:</strong></td><td>INT</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

### P 5.27.1.54 Fieldbus Speed Reference

Shows the fieldbus speed reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (-1000 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1345</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.27.1.89 Fieldbus Control Word 2

Shows the fieldbus control word 2.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1347</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>WORD</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The fieldbus control and status words are freely configurable, and specific features can be assigned to the bits.

### P 5.27.1.90 Fieldbus Status Word 2

Shows the profile specific fieldbus status word 2.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1344</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>WORD</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

The fieldbus control and status words are freely configurable, and specific features can be assigned to the bits.

### P 5.27.1.100 Fieldbus Process Reference

Shows the fieldbus process reference used in the process controller.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (-32768 — 32767)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6046</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>INT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>
