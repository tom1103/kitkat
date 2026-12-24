# 8 Specifications

## 8.1 Ratings

### 8.1.1 Overview

The rating tables provide maximum ratings of the bypass at 2 overload ratings. Pay attention to the supply voltage range when selecting the correct bypass. The overload ratings are:

- Low Overload (LO): Overload capability of 110% for 1 minute every 10 minutes. Typically used where a limited or no overload current is needed, and the maximum ambient temperature is up to 40 °C (104 °F) without derating, or up to 55 °C (131 °F) with derating.

- High Overload (HO1): Overload capability of up to 150% for 1 minute every 10 minutes. This mode supports increased current for a shorter time, for example, acceleration of heavier loads and cyclic operations with long cycle times. The maximum ambient temperature is up to 40 °C (104 °F) without derating and up to 55 °C (131 °F) with derating.

For more information on the overload modes, see 5.7.1 <u>Load Profile Overview.</u>

Typical motor power ratings are given in kW and HP at defined voltage levels for 4-pole IEC2-rated induction motors.

If operated outside nominal conditions, derating is required. For detailed information on derating, see 10.4.1 <u>Derating for Operating Conditions.</u>

The rating tables refer to the bypass by a product code that consists of the product type, mains voltage code, and current rating code as defined in the model code positions 9–17, for example, ”3N04-12A5”. For more information about the model code, see 12.2.1 <u>Model Code Overview.</u>

The input current ratings (ILO-in and IHO1-in) are RMS values. The fundamental input current rating is typically 10% lower.

**Table 5: Abbreviations Used in the Rating Tables**

|**Abbreviation**<sup>(1)</sup>|**Long form**|**Description**|
|---|---|---|
|I[X]-in|Input current|Rated continuous input current at the selected overload capability|
|I[X]|Rated output current|Rated continuous output current of the selected overload capabil-<br>ity|
|I[X]-OL|Overload current|Overload current (1 minute) available for the selected overload ca-<br>pability|
|Ptyp|Typical power|Typical motor power|

_1) In the ratings tables, [X] is replaced with the relevant overload type abbreviation:_

• . _LO: Low Overload_

• . _HO1: High Overload_

### 8.1.2 441–480 V AC, Current and Power Ratings

**Table 6: Current and Power Rating 441–480 V AC – Voltage Class: High (Ptyp in HP at 460 V)**

|**Product code**<sup>(1)</sup>|**Low overload**||||**High overload**||||**Frame**|
|---|---|---|---|---|---|---|---|---|---|
||**ILO-in [A]**|**ILO [A]**|**ILO-OL [A]**|**Ptyp [HP]**|**IHO1-in [A]**|**IHO1 [A]**|**IHO1-OL [A]**|**Ptyp [HP]**||
|3N04-01A3|1.2|1.2|1.3|0.50|0.9|0.8|1.2|0.50|PK11|
|3N04-01A8|1.5|1.6|1.8|0.75|1.1|1.2|1.8|0.75|PK11|
|3N04-02A4|1.9|2.1|2.3|1.0|1.5|1.6|2.4|1.0|PK11|
|3N04-03A0|2.2|2.7|3.0|1.5|1.9|2.1|3.2|1.5|PK11|
|3N04-04A0|2.9|3.4|3.7|2|2.2|2.7|4.1|2|PK11|
|3N04-05A6|4.1|4.8|5.3|3|2.9|3.4|5.1|3|PK11|

<span id="page-29"></span>

**Table 6: Current and Power Rating 441–480 V AC – Voltage Class: High (Ptyp in HP at 460 V) -** (continued)

|**Product code**<sup>(1)</sup>|**Low overload**||||**High overload**||||**Frame**|
|---|---|---|---|---|---|---|---|---|---|
||**ILO-in [A]**|**ILO [A]**|**ILO-OL [A]**|**Ptyp [HP]**|**IHO1-in [A]**|**IHO1 [A]**|**IHO1-OL [A]**|**Ptyp [HP]**||
|3N04-09A2|7.2|8.2|9.0|5|5.5|6.3|9.5|5|PK11|
|3N04-12A5|9.7|11.0|12.1|7.5|7.2|8.2|12.3|7.5|PK11|
|3N04-16A0|13.0|14.5|16.0|10|9.7|11.0|16.5|10|PK11|
|3N04-24A0|18.6|21|23.1|15|12.9|14.5|21.8|15|PK12|
|3N04-31A0|25.1|27|29.7|20|18.6|21|31.5|20|PK12|
|3N04-38A0|30.7|34|37.4|25|25.1|27|40.5|25|PK12|
|3N04-43A0|36.3|40|44|30|30.7|34|51|30|PK12|

_1) The product code consists of the product type, mains voltage, and current rating codes of the model code. For more information, see 12.2.1 Model Code Overview._

## 8.2 General Technical Data

### 8.2.1 Grid Side

**Table 7: Mains Supply**

|**Function**|**Data**|
|---|---|
|Supply voltage (3-phase)|380–480 V AC ±10%, -15% at reduced torque performance, depending on motor type.|
|Grid types|TN, TT, IT, and delta (grounded and ungrounded grids)<sup>(1)</sup><br>For details on the parameters related to grid types, refer to the application guide.|
|Supply frequency|45–65 Hz|
|Maximum temporary imbalance between<br>mains phases|3% of rated voltage, depending on grid impedance.|
|True power factor (λ)|≥ 0.9 nominal at rated load and 400 V AC supply|
|Displacement power factor|Near unity (>0.98)|
|Switching on input supply from a dis-<br>charged drive|Maximum 2 times/minute|
|Environment|Overvoltage category III/pollution degree 2|

_1) For operation on IT and delta grids with ultra low-harmonic (3H) drives in frames FK07 and FB07, contact Danfoss._

### 8.2.2 Motor Output and Motor Data

**Table 8: Motor Output (U, V, W)**

|**Function**|**Data**|
|---|---|
|Output voltage|0–100% of supply voltage|
|Output frequency|0–590 Hz<sup>(1)(1)</sup>|
|Frequency resolution|0.001 Hz|
|Switching on output|Unlimited|

_1) Dependent on voltage, current, and control mode._

<span id="page-30"></span>

### 8.2.3 Torque Characteristics

**Table 9: Torque Characteristics**

|**Function**||**Data**|
|---|---|---|
|Low overload (at LO rat-|Overload torque|110% up to 60 s every 10 minutes|
|ing)|Peak torque – Break-away torque|140% for 2 s|
|High overload (at HO1|Overload torque|150% for 60 s every 10 minutes|
|rating)|Peak torque – Break-away torque|170% for 2 s|
|Torque rise time|VVC+ (Voltage Vector Control)|10 ms|

_1) Within the thermal limit_

### 8.2.4 Control Characteristics

All control characteristics are based on a 4-pole induction motor under the following conditions:

- The bypass has been set up according to motor nameplate data.

- Automatic Motor Adaptation has been conducted.

- The bypass is configured for open-loop operation.

- Motor control mode has been set to VVC+.

- Nominal motor speed is not exceeded.

**Table 10: Control Characteristics**

|**Function**||**Data**|
|---|---|---|
|Static speed accuracy|IM (induction motor)|20% of nominal slip<sup>(1)</sup>|
||PM (permanent magnet motor)|< 1% of nominal speed|
|Dynamic speed accuracy|All motor types|< 1% second with nominal torque step|

_1) The accuracy depends on the motor slip:_

- . _For a 50 Hz, 4-pole motor with a rated speed of 1460 RPM, the slip is 40 RPM. Accuracy is 8 RPM, equal to 0.6%._

- . _For a 50 Hz, 2-pole motor with a rated speed of 2950 RPM, the slip is 85 RPM. Accuracy is 17 RPM, equal to 0.6%._

### 8.2.5 Control I/O

#### 8.2.5.1 Standard Control Board (B5S)

The following I/Os are supported in the integrated I/O of the drive:

- 4 digital inputs

- 2 digital I/O (selected by user)

- 2 analog inputs (voltage or current)

- 1 analog output (voltage or current)

- 2 relay outputs (NC/NO)

- 24 V and 10 V reference for digital and analog I/O

All control circuits operate at PELV potential and must be properly isolated from any external non-PELV voltage source or terminal.

#### 8.2.5.2 Analog Input

Control inputs and outputs are PELV galvanically isolated from supply voltage and other high-voltage terminals, unless otherwise specified.

<span id="page-31"></span>

**Table 11: Analog Input**

|**Function**|**Data**|
|---|---|
|Input modes|Current or Voltage<sup>(1)(1)</sup>|
|Voltage mode|l<br>Voltage range: 0 V–10 V (scalable)<br>l<br>Input impedance: 12 kΩ<br>l<br>Maximum voltage: +12 V/-12 V|
|Current mode|l<br>Current range: 0/4-20 mA (scalable)<br>l<br>Input impedance: 200 Ω<br>l<br>Maximum current: 24 mA|
|Resolution|0.1% of full scale|
|Accuracy|1% of full scale|
|Bandwidth|440 Hz|
|Reaction time|< 1.2 ms|
|Temperature sensor support<sup>(2)(2)</sup>|Pt1000, Ni1000, KTY81, KTY82, KTY84|

_1) The selection is made in the software. For more information, refer to the application guide._

_2) External insulation of the sensor is required to comply with PELV._

#### 8.2.5.3 Analog Output

Control inputs and outputs are PELV galvanically isolated from supply voltage and other high-voltage terminals, unless otherwise specified.

**Table 12: Analog Output**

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

#### 8.2.5.4 Digital and Pulse Input

Control inputs and outputs are PELV galvanically isolated from supply voltage and other high-voltage terminals, unless otherwise specified.

<span id="page-32"></span>

**Table 13: Digital and Pulse Input**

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

#### 8.2.5.5 Digital and Pulse Output

Control inputs and outputs are PELV galvanically isolated from supply voltage and other high-voltage terminals, unless otherwise specified.

**Table 14: Digital and Pulse Output (24 V)**

|**Function**|**Data**|
|---|---|
|Voltage level|0/24 V|
|Maximum output load (sink/source)|50 mA|
|Frequency range - Pulse output|1–100 kHz|
|Maximum load|1 kΩ|
|Maximum capacitive load at maximum frequency|10 nF|
|Pulse output accuracy|0.1% of full scale|
|Resolution of pulse output|>12 bit|

#### 8.2.5.6 Relay Output

Relays provide PELV isolation to supply voltage, other high-voltage terminals, and low-voltage control.

**Table 15: Relay Output**

|**Function**|**Data**|
|---|---|
|Relay configuration|SPDT (NO/NC)|
|Maximum terminal load (AC-1): Resistive load|250 V AC, 2 A|
|Maximum terminal load (AC-15): Inductive load @ cosφ=0.4|250 V AC, 0.2 A|
|Maximum terminal load (DC-1): Resistive load|80 V DC, 2 A|
|Maximum terminal load (DC-13): Inductive load|24 V DC, 0.1 A|
|Minimum load|l<br>24 V DC, 10 mA|
||l<br>24 V AC, 20 mA|
|Rated number of cycles (@2 A resistive load)|400.000 switchings|

<span id="page-33"></span>

#### 8.2.5.7 Auxiliary Voltages

The iC7-HVACR Bypass can have multiple power sources, which must be considered when operating the unit. For information on the necessary safety precautions, refer to the product-specific installation, safety, and operating guides.

Auxiliary voltage outputs are used as a reference for analog and digital inputs. All voltage outputs must be Class 2.

If the mains supply is disconnected from the bypass with an Ethernet-based control board, the auxiliary 24 V input is also used as a backup source for the control and fieldbus connections.

**Table 16: Auxiliary Voltages**

|**Function**||**Data**|
|---|---|---|
|24 V external supply (X61)<sup>(1)</sup>|Input voltage|24 V ± 10%|
||Maximum input current|2 A|
|24 V output, functional safety (X31, X32)|Output voltage|24 V ±15%|
||Maximum load|100 mA|
|10 V output|Output voltage|10 V +2%|
||Maximum load|10 mA|
|24 V output|Output voltage|24 V ±20%|
||Maximum load|150 mA|

_1) Applies to drives with an Ethernet-based control board (B5E) ._

### 8.2.6 Real-time Clock

**Table 17: Real-time Clock Features in the iC7-HVACR Bypass with the B5S Control Board**

|**Function**|**Data**||
|---|---|---|
|Real-time clock|Time format|l<br>Year, month, day, weekday, hours,<br>minutes, seconds|
|||l<br>Leap year correction|
||Precision|Better than 30 ppm/2.6 s/day|
||Battery backup|Exchangeable coin-cell battery.<br>l<br>Panasonic CR2032 (3 V, 85°C) for<br>Control Board B5S<sup>(1)</sup>|
|||l<br>Panasonic BR1632 (3 V, 125°C) for<br>Control Board A5S and A5E<sup>(2)</sup>|
||Battery monitor|Yes|
||Expected battery life|> 15 years, depending on temperature|

> _1) Replace battery with Panasonic type CR2032. Only qualified personnel can exchange the battery._

_2) Replace battery with Panasonic type BR1632/DBN. Only qualified personnel can exchange the battery._

### 8.2.7 Ambient Conditions

#### 8.2.7.1 Ambient Conditions Overview

The bypass is designed for installation and use in weather-protected environments. The bypass has IP21/UL Type 1 protection rating. Conditions are given for:

- Transport (see <u>8.2.7.2 Ambient Conditions during Transport)</u>

- Storage (see 8.2.7.3 <u>Ambient Conditions during Storage)</u>

<span id="page-34"></span>

- Operation (see <u>8.2.7.4 Ambient Conditions during Operation)</u>

#### 8.2.7.2 Ambient Conditions during Transport

The environments used as reference for the design criteria are described in the standards IEC 60721-3-1:2019, IEC 60721-3-2:2018 and, IEC 60721-3-3:2019, unless otherwise specified. References based on IEC/EN 61800-2 are given in parentheses.

**Table 18: Ambient Conditions during Transport**

|**Function**|**Data**|
|---|---|
|Ambient temperature|-40...+70 °C (-40...+158 °F)|
|Climatic condition|2K11 (2K2), maximum 95% non-condensing|
|Chemically active substances|2C2 (2C2)|
|Solid particles (nonconductive)|2S5 (2S5)|
|Vibration|2M5 (2M5)|
|Shock|2M5 (2M5)|
||When installed on equipment: 2M4 (2M4)|
|Biological ambient|2B1 (2B1)|

#### 8.2.7.3 Ambient Conditions during Storage

The environments used as reference for the design criteria are described in the standards IEC 60721-3-1:2019, IEC 60721-3-2:2018 and, IEC 60721-3-3:2019, unless otherwise specified. References based on IEC/EN 61800-2 are given in parentheses.

**Table 19: Ambient Conditions during Storage**

|**Function**|**Data**|
|---|---|
|Ambient temperature|-40...+55 °C (-40...+131 °F), 70 °C (158 °F) up to 4 months|
|Climatic condition|1K21 (1K4), maximum 95% non-condensing|
|Chemically active substances|1C2 (1C2)|
|Solid particles (non-conductive)|1S12 (1S12)|
|Vibration|1M11 (1M11)|
|Shock|1M11 (1M11)|
|Biological ambient|1B2 (1B12)|

#### 8.2.7.4 Ambient Conditions during Operation

The environments used as reference for the design criteria are described in the standards IEC 60721-3-1:2019, IEC 60721-3-2:2018 and, IEC 60721-3-3:2019, unless otherwise specified. References based on IEC/EN 61800-2 are given in parentheses.

**Table 20: Ambient Conditions during Operation**

|**Function**|**Data**|
|---|---|
|Ambient temperature|l<br>Low overload: -10...+40 °C (14...+104 °F)|
||l<br>High overload: -10...+40 °C (14...+104 °F)|
||With derating: -30...+55 °C (-22...+131 °F)|
|Climatic condition|3K22 (3K3), maximum 95% non-condensing<sup>(1)</sup>|
|Chemically active substances|l<br>C3 (P1) Medium – non-coated drives (3C2)|
||<br>IP21/UL Type 1|

<span id="page-35"></span>

**Table 20: Ambient Conditions during Operation -** (continued)

|**Function**|**Data**|
|---|---|
|Solid particles (non-conductive)|3S6 (3S2)|
|Vibration|3M12 (3M4)|
|Shock|3M12 (3M4)|
|Biological ambient|3B1 (3B1)|
|Maximum altitude above sea level|Without derating: 1000 m (3300 ft)|
||With derating:|
||l<br>TN/TT/IT grids: 4400 m (14400 ft)|
||l<br>Delta grids: 2000 m (6600 ft)|

_1) Ensure a maximum rate of change of temperature 0.1°C/minute to avoid condensation._

## 8.3 Fuses and Circuit Breakers

### 8.3.1 Fuse and Circuit Breaker Overview

Factory options include fused disconnect and circuit breaker offering integrated protection. If a short circuit occurs, fuses and circuit breakers protect the bypass and components connected to the bypass.

The recommendations for fuses must be followed to comply with relevant regulations. If recommendations are not followed, and problems occur, warranty may be affected.

For further details, contact Danfoss.

### 8.3.2 UL Compliant Fuses and Circuit Breakers

**NOTICE**

##### DISCONNECT SWITCH SCCR REQUIREMENTS

All units are supplied with a factory installed fused disconnect switch with 100 kA SCCR (+AJFD) or a circuit breaker (+AJCB).

If a circuit breaker is selected, the SCCR rating is either 25 kA or 100 kA SCCR depending on the option configured.

- The product code of the drive determines the specific Class fuse. The product code is stated on the product label.

- For more details on the fuses and circuit breakers, see Table 21.

**Table 21: Disconnect Switch SCCR Requirements for PK11–PK12 Frames (380–480 V Input Voltage)**

|**Product**<br>**code**<sup>(1)</sup>|**hp**|**Input device**<br>**(+ code)**|**SCCR (+ code)**|**SCCR**|**Mains fuse**<br>**(maximum)**|**Drive fuse**<br>**(standard)**|**Drive fuse**<br>**(maximum)**|**Protection**|
|---|---|---|---|---|---|---|---|---|
|3N04-01A|0.5|+AJCB|+AX25K|25 kA|–|LP-CC-6|30 A, Class CC|Circuit breaker|
|3||+AJCB|+AX100|100 kA|–|LP-CC-6|30 A, Class CC|Circuit breaker|
|||+AJFD|+AX100|100 kA|2 A, Class J|LP-CC-6|30 A, Class CC|Fused dis-<br>connect|
|3N04-01A|0.75|+AJCB|+AX25K|25 kA|–|LP-CC-6|30 A, Class CC|Circuit breaker|
|8||+AJCB|+AX100|100 kA|–|LP-CC-6|30 A, Class CC|Circuit breaker|
|||+AJFD|+AX100|100 kA|3 A, Class J|LP-CC-6|30 A, Class CC|Fused dis-<br>connect|

<span id="page-36"></span>

**Table 21: Disconnect Switch SCCR Requirements for PK11–PK12 Frames (380–480 V Input Voltage) -** (continued)

|**Product**<br>**code**<sup>(1)</sup>|**hp**|**Input device**<br>**(+ code)**|**SCCR (+ code)**|**SCCR**|**Mains fuse**<br>**(maximum)**|**Drive fuse**<br>**(standard)**|**Drive fuse**<br>**(maximum)**|**Protection**|
|---|---|---|---|---|---|---|---|---|
|3N04-02A|1|+AJCB|+AX25K|25 kA|–|LP-CC-6|30 A, Class CC|Circuit breaker|
|4||+AJCB|+AX100|100 kA|–|LP-CC-6|30 A, Class CC|Circuit breaker|
|||+AJFD|+AX100|100 kA|4 A, Class J|LP-CC-6|30 A, Class CC|Fused dis-<br>connect|
|3N04-03A|1.5|+AJCB|+AX25K|25 kA|–|LP-CC-6|30 A, Class CC|Circuit breaker|
|0||+AJCB|+AX100|100 kA|–|LP-CC-6|30 A, Class CC|Circuit breaker|
|||+AJFD|+AX100|100 kA|6 A, Class J|LP-CC-6|30 A, Class CC|Fused dis-<br>connect|
|3N04-04A<br>|2|+AJCB|+AX25K|25 kA|–|LP-CC-10|30 A, Class CC|Circuit breaker|
|0||+AJCB|+AX100|100 kA|–|LP-CC-10|30 A, Class CC|Circuit breaker|
|||+AJFD|+AX100|100 kA|6 A, Class J|LP-CC-10|30 A, Class CC|Fused dis-<br>connect|
|3N04-05A|3|+AJCB|+AX25K|25 kA|–|LP-CC-10|30 A, Class CC|Circuit breaker|
|6||+AJCB|+AX100|100 kA|–|LP-CC-10|30 A, Class CC|Circuit breaker|
|||+AJFD|+AX100|100 kA|10 A, Class J|LP-CC-10|30 A, Class CC|Fused dis-<br>connect|
|3N04-09A|5|+AJCB|+AX25K|25 kA|–|LP-CC-20|30 A, Class CC|Circuit breaker|
|2||+AJCB|+AX100|100 kA|–|LP-CC-20|30 A, Class CC|Circuit breaker|
|||+AJFD|+AX100|100 kA|15 A, Class J|LP-CC-20|30 A, Class CC|Fused dis-<br>connect|
|3N04-12A<br>|7.5|+AJCB|+AX25K|25 kA|–|LP-CC-25|30 A, Class CC|Circuit breaker|
|5||+AJCB|+AX100|100 kA|–|LP-CC-25|30 A, Class CC|Circuit breaker|
|||+AJFD|+AX100|100 kA|25 A, Class J|LP-CC-25|30 A, Class CC|Fused dis-<br>connect|
|3N04-16A|10|+AJCB|+AX25K|25 kA|–|LP-CC-30|30 A, Class CC|Circuit breaker|
|0||+AJCB|+AX100|100 kA|–|LP-CC-30|30 A, Class CC|Circuit breaker|
|||+AJFD|+AX100|100 kA|30 A, Class J|LP-CC-30|30 A, Class CC|Fused dis-<br>connect|
|3N04-24A|15|+AJCB|+AX25K|25 kA|–|80FE|60 A, Class T|Circuit breaker|
|0||+AJCB|+AX100|100 kA|–|80FE|60 A, Class T|Circuit breaker|
|||+AJFD|+AX100|100 kA|40 A, Class J|80FE|60 A, Class T|Fused dis-<br>connect|
|3N04-31A|20|+AJCB|+AX25K|25 kA|–|80FE|60 A, Class T|Circuit breaker|
|0||+AJCB|+AX100|100 kA|–|80FE|60 A, Class T|Circuit breaker|
|||+AJFD|+AX100|100 kA|50 A, Class J|80FE|60 A, Class T|Fused dis-<br>connect|

<span id="page-37"></span>

**Table 21: Disconnect Switch SCCR Requirements for PK11–PK12 Frames (380–480 V Input Voltage) -** (continued)

|**Product**<br>**code**<sup>(1)</sup>|**hp**|**Input device**<br>**(+ code)**|**SCCR (+ code)**|**SCCR**|**Mains fuse**<br>**(maximum)**|**Drive fuse**<br>**(standard)**|**Drive fuse**<br>**(maximum)**|**Protection**|
|---|---|---|---|---|---|---|---|---|
|3N04-38A|25|+AJCB|+AX25K|25 kA|–|80FE|60 A, Class T|Circuit breaker|
|0||+AJCB|+AX100|100 kA|–|80FE|60 A, Class T|Circuit breaker|
|||+AJFD|+AX100|100 kA|60 A, Class J|80FE|60 A, Class T|Fused dis-<br>connect|
|3N04-43A|30|+AJCB|+AX25K|25 kA|–|80FE|60 A, Class T|Circuit breaker|
|0||+AJCB|+AX100|100 kA|–|80FE|60 A, Class T|Circuit breaker|
|||+AJFD|+AX100|100 kA|60 A, Class J|80FE|60 A, Class T|Fused dis-<br>connect|

_1) The product code consists of the product type, mains voltage, and current rating of the model code. For more information, see 12.2.1 Model Code Overview._

## 8.4 Mains, Motor, and Ground Cables

To ensure proper operation, observe the cross-section dimensions, stripping length, and tightening torques. Further details are stated in the product-specific installation guides, including the torque for bypass units delivered with fusible disconnect (+AJFD) or circuit breaker (+AJCB).

The dimensions apply to both solid and stranded cables. Proper connections must be secured by removing the oxide layer and applying joint compound.

NOTE: Using a cable with the maximum allowed cross-section requires more effort during the installation.

![](_img/p0037-08.png){width=682px}

**Figure 6: Cross-section and Stripping Length for Power Cables**

<span id="page-38"></span>

## 8.5 Motor and Control Cable Lengths

**Table 22: Cable Lengths**

|**Cable type**|**Maximum length [m (ft)]**|
|---|---|
|Motor cable|Shielded: 300 (984)|
||Unshielded: 300 (984)|
|Control panel|10 (33)<sup>(1)</sup>|

_1) Use the Control Panel Cable, available in 2.5 m (8 ft), 5 m (16 ft), and 10 m (33 ft)._

## 8.6 Cooling and Power Losses

The iC7-HVACR Bypass dissipates heat due to power loss when powered on and running. The main heat dissipating sources are:

- Cooling of power components (IGBTs, SCRs, or rectifiers).

- DC-link inductor

- DC-link capacitors

- Busbars

[Power loss data at other operating points according to IEC 61800-9-2 is available in MyDrive® Energy (https://](https://energy.mydrive.danfoss.com/) <u>[energy.mydrive.danfoss.com/).](https://energy.mydrive.danfoss.com/)</u>

**Table 23: Power Loss by Unit**

|**Product code**<sup>(1)</sup>|**Low overload**||**High overload**||
|---|---|---|---|---|
||**Ptyp**<br>(2)|**Pmax**<br>(3)|**Ptyp**|**Pmax**|
|3N04-01A3|36 W|39 W|35 W|37 W|
|3N04-01A8|38 W|43 W|36 W|39 W|
|3N04-02A4|41 W|51 W|40 W|45 W|
|3N04-03A0|44 W|60 W|42 W|53 W|
|3N04-04A0|49 W|73 W|44 W|60 W|
|3N04-05A6|57 W|86 W|49 W|68 W|
|3N04-07A2|66 W|107 W|57 W|86 W|
|3N04-09A2|75 W|139 W|64 W|108 W|
|3N04-12A5|84 W|179 W|76 W|126 W|
|3N04-16A0|105 W|229 W|91 W|176 W|
|3N04-24A0|142 W|342 W|103 W|213 W|
|3N04-31A0|187 W|432 W|152 W|319 W|
|3N04-38A0|215 W|529 W|179 W|408 W|
|3N04-43A0|241 W|596 W|214 W|506 W|

_1) The product code consists of the product type, mains voltage, and current rating code of the model code. For more information, see 12.2.1 Model Code Overview._

> _2) Absolute power loss at 50% rated output frequency, and 50% of rated current._

_3) Absolute power loss at 100% rated output frequency, and 100% of rated current._

## 8.7 EMC Emission Requirements

According to the EMC product standard for the iC7-HVACR Bypass, EN/IEC 61800-3, the EMC requirements depend on the intended use of the bypass. Four categories are defined in the EMC product standard. The definitions of the 4 compliance classes are given in <u>Table 24.</u>

<span id="page-39"></span>

**Table 24: Compliance Class and Intended Use of the iC7-HVACR Bypass**

|**Compliance class**|**Intended use**|
|---|---|
|C3|Bypass units installed in the 2nd environment (industrial) with a supply voltage lower than 1000 V.|

## 8.8 Weights and Dimensions

Specific weights for each frame are also listed in the Danfoss Product Configuration Tool.

**Table 25: Dimensions and Maximum Weight for the iC7-HVACR Bypass as Shipped on Pallet**

|**Frame**|**Height [mm (in)]**|**Width [mm (in)]**|**Depth [mm (in)]**|**Maximum weight [kg (lb)]**|
|---|---|---|---|---|
|PK11|1219 (48.0)|330 (13.0)|518 (20.4)|27.4 (60.3)|
|PK12|1416 (55.8)|406 (16.0)|518 (20.4)|47.4 (104.5)|

**Table 26: Dimensions and Maximum Weight for iC7-HVACR Bypass Unit**

|**Frame**|**Height [mm (in)]**|**Width [mm (in)]**|**Depth [mm (in)]**|**Maximum weight [kg (lb)]**|
|---|---|---|---|---|
|PK11|1021 (40.2)|143 (5.6)|295 (11.6)|18.3 (40.3)|
|PK12|1212 (47.7)|219 (8.6)|335 (13.2)|33.8 (74.5)|

<span id="page-40"></span>
