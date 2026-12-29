# Group 4 Motor

## Motor Overview

This parameter group contains parameters for configuring the motor, motor control, and motor protection.

<span id="page-121"></span>

## Group 4.1 Motor Status

#### P 4.1.1 Motor Current

Shows the actual motor current.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (0 — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>9000</td><td><strong>Unit:</strong></td><td>A</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

#### P 4.1.2 Relative Motor Current

Shows the actual motor current in % of the nominal motor current.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 200)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>9001</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

#### P 4.1.3 U-phase RMS Current

Shows the U-phase RMS current.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (0 — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>9020</td><td><strong>Unit:</strong></td><td>A</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

#### P 4.1.4 V-phase RMS Current

Shows the V-phase RMS current.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (0 — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>9021</td><td><strong>Unit:</strong></td><td>A</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

#### P 4.1.5 W-phase RMS Current

Shows the W-phase RMS current.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (0 — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>9022</td><td><strong>Unit:</strong></td><td>A</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

#### P 4.1.6 Motor Voltage

Shows the actual motor voltage.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (0 — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>9005</td><td><strong>Unit:</strong></td><td>V</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

#### P 4.1.7 Relative Motor Voltage

Shows the actual motor voltage in % of the nominal motor voltage.

<span id="page-122"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 200)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>9006</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

#### P 4.1.11 Motor Torque

Shows the actual motor torque.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (-10000000 — 10000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>9009</td><td><strong>Unit:</strong></td><td>Nm</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

#### P 4.1.12 Relative Motor Torque

Shows the motor torque in % of the nominal motor torque.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1708</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

#### P 4.1.13 Motor Shaft Power

Shows the actual power at the motor shaft.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>9008</td><td><strong>Unit:</strong></td><td>kW</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

#### P 4.1.14 Relative Motor Shaft Power

Shows the actual motor shaft power in % of the nominal motor shaft power.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (-300 — 300)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1707</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

#### P 4.1.15 Motor Electrical Power

Shows the actual motor power.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>9043</td><td><strong>Unit:</strong></td><td>kW</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

#### P 4.1.16 Motor Thermal Load (ETR)

Shows the estimated thermal load of the motor calculated by the ETR function.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 100)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2951</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

![](../_img/p0122-20.png){width=701px}

<span id="page-123"></span>

#### P 4.1.17 Motor Current Output

Select an output for the motor current signal. The scale of the signal is 0–100% of the nominal current.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2302</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 4.1.18 Motor Voltage Output

Select an output for the motor voltage signal. The scale of the signal is 0–100% of the nominal voltage.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2303</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 4.1.19 Absolute Motor Torque Output

Select an output for the motor torque signal. The scale of the signal is 0–100% of the absolute value of the nominal torque.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2306</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 4.1.20 Extended Motor Torque Output

Select an output for the motor torque signal. The scale of the signal is -200...200% of the nominal torque.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2310</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 4.1.21 Absolute Motor Speed Output

Select an output for the motor speed signal. The scale of the signal is 0–100% of the absolute value of the nominal speed.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2310</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 4.1.22 Extended Motor Speed Output

Select an output for the motor speed signal. The scale of the signal is -200...200% of the nominal speed.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2309</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 4.1.23 Motor Power Output

Select an output for the motor power signal. The scale of the signal is 0–100% of the nominal power.

**Default Value:** – **Parameter Type:** Selection

<span id="page-124"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Parameter Number:</strong></td><td>2305</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 4.1.24 AMA in progress

Shows the progress of the Automatic Motor Adaptation (AMA).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 100)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>429</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

#### P 4.1.25 Motor Shaft Power Filtered

Shows the filtered power at the motor shaft with a filter time of 1 second.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>9042</td><td><strong>Unit:</strong></td><td>kW</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

#### P 4.1.26 Motor Temperature

Shows the actual temperature of the motor.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (-300 — 300)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1630</td><td><strong>Unit:</strong></td><td>°C</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

## Group 4.2 Motor Data

### Group 4.2.1 General Settings

#### P 4.2.1.1 Motor Type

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

#### P 4.2.1.2 Number of Pole Pairs

Set the number of pole pairs. For example, a 4-pole motor is set as 2 pole pairs.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>2</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 65535)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>406</td><td><strong>Unit:</strong></td><td>–</td></tr>
</table>
</div>

<span id="page-125"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

The synchronous speed of a motor can be calculated when the supply frequency and number of pole pairs are known. The formula to calculate the synchronous speed of the motor (ns) with supply frequency (f) and number of pole pairs (p) is as follows:

![](../_img/p0125-03.png){width=682px}

**Figure 76: Two Inductors in 1 Phase Connected in Series to A) 2 Poles B) 4 Poles**

While the frequency is determined by the grid or the drive, the number of poles is determined by the way the stator inductors are connected. Pole pairs (p) or pole number and synchronous motor speed lists the number of poles corresponding to synchronous speed (n0) at 50 Hz and 60 Hz supply.

**Table 34: Number of Pole Pairs (p) and Nominal Speed (~nn) for Motors @ 50 Hz and 60 Hz**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Number of pole pairs (p)</strong></th><th><strong>~nn @ 50 Hz</strong></th><th><strong>~nn @ 60 Hz</strong></th></tr>
<tr><td>1</td><td>2700–2880</td><td>3250–3460</td></tr>
<tr><td>2</td><td>1350–1450</td><td>1625–1730</td></tr>
<tr><td>3</td><td>700–960</td><td>840–1153</td></tr>
</table>
</div>

**Table 35: Pole Pairs (p) or Pole Number and Synchronous Motor Speed**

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

#### P 4.2.1.3 AMA Mode

Select the Automatic Motor Adaptation (AMA) mode. If motor type was set to induction motor, the results of the measurement can be seen under the menu Induction Motor. If motor type was set to either permanent magnet motor or synchronous reluctance motor, the result can be seen under the menu Synchronous Motor.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Off)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>420</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

![](../_img/p0125-16.png){width=720px}

<span id="page-126"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Off</td><td>AMA is disabled for normal operation.</td></tr>
<tr><td>3</td><td>Motor Data</td><td>The next start command initiates measurement of the motor data.</td></tr>
<tr><td>4</td><td>Reduced Motor Data (Rs)</td><td>The next start command initiates a measurement of the motor stator resistance - Rs. This method also works if a sine-wave filter is connected between the motor and drive.</td></tr>
</table>
</div>

Automatic Motor Adaptation (AMA) is an automated test procedure providing an optimization of the motor parameters for improved shaft performance. The measurement is performed based on the motor product label data in parameter group 4.2.2 Motor Nameplate Data. The motor-type-specific parameters in parameter group 4.2.3 Induction Motor or parameter group 4.2.4 Synchronous Motor are recalculated and used to fine-tune the motor control algorithm. Running the AMA procedure also maximizes the automatic energy optimization (AEO) feature of the drive. AMA also allows the automatic detection of the motor type based on the product label data.

- The AMA must be run on a cold motor. Running the AMA multiple times also increases the motor temperature.

- The AMA must be conducted with the motor at standstill.

- Avoid generating external torque during AMA.

- The AMA cannot run with a sine-wave filter connected.

- Uncoupling the load from the motor is not needed.

- The duration of the AMA depends on the power rating of the motor.

- Changing the product label data in parameter group 4.2.2 Motor Nameplate Data also modifies the data in the parameter group 4.2.3 Induction Motor or 4.2.4 Synchronous Motor.

NOTE: The parameter automatically switches back to Off after the AMA has been performed.

#### P 4.2.1.5 Motor Cable Length

Set the motor cable length.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>100</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 10000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>425</td><td><strong>Unit:</strong></td><td>m</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

In some products, depending on the EMC configuration, this parameter can adjust the allowable switching frequency automatically to achieve optimum performance of the drive system.

Depending on whether metric or imperial units are in use, give the value for the parameter in either meters (m) or feet (ft). The value range is different with the different units.

#### P 4.2.1.6 Output Phase Sequence

Set the output phase sequence. This function virtually swaps the output phases, which can be used to change the direction of motor rotation without having to physically rewire motor cables.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (UVW)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>431</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

<span id="page-127"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>UVW</td><td>Select the normal phase sequence.</td></tr>
<tr><td>1</td><td>WVU</td><td>Select the reverse phase sequence.</td></tr>
</table>
</div>

#### P 4.2.1.7 Motor Rotation Check

Set this parameter to initiate a visual inspection process of the rotation direction of the motor. The process is guided. It will rotate the motor at 5 Hz.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Off)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>7050</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>BOOL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Off</td><td>The feature is disabled.</td></tr>
<tr><td>1</td><td>On</td><td></td></tr>
</table>
</div>

### Group 4.2.2 Motor Nameplate Data

These parameters allow the setting of motor nameplate data.

Often, permanent magnet motors have torque but not power given on the motor nameplate. For those motors, set the speed and torque product label settings, then the system calculates the power value. The system also calculates the torque value for induction motors, when the power and speed values are set.

When a higher priority parameter is set, the value of the lower priority parameter is calculated by the system. The parameters have the following priority order:

1. Nominal Power

2. Nominal Speed

3. Nominal Torque

To calculate the nominal torque of the motor, first set nominal power and then nominal speed.

To calculate nominal power of the motor, first set nominal speed and then nominal torque.

#### P 4.2.2.1 Nominal Power

Set the nominal motor shaft power.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>5.50</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>405</td><td><strong>Unit:</strong></td><td>kW</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

#### P 4.2.2.2 Nominal Current

Set the nominal motor current.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>11.5</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>400</td><td><strong>Unit:</strong></td><td>A</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

<span id="page-128"></span>

#### P 4.2.2.3 Nominal Speed

Set the nominal motor shaft speed.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1450</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 100000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>402</td><td><strong>Unit:</strong></td><td>rpm</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

#### P 4.2.2.4 Nominal Frequency

Set the nominal motor frequency.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>50</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 2000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>403</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

#### P 4.2.2.5 Nominal Voltage

Set the nominal motor voltage.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>400</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>401</td><td><strong>Unit:</strong></td><td>V</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

#### P 4.2.2.6 Nominal Torque

Set the nominal torque from the nameplate of the motor.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>52521.13</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>9951</td><td><strong>Unit:</strong></td><td>NomTorqueSI</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

### Group 4.2.3 Induction Motor

#### P 4.2.3.1 Stator Resistance Rs

Set the motor stator resistance. Overwritten by AMA.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1.21</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>408</td><td><strong>Unit:</strong></td><td>Ω</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

#### P 4.2.3.2 Rotor Resistance Rr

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

<span id="page-129"></span>

- Use the Rr default setting. The drive establishes the setting based on the motor nameplate data.

#### P 4.2.3.3 Iron Loss Resistance Rfe

Set the motor iron-loss equivalent resistance.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>874</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 11000000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>413</td><td><strong>Unit:</strong></td><td>Ω</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

The RFe value cannot be found by performing an AMA. The RFe value is especially important in torque control applications. If RFe is unknown, make sure to keep the default setting of the parameter.

#### P 4.2.3.4 Stator Leakage Reactance Xls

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

#### P 4.2.3.5 Rotor Leakage Reactance Xlr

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

- Enter the Xlr value manually. Obtain the value from the motor supplier.

- Use the Xlr default setting. The drive establishes the setting based on the motor nameplate data.

#### P 4.2.3.6 Magnetizing Reactance Xm

Set the motor magnetizing reactance. Overwritten by AMA.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0.94</td><td><strong>Parameter Type:</strong></td><td>Range (0.00 — 62.83)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>442</td><td><strong>Unit:</strong></td><td>Ω</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

### Group 4.2.4 Synchronous Motor

#### P 4.2.4.1 Back EMF

Set the stator nominal induced voltage (back-EMF voltage) when running at 1000 RPM (line-to-line RMS). Overwritten by AMA.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>190</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 10000)</td></tr>
</table>
</div>

<span id="page-130"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Parameter Number:</strong></td><td>415</td><td><strong>Unit:</strong></td><td>V</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

#### P 4.2.4.2 Stator Resistance Rs

Set the motor stator resistance. Overwritten by AMA.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1.21</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>408</td><td><strong>Unit:</strong></td><td>Ω</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

#### P 4.2.4.3 d-axis Inductance Ld

Set the motor non-saturated d-axis inductance. Overwritten by AMA.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>23.00</td><td><strong>Parameter Type:</strong></td><td>Range (0.00 — 1000.00)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>417</td><td><strong>Unit:</strong></td><td>mH</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

#### P 4.2.4.4 d-axis Inductance Ld-Sat

Set the motor saturated d-axis inductance. Overwritten by AMA.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>23.00</td><td><strong>Parameter Type:</strong></td><td>Range (0.00 — 1000.00)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>418</td><td><strong>Unit:</strong></td><td>mH</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

#### P 4.2.4.5 Ld Saturation Point

Set the point (in % of nominal motor current) at which the Ld inductance saturates (average of non-saturated and saturated). Overwritten by AMA.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>100</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 300)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>426</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

#### P 4.2.4.6 q-axis Inductance Lq

Set the motor non-saturated q-axis inductance. Overwritten by AMA.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>85.00</td><td><strong>Parameter Type:</strong></td><td>Range (0.00 — 1000.00)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>427</td><td><strong>Unit:</strong></td><td>mH</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

#### P 4.2.4.7 q-axis Inductance Lq-Sat

Set the motor saturated q-axis inductance. Overwritten by AMA.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>85.00</td><td><strong>Parameter Type:</strong></td><td>Range (0.00 — 1000.00)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>422</td><td><strong>Unit:</strong></td><td>mH</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

![](../_img/p0130-19.png){width=701px}

<span id="page-131"></span>

#### P 4.2.4.8 Lq Saturation Point

Set the point (in % of nominal motor current) at which the Lq inductance saturates (average of non-saturated and saturated). Overwritten by AMA.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>100</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 300)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>424</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

## Group 4.3 Motor Control

### Group 4.3.1 General Settings

#### P 4.3.1.1 Motor Control Principle

Select the motor control principle.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1 (VVC+ Control)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2503</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>U/f Control</td><td>Selects U/f control as motor control.</td></tr>
<tr><td>1</td><td>VVC+ Control</td><td>Selects Voltage Vector Control (VVC+) as motor control.</td></tr>
<tr><td>2</td><td>FVC+ Control</td><td>Selects Flux Vector Control (FVC+) as motor control.</td></tr>
</table>
</div>

#### P 4.3.1.2 Breakaway Current Boost

Enables the breakaway current boost, which temporarily allows a higher starting current.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>False</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2930</td><td><strong>Unit:</strong></td><td>–</td></tr>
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

#### P 4.3.1.9 Maximum Motor Voltage

Set the maximum output voltage applied to the motor. This can be used to avoid a field-weakening operation when running at speeds above the nominal motor speed, when the drive is supplied with a voltage higher than the nominal motor voltage.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>400</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5433</td><td><strong>Unit:</strong></td><td>V</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

<span id="page-132"></span>

#### P 4.3.1.10 Motor Voltage Limitation Mode

Motor voltage limitation mode selection. The limitation is performed based on the DC-link voltage.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Average DC-link voltage)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4620</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Average DC-link voltage</td><td>Motor voltage is limited based on the average DC-link voltage.</td></tr>
<tr><td>1</td><td>Minimum DC-link voltage</td><td>Motor voltage is limited based on the minimum DC-link voltage.</td></tr>
</table>
</div>

### Group 4.3.2 U/f Settings

The parameters are used to set the U/f motor control curve manually. Make sure that the parameter Motor Control Principle is set to U/f.

![](../_img/p0132-07.png){width=682px}

**Figure 77: U/f Settings**

#### P 4.3.2.1 Voltage Point 0

Set the U/f curve voltage point 0.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>8</td><td><strong>Parameter Type:</strong></td><td>Range (0 — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2600</td><td><strong>Unit:</strong></td><td>V</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 4.3.2.2 Voltage Point 1

Set the U/f curve voltage point 1.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>80</td><td><strong>Parameter Type:</strong></td><td>Range (0 — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2601</td><td><strong>Unit:</strong></td><td>V</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 4.3.2.3 Voltage Point 2

Set the U/f curve voltage point 2.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>160</td><td><strong>Parameter Type:</strong></td><td>Range (0 — \*)</td></tr>
</table>
</div>

<span id="page-133"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Parameter Number:</strong></td><td>2602</td><td><strong>Unit:</strong></td><td>V</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 4.3.2.4 Voltage Point 3

Set the U/f curve voltage point 3.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>240</td><td><strong>Parameter Type:</strong></td><td>Range (0 — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2603</td><td><strong>Unit:</strong></td><td>V</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 4.3.2.5 Voltage Point 4

Set the U/f curve voltage point 4.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>240</td><td><strong>Parameter Type:</strong></td><td>Range (0 — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2603</td><td><strong>Unit:</strong></td><td>V</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 4.3.2.6 Voltage Point 5

Set the U/f curve voltage point 5.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>400</td><td><strong>Parameter Type:</strong></td><td>Range (0 — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2605</td><td><strong>Unit:</strong></td><td>V</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 4.3.2.7 Frequency Point 0

Set the U/f curve frequency point 0.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 2000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2610</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 4.3.2.8 Frequency Point 1

Set the U/f curve frequency point 1.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>10</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 2000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2611</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 4.3.2.9 Frequency Point 2

Set the U/f curve frequency point 2.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>20</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 2000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2612</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

P 4.3.2.10 Frequency Point 3

<span id="page-134"></span>

Set the U/f curve frequency point 3.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>30</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 2000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2613</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 4.3.2.11 Frequency Point 4

Set the U/f curve frequency point 4.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>40</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 2000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2614</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 4.3.2.12 Frequency Point 5

Set the U/f curve frequency point 5.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>50</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 2000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2615</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### Group 4.3.4 VVC+ & U/f Settings

#### P 4.3.4.1 Slip Compensation

Set the slip compensation in % of nominal motor slip.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2804</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 4.3.4.2 Slip Compensation Tc

Set the slip compensation time constant.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>50.00</td><td><strong>Parameter Type:</strong></td><td>Range (0.00 — 100000.00)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2805</td><td><strong>Unit:</strong></td><td>ms</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 4.3.4.3 High-speed Load Comp.

Set the high-speed load compensation in % of the motor voltage drop.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>100</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2803</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The parameters 4.3.4.3 High-speed Load Comp. and 4.3.4.4 Low Speed Load Comp. are used to set the % value to compensate voltage in relation to load when the motor is running at high/low speed, and obtain the optimum U/f characteristics. The motor size determines the frequency range within which the parameters are active, as shown in the illustration.

<span id="page-135"></span>

![](../_img/p0135-01.png){width=682px}

**Figure 78: Changeover from Low Speed Load Compensation to High Speed Load Compensation**

#### P 4.3.4.4 Low-speed Load Comp.

Set the low-speed load compensation in % of the motor voltage drop.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>100</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2802</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 4.3.4.5 Res. Damp. Gain

Set the resonance damping gain in % of nominal slip for induction motors, and 0.1 times the nominal frequency for permanent magnet motors.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>100</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 50000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2806</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 4.3.4.6 Res. Damp. High Pass Tc

Set the resonance damping high-pass time constant.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>50.00</td><td><strong>Parameter Type:</strong></td><td>Range (0.00 — 100000.00)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2807</td><td><strong>Unit:</strong></td><td>ms</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 4.3.4.7 Res. Damp Low Pass Tc

Set the resonance damping low-pass time constant.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1.00</td><td><strong>Parameter Type:</strong></td><td>Range (0.00 — 100000.00)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2808</td><td><strong>Unit:</strong></td><td>ms</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 4.3.4.9 Res. Damp. High Pass Tc (SM)

Set time constant of resonance damping for VVC+ control of synchronous motors (SM).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 1)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2819</td><td><strong>Unit:</strong></td><td>s</td></tr>
</table>
</div>

<span id="page-136"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 4.3.4.10 Motor Model Tc (SM)

Set the time constant of the internal model used for VVC+ control of synchronous motors (SM). A lower value improves the dynamic control performance. A higher value improves the noise reduction.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 1)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2820</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 4.3.4.11 Low Speed Minimum Current

Set the low-speed minimum current reference in % of nominal motor current.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>20</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 100)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2837</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 4.3.4.12 Nominal Magnetization Speed

Set the minimum speed for nominal motor magnetization. Used by constant torque (CT).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0.5</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2844</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 4.3.4.13 Zero Speed Magnetization

Set the % of motor magnetization at 0 speed used by constant torque (CT). The selection of a low value reduces energy loss in the motor, but also reduces load capacity.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>100</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2845</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 4.3.4.14 Current Limiter Kp

Set the proportional gain of the current limit controller.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>100</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 500)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>3193</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 4.3.4.15 Current Limiter Ti

Set the integration time of the current limit controller. The value is scaled to % of the nominal setting.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>100</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 500)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>3194</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

<span id="page-137"></span>

## Group 4.5 Protection

#### P 4.5.4 ETR Overtemperature Response

Select the response to motor overtemperature indicated by the electronic thermal relay (ETR).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>10 (Fault)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2825</td><td><strong>Unit:</strong></td><td>–</td></tr>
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

#### P 4.5.5 Motor Thermistor Input

Select an input for the motor thermistor feedback.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2839</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 4.5.6 Motor Thermistor Response

Select the response to a motor thermistor event.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>9 (Fault, ramp to coast)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2846</td><td><strong>Unit:</strong></td><td>–</td></tr>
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

#### P 4.5.7 Motor Temperature Input

Select the input for the motor temperature sensor.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2847</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

![](../_img/p0137-18.png){width=720px}

<span id="page-138"></span>

#### P 4.5.8 Motor Temperature Warning Level

Set the temperature level for issuing a warning.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>120</td><td><strong>Parameter Type:</strong></td><td>Range (-300 — 300)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2848</td><td><strong>Unit:</strong></td><td>°C</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 4.5.9 Motor Temperature Fault Level

Set the temperature level for issuing a fault. The response is ramp down and coast.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>150</td><td><strong>Parameter Type:</strong></td><td>Range (-300 — 300)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2919</td><td><strong>Unit:</strong></td><td>°C</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 4.5.10 Motor Sync Loss

Select the drive response if the synchronization between motor and drive is lost. This is only relevant when using a permanent magnet or synchronous reluctance motor.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>3 (Warning)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2922</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Disable</td><td>Synchronization loss detection is disabled.</td></tr>
<tr><td>1</td><td>Fault</td><td>The drive issues a fault if this event happens.</td></tr>
<tr><td>3</td><td>Warning</td><td>The drive will issue a warning if this event happens.</td></tr>
</table>
</div>

#### P 4.5.12 Demagnetization Protection

Set the maximum allowed motor current. At this level the drive will disable the inverter to protect the motor. This limit can be used to

protect PM motors from demagnetization caused by too high peak currents. The value is given in percentage of motor nominal current. If set to 0, the function is disabled.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2368</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## Group 4.6 Connection Monitors

### Group 4.6.1 While Running

#### P 4.6.1.1 Start-up Detection

Specific monitor to check for disconnections when a start command is received. The associated responses be configured in the following parameters.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Disabled)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
</table>
</div>

<span id="page-139"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Parameter Number:</strong></td><td>6070</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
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

#### P 4.6.1.2 Missing Motor Phase Response

Select the response to a missing motor phase.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1 (Fault)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2348</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>No response</td><td>The event is ignored.</td></tr>
<tr><td>2</td><td>Warning</td><td>The drive issues a warning.</td></tr>
<tr><td>1</td><td>Fault</td><td>The drive issues a fault and coasts the motor.</td></tr>
</table>
</div>

#### P 4.6.1.3 Disconnected Motor Response

Select the response to a disconnected motor.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (No response)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2349</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>No response</td><td>The event is ignored.</td></tr>
<tr><td>2</td><td>Warning</td><td>The drive issues a warning.</td></tr>
<tr><td>1</td><td>Fault</td><td>The drive issues a fault and coasts the motor.</td></tr>
<tr><td>3</td><td>Connection Check</td><td>Drive will coast, and monitor if the connection is re-established and if so the drive will ramp towards reference. The interval can be programmed separately. Useful if the disconnection is expected, e.g. via door switch.</td></tr>
</table>
</div>

#### P 4.6.1.4 Connection Check Retry Time

Set the time for the motor check retry. Used in combination with Motor Check as Disconnected Motor response. If the retry check fails, a Disconnected Motor event is given. When set to zero, it keeps checking for a connected motor at regular time intervals.

**Default Value:** –

**Parameter Type:** Range (0 — 5)

<span id="page-140"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Parameter Number:</strong></td><td>2350</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### Group 4.6.2 While Stopped

#### P 4.6.2.1 Motor Check Detection

Enables Motor Check while stopped. Motor Check will happen when the drive state is Drive Ready.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>false</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>9597</td><td><strong>Unit:</strong></td><td>–</td></tr>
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

#### P 4.6.2.2 Motor Check Interval

Set time interval between each Motor Check.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>5</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 60000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>9599</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 4.6.2.3 Motor Check Response

Response in case the motor is disconnected.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>2 (Warning)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>9598</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>2</td><td>Warning</td><td>The drive issues a warning.</td></tr>
<tr><td>1</td><td>Fault</td><td>The drive issues a fault and coasts the motor.</td></tr>
</table>
</div>
