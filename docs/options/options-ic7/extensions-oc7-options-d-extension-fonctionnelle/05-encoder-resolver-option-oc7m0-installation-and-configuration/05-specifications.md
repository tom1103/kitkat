# 5.5 Specifications

**NOTICE**

Voltage can be up to 24 V. Setting the voltage too high can damage the connected encoder.

The voltage is configured in parameter 9.4.3 Encoder Supply Voltage. For details, refer to 5.8.3 <u>Configuration (Menu Index 9.4).</u>

<span id="page-21"></span>

**Table 11: Electrical Specifications for Encoder/Resolver Option OC7M0**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Encoder supply voltage [V DC]</strong></th><th><strong>Maximum current [mA]</strong></th></tr>
<tr><td>24</td><td>125</td></tr>
<tr><td>15</td><td>150</td></tr>
<tr><td>12</td><td>150</td></tr>
<tr><td>8</td><td>225</td></tr>
<tr><td>5</td><td>300</td></tr>
</table>
</div>

If the available power is insufficient, it is possible to use an external power supply for the encoder.

**Table 12: Device Type Specifications**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Device type</strong></th><th colspan="2"><strong>Specifications</strong></th><th rowspan="2"><strong>Additional information</strong></th></tr>
<tr><td><strong>Data</strong></td><td><strong>Value</strong></td></tr>
<tr><td rowspan="3">TTL (A, B, Z)</td><td>Signal level</td><td>0–5 V</td><td rowspan="6">Differential signals are preferred, but single signals are also supported. For single signals, the trigger threshold is 0.33– 0.4 times the encoder supply voltage.</td></tr>
<tr><td>Maximum resolution</td><td>65535</td></tr>
<tr><td>Maximum frequency</td><td>750 kHz</td></tr>
<tr><td rowspan="3">HTL (A, B, Z)</td><td>Signal level</td><td>0–24 V</td></tr>
<tr><td>Maximum resolution</td><td>65535</td></tr>
<tr><td>Maximum frequency</td><td>500 kHz</td></tr>
<tr><td rowspan="3">SinCos</td><td>Signal level</td><td>1 V peak-peak</td><td rowspan="3">–</td></tr>
<tr><td>Maximum resolution</td><td>65535</td></tr>
<tr><td>Maximum frequency</td><td>750 kHz</td></tr>
<tr><td rowspan="3">SSI</td><td>Maximum resolution</td><td>32 bit</td><td rowspan="3">–</td></tr>
<tr><td>Maximum data length</td><td>64 bit</td></tr>
<tr><td>Maximum clock frequency</td><td>2 MHz</td></tr>
<tr><td rowspan="3">EnDat</td><td>Maximum resolution</td><td>32 bit</td><td rowspan="3">Both EnDat 2.1 and EnDat 2.2 are supported.</td></tr>
<tr><td>Maximum data length</td><td>64 bit</td></tr>
<tr><td>Maximum clock frequency</td><td>8.33 MHz</td></tr>
<tr><td rowspan="3">HIPERFACE DSL®</td><td>Maximum resolution</td><td>32 bit</td><td rowspan="3">–</td></tr>
<tr><td>Maximum data length</td><td>64 bit</td></tr>
<tr><td>Baud rate</td><td>10 Mbps</td></tr>
<tr><td rowspan="3">BiSS</td><td>Maximum resolution</td><td>32 bit</td><td rowspan="3">BiSS C is supported.</td></tr>
<tr><td>Maximum data length</td><td>64 bit</td></tr>
<tr><td>Maximum clock frequency</td><td>8.33 MHz</td></tr>
<tr><td rowspan="5">Resolver</td><td>Excitation voltage</td><td>2–8 Vrms</td><td rowspan="5"></td></tr>
<tr><td>Excitation frequency</td><td>2–20 kHz</td></tr>
<tr><td>Maximum number of poles</td><td>254</td></tr>
<tr><td>Maximum input voltage</td><td>7 Vpeak</td></tr>
<tr><td>Maximum load</td><td>100 mArms</td></tr>
</table>
</div>

<span id="page-22"></span>

**Table 12: Device Type Specifications -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Device type</strong></th><th colspan="2"><strong>Specifications</strong></th><th rowspan="2"><strong>Additional information</strong></th></tr>
<tr><td><strong>Data</strong></td><td><strong>Value</strong></td></tr>
<tr><td rowspan="4">Encoder simulation (TTL Output)</td><td>Voltage level</td><td>Minimum: 1.5 V Typical: 2 V differential</td><td rowspan="4">–</td></tr>
<tr><td>Maximum resolution</td><td>65535</td></tr>
<tr><td>Maximum frequency</td><td>750 kHz</td></tr>
<tr><td>Maximum load</td><td>60 mA</td></tr>
</table>
</div>

**Table 13: Cable Specifications for Encoder/Resolver Option OC7M0**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Cable type</strong></th><th><strong>Cross-section [mm<sup>2</sup> (AWG)]</strong></th><th><strong>Minimum stripping length [mm (in)]</strong></th></tr>
<tr><td>Flexible/rigid wire without cable end sleeves</td><td>0.2–1.5 (26–16)</td><td rowspan="2">10 (0.4)</td></tr>
<tr><td>Flexible wire with cable end sleeves with collar</td><td>0.2–0.75 (26–18)</td></tr>
</table>
</div>

A standard RS485 interface supports cable lengths up to 1200 m (3940 ft) depending on signal frequency and cable type. Consult the documentation for the respective encoder or resolver for details on the allowed cable length.
