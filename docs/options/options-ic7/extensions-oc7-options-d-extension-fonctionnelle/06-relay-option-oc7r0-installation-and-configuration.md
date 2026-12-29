# 6 Relay Option OC7R0 Installation and Configuration

## 6.1 Overview

The Relay Option OC7R0 makes it possible to extend relay functions with 3 relay outputs: 2 NO/NC and 1 NO rated for up to 250 V AC/2 A. For detailed specifications, see <u>6.3 Specifications.</u>

## 6.2 Pin Assignment

![](_img/p0068-05.png){width=682px}

**Figure 39: Relay Option OC7R0 Terminals**

**Table 50: Functions for Relay Option OC7R0 Terminals**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Terminal X101 (Relay T2)</strong></th><th colspan="2"><strong>Terminal X102 (Relay T5)</strong></th><th colspan="2"><strong>Terminal X103 (Relay T8)</strong></th></tr>
<tr><td><strong>Number</strong></td><td><strong>Function</strong></td><td><strong>Number</strong></td><td><strong>Function</strong></td><td><strong>Number</strong></td><td><strong>Function</strong></td></tr>
<tr><td>1</td><td>Common</td><td>4</td><td>Common</td><td>7</td><td>Common</td></tr>
<tr><td>2</td><td>Normally Open (NO)</td><td>5</td><td>Normally Open (NO)</td><td rowspan="2">8</td><td rowspan="2">Normally Open (NO)</td></tr>
<tr><td>3</td><td>Normally Closed (NC)</td><td>6</td><td>Normally Closed (NC)</td></tr>
</table>
</div>

The connectors are coded and cannot be exchanged in the control board.

See <u>6.4.1 Setup and Connection Examples for Relay Option OC7R0</u> for more information on wiring the option.

## 6.3 Specifications

Relays are PELV galvanic isolated from supply voltage and other high-voltage terminals, unless otherwise specified.

**Table 51: Technical Specifications for Relay Option OC7R0**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Functions</strong></th><th><strong>Data</strong></th></tr>
<tr><td>Number of relay outputs</td><td>3 (2 NO/NC, 1 NO)</td></tr>
<tr><td>Maximum terminal load (AC-1): Resistive load</td><td>250 V AC, 2 A</td></tr>
<tr><td>Maximum terminal load (AC-15): Inductive load @ cos =0.4</td><td>250 V AC, 0.2 A</td></tr>
<tr><td>Maximum terminal load (DC-1): Resistive load</td><td>80 V DC, 2 A</td></tr>
</table>
</div>

<span id="page-69"></span>

**Table 51: Technical Specifications for Relay Option OC7R0 -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Functions</strong></th><th><strong>Data</strong></th></tr>
<tr><td>Maximum terminal load (DC-13): Inductive load</td><td>24 V DC, 0.1 A</td></tr>
<tr><td rowspan="2">Minimum load</td><td>24 V DC, 10 mA</td></tr>
<tr><td>24 V AC, 20 mA</td></tr>
<tr><td>Rated number of cycles (@2 A resistive load)</td><td>400 000 switchings</td></tr>
<tr><td>Cable type</td><td>Cu, 75 °C (167 °F)</td></tr>
<tr><td rowspan="4">Cable size</td><td>Solid: 0.2–2.5 mm<sup>2</sup> (24–14 AWG)</td></tr>
<tr><td>Flexible: 0.2–2.5 mm<sup>2</sup> (24–14 AWG)</td></tr>
<tr><td>Flexible with ferrule, without plastic sleeve: 0.25–2.5 mm<sup>2</sup> (24–14 AWG)</td></tr>
<tr><td>Flexible without ferrule, with plastic sleeve: 0.25–2.5 mm<sup>2</sup> (24–14 AWG)</td></tr>
<tr><td>Maximum cable length</td><td>300 m (984 ft)</td></tr>
<tr><td rowspan="3">Maximum altitude</td><td>4400 m (14400 ft)</td></tr>
<tr><td>NOTE: The operating altitude sets requirements on voltages. For the wiring diagrams for different operating altitudes, see 6.4.2 Wiring Diagrams for Different Operating Altitudes.</td></tr>
<tr><td></td></tr>
<tr><td>Ambient temperature</td><td>-30 °C...60 °C (-22 °F...140 °F)</td></tr>
<tr><td>Weight</td><td>0.12 kg (0.26 lb)</td></tr>
<tr><td>Environment</td><td>Overvoltage category III/pollution degree 2</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit number</strong></th><th><strong>Value</strong></th></tr>
<tr><td>12</td><td>Relay X101</td></tr>
<tr><td>13</td><td>Relay X102</td></tr>
<tr><td>14</td><td>Relay X103</td></tr>
</table>
</div>

##### P 9.3.2 Relay 2 Counter

**Description:** Shows the number of relay switchings.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong> 0</td><td><strong>Parameter Type:</strong> Range (0 — 4294967295)</td><td><strong>Parameter Number:</strong> 4910</td></tr>
<tr><td><strong>Unit:</strong> -</td><td><strong>Data Type:</strong> UDINT</td><td><strong>Access Type:</strong> Read Only</td></tr>
</table>
</div>

##### P 9.3.3 Relay 5 Counter

**Description:** Shows the number of relay switchings.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong> 0</td><td><strong>Parameter Type:</strong> Range (0 — 4294967295)</td><td><strong>Parameter Number:</strong> 4911</td></tr>
<tr><td><strong>Unit:</strong> -</td><td><strong>Data Type:</strong> UDINT</td><td><strong>Access Type:</strong> Read Only</td></tr>
</table>
</div>

##### P 9.3.4 Relay 8 Counter

**Description:** Shows the number of relay switchings.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong> 0</td><td><strong>Parameter Type:</strong> Range (0 — 4294967295)</td><td><strong>Parameter Number:</strong> 4912</td></tr>
<tr><td><strong>Unit:</strong> -</td><td><strong>Data Type:</strong> UDINT</td><td><strong>Access Type:</strong> Read Only</td></tr>
</table>
</div>

<span id="page-73"></span>
