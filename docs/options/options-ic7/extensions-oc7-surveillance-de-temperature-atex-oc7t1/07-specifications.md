# 7 Specifications

## 7.1 Mains Supply

**Table 4: Specifications for Mains Supply**

|**Function**|**Data**|
|---|---|
|Rated supply voltage Us|24 V DC|
|Tolerance|20%|
|Power consumption|< 5 W|

## 7.2 Control Inputs and Outputs

### 7.2.1 Option PTC Thermistor Connection T5 and T6

**Table 5: Specification for PTC Thermistor Connection T5 and T6**

|**Function**|**Data**|
|---|---|
|Standard|DIN VDE V0898-1-401|
|Numbers|Set with 1, 3, or 6 PTCs in series|
|Cutout point|3.3 kΩ...3.65 kΩ...3.85 kΩ|
|Reclosing point|1.7 kΩ...1.8 kΩ...1.95 kΩ|
|Collective resistance cold sensors|≤1.65 kΩ|
|Terminal voltage (sensors)|≤2.5 V at R ≤3.65 kΩ, ≤9 V at R=∞|
|Terminal current (sensors)|≤1 mA|
|Short circuit|20Ω≤40Ω|
|Power consumption|≤2 mW|

### 7.2.2 Safe Torque Off Terminals T1 and T2

**Table 6: Specifications for Safe Torque Off Terminals T1 and T2**

|**Function**|**Data**|
|---|---|
|Output|PNP transistor|
|Logical voltage level|0–24 V DC|
|Voltage, Low=0|PNP <4 V DC|
|Voltage, High=1|PNP >20 V DC|
|Current|10 mA|

### 7.2.3 Logic Out, T3

**Table 7: Specifications for Terminal T3**

|**Function**|**Data**|
|---|---|
|Output|PNP transistor|
|Logical voltage level|0–24 V DC|
|Voltage, Low=0|PNP <5 V DC|

<span id="page-30"></span>

**Table 7: Specifications for Terminal T3 -** (continued)

|**Function**|**Data**|
|---|---|
|Voltage, High=1|PNP >10 V DC|
|Current|10 mA|

## 7.3 Ambient Conditions

### 7.3.1 Environment

**Table 8: Environmental Conditions**

|**Function**|**Data**|
|---|---|
|Rated ambient temperature range, Ta|-20 °C...+55 °C (-4 °F…131 °F)|
|Relative humidity|5–95%, without condensation|
|EMC - Immunity Industry Standard|EN 61000-6-2|
|EMC - Emission Industry Standard|EN 61000-6-4|
|Vibration resistance|10–1000 Hz 1.14 g|
|Shock resistance|5 g|

### 7.3.2 Testing Conditions

**Table 9: Testing Conditions**

|**Function**|**Data**|
|---|---|
|Standards|EN 60947-8|
|Rated impulse voltage|6000 V|
|Overvoltage category|III|
|Contamination level|2|
|Rated insulation voltage UI|690 V|
|Safe separation up to UI|690 V|

## 7.4 Other Specifications

**Table 10: Other Specifications**

|**Function**|**Data**|
|---|---|
|Dimensions H x W x T|62 x 133 x 20 mm (2.44 x 5.24 x 0.79 in)|
|Wire connection, solid wire|1 x 0.25–2.5 mm<sup>2</sup>(AWG 23–13 solid wire)|
|Insulation strip length|10–11 mm (0.39–0.43 in)|
|Protection rating IEC 60529|IP20|
|Weight|≈ 0.1 kg (0.22 lb)|
|Mean Time Between Failures (MTBF)<sup>(1)</sup>|162 years|

_1) The value at 40 °C (140 °F) ambient temperature_

<span id="page-31"></span>

## 7.5 Safety Characteristics of the ATEX Temperature Monitor OC7T1

The safety characteristics stated in Table 11 and Table 12 apply only to the ATEX Temperature Monitor OC7T1 safety option and do not represent the complete safety performance of the temperature monitoring function. The complete safety performance of the temperature monitoring function is obtained by combining the safety characteristics of the ATEX Temperature Monitor OC7T1 safety option with the safety characteristics of the drive to which the option is connected. For details on the applicable safety characteristics of the drive, refer to the functional safety operating guide of the drive in use:

- <u>[iC7-Automation Functional Safety Operating Guide (danfoss.com)](https://assets.danfoss.com/documents/latest/457444/AQ319741840653en-000501.pdf)</u>

- <u>[iC7 Series Air-cooled and Liquid-cooled System Modules Functional Safety Operating Guide](https://assets.danfoss.com/documents/latest/601564/AQ477043679710en-010501.pdf)</u>

The safety characteristics are based on the following fault exclusions for the safety circuit wiring, including the wiring between terminals T1 and T2 of the ATEX Temperature Monitor OC7T1 and terminals T42 and T43 of the connected drive:

- Open-circuit and short-circuit faults in the safety circuit wiring.

- If external emergency stop devices are used, emergency stop button contact failures, including failure to open and short circuits between adjacent contacts.

The functional safety data stated are valid for an ambient temperature of 40 °C (104 °F). Safety data for other ambient temperatures is available on request.

**Table 11: Performance Values according to IEC 61508**

|**Function**|**Data**|
|---|---|
|Safety integrity level (SIL)|SIL 2|
|Hardware fault tolerance (HFT)|0|
|Subsystem classification|Type A|
|Average probability of dangerous failures on demand (PFDavg)|1.07E-04|
|Average frequency of dangerous failures per hour (1/h) (PFH)|2.44E-08|
|Proof test interval (T1)|1 year|
|Mission time (TM)|10 years|
|Mode of operation|High Demand, Low demand|

**Table 12: PFD Values according to Different Proof Test Intervals**

|**Proof test interval**|**PFDavg**|
|---|---|
|1 year|1.07E-04|
|2 years|2.14E-04|
|3 years|3.20E-04|
|5 years|5.34E-04|
|10 years|1.07E-03|

Typical motor thermal protection applications according to EN 60079-14 are considered low-demand applications. Observe the proof test interval according to EN 60079-17 for electrical equipment ≤3 years.

<span id="page-32"></span>
