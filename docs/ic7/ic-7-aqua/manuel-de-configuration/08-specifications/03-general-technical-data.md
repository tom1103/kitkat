# 8.3 General Technical Data

## 8.3.1 Grid Side

**Table 15: Mains Supply**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Function</strong></th><th><strong>Data</strong></th></tr>
<tr><td>Supply voltage (3-phase)</td><td>• 6-pulse frequency converters: 380–480 V AC ±10%, -15% at reduced torque performance, depending on motor type.<br>• Ultra low-harmonic frequency converters: 380–480 V AC +10%, -15% at reduced torque performance, depending on motor type.</td></tr>
<tr><td>Grid types</td><td>TN, TT, IT, and delta (grounded and ungrounded grids)<sup>(1)</sup><br>For details on the parameters related to grid types, refer to the application guide.</td></tr>
<tr><td>Supply frequency</td><td>45–65 Hz</td></tr>
<tr><td>Maximum temporary imbalance between mains phases</td><td>3% of rated voltage, depending on grid impedance.</td></tr>
<tr><td>True power factor (λ)</td><td>• 6-pulse frequency converters: ≥ 0.9 nominal at rated load and 400 V AC supply<br>• Ultra low-harmonic frequency converters: ~1 at rated load and 400 V AC supply</td></tr>
<tr><td>Displacement power factor</td><td>• 6-pulse frequency converters: Near unity (&gt;0.98)<br>• Ultra low-harmonic frequency converters: Unity (~1)</td></tr>
<tr><td rowspan="2">Switching on input supply from a dis-charged drive</td><td>6-pulse frequency converters:<br>• Fx02-Fx05: Maximum 2 times/minute<br>• Fx06-Fx08: Maximum 1 time/minute<br>• Fx09-Fx12: Maximum 1 time every 2 minutes</td></tr>
<tr><td>Ultra low-harmonic frequency converters:<br>• Fx07, Fx10b: Maximum 1 time every 2 minutes</td></tr>
<tr><td>Environment</td><td>Overvoltage category III/pollution degree 2</td></tr>
</table>
</div>

_1) For operation on IT and delta grids with ultra low-harmonic (3H) drives in frames FK07 and FB07, contact Danfoss._

## 8.3.2 Motor Output and Motor Data

**Table 16: Motor Output (U, V, W)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Function</strong></th><th><strong>Data</strong></th></tr>
<tr><td>Output voltage</td><td>0–100% of supply voltage</td></tr>
<tr><td>Output frequency</td><td>0–590 Hz<sup>(1)(1)</sup></td></tr>
</table>
</div>

<span id="page-49"></span>

**Table 16: Motor Output (U, V, W) -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Function</strong></th><th><strong>Data</strong></th></tr>
<tr><td>Frequency resolution</td><td>0.001 Hz</td></tr>
<tr><td>Switching on output</td><td>Unlimited</td></tr>
</table>
</div>

_1) Dependent on voltage, current, and control mode._

## 8.3.3 Torque Characteristics

The iC7 ultra low-harmonic drives have a generative non-continuous brake capability, rated up to 40% power for 1 minute. The braking capability supports the occasional braking of low-inertia loads or a change in the direction of fans.

**Table 17: Torque Characteristics**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Function</strong></th><th></th><th><strong>Data</strong></th></tr>
<tr><td rowspan="2">Low overload (at LO rat-ing)</td><td>Overload torque</td><td>110% up to 60 s every 10 minutes</td></tr>
<tr><td>Peak torque – Break-away torque</td><td>Fx02–Fx08: 140% for 2 s<br>Fx09–Fx12: 140% for 3 s</td></tr>
<tr><td rowspan="2">High overload (at HO1 rating)</td><td>Overload torque</td><td>150% for 60 s every 10 minutes<sup>(1)</sup></td></tr>
<tr><td>Peak torque – Break-away torque</td><td>Fx02–Fx08: 170% for 2 s<br>Fx09–Fx12: 170% for 3 s</td></tr>
<tr><td>Torque rise time</td><td>VVC+ (Voltage Vector Control)</td><td>10 ms</td></tr>
</table>
</div>

_1) Within the thermal limit_

## 8.3.4 Control Characteristics

All control characteristics are based on a 4-pole induction motor under the following conditions:

- The drive has been set up according to motor nameplate data.

- Automatic Motor Adaptation has been conducted.

- The drive is configured for open-loop operation.

- Motor control mode has been set to VVC+.

- Nominal motor speed is not exceeded.

**Table 18: Control Characteristics**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Function</strong></th><th><strong>Data</strong></th></tr>
<tr><td rowspan="2">Static speed accuracy</td><td>IM (induction motor)</td><td>20% of nominal slip<sup>(1)</sup></td></tr>
<tr><td>PM (permanent magnet motor)</td><td>&lt; 1% of nominal speed</td></tr>
<tr><td>Dynamic speed accuracy</td><td>All motor types</td><td>&lt; 1% second with nominal torque step</td></tr>
</table>
</div>

_1) The accuracy depends on the motor slip:_

- . _For a 50 Hz, 4-pole motor with a rated speed of 1460 RPM, the slip is 40 RPM. Accuracy is 8 RPM, equal to 0.6%._

- . _For a 50 Hz, 2-pole motor with a rated speed of 2950 RPM, the slip is 85 RPM. Accuracy is 17 RPM, equal to 0.6%._

## 8.3.5 Control I/O

### 8.3.5.1 Standard Control Board (B5S, B5E)

The standard configuration for drives with the standard control board (B5S, B5E) is:

- Dual-channel STO, with galvanic isolation

<span id="page-50"></span>

##### STO feedback signal

The following I/Os are supported in the integrated I/O of the drive:

- 4 digital inputs

- 2 digital I/O (selected by user)

- 2 analog inputs (voltage or current)

- 1 analog output (voltage or current)

- 2 relay outputs (NC/NO)

- 24 V and 10 V reference for digital and analog I/O

The Ethernet-based standard control board (B5E) also supports 24 V external supply.

All control circuits operate at PELV potential and must be properly isolated from any external non-PELV voltage source or terminal.

### 8.3.5.2 Advanced Control Board (A5S, A5E)

The standard configuration for frequency converters with the advanced control board (A5S, A5E) is:

- 24 V external supply

- Dual-channel STO, with galvanic isolation

- STO feedback signal

With Basic I/O (+BDBA) installed, the following additional I/Os are supported:

- 4 digital inputs

- 2 digital I/O (selected by user)

- 2 analog inputs (voltage or current)

- 1 analog output (voltage or current)

- 2 relay outputs (NC/NO)

- 24 V and 10 V reference for digital and analog I/O

All control circuits operate at PELV potential and must be properly isolated from any external non-PELV voltage source or terminal.

### 8.3.5.3 Analog Input

Control inputs and outputs are PELV galvanically isolated from supply voltage and other high-voltage terminals, unless otherwise specified.

**Table 19: Analog Input**

|**Function**|**Data**|
|---|---|
|Input modes|Current or Voltage<sup>(1)(1)</sup>|
|Voltage mode|l<br>Voltage range: 0 V–10 V (scalable)|
||l<br>Input impedance: 12 kΩ<br>l<br>Maximum voltage: +12 V/-12 V|
|Current mode|l<br>Current range: 0/4-20 mA (scalable)|
||l<br>Input impedance: 200 Ω<br>l<br>Maximum current: 24 mA|
|Resolution|0.1% of full scale|
|Accuracy|1% of full scale|
|Bandwidth|440 Hz|

<span id="page-51"></span>

iC7-Aqua Frequency Converters > Design Guide > Specifications

**Table 19: Analog Input -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Function</strong></th><th><strong>Data</strong></th></tr>
<tr><td>Reaction time</td><td>&lt; 1.2 ms</td></tr>
<tr><td>Temperature sensor support<sup>(2)(2)</sup></td><td>Pt1000, Ni1000, KTY81, KTY82, KTY84</td></tr>
</table>
</div>

_1) The selection is made in the software. For more information, refer to the application guide._

_2) External insulation of the sensor is required to comply with PELV._

### 8.3.5.4 Analog Output

Control inputs and outputs are PELV galvanically isolated from supply voltage and other high-voltage terminals, unless otherwise specified.

**Table 20: Analog Output**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Function</strong></th><th><strong>Data</strong></th></tr>
<tr><td rowspan="2">Output range</td><td>Current: 0/4-20 mA</td></tr>
<tr><td>Voltage: 0–10 V</td></tr>
<tr><td rowspan="2">Load resistor to GND</td><td>Current output: &lt;500 Ω</td></tr>
<tr><td>Voltage output: &gt;1 kΩ</td></tr>
<tr><td>Resolution</td><td>0.1% of full scale</td></tr>
<tr><td>Accuracy</td><td>1% of full scale</td></tr>
<tr><td>Bandwidth</td><td>440 Hz</td></tr>
<tr><td>Reaction time</td><td>&lt; 1 ms</td></tr>
</table>
</div>

### 8.3.5.5 Digital and Pulse Input

Control inputs and outputs are PELV galvanically isolated from supply voltage and other high-voltage terminals, unless otherwise specified.

**Table 21: Digital and Pulse Input**

|**Function**||**Data**|
|---|---|---|
|Digital input|Logic|Selectable PNP or NPN|
||Voltage levels|0/24 V|
||PNP|l<br>0: <5 V DC|
|||l<br>1: >11 V DC|
||NPN|l<br>0: >19 V DC|
|||l<br>1: <14 V DC|
||Maximum allowed voltage|30 V DC|
||Input resistance|4 kΩ|
|Thermistor input|PTC<sup>(1)(1)</sup>|1.5–4 kΩ|
|Pulse input|Pulse frequency range|0–110 kHz|
||Minimum duty cycle|40%|

_1) External insulation of the sensor is required to comply with PELV._

<span id="page-52"></span>

### 8.3.5.6 Digital and Pulse Output

Control inputs and outputs are PELV galvanically isolated from supply voltage and other high-voltage terminals, unless otherwise specified.

**Table 22: Digital and Pulse Output (24 V)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Function</strong></th><th><strong>Data</strong></th></tr>
<tr><td>Voltage level</td><td>0/24 V</td></tr>
<tr><td>Maximum output load (sink/source)</td><td>50 mA</td></tr>
<tr><td>Frequency range - Pulse output</td><td>1–100 kHz</td></tr>
<tr><td>Maximum load</td><td>1 kΩ</td></tr>
<tr><td>Maximum capacitive load at maximum frequency</td><td>10 nF</td></tr>
<tr><td>Pulse output accuracy</td><td>0.1% of full scale</td></tr>
<tr><td>Resolution of pulse output</td><td>&gt;12 bit</td></tr>
</table>
</div>

### 8.3.5.7 Relay Output

Relays provide PELV isolation to supply voltage, other high-voltage terminals, and low-voltage control.

**Table 23: Relay Output**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Function</strong></th><th><strong>Data</strong></th></tr>
<tr><td>Relay configuration</td><td>SPDT (NO/NC)</td></tr>
<tr><td>Maximum terminal load (AC-1): Resistive load</td><td>250 V AC, 2 A</td></tr>
<tr><td>Maximum terminal load (AC-15): Inductive load @ cosφ=0.4</td><td>250 V AC, 0.2 A</td></tr>
<tr><td>Maximum terminal load (DC-1): Resistive load</td><td>80 V DC, 2 A</td></tr>
<tr><td>Maximum terminal load (DC-13): Inductive load</td><td>24 V DC, 0.1 A</td></tr>
<tr><td>Minimum load</td><td>• 24 V DC, 10 mA<br>• 24 V AC, 20 mA</td></tr>
<tr><td>Rated number of cycles (@2 A resistive load)</td><td>400.000 switchings</td></tr>
</table>
</div>

### 8.3.5.8 Auxiliary Voltages

Drives can have multiple power sources, which must be considered when operating the drive. For information on the necessary safety precautions, refer to the product-specific installation, safety, and operating guides.

Auxiliary voltage outputs are used as a reference for analog and digital inputs. All voltage outputs must be Class 2.

If the mains supply is disconnected from a drive with an Ethernet-based control board, the auxiliary 24 V input is also used as a backup source for the control and fieldbus connections.

**Table 24: Auxiliary Voltages**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Function</strong></th><th><strong>Data</strong></th></tr>
<tr><td rowspan="2">24 V external supply (X61)<sup>(1)</sup></td><td>Input voltage</td><td>24 V ± 10%</td></tr>
<tr><td>Maximum input current</td><td>2 A</td></tr>
<tr><td rowspan="2">24 V output, functional safety (X31, X32)</td><td>Output voltage</td><td>24 V ±15%</td></tr>
<tr><td>Maximum load</td><td>100 mA</td></tr>
<tr><td rowspan="2">10 V output</td><td>Output voltage</td><td>10 V +2%</td></tr>
<tr><td>Maximum load</td><td>10 mA</td></tr>
</table>
</div>

<span id="page-53"></span>

**Table 24: Auxiliary Voltages -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Function</strong></th><th><strong>Data</strong></th></tr>
<tr><td rowspan="2">24 V output</td><td>Output voltage</td><td>24 V ±20%</td></tr>
<tr><td>Maximum load</td><td>150 mA</td></tr>
</table>
</div>

_1) Applies to drives with an Ethernet-based control board (A5E, B5E) or the serial control board A5S._

## 8.3.6 Functional Safety

### 8.3.6.1 Functional Safety Standards and Performance

All safety functions in the iC7 frequency converters meet the requirements of the standards listed in this chapter. For more information on the functional safety features, see <u>[iC7-Aqua and iC7-HVACR Functional Safety Operating Guide](https://assets.danfoss.com/documents/latest/566968/AQ540338948377en-000101.pdf) [(www.danfoss.com).](https://www.danfoss.com)</u>

**Table 25: Functional Safety Standards and Performance**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Directive or Standard</strong></th><th><strong>Version</strong></th></tr>
<tr><td rowspan="5"><strong>European Union directives</strong></td><td rowspan="2">Machinery Directive (2006/42/EC)</td><td>EN ISO 13849-1:2015, EN ISO 13849-2:2012</td></tr>
<tr><td>EN IEC 61800-5-2:2007</td></tr>
<tr><td rowspan="2">EMC Directive (2014/30/EU)</td><td>EN IEC 61800-3:2018 – second environment</td></tr>
<tr><td>EN IEC 61326-3-1:2017</td></tr>
<tr><td>Low Voltage Directive (2014/35/EU)</td><td>EN IEC 61800-5-1:2017</td></tr>
<tr><td rowspan="2"><strong>Safety standards</strong></td><td>Safety of Machinery</td><td>EN ISO 13849-1:2023, IEC 60204-1:2018</td></tr>
<tr><td>Functional Safety</td><td>IEC 61508-1:2010, IEC 61508-2:2010,<br>EN IEC 61800-5-2:2017</td></tr>
<tr><td rowspan="2" colspan="2"><strong>Safety function</strong></td><td>EN IEC 61800-5-2:2017 Safe Torque<br>Off (STO)</td></tr>
<tr><td>IEC 60204-1:2018 Stop Category 0</td></tr>
<tr><td rowspan="13"><strong>Safety performance</strong></td><td colspan="2"><strong>EN ISO 13849-1:2023</strong></td></tr>
<tr><td>Category</td><td>Cat 3</td></tr>
<tr><td>Coverage of diagnostic (functional) test</td><td>&gt;90% (Medium)</td></tr>
<tr><td>Performance Level</td><td>Up to PL e</td></tr>
<tr><td>Mean Time to Dangerous Failure</td><td>High (100 years per channel)</td></tr>
<tr><td colspan="2"><strong>IEC 61508:2010</strong></td></tr>
<tr><td>Safety Integrity Level</td><td>Up to SIL 3</td></tr>
<tr><td>Probability of Dangerous Failure per Hour</td><td>PFH: &lt; 8 FIT</td></tr>
<tr><td>Probability of Dangerous Failure on De-mand</td><td>PFD: &lt; 5·10<sup>-4</sup></td></tr>
<tr><td>HFT</td><td>Hardware Fault Tolerance = 1</td></tr>
<tr><td>Subsystem Classification</td><td>Type A</td></tr>
<tr><td>Proof Test Interval T1</td><td>20 years</td></tr>
<tr><td>Mission time TM</td><td>20 years</td></tr>
</table>
</div>

<span id="page-54"></span>

**Table 25: Functional Safety Standards and Performance -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Directive or Standard</strong></th><th><strong>Version</strong></th></tr>
<tr><td rowspan="2">Reaction time</td><td>Input to output response time</td><td>&lt; 30 ms</td></tr>
<tr><td>Internal fault reaction time of the drive</td><td>&lt; 1 s</td></tr>
<tr><td>Mode of operation</td><td colspan="2">High demand, Low demand, and Continuous</td></tr>
</table>
</div>

### 8.3.6.2 Technical Data

Control input and outputs are galvanically isolated from supply voltage (PELV) and other high-voltage terminals, unless otherwise specified.

**Table 26: 24 V Digital Input for STO Input**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Function</strong></th><th><strong>Data</strong></th></tr>
<tr><td>Input type</td><td>Single-ended/floating</td></tr>
<tr><td>Logic</td><td>PNP</td></tr>
<tr><td>Voltage level</td><td>0–24 V DC</td></tr>
<tr><td>Voltage level, logic 0 PNP</td><td>&lt;5 V</td></tr>
<tr><td>Voltage level, logic 1 PNP</td><td>&gt;11 V</td></tr>
<tr><td>Maximum voltage on input @ functional</td><td>30 V</td></tr>
<tr><td>Maximum voltage on input @ safe state</td><td>60 V</td></tr>
<tr><td>Input current</td><td>8 mA &gt; Ic &gt; 5 mA @ 24 V</td></tr>
<tr><td>Equivalent input resistance</td><td>3 kΩ &lt; Ri &lt; 4.7 kΩ @ 24 V</td></tr>
<tr><td>Isolation</td><td>Functional</td></tr>
<tr><td>Reverse polarity protection</td><td>Yes</td></tr>
<tr><td>Maximum input current off-state</td><td>0.1 mA</td></tr>
</table>
</div>

**Table 27: 24 V Digital Outputs for STO Feedback**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Function</strong></th><th><strong>Data</strong></th></tr>
<tr><td>Output type</td><td>Sink/source</td></tr>
<tr><td>Voltage rating</td><td>24 V DC open collector/60 V maximum</td></tr>
<tr><td>Current rating</td><td>50 mA</td></tr>
<tr><td>Isolation</td><td>Functional</td></tr>
<tr><td>Overload protection</td><td>Yes</td></tr>
<tr><td>Reverse polarity protection</td><td>Yes</td></tr>
<tr><td>ON state voltage</td><td>&gt;17.4 V</td></tr>
<tr><td>Off state leakage current</td><td>0.1 mA</td></tr>
</table>
</div>

**Table 28: Auxiliary Voltages**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Function</strong></th><th><strong>Data</strong></th></tr>
<tr><td rowspan="2">24 V output, functional safety (X31, X32)</td><td>Output voltage</td><td>24 V ±15%</td></tr>
<tr><td>Maximum load</td><td>100 mA</td></tr>
</table>
</div>

<span id="page-55"></span>

## 8.3.7 Real-time Clock

**Table 29: Real-time Clock Features in iC7-Aqua Drives with the B5S, A5S, or A5E Control Board**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Function</strong></th><th colspan="2"><strong>Data</strong></th></tr>
<tr><td rowspan="5">Real-time clock</td><td>Time format</td><td>• Year, month, day, weekday, hours, minutes, seconds<br>• Leap year correction</td></tr>
<tr><td>Precision</td><td>Better than 30 ppm/2.6 s/day</td></tr>
<tr><td>Battery backup</td><td>Exchangeable coin-cell battery.<br>• Panasonic CR2032 (3 V, 85°C) for Control Board B5S<sup>(1)</sup><br>• Panasonic BR1632 (3 V, 125°C) for Control Board A5S and A5E<sup>(2)</sup></td></tr>
<tr><td>Battery monitor</td><td>Yes</td></tr>
<tr><td>Expected battery life</td><td>Drives with the standard control board B5S: &gt; 15 years, depending on temperature Drives with the advanced control board A5E or A5S: &gt; 9 years, depending on tem-perature</td></tr>
</table>
</div>

_1) Replace battery with Panasonic type CR2032. Only qualified personnel can exchange the battery._

_2) Replace battery with Panasonic type BR1632/DBN. Only qualified personnel can exchange the battery._

## 8.3.8 Ambient Conditions

### 8.3.8.1 Overview

The frequency converter is designed for installation and use in weather-protected environments. The available protection ratings are:

- IP20/UL Open Type (frames FA02–FA12)

- IP21/UL Type 1 (frames FK03, FK05–FK12)

- IP54/UL Type 12 (frames FB09–FB12)

- IP55/UL Type 12 (frames FB03, FB05–FB08)

Conditions are given for:

- Transport (see <u>8.3.8.2 Ambient Conditions during Transport).</u>

- Storage (see 8.3.8.3 <u>Ambient Conditions during Storage).</u>

- Operation (see <u>8.3.8.4 Ambient Conditions during Operation).</u>

### 8.3.8.2 Ambient Conditions during Transport

The environments used as reference for the design criteria are described in the standards IEC 60721-3-1:2019, IEC 60721-3-2:2018 and, IEC 60721-3-3:2019, unless otherwise specified. References based on IEC/EN 61800-2 are given in parentheses.

**Table 30: Ambient Conditions during Transport**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Function</strong></th><th><strong>Data</strong></th></tr>
<tr><td>Ambient temperature</td><td>-40...+70 °C (-40...+158 °F)</td></tr>
<tr><td>Climatic condition</td><td>2K11 (2K2), maximum 95% non-condensing</td></tr>
<tr><td>Chemically active substances</td><td>2C2 (2C2)</td></tr>
</table>
</div>

<span id="page-56"></span>

**Table 30: Ambient Conditions during Transport -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Function</strong></th><th><strong>Data</strong></th></tr>
<tr><td>Solid particles (nonconductive)</td><td>2S5 (2S5)</td></tr>
<tr><td>Vibration</td><td>2M5 (2M5)</td></tr>
<tr><td rowspan="2">Shock</td><td>2M5 (2M5)</td></tr>
<tr><td>When installed on equipment: 2M4 (2M4)</td></tr>
<tr><td>Biological ambient</td><td>2B1 (2B1)</td></tr>
</table>
</div>

### 8.3.8.3 Ambient Conditions during Storage

The environments used as reference for the design criteria are described in the standards IEC 60721-3-1:2019, IEC 60721-3-2:2018 and, IEC 60721-3-3:2019, unless otherwise specified. References based on IEC/EN 61800-2 are given in parentheses.

**Table 31: Ambient Conditions during Storage**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Function</strong></th><th><strong>Data</strong></th></tr>
<tr><td>Ambient temperature</td><td>-40...+55 °C (-40...+131 °F), 70 °C (158 °F) up to 4 months</td></tr>
<tr><td>Climatic condition</td><td>1K21 (1K4), maximum 95% non-condensing</td></tr>
<tr><td>Chemically active substances</td><td>1C2 (1C2)</td></tr>
<tr><td>Solid particles (non-conductive)</td><td>1S12 (1S12)</td></tr>
<tr><td>Vibration</td><td>1M11 (1M11)</td></tr>
<tr><td>Shock</td><td>1M11 (1M11)</td></tr>
<tr><td>Biological ambient</td><td>1B2 (1B12)</td></tr>
</table>
</div>

### 8.3.8.4 Ambient Conditions during Operation

The environments used as reference for the design criteria are described in the standards IEC 60721-3-1:2019, IEC 60721-3-2:2018 and, IEC 60721-3-3:2019, unless otherwise specified. References based on IEC/EN 61800-2 are given in parentheses.

**Table 32: Ambient Conditions during Operation**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Function</strong></th><th><strong>Data</strong></th></tr>
<tr><td rowspan="2">Ambient temperature</td><td>• Low overload: -30...+40 °C (-22...+104 °F)<br>• High overload:<br>• 6-pulse (3N) drives: -30...+50 °C (-22...+122 °F)<br>• Ultra low-harmonic (3H) drives: -30...+45 °C (-22...+113 °F)</td></tr>
<tr><td>With derating:<br>• 6-pulse frequency converters: -30...+60 °C (-22...+140 °F)<br>• Ultra low-harmonic frequency converters: -30...+50 °C (-22... +122 °F)</td></tr>
<tr><td>Climatic condition</td><td>3K22 (3K3), maximum 95% non-condensing<sup>(1)(1)</sup></td></tr>
<tr><td>Chemically active substances</td><td>• C3 (P1) Medium – non-coated drives (3C2)<br>• C4 (P2) High – coated (3C3)<br>• IP20/UL Open Type installed in cabinet<br>• IP21/UL Type 1<br>• IP54/IP55/UL Type 12</td></tr>
<tr><td>Solid particles (nonconductive)</td><td>3S6 (3S2)</td></tr>
</table>
</div>

<span id="page-57"></span>

**Table 32: Ambient Conditions during Operation -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Function</strong></th><th><strong>Data</strong></th></tr>
<tr><td>Vibration</td><td>3M12 (3M4)</td></tr>
<tr><td>Shock</td><td>3M12 (3M4)</td></tr>
<tr><td>Biological ambient</td><td>3B1 (3B1)</td></tr>
<tr><td rowspan="2">Maximum altitude above sea level</td><td>Without derating: 1000 m (3300 ft)</td></tr>
<tr><td>With derating:<br>• TN/TT/IT grids: 4400 m (14400 ft)<br>• Delta grids: 2000 m (6600 ft)</td></tr>
</table>
</div>

_1) To avoid condensation, ensure a maximum rate of change of temperature 0.1°C/minute._

## 8.3.9 Discharge Times

Discharge time is the time required to discharge the DC-link capacitors of the drive after all external power sources have been disconnected.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Frame</strong></th><th><strong>Minimum waiting time (min)</strong></th></tr>
<tr><td>Fx02–Fx03</td><td>5</td></tr>
<tr><td>Fx04–Fx08</td><td>15</td></tr>
<tr><td>Fx09–Fx10</td><td>20</td></tr>
<tr><td>Fx11–Fx12</td><td>40</td></tr>
</table>
</div>
