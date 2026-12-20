# 8.3 General Technical Data

## 8.3.1 Grid Side

**Table 15: Mains Supply**

|**Function**|**Data**|
|---|---|
|Supply voltage (3-phase)|l<br>6-pulse frequency converters: 380–480 V AC ±10%, -15% at reduced torque<br>performance, depending on motor type.<br>l<br>Ultra low-harmonic frequency converters: 380–480 V AC +10%, -15% at reduced<br>torque performance, depending on motor type.|
|Grid types|TN, TT, IT, and delta (grounded and ungrounded grids)<sup>(1)</sup><br>For details on the parameters related to grid types, refer to the application guide.|
|Supply frequency|45–65 Hz|
|Maximum temporary imbalance between<br>mains phases|3% of rated voltage, depending on grid impedance.|
|True power factor (λ)|l<br>6-pulse frequency converters: ≥ 0.9 nominal at rated load and 400 V AC supply<br>l<br>Ultra low-harmonic frequency converters: ~1 at rated load and 400 V AC supply|
|Displacement power factor|l<br>6-pulse frequency converters: Near unity (>0.98)<br>l<br>Ultra low-harmonic frequency converters: Unity (~1)|
|Switching on input supply from a dis-<br>charged drive|6-pulse frequency converters:<br>l<br>Fx02-Fx05: Maximum 2 times/minute<br>l<br>Fx06-Fx08: Maximum 1 time/minute<br>l<br>Fx09-Fx12: Maximum 1 time every 2 minutes|
||Ultra low-harmonic frequency converters:<br>l<br>Fx07, Fx10b: Maximum 1 time every 2 minutes|
|Environment|Overvoltage category III/pollution degree 2|

_1) For operation on IT and delta grids with ultra low-harmonic (3H) drives in frames FK07 and FB07, contact Danfoss._

## 8.3.2 Motor Output and Motor Data

**Table 16: Motor Output (U, V, W)**

|**Function**|**Data**|
|---|---|
|Output voltage|0–100% of supply voltage|
|Output frequency|0–590 Hz<sup>(1)(1)</sup>|

<span id="page-49"></span>

**Table 16: Motor Output (U, V, W) -** (continued)

|**Function**|**Data**|
|---|---|
|Frequency resolution|0.001 Hz|
|Switching on output|Unlimited|

_1) Dependent on voltage, current, and control mode._

## 8.3.3 Torque Characteristics

The iC7 ultra low-harmonic drives have a generative non-continuous brake capability, rated up to 40% power for 1 minute. The braking capability supports the occasional braking of low-inertia loads or a change in the direction of fans.

**Table 17: Torque Characteristics**

|**Function**||**Data**|
|---|---|---|
|Low overload (at LO rat-|Overload torque|110% up to 60 s every 10 minutes|
|ing)|Peak torque – Break-away torque|Fx02–Fx08: 140% for 2 s|
|||Fx09–Fx12: 140% for 3 s|
|High overload (at HO1|Overload torque|150% for 60 s every 10 minutes<sup>(1)</sup>|
|rating)|Peak torque – Break-away torque|Fx02–Fx08: 170% for 2 s|
|||Fx09–Fx12: 170% for 3 s|
|Torque rise time|VVC+ (Voltage Vector Control)|10 ms|

_1) Within the thermal limit_

## 8.3.4 Control Characteristics

All control characteristics are based on a 4-pole induction motor under the following conditions:

- The drive has been set up according to motor nameplate data.

- Automatic Motor Adaptation has been conducted.

- The drive is configured for open-loop operation.

- Motor control mode has been set to VVC+.

- Nominal motor speed is not exceeded.

**Table 18: Control Characteristics**

|**Function**||**Data**|
|---|---|---|
|Static speed accuracy|IM (induction motor)|20% of nominal slip<sup>(1)</sup>|
||PM (permanent magnet motor)|< 1% of nominal speed|
|Dynamic speed accuracy|All motor types|< 1% second with nominal torque step|

_1) The accuracy depends on the motor slip:_

- . _For a 50 Hz, 4-pole motor with a rated speed of 1460 RPM, the slip is 40 RPM. Accuracy is 8 RPM, equal to 0.6%._

- . _For a 50 Hz, 2-pole motor with a rated speed of 2950 RPM, the slip is 85 RPM. Accuracy is 17 RPM, equal to 0.6%._

## 8.3.5 Control I/O

### 8.3.5.1 Standard Control Board (B5S, B5E)

The standard configuration for drives with the standard control board (B5S, B5E) is:

- Dual-channel STO, with galvanic isolation

<span id="page-50"></span>

##### l STO feedback signal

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

|**Function**|**Data**|
|---|---|
|Reaction time|< 1.2 ms|
|Temperature sensor support<sup>(2)(2)</sup>|Pt1000, Ni1000, KTY81, KTY82, KTY84|

_1) The selection is made in the software. For more information, refer to the application guide._

_2) External insulation of the sensor is required to comply with PELV._

### 8.3.5.4 Analog Output

Control inputs and outputs are PELV galvanically isolated from supply voltage and other high-voltage terminals, unless otherwise specified.

**Table 20: Analog Output**

|**Function**|**Data**|
|---|---|
|Output range|Current: 0/4-20 mA|
||Voltage: 0–10 V|
|Load resistor to GND|Current output: <500 Ω|
||Voltage output: >1 kΩ|
|Resolution|0.1% of full scale|
|Accuracy|1% of full scale|
|Bandwidth|440 Hz|
|Reaction time|< 1 ms|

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

|**Function**|**Data**|
|---|---|
|Voltage level|0/24 V|
|Maximum output load (sink/source)|50 mA|
|Frequency range - Pulse output|1–100 kHz|
|Maximum load|1 kΩ|
|Maximum capacitive load at maximum frequency|10 nF|
|Pulse output accuracy|0.1% of full scale|
|Resolution of pulse output|>12 bit|

### 8.3.5.7 Relay Output

Relays provide PELV isolation to supply voltage, other high-voltage terminals, and low-voltage control.

**Table 23: Relay Output**

|**Function**|**Data**|
|---|---|
|Relay configuration|SPDT (NO/NC)|
|Maximum terminal load (AC-1): Resistive load|250 V AC, 2 A|
|Maximum terminal load (AC-15): Inductive load @ cosφ=0.4|250 V AC, 0.2 A|
|Maximum terminal load (DC-1): Resistive load|80 V DC, 2 A|
|Maximum terminal load (DC-13): Inductive load|24 V DC, 0.1 A|
|Minimum load|l<br>24 V DC, 10 mA<br>l<br>24 V AC, 20 mA|
|Rated number of cycles (@2 A resistive load)|400.000 switchings|

### 8.3.5.8 Auxiliary Voltages

Drives can have multiple power sources, which must be considered when operating the drive. For information on the necessary safety precautions, refer to the product-specific installation, safety, and operating guides.

Auxiliary voltage outputs are used as a reference for analog and digital inputs. All voltage outputs must be Class 2.

If the mains supply is disconnected from a drive with an Ethernet-based control board, the auxiliary 24 V input is also used as a backup source for the control and fieldbus connections.

**Table 24: Auxiliary Voltages**

|**Function**||**Data**|
|---|---|---|
|24 V external supply (X61)<sup>(1)</sup>|Input voltage|24 V ± 10%|
||Maximum input current|2 A|
|24 V output, functional safety (X31, X32)|Output voltage|24 V ±15%|
||Maximum load|100 mA|
|10 V output|Output voltage|10 V +2%|
||Maximum load|10 mA|

<span id="page-53"></span>

**Table 24: Auxiliary Voltages -** (continued)

|**Function**||**Data**|
|---|---|---|
|24 V output|Output voltage|24 V ±20%|
||Maximum load|150 mA|

_1) Applies to drives with an Ethernet-based control board (A5E, B5E) or the serial control board A5S._

## 8.3.6 Functional Safety

### 8.3.6.1 Functional Safety Standards and Performance

All safety functions in the iC7 frequency converters meet the requirements of the standards listed in this chapter. For more information on the functional safety features, see <u>[iC7-Aqua and iC7-HVACR Functional Safety Operating Guide](https://assets.danfoss.com/documents/latest/566968/AQ540338948377en-000101.pdf) [(www.danfoss.com).](https://www.danfoss.com)</u>

**Table 25: Functional Safety Standards and Performance**

|**Directive or Standard**||**Version**|
|---|---|---|
|**European Union directives**|Machinery Directive (2006/42/EC)|EN ISO 13849-1:2015, EN ISO 13849-2:2012|
|||EN IEC 61800-5-2:2007|
||EMC Directive (2014/30/EU)|EN IEC 61800-3:2018 – second environment|
|||EN IEC 61326-3-1:2017|
||Low Voltage Directive (2014/35/EU)|EN IEC 61800-5-1:2017|
|**Safety standards**|Safety of Machinery|EN ISO 13849-1:2023, IEC 60204-1:2018|
||Functional Safety|IEC 61508-1:2010, IEC 61508-2:2010,<br>EN IEC 61800-5-2:2017|
|**Safety function**||EN IEC 61800-5-2:2017 Safe Torque<br>Off (STO)|
|||IEC 60204-1:2018 Stop Category 0|
|**Safety performance**|**EN ISO 13849-1:2023**||
||Category|Cat 3|
||Coverage of diagnostic (functional) test|>90% (Medium)|
||Performance Level|Up to PL e|
||Mean Time to Dangerous Failure|High (100 years per channel)|
||**IEC 61508:2010**||
||Safety Integrity Level|Up to SIL 3|
||Probability of Dangerous Failure per Hour|PFH: < 8 FIT|
||Probability of Dangerous Failure on De-<br>mand|PFD: < 5·10<sup>-4</sup>|
||HFT|Hardware Fault Tolerance = 1|
||Subsystem Classification|Type A|
||Proof Test Interval T1|20 years|
||Mission time TM|20 years|

<span id="page-54"></span>

**Table 25: Functional Safety Standards and Performance -** (continued)

|**Directive or Standard**||**Version**|
|---|---|---|
|Reaction time|Input to output response time|< 30 ms|
||Internal fault reaction time of the drive|< 1 s|
|Mode of operation|High demand, Low demand, and Continuous||

### 8.3.6.2 Technical Data

Control input and outputs are galvanically isolated from supply voltage (PELV) and other high-voltage terminals, unless otherwise specified.

**Table 26: 24 V Digital Input for STO Input**

|**Function**|**Data**|
|---|---|
|Input type|Single-ended/floating|
|Logic|PNP|
|Voltage level|0–24 V DC|
|Voltage level, logic 0 PNP|<5 V|
|Voltage level, logic 1 PNP|>11 V|
|Maximum voltage on input @ functional|30 V|
|Maximum voltage on input @ safe state|60 V|
|Input current|8 mA > Ic> 5 mA @ 24 V|
|Equivalent input resistance|3 kΩ< Ri < 4.7 kΩ@ 24 V|
|Isolation|Functional|
|Reverse polarity protection|Yes|
|Maximum input current off-state|0.1 mA|

**Table 27: 24 V Digital Outputs for STO Feedback**

|**Function**|**Data**|
|---|---|
|Output type|Sink/source|
|Voltage rating|24 V DC open collector/60 V maximum|
|Current rating|50 mA|
|Isolation|Functional|
|Overload protection|Yes|
|Reverse polarity protection|Yes|
|ON state voltage|>17.4 V|
|Off state leakage current|0.1 mA|

**Table 28: Auxiliary Voltages**

|**Function**||**Data**|
|---|---|---|
|24 V output, functional safety (X31, X32)|Output voltage|24 V ±15%|
||Maximum load|100 mA|

<span id="page-55"></span>

## 8.3.7 Real-time Clock

**Table 29: Real-time Clock Features in iC7-Aqua Drives with the B5S, A5S, or A5E Control Board**

|**Function**|**Data**||
|---|---|---|
|Real-time clock|Time format|l<br>Year, month, day, weekday, hours,<br>minutes, seconds<br>l<br>Leap year correction|
||Precision|Better than 30 ppm/2.6 s/day|
||Battery backup|Exchangeable coin-cell battery.<br>l<br>Panasonic CR2032 (3 V, 85°C) for<br>Control Board B5S<sup>(1)</sup><br>l<br>Panasonic BR1632 (3 V, 125°C) for<br>Control Board A5S and A5E<sup>(2)</sup>|
||Battery monitor|Yes|
||Expected battery life|Drives with the standard control board B5S:<br>> 15 years, depending on temperature<br>Drives with the advanced control board<br>A5E or A5S: > 9 years, depending on tem-<br>perature|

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

|**Function**|**Data**|
|---|---|
|Ambient temperature|-40...+70 °C (-40...+158 °F)|
|Climatic condition|2K11 (2K2), maximum 95% non-condensing|
|Chemically active substances|2C2 (2C2)|

<span id="page-56"></span>

**Table 30: Ambient Conditions during Transport -** (continued)

|**Function**|**Data**|
|---|---|
|Solid particles (nonconductive)|2S5 (2S5)|
|Vibration|2M5 (2M5)|
|Shock|2M5 (2M5)|
||When installed on equipment: 2M4 (2M4)|
|Biological ambient|2B1 (2B1)|

### 8.3.8.3 Ambient Conditions during Storage

The environments used as reference for the design criteria are described in the standards IEC 60721-3-1:2019, IEC 60721-3-2:2018 and, IEC 60721-3-3:2019, unless otherwise specified. References based on IEC/EN 61800-2 are given in parentheses.

**Table 31: Ambient Conditions during Storage**

|**Function**|**Data**|
|---|---|
|Ambient temperature|-40...+55 °C (-40...+131 °F), 70 °C (158 °F) up to 4 months|
|Climatic condition|1K21 (1K4), maximum 95% non-condensing|
|Chemically active substances|1C2 (1C2)|
|Solid particles (non-conductive)|1S12 (1S12)|
|Vibration|1M11 (1M11)|
|Shock|1M11 (1M11)|
|Biological ambient|1B2 (1B12)|

### 8.3.8.4 Ambient Conditions during Operation

The environments used as reference for the design criteria are described in the standards IEC 60721-3-1:2019, IEC 60721-3-2:2018 and, IEC 60721-3-3:2019, unless otherwise specified. References based on IEC/EN 61800-2 are given in parentheses.

**Table 32: Ambient Conditions during Operation**

|**Function**|**Data**|
|---|---|
|Ambient temperature|l<br>Low overload: -30...+40 °C (-22...+104 °F)<br>l<br>High overload:<br><br>6-pulse (3N) drives: -30...+50 °C (-22...+122 °F)<br><br>Ultra low-harmonic (3H) drives: -30...+45 °C (-22...+113 °F)|
||With derating:<br>l<br>6-pulse frequency converters: -30...+60 °C (-22...+140 °F)<br>l<br>Ultra low-harmonic frequency converters: -30...+50 °C (-22...<br>+122 °F)|
|Climatic condition|3K22 (3K3), maximum 95% non-condensing<sup>(1)(1)</sup>|
|Chemically active substances|l<br>C3 (P1) Medium – non-coated drives (3C2)<br>l<br>C4 (P2) High – coated (3C3)<br><br>IP20/UL Open Type installed in cabinet<br><br>IP21/UL Type 1<br><br>IP54/IP55/UL Type 12|
|Solid particles (nonconductive)|3S6 (3S2)|

<span id="page-57"></span>

**Table 32: Ambient Conditions during Operation -** (continued)

|**Function**|**Data**|
|---|---|
|Vibration|3M12 (3M4)|
|Shock|3M12 (3M4)|
|Biological ambient|3B1 (3B1)|
|Maximum altitude above sea level|Without derating: 1000 m (3300 ft)|
||With derating:|
||l<br>TN/TT/IT grids: 4400 m (14400 ft)|
||l<br>Delta grids: 2000 m (6600 ft)|

_1) To avoid condensation, ensure a maximum rate of change of temperature 0.1°C/minute._

## 8.3.9 Discharge Times

Discharge time is the time required to discharge the DC-link capacitors of the drive after all external power sources have been disconnected.

|**Frame**|**Minimum waiting time (min)**|
|---|---|
|Fx02–Fx03|5|
|Fx04–Fx08|15|
|Fx09–Fx10|20|
|Fx11–Fx12|40|
