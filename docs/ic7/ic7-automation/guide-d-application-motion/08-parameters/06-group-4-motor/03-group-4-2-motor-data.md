# 8.6.3 Group 4.2 Motor Data

## 8.6.3.1 Group 4.2.1 General Settings

### P 4.2.1.1 Motor Type

Select the motor type.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Induction Motor)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>407</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Induction Motor</td><td>Asynchronous Induction Motor.</td></tr>
<tr><td>1</td><td>Permanent Magnet Motor</td><td>Permanent Magnet Synchronous Motor.</td></tr>
<tr><td>2</td><td>Sync. Reluctance Motor</td><td>Synchronous reluctance motor.</td></tr>
</table>
</div>

NOTE: If the motor type is a PM-assisted synchronous reluctance motor, select [1] Permanent Magnet Motor.

### P 4.2.1.2 Number of Pole Pairs

Set the number of pole pairs. For example, a 4-pole motor is set as 2 pole pairs.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>2</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 65535)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>406</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

The synchronous speed of a motor can be calculated when the supply frequency and number of pole pairs are known. The formula to calculate the synchronous speed of the motor (ns) with supply frequency (f) and number of pole pairs (p) is as follows:

ns=<sup>60×</sup><sup>_f_</sup> [RPM] _p_

<span id="page-155"></span>

![](../../_img/p0155-01.png){width=682px}

**Figure 112: Two Inductors in 1 Phase Connected in Series to A) 2 Poles B) 4 Poles**

While the frequency is determined by the grid or the drive, the number of poles is determined by the way the stator inductors are connected. Pole pairs (p) or pole number and synchronous motor speed lists the number of poles corresponding to synchronous speed (n0) at 50 Hz and 60 Hz supply.

**Table 88: Number of Pole Pairs (p) and Nominal Speed (~nn) for Motors @ 50 Hz and 60 Hz**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Number of pole pairs (p)</strong></th><th><strong>~nn @ 50 Hz</strong></th><th><strong>~nn @ 60 Hz</strong></th></tr>
<tr><td>1</td><td>2700–2880</td><td>3250–3460</td></tr>
<tr><td>2</td><td>1350–1450</td><td>1625–1730</td></tr>
<tr><td>3</td><td>700–960</td><td>840–1153</td></tr>
</table>
</div>

**Table 89: Pole Pairs (p) or Pole Number and Synchronous Motor Speed**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Number of pole pairs (p)</strong></th><th><strong>1</strong></th><th><strong>2</strong></th><th><strong>3</strong></th><th><strong>4</strong></th><th><strong>6</strong></th></tr>
<tr><td>Number of poles</td><td>2</td><td>4</td><td>6</td><td>8</td><td>12</td></tr>
<tr><td>50 Hz supply</td><td>3000</td><td>1500</td><td>1000</td><td>750</td><td>500</td></tr>
<tr><td>60 Hz supply</td><td>3600</td><td>1800</td><td>1200</td><td>900</td><td>600</td></tr>
</table>
</div>

The dependency of the motor’s synchronous speed ns in RPM of the frequency f of the power supply in Hz (parameter 1.1.1 Grid Frequency) and the number of pole pairs in parameter 4.2.1.2 Number of Pole Pairs is provided by the earlier formula.

For example, for a motor with 2 pole pairs (4 poles) and a frequency of the power supply of 50 Hz, the synchronous speed of the motor is:

ns=<sup>60×</sup><sup>_f_</sup> [RPM] = 1500 RPM _p_

### P 4.2.1.3 AMA Mode

Select the Automatic Motor Adaptation (AMA) mode. If motor type was set to induction motor, the results of the measurement can be seen under the menu Induction Motor. If motor type was set to either permanent magnet motor or synchronous reluctance motor, the result can be seen under the menu Synchronous Motor.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Off)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>420</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

<span id="page-156"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Off</td><td>AMA is disabled for normal operation.</td></tr>
<tr><td>3</td><td>Motor Data</td><td>The next start command initiates measurement of the motor data.</td></tr>
<tr><td>4</td><td>Reduced Motor Data (Rs)</td><td>The next start command initiates a measurement of the motor stator resistance - Rs. This method also works if a sine-wave filter is connected between the motor and drive.</td></tr>
</table>
</div>

Automatic Motor Adaptation (AMA) is an automated test procedure providing an optimization of the motor parameters for improved shaft performance. The measurement is performed based on the motor product label data in parameter group 4.2.2 Motor Nameplate Data. The motor-type-specific parameters in parameter group 4.2.3 Induction Motor or parameter group 4.2.4 Permanent Magnet Motor are recalculated and used to fine-tune the motor control algorithm. Running the AMA procedure also maximizes the automatic energy optimization (AEO) feature of the drive. AMA also allows the automatic detection of the motor type based on the product label data.

- The AMA must be run on a cold motor. Running the AMA multiple times also increases the motor temperature.

- The AMA must be conducted with the motor at standstill.

- Avoid generating external torque during AMA.

- The Motor Data mode (selection 3) cannot be run with a sine-wave filter connected. The Reduced Motor Data (Rs) mode (selection 4) can be run with a sine-filter connected.

- Uncoupling the load from the motor is not needed.

- The duration of the AMA depends on the power rating of the motor.

- Changing the product label data in parameter group 4.2.2 Motor Nameplate Data also modifies the data in the parameter group 4.2.3 Induction Motor or 4.2.4 Permanent Magnet Motor.

NOTE: The parameter automatically switches back to Off after the AMA has been performed.

### P 4.2.1.4 Rs Measurement at start

Determine when a Rs measurement is performed.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Off)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>432</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Off</td><td>Select this setting to disable Rs measurement. To reset the triggering, this setting must be selected in between the other methods.</td></tr>
<tr><td>1</td><td>First start after power on</td><td>Select performing a Rs measurement at the first start after the drive is powered on.</td></tr>
<tr><td>2</td><td>Every start</td><td>A Rs measurement is performed before every start.</td></tr>
<tr><td>3</td><td>First start with store</td><td>Enable performing a Rs measurement at the first start. The measurement is stored.</td></tr>
</table>
</div>

Use Rs measurement at start to measure the resistance of the stator (Rs) before motor start, for induction and permanent magnet motors running FVC+. For induction motors, the rotor resistance (Rr) is also provided.

<span id="page-157"></span>

Accurate motor parameters are important for optimum motor performance, and measuring resistances before starting the motor can help compensate for variation caused by changes in motor operating temperature.

It is important that the shaft is not rotating when the measurement is made. If it cannot be guaranteed, use DC hold to stop the shaft before start.

### P 4.2.1.5 Motor Cable Length

Set the motor cable length.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>100</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 10000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>425</td><td><strong>Unit:</strong></td><td>m</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

In some products, depending on the EMC configuration, this parameter may adjust the allowable switching frequency automatically to achieve optimum performance of the drive system.

Depending on whether metric or imperial units are in use, give the value for the parameter in either meters (m) or feet (ft). The value range is different with the different units.

### P 4.2.1.6 Output Phase Sequence

Set the output phase sequence. This function virtually swaps the output phases, which can be used to change the direction of motor rotation without having to physically rewire motor cables.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (UVW)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>431</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>UVW</td><td>Select the normal phase sequence.</td></tr>
<tr><td>1</td><td>WVU</td><td>Select the reverse phase sequence.</td></tr>
</table>
</div>

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

## 8.6.3.2 Group 4.2.2 Motor Nameplate Data

These parameters allow the setting of motor nameplate data.

Often, permanent magnet motors have torque but not power given on the motor nameplate. For those motors, set the speed and torque product label settings, then the system calculates the power value. The system also calculates the torque value for asynchronous motors, when the power and speed values are set.

When a higher priority parameter is set, the value of the lower priority parameter is calculated by the system. The parameters have the following priority order:

1. Nominal Power

2. Nominal Speed

3. Nominal Torque

To calculate the nominal torque of the motor, first set nominal power and then nominal speed.

To calculate nominal power of the motor, first set nominal speed and then nominal torque.

<span id="page-158"></span>

### P 4.2.2.1 Nominal Power

Set the nominal motor shaft power.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>5.50</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>405</td><td><strong>Unit:</strong></td><td>kW</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

### P 4.2.2.2 Nominal Current

Set the nominal motor current.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>11.5</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>400</td><td><strong>Unit:</strong></td><td>A</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

### P 4.2.2.3 Nominal Speed

Set the nominal motor shaft speed.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1450</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 100000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>402</td><td><strong>Unit:</strong></td><td>rpm</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

### P 4.2.2.4 Nominal Frequency

Set the nominal motor frequency.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>50</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 2000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>403</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

### P 4.2.2.5 Nominal Voltage

Set the nominal motor voltage.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>400</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>401</td><td><strong>Unit:</strong></td><td>V</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

### P 4.2.2.6 Nominal Torque

Set the nominal torque from the nameplate of the motor.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>52521.13</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>9951</td><td><strong>Unit:</strong></td><td>NomTorqueSI</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

## 8.6.3.3 Group 4.2.3 Induction Motor

### P 4.2.3.1 Stator Resistance Rs

Set the motor stator resistance. Overwritten by AMA.

<span id="page-159"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1.21</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>408</td><td><strong>Unit:</strong></td><td>Ω</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

### P 4.2.3.2 Rotor Resistance Rr

Set the motor rotor resistance. Overwritten by AMA.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0.79</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>409</td><td><strong>Unit:</strong></td><td>Ω</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

Use any of the following methods for setting Rr:

- Run an AMA on a cold motor. The drive measures the value from the motor. All compensations are reset to 100%.

- Enter the Rr value manually. Obtain the value from the motor supplier.

- Use the Rr default setting. The drive establishes the setting based on the motor nameplate data.

### P 4.2.3.3 Iron Loss Resistance Rfe

Set the motor iron-loss equivalent resistance.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>874</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 11000000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>413</td><td><strong>Unit:</strong></td><td>Ω</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

The RFe value cannot be found by performing an AMA. The RFe value is especially important in torque control applications. If RFe is unknown, make sure to keep the default setting of the parameter.

### P 4.2.3.4 Stator Leakage Reactance Xls

Set the motor stator leakage reactance. Overwritten by AMA.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0.03</td><td><strong>Parameter Type:</strong></td><td>Range (0.00 — 62.83)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>440</td><td><strong>Unit:</strong></td><td>Ω</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

Use any of the following methods for setting Xls:

- Run an AMA on a cold motor. The drive measures the value from the motor.

- Enter the Xls value manually. Obtain the value from the motor supplier.

- Use the Xls default setting. The drive establishes the setting based on the motor nameplate data.

### P 4.2.3.5 Rotor Leakage Reactance Xlr

Set the motor rotor leakage reactance. Overwritten by AMA.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0.03</td><td><strong>Parameter Type:</strong></td><td>Range (0.00 — 62.83)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>441</td><td><strong>Unit:</strong></td><td>Ω</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

Use any of the following methods to set Xlr:

- Run an AMA on a cold motor. The drive measures the value from the motor.

<span id="page-160"></span>

- Enter the Xlr value manually. Obtain the value from the motor supplier.

- Use the Xlr default setting. The drive establishes the setting based on the motor nameplate data.

### P 4.2.3.6 Magnetizing Reactance Xm

Set the motor magnetizing reactance. Overwritten by AMA.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0.94</td><td><strong>Parameter Type:</strong></td><td>Range (0.00 — 62.83)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>442</td><td><strong>Unit:</strong></td><td>Ω</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

## 8.6.3.4 Group 4.2.4 Synchronous Motor

### P 4.2.4.1 Back EMF

Set the stator nominal induced voltage (back-EMF voltage) when running at 1000 RPM (line-to-line RMS). Overwritten by AMA.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>190</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 10000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>415</td><td><strong>Unit:</strong></td><td>V</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

### P 4.2.4.2 Stator Resistance Rs

Set the motor stator resistance. Overwritten by AMA.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1.21</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>408</td><td><strong>Unit:</strong></td><td>Ω</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

### P 4.2.4.3 d-axis Inductance Ld

Set the motor non-saturated d-axis inductance. Overwritten by AMA.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>23.00</td><td><strong>Parameter Type:</strong></td><td>Range (0.00 — 1000.00)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>417</td><td><strong>Unit:</strong></td><td>mH</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

### P 4.2.4.4 d-axis Inductance Ld-Sat

Set the motor saturated d-axis inductance. Overwritten by AMA.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>23.00</td><td><strong>Parameter Type:</strong></td><td>Range (0.00 — 1000.00)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>418</td><td><strong>Unit:</strong></td><td>mH</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

### P 4.2.4.5 Ld Saturation Point

Set the point (in % of nominal motor current) at which the Ld inductance saturates (average of non-saturated and saturated). Overwritten by AMA.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>100</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 300)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>426</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

![](../../_img/p0160-22.png){width=701px}

<span id="page-161"></span>

### P 4.2.4.6 q-axis Inductance Lq

Set the motor non-saturated q-axis inductance. Overwritten by AMA.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>85.00</td><td><strong>Parameter Type:</strong></td><td>Range (0.00 — 1000.00)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>427</td><td><strong>Unit:</strong></td><td>mH</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

### P 4.2.4.7 q-axis Inductance Lq-Sat

Set the motor saturated q-axis inductance. Overwritten by AMA.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>85.00</td><td><strong>Parameter Type:</strong></td><td>Range (0.00 — 1000.00)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>422</td><td><strong>Unit:</strong></td><td>mH</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

### P 4.2.4.8 Lq Saturation Point

Set the point (in % of nominal motor current) at which the Lq inductance saturates (average of non-saturated and saturated). Overwritten by AMA.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>100</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 300)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>424</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>
