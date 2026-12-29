# 6 Installation

## 6.1 Installation for System Modules with +BEF2

###### Prerequisites:

For motor connection, AC mains connection, and control wiring, follow the instructions for safe installation in the documentation shipped with the drive.

All wiring related to functional safety must be done on terminal block X33. See Figure 10 for the location of the terminals.

![](_img/p0031-06.png){width=682px}

**Figure 10: Functional Safety Terminals in the Modular Control Unit**

**Table 18: Functional Safety I/O Terminal (X33) Functions in System Modules**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numbering</strong></th><th><strong>Terminal name</strong></th><th><strong>Function</strong></th></tr>
<tr><td>41A<sup>(1)(1)</sup></td><td>24 V</td><td>+ 24 V DC Output</td></tr>
<tr><td>41B<sup>(1)</sup></td><td>24 V</td><td>+ 24 V DC Output</td></tr>
<tr><td>42</td><td>S.INA+</td><td>+ Safe Input Channel A</td></tr>
<tr><td>43</td><td>S.INB+</td><td>+ Safe Input Channel B</td></tr>
<tr><td>44</td><td>S.FB+</td><td>+ STO Feedback</td></tr>
<tr><td>45A<sup>(1)</sup></td><td>GND</td><td>0 V/GND</td></tr>
<tr><td>45B<sup>(1)</sup></td><td>GND</td><td>0 V/GND</td></tr>
<tr><td>46</td><td>S.INA-</td><td>- Safe Input Channel A</td></tr>
</table>
</div>

<span id="page-32"></span>

**Table 18: Functional Safety I/O Terminal (X33) Functions in System Modules -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numbering</strong></th><th><strong>Terminal name</strong></th><th><strong>Function</strong></th></tr>
<tr><td>47</td><td>S.INB-</td><td>- Safe Input Channel B</td></tr>
<tr><td>48</td><td>S.FB-</td><td>- STO Feedback</td></tr>
</table>
</div>

_1) Terminals 41A, 41B, 45A, and 45B have double pins to make connections easier._

Due to the galvanic isolation of the safe inputs, various connections and different polarities are possible in the wiring.

See <u>Figure 11 and Figure 13 for connection examples.</u>

Setups with the same voltage level on both channels (+24 V) are supported as well as setups with different voltage levels (+24 V and GND).

**NOTICE**

##### DANGEROUS VOLTAGE LEVEL

l To avoid stacking and drifting of voltages to a dangerous level, interconnect GND PELV of the drive and the external safety device.

![](_img/p0032-10.png){width=695px}

**Figure 11: STO Connection Example for System Modules with +BEF2 Using Same Polarity**

<span id="page-33"></span>

![](_img/p0033-01.png){width=682px}

**Figure 12: External Safety Device Connection Example for System Modules with +BEF2 Using Same Polarity**

![](_img/p0033-03.png){width=696px}

**Figure 13: STO Connection Example for System Modules with +BEF2 Using Different Polarities**

A Safety actuator

<span id="page-34"></span>

**NOTICE**

##### SWITCHING S.INA- OR S.INB- SIGNALS

When switching S.INA- or S.INB- signal, it is essential to conduct periodic tests to ensure compliance with EN IEC 61800-5-2. This practice is crucial to prevent the accumulation of potential sleeping faults within the safety input.

- To maintain the integrity of the safety system, periodic testing of the safety inputs, by requesting it, is required:

It is required for PL e or SIL 3 to conduct a functional test every 3 months to detect any failure or malfunction of the safety input.

It is required for PL d or SIL 2 to conduct a functional test every 12 months to detect any failure or malfunction of the safety input.

- Perform the tests by following the commissioning test sequence. For instructions, see <u>8.4 Commissioning Test for Safety Function STO and 8.5 Commissioning Test for Safety Function Safe Stop 1 Time-controlled (SS1-t). Refer to 10.4 Event List to</u> resolve any faults or warnings that occur during testing.

- If the S.INA- or S.INB- signals are always connected to the GND potential and are not switched, this periodic testing is not required by the drive.

<span id="page-35"></span>
