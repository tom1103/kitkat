# 5.5 Specifications

**NOTICE**

Voltage can be up to 24 V. Setting the voltage too high can damage the connected encoder.

The voltage is configured in parameter 9.4.3 Encoder Supply Voltage. For details, refer to 5.8.3 <u>Configuration (Menu Index 9.4).</u>

<span id="page-21"></span>

**Table 11: Electrical Specifications for Encoder/Resolver Option OC7M0**

|**Encoder supply voltage [V DC]**|**Maximum current [mA]**|
|---|---|
|24|125|
|15|150|
|12|150|
|8|225|
|5|300|

If the available power is insufficient, it is possible to use an external power supply for the encoder.

**Table 12: Device Type Specifications**

|**Device type**|**Specifications**||**Additional information**|
|---|---|---|---|
||**Data**|**Value**||
|TTL (A, B, Z)|Signal level|0–5 V|Differential signals are preferred, but single signals are also|
||Maximum resolution|65535|supported. For single signals, the trigger threshold is 0.33–<br>0.4 times the encoder supply voltage.|
||Maximum frequency|750 kHz||
|HTL (A, B, Z)|Signal level|0–24 V||
||Maximum resolution|65535||
||Maximum frequency|500 kHz||
|SinCos|Signal level|1 V peak-<br>peak|–|
||Maximum resolution|65535||
||Maximum frequency|750 kHz||
|SSI|Maximum resolution|32 bit|–|
||Maximum data length|64 bit||
||Maximum clock frequency|2 MHz||
|EnDat|Maximum resolution|32 bit|Both EnDat 2.1 and EnDat 2.2 are supported.|
||Maximum data length|64 bit||
||Maximum clock frequency|8.33 MHz||
|HIPERFACE DSL®|Maximum resolution|32 bit|–|
||Maximum data length|64 bit||
||Baud rate|10 Mbps||
|BiSS|Maximum resolution|32 bit|BiSS C is supported.|
||Maximum data length|64 bit||
||Maximum clock frequency|8.33 MHz||
|Resolver|Excitation voltage|2–8 Vrms||
||Excitation frequency|2–20 kHz||
||Maximum number of poles|254||
||Maximum input voltage|7 Vpeak||
||Maximum load|100 mArms||

<span id="page-22"></span>

**Table 12: Device Type Specifications -** (continued)

|**Device type**|**Specifications**||**Additional information**|
|---|---|---|---|
||**Data**|**Value**||
|Encoder simulation (TTL|Voltage level|Minimum:|–|
|Output)||1.5 V||
|||Typical: 2 V<br>differential||
||Maximum resolution|65535||
||Maximum frequency|750 kHz||
||Maximum load|60 mA||

**Table 13: Cable Specifications for Encoder/Resolver Option OC7M0**

|**Cable type**|**Cross-section [mm**<sup>**2**</sup>**(AWG)]**|**Minimum stripping length [mm (in)]**|
|---|---|---|
|Flexible/rigid wire without cable end|0.2–1.5 (26–16)|10 (0.4)|
|sleeves|||
|Flexible wire with cable end sleeves with<br>collar|0.2–0.75 (26–18)||

A standard RS485 interface supports cable lengths up to 1200 m (3940 ft) depending on signal frequency and cable type. Consult the documentation for the respective encoder or resolver for details on the allowed cable length.
