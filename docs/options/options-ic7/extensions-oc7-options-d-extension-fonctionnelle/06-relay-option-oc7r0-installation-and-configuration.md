# 6 Relay Option OC7R0 Installation and Configuration

## 6.1 Overview

The Relay Option OC7R0 makes it possible to extend relay functions with 3 relay outputs: 2 NO/NC and 1 NO rated for up to 250 V AC/2 A. For detailed specifications, see <u>6.3 Specifications.</u>

## 6.2 Pin Assignment

![](_img/p0068-05.png){width=682px}

**Figure 39: Relay Option OC7R0 Terminals**

**Table 50: Functions for Relay Option OC7R0 Terminals**

|**Terminal X101 (**|**Relay T2)**|**Terminal X102**|**(Relay T5)**|**Terminal X103 (Relay**|**T8)**|
|---|---|---|---|---|---|
|**Number**|**Function**|**Number**|**Function**|**Number**|**Function**|
|1|Common|4|Common|7|Common|
|2|Normally Open (NO)|5|Normally Open (NO)|8|Normally Open (NO)|
|3|Normally Closed<br>(NC)|6|Normally Closed<br>(NC)|||

The connectors are coded and cannot be exchanged in the control board.

See <u>6.4.1 Setup and Connection Examples for Relay Option OC7R0</u> for more information on wiring the option.

## 6.3 Specifications

Relays are PELV galvanic isolated from supply voltage and other high-voltage terminals, unless otherwise specified.

**Table 51: Technical Specifications for Relay Option OC7R0**

|**Functions**|**Data**|
|---|---|
|Number of relay outputs|3 (2 NO/NC, 1 NO)|
|Maximum terminal load (AC-1): Resistive|250 V AC, 2 A|
|load||
|Maximum terminal load (AC-15): Inductive|250 V AC, 0.2 A|
|load @ cos =0.4||
|Maximum terminal load (DC-1): Resistive|80 V DC, 2 A|
|load||

<span id="page-69"></span>

**Table 51: Technical Specifications for Relay Option OC7R0 -** (continued)

|**Functions**|**Data**|
|---|---|
|Maximum terminal load (DC-13): Inductive<br>load|24 V DC, 0.1 A|
|Minimum load|24 V DC, 10 mA|
||24 V AC, 20 mA|
|Rated number of cycles (@2 A resistive<br>load)|400 000 switchings|
|Cable type|Cu, 75 °C (167 °F)|
|Cable size|Solid: 0.2–2.5 mm<sup>2</sup>(24–14 AWG)|
||Flexible: 0.2–2.5 mm<sup>2</sup>(24–14 AWG)|
||Flexible with ferrule, without plastic sleeve: 0.25–2.5 mm<sup>2</sup>(24–14 AWG)|
||Flexible without ferrule, with plastic sleeve: 0.25–2.5 mm<sup>2</sup>(24–14 AWG)|
|Maximum cable length|300 m (984 ft)|
|Maximum altitude|4400 m (14400 ft)|
||NOTE: The operating altitude sets requirements on voltages. For the wiring diagrams for<br>different operating altitudes, see6.4.2<br>Wiring DiagramsforDifferent OperatingAltitudes<br>.|
|Ambient temperature|-30 °C...60 °C (-22 °F...140 °F)|
|Weight|0.12 kg (0.26 lb)|
|Environment|Overvoltage category III/pollution degree 2|

## 6.4 Setup and Connection Examples

### 6.4.1 Setup and Connection Examples for Relay Option OC7R0

![](_img/p0069-05.png){width=682px}

**Figure 40: Wiring Configuration for Relay Option OC7R0**

<span id="page-70"></span>

![](_img/p0070-01.png){width=682px}

**Figure 41: Inserting Wires into the Relay Option OC7R0 Connectors**

### 6.4.2 Wiring Diagrams for Different Operating Altitudes

- Operation up to 2000 m (6560 ft) altitude: Each relay can operate at different phase voltages. See <u>Figure 42.</u>

- Operation above 2000 m (6560 ft) altitude: Operation with voltage above 50 V AC requires operation on the same phase voltage. See <u>Figure 43.</u>

- Operation with mixed voltage (24 V) and high voltage is possible. High voltage must be on the same phase. See <u>Figure 44.</u>

![](_img/p0070-07.png){width=232px}

![](_img/p0070-08.png){width=8px}

**Figure 42: Operation up to 2000 m (6560 ft) Altitude**

<span id="page-71"></span>

![](_img/p0071-03.png){width=266px}

**Figure 43: Operation above 2000 m (6560 ft) Altitude with Voltage above 50 V AC**

![](_img/p0071-05.png){width=270px}

**Figure 44: Operation above 2000 m (6560 ft) Altitude with Mixed Voltages**

## 6.5 Parameter Descriptions

### 6.5.1 Relay Output Parameters

To set relay output, see parameter group 5.26.1 General Digital Outputs. For more information on the parameters and available selections, refer to the relevant application guide.

### 6.5.2 Status (Menu Index 9.3)

##### P 9.3.1 Digital Relay Bit Word

**Description:** Shows the digital relay word.

**Default Value:** NA **Parameter Type:** Range (0 — 65535) **Parameter Number:** 4909 **Unit:** - **Data Type:** WORD **Access Type:** Read Only

![](_img/p0071-14.png){width=720px}

<span id="page-72"></span>

**Table 52: Digital Output Mapping for Relay Option OC7R0**

|**Bit number**|**Value**|
|---|---|
|12|Relay X101|
|13|Relay X102|
|14|Relay X103|

##### P 9.3.2 Relay 2 Counter

**Description:** Shows the number of relay switchings.

|**Default Value:**0|**Parameter Type:**Range (0 — 4294967295)|**Parameter Number:**4910|
|---|---|---|
|**Unit:**-|**Data Type:**UDINT|**Access Type:**Read Only|

##### P 9.3.3 Relay 5 Counter

**Description:** Shows the number of relay switchings.

|**Default Value:**0|**Parameter Type:**Range (0 — 4294967295)|**Parameter Number:**4911|
|---|---|---|
|**Unit:**-|**Data Type:**UDINT|**Access Type:**Read Only|

##### P 9.3.4 Relay 8 Counter

**Description:** Shows the number of relay switchings.

|**Default Value:**0|**Parameter Type:**Range (0 — 4294967295)|**Parameter Number:**4912|
|---|---|---|
|**Unit:**-|**Data Type:**UDINT|**Access Type:**Read Only|

<span id="page-73"></span>
