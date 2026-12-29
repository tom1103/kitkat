# 5.7.6 5-6* Pulse Outputs

Parameters for configuring the scaling and output functions of pulse outputs. The pulse outputs are designated to terminal 27 or 29. Select terminal 27 output in parameter 5-01 Terminal 27 Mode and terminal 29 in parameter 5-02 Terminal 29 Mode.

<span id="page-180"></span>

![](../../_img/p0180-01.png){width=683px}

**Figure 61: Pulse Output**

## 5-60 Terminal 27 Pulse Output Variable

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] No operation</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>No operation</td><td>Select the display output for terminal 27.</td></tr>
<tr><td>[45]</td><td>Bus ctrl.</td><td></td></tr>
<tr><td>[48]</td><td>Bus ctrl., timeout</td><td></td></tr>
<tr><td>[51]</td><td>MCO controlled</td><td></td></tr>
<tr><td>[100]</td><td>Output freq. 0–100</td><td></td></tr>
<tr><td>[101]</td><td>Reference min–max</td><td></td></tr>
<tr><td>[102]</td><td>Feedback ±200%</td><td></td></tr>
<tr><td>[103]</td><td>Motor cur. 0–I MAX</td><td></td></tr>
<tr><td>[104]</td><td>Torque 0–T lim</td><td></td></tr>
<tr><td>[105]</td><td>Torque 0–T nom</td><td></td></tr>
<tr><td>[106]</td><td>Power 0–P nom</td><td></td></tr>
<tr><td>[107]</td><td>Speed 0–HighLim</td><td></td></tr>
<tr><td>[108]</td><td>Torque ±160%</td><td></td></tr>
<tr><td>[109]</td><td>Out frq 0–FMAX</td><td></td></tr>
<tr><td>[113]</td><td>Ext. closed loop 1</td><td></td></tr>
<tr><td>[114]</td><td>Ext. closed loop 2</td><td></td></tr>
<tr><td>[115]</td><td>Ext. closed loop 3</td><td></td></tr>
<tr><td>[116]</td><td>Cascade reference</td><td></td></tr>
</table>
</div>

![](../../_img/p0180-05.png){width=362px}

## 5-62 Pulse Output Max Freq #27

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>5000 Hz</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 32000 Hz</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
</table>
</div>

<span id="page-181"></span>

Set the maximum frequency for terminal 27 corresponding to the output variable selected in parameter 5-60 Terminal 27 Pulse Output Variable.

## 5-63 Terminal 29 Pulse Output Variable

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] No operation</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>No operation</td><td>Select the display output for terminal 27.</td></tr>
<tr><td>[45]</td><td>Bus ctrl.</td><td>Control the digital outputs via bus. The state of the output is set in parameter 5-90 Digital &amp; Relay Bus Control. The output state is retained if a bus timeout occurs.</td></tr>
<tr><td>[48]</td><td>Bus ctrl., timeout</td><td></td></tr>
<tr><td>[51]</td><td>MCO controlled</td><td></td></tr>
<tr><td>[100]</td><td>Output freq. 0–100</td><td></td></tr>
<tr><td>[101]</td><td>Reference min–max</td><td></td></tr>
<tr><td>[102]</td><td>Feedback ±200%</td><td></td></tr>
<tr><td>[103]</td><td>Motor cur. 0–I MAX</td><td></td></tr>
<tr><td>[104]</td><td>Torque 0–T lim</td><td></td></tr>
<tr><td>[105]</td><td>Torque 0–T nom</td><td></td></tr>
<tr><td>[106]</td><td>Power 0–P nom</td><td></td></tr>
<tr><td>[107]</td><td>Speed 0–HighLim</td><td></td></tr>
<tr><td>[108]</td><td>Torque ±160%</td><td></td></tr>
<tr><td>[109]</td><td>Out frq 0–FMAX</td><td></td></tr>
<tr><td>[113]</td><td>Ext. closed loop 1</td><td></td></tr>
<tr><td>[114]</td><td>Ext. closed loop 2</td><td></td></tr>
<tr><td>[115]</td><td>Ext. closed loop 3</td><td></td></tr>
<tr><td>[116]</td><td>Cascade reference</td><td></td></tr>
</table>
</div>

## 5-65 Pulse Output Max Freq #29

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>5000 Hz</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 32000 Hz</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the maximum frequency for terminal 27 corresponding to the output variable selected in parameter 5-60 Terminal 27 Pulse Output Variable.

## 5-66 Terminal X30/6 Pulse Output Variable

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] No operation</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
</table>
</div>

<span id="page-182"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>No operation</td><td>Select the display output for terminal 27.</td></tr>
<tr><td>[45]</td><td>Bus ctrl.</td><td>Control the digital outputs via bus. The state of the output is set in parameter 5-90 Digital &amp; Relay Bus Control. The output state is retained if a bus timeout occurs.</td></tr>
<tr><td>[48]</td><td>Bus ctrl., timeout</td><td></td></tr>
<tr><td>[51]</td><td>MCO controlled</td><td></td></tr>
<tr><td>[100]</td><td>Output freq. 0–100</td><td></td></tr>
<tr><td>[101]</td><td>Reference min–max</td><td></td></tr>
<tr><td>[102]</td><td>Feedback ±200%</td><td></td></tr>
<tr><td>[103]</td><td>Motor cur. 0–I MAX</td><td></td></tr>
<tr><td>[104]</td><td>Torque 0–T lim</td><td></td></tr>
<tr><td>[105]</td><td>Torque 0–T nom</td><td></td></tr>
<tr><td>[106]</td><td>Power 0–P nom</td><td></td></tr>
<tr><td>[107]</td><td>Speed 0–HighLim</td><td></td></tr>
<tr><td>[108]</td><td>Torque ±160%</td><td></td></tr>
<tr><td>[109]</td><td>Out frq. 0–FMAX</td><td></td></tr>
<tr><td>[113]</td><td>Ext. closed loop 1</td><td></td></tr>
<tr><td>[114]</td><td>Ext. closed loop 2</td><td></td></tr>
<tr><td>[115]</td><td>Ext. closed loop 3</td><td></td></tr>
<tr><td>[116]</td><td>Cascade reference</td><td></td></tr>
</table>
</div>

## 5-68 Pulse Output Max Freq #30/6

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>5000 Hz</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 32000 Hz</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the maximum frequency for terminal 27 corresponding to the output variable selected in parameter 5-60 Terminal 27 Pulse Output Variable.
