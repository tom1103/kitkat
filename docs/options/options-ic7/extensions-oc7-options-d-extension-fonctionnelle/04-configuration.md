# 4 Configuration

## 4.1 Overview

The parameters related to functional extensions are in parameter group 9, called I/O. Parameters are dependent on the mounting and appear in the parameter menu after the functional extension has been mounted and wired.

## 4.2 Option Slot Addressing in Systems with Integrated Control

Functional extension options are positioned in the physical slots A, B, C, D, or E, depending on the drive frame as shown in Figure 3. When referred to in the software, the option uses a different name for the software address. The 1st slot position with an installed option is always addressed as 2.01, the 2nd position as 2.02, and so on, regardless of which option slot the 1st option is installed in.

**Table 3: Physical Option Slot and Its Software Address in Systems with Integrated Control**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Slots</strong></th><th colspan="4"><strong>Software address</strong></th></tr>
<tr><td><strong>2.01</strong></td><td><strong>2.02</strong></td><td><strong>2.03</strong></td><td><strong>2.04</strong></td></tr>
<tr><td>A</td><td>A (2.01)</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>C</td><td>C (2.01)</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>AB</td><td>A (2.01)</td><td>B (2.02)</td><td>–</td><td>–</td></tr>
<tr><td>AC</td><td>A (2.01)</td><td>C (2.02)</td><td>–</td><td>–</td></tr>
<tr><td>CD</td><td>C (2.01)</td><td>D (2.02)</td><td>–</td><td>–</td></tr>
<tr><td>ABC</td><td>A (2.01)</td><td>B (2.02)</td><td>C (2.03)</td><td>–</td></tr>
<tr><td>ACD</td><td>A (2.01)</td><td>C (2.02)</td><td>D (2.03)</td><td>–</td></tr>
<tr><td>CDE</td><td>C (2.01)</td><td>D (2.02)</td><td>E (2.03)</td><td>–</td></tr>
<tr><td>ACDE</td><td>A (2.01)</td><td>C (2.02)</td><td>D (2.03)</td><td>E (2.04)</td></tr>
</table>
</div>

<span id="page-14"></span>

![](_img/p0014-01.png){width=682px}

**Figure 3: Option Slot Locations in iC7 Frequency Converters**

## 4.3 Option Slot Addressing in Systems with Modular Control Unit

The physical slots 1 and 2 on the modular control unit are reserved for default control unit components. Functional extension options are positioned in the physical slots A–H as shown in Figure 4.

<span id="page-15"></span>

When referred to in the software, the option uses a different name for the software address. The 1st slot position with an installed option is always addressed as 201, the 2nd position as 202, and so on, regardless of which option slot the 1st option is installed in. Software address 101 is reserved for default control unit components.

**Table 4: Physical Option Slot and Its Software Address in Systems with Modular Control Unit**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Software address</strong></td><td>101</td><td>101</td><td>201</td><td>202</td><td>203</td><td>204</td><td>205</td><td>206</td><td>207</td><td>208</td></tr>
<tr><td><strong>Slot</strong></td><td>1</td><td>2</td><td>A</td><td>B</td><td>C</td><td>D</td><td>E</td><td>F</td><td>G</td><td>H</td></tr>
</table>
</div>

**Figure 4: Option Slot Locations in Systems with Modular Control Unit**

<span id="page-16"></span>
