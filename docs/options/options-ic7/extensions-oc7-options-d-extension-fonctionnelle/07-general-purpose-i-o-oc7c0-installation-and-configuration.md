# 7 General Purpose I/O OC7C0 Installation and Configuration

## 7.1 Overview

The General Purpose I/O option adds 3 digital inputs, 2 digital outputs, 2 analog inputs, 1 analog output, and temperature measurement support.

For detailed specifications, see <u>7.3.1 General Purpose I/O OC7C0 Specifications.</u>

## 7.2 Pin Assignment

![](_img/p0073-06.png){width=682px}

**Figure 45: General Purpose I/O Option Terminals**

**Table 53: Pin Assignment and Function for General Purpose I/O**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numbering</strong></th><th><strong>Functions</strong><sup>(1)(1)</sup></th><th><strong>Numbering</strong></th><th><strong>Functions</strong></th></tr>
<tr><td>1</td><td>+ 10 V</td><td>2</td><td>Analog input 1 (T2)</td></tr>
<tr><td>3</td><td>Analog input 2 (T3)</td><td>4</td><td>Analog output (T4)</td></tr>
<tr><td>5</td><td>GND</td><td>6</td><td>GND</td></tr>
<tr><td>7</td><td>Digital output 1 (T7)</td><td>8</td><td>Digital output 2 (T8)</td></tr>
<tr><td>9</td><td>24 V</td><td>10</td><td>DGND</td></tr>
<tr><td>11</td><td>Digital input 1 (T11)</td><td>12</td><td>Digital input 2 (T12)</td></tr>
<tr><td>13</td><td>Digital input 3 (T13)</td><td>14</td><td>DGND</td></tr>
</table>
</div>

_1) The designations in brackets indicate terminal addressing in software._

## 7.3 Specifications

### 7.3.1 General Purpose I/O OC7C0 Specifications

**Table 54: Technical Specifications for General Purpose I/O OC7C0**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Functions</strong></th><th><strong>Data</strong></th></tr>
<tr><td>Cable type</td><td>Cu, 75 °C (167 °F)</td></tr>
<tr><td>Flexible/rigid wire without cable end sleeves</td><td>0.2–1.5 mm² (24–16 AWG)</td></tr>
<tr><td>Flexible wire without cable end sleeves</td><td>0.2–1.5 mm² (24–16 AWG)</td></tr>
<tr><td>Maximum altitude</td><td>4400 m (14400 ft)</td></tr>
<tr><td>Protection rating</td><td>IP00/UL Open Type</td></tr>
</table>
</div>

<span id="page-74"></span>

Functional Extension Options > Operating Guide > General Purpose I/O OC7C0 Installation and Configuration

**Table 54: Technical Specifications for General Purpose I/O OC7C0 -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Functions</strong></th><th><strong>Data</strong></th></tr>
<tr><td>Ambient temperature</td><td>-30 °C…60 °C (-22 °F…140 °F)</td></tr>
<tr><td>Weight</td><td>0.113 kg (0.25 lb)</td></tr>
</table>
</div>

### 7.3.2 I/O Specifications

#### 7.3.2.1 Analog Input

Control inputs and outputs are PELV galvanically isolated from supply voltage and other high-voltage terminals, unless otherwise specified.

**Table 55: Analog Input**

|**Function**|**Data**|
|---|---|
|Input modes|Current or Voltage<sup>(1)</sup>|
|Voltage mode|l<br>Voltage range: -10 V to 10 V (scalable)<br>l<br>Input impedance: 10 kΩ<br>l<br>Maximum voltage: +12 V/-12 V|
|Current mode|l<br>Current range: 0/4-20 mA (scalable)<br>l<br>Input impedance: 200 Ω<br>l<br>Maximum current: 24 mA|
|Resolution|0.1% of full scale|
|Accuracy|1% of full scale|
|Bandwidth|440 Hz|
|Reaction time|1 ms|
|Temperature sensor support<sup>(2)</sup>|Pt1000, Pt100, 2xPt100, 3xPt100, Ni1000, KTY81, KTY82, KTY84|

_1) The selection is made in the software. For more information, refer to the application guide._

_2) External insulation of the sensor is required to comply with PELV. See 7.4 Setup and Connection Examples for the wiring configuration._

#### 7.3.2.2 Analog Output

Control inputs and outputs are PELV galvanically isolated from supply voltage and other high-voltage terminals, unless otherwise specified.

**Table 56: Analog Output**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Function</strong></th><th><strong>Data</strong></th></tr>
<tr><td>Output modes</td><td>Current or Voltage<sup>(1)</sup></td></tr>
<tr><td>Current mode</td><td>Current 0/4-20 mA (scalable)<br>Minimum load resistor to GND: 500 Ω</td></tr>
<tr><td>Voltage mode</td><td>Voltage 0–10 V (scalable)</td></tr>
<tr><td>Resolution</td><td>0.1% of full scale</td></tr>
<tr><td>Accuracy</td><td>1% of full scale</td></tr>
<tr><td>Bandwidth</td><td>440 Hz</td></tr>
<tr><td>Reaction time</td><td>1 ms</td></tr>
</table>
</div>

_1) The selection is made in the software. For more information, refer to the application guide._

<span id="page-75"></span>

#### 7.3.2.3 Digital and Encoder/Pulse Input

Control inputs and outputs are PELV galvanically isolated from supply voltage and other high-voltage terminals, unless otherwise specified.

**Table 57: Digital and Encoder/Pulse Input**

|**Function**||**Data**|
|---|---|---|
|Digital input|Logic|PNP or NPN<sup>(1)</sup>|
||Voltage levels|0/24 V|
||PNP|l<br>0: <5 V DC|
|||l<br>1: >11 V DC|
||NPN|l<br>0: >19 V DC|
|||l<br>1: < 13 V DC|
||Maximum allowed voltage|30 V DC|
||Input resistance|4.8 kΩ|
|Thermistor input|PTC<sup>(2)</sup>|1.5–4 kΩ|
|Pulse input|Pulse frequency range|0–110 kHz|
||Minimum duty cycle|40%|
||Accuracy|l<br>Position resolution: 24 bit<br>l<br>Speed resolution: 24 bit|
|Encoder input|Signal type|24 V single line A and B|
||Maximum frequency|110 kHz|
||Maximum resolution|65535|

_1) PNP and NPN functionality depends on the wiring as shown in 7.4 Setup and Connection Examples._

_2) External insulation of the sensor is required to comply with PELV. A series resistor must be used._

#### 7.3.2.4 Digital and Pulse Output

Control inputs and outputs are PELV galvanically isolated from supply voltage and other high-voltage terminals, unless otherwise specified.

**Table 58: Digital and Pulse Output (24 V)**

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

<span id="page-76"></span>

## 7.4 Setup and Connection Examples

![](_img/p0076-02.png){width=682px}

**Figure 46: Wiring Configuration for General Purpose I/O Option OC7C0, Terminal X14**

The digital input is isolated from the analog signal. If used with common ground, the connection is made between GND and DGND.

![](_img/p0076-05.png){width=682px}

**Figure 47: Wiring Configuration for General Purpose I/O Option Using Digital Input with PNP Configuration**

<span id="page-77"></span>

![](_img/p0077-01.png){width=252px}

**Figure 48: Wiring Configuration for General Purpose I/O Option Using Digital Input with NPN Configuration**

When using digital input with NPN configuration, DGND is connected to pin 9 (24 V).

![](_img/p0077-05.png){width=682px}

**Figure 49: Wiring Diagram for General Purpose I/O Option with Connections for Pt100 Sensors**

## 7.5 Parameter Descriptions

### 7.5.1 I/O Status (Menu Index 9.3)

##### P 9.3.1 Digital Input Status

**Description:** Shows the digital input I/O word. Each bit represents the status of a digital input.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong> NA</td><td><strong>Parameter Type:</strong> Range (0 — 65535)</td><td><strong>Parameter Number:</strong> 1614</td></tr>
<tr><td><strong>Unit:</strong> -</td><td><strong>Data Type:</strong> WORD</td><td><strong>Access Type:</strong> Read Only</td></tr>
</table>
</div>

**Table 59: Bit Descriptions for Digital Input**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit number</strong></th><th><strong>Bit name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>DigIn1 (T11)</td><td>Digital Input T11</td></tr>
<tr><td>1</td><td>DigIn2 (T12)</td><td>Digital Input T12</td></tr>
</table>
</div>

<span id="page-78"></span>

**Table 59: Bit Descriptions for Digital Input -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit number</strong></th><th><strong>Bit name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>2</td><td>DigIn3 (T13)</td><td>Digital Input T13</td></tr>
<tr><td>3–15</td><td>Not in use</td><td>–</td></tr>
</table>
</div>

##### P 9.3.2 Digital Output Status

**Description:** Shows the digital output I/O word. Each bit represents the status of a digital output.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong> NA</td><td><strong>Parameter Type:</strong> Range (0 — 65535)</td><td><strong>Parameter Number:</strong> 1615</td></tr>
<tr><td><strong>Unit:</strong> -</td><td><strong>Data Type:</strong> WORD</td><td><strong>Access Type:</strong> Read Only</td></tr>
</table>
</div>

**Table 60: Bit Descriptions for Digital Output**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit number</strong></th><th><strong>Bit name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>DigOut07 (T7</td><td>Digital Output T7</td></tr>
<tr><td>1</td><td>DigOut08 (T8)</td><td>Digital Output T8</td></tr>
<tr><td>2–15</td><td>Not in use</td><td>–</td></tr>
</table>
</div>

##### P 9.3.3 T2 Analog Input Value

**Description:** Shows the actual value of the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong> NA</td><td><strong>Parameter Type:</strong> Range (-20 — 20)</td><td><strong>Parameter Number:</strong> 1620</td></tr>
<tr><td><strong>Unit:</strong> -</td><td><strong>Data Type:</strong> REAL</td><td><strong>Access Type:</strong> Read Only</td></tr>
</table>
</div>

##### P 9.3.4 T3 Analog Input Value

**Description:** Shows the actual value of the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong> NA</td><td><strong>Parameter Type:</strong> Range (-20 — 20)</td><td><strong>Parameter Number:</strong> 1621</td></tr>
<tr><td><strong>Unit:</strong> -</td><td><strong>Data Type:</strong> REAL</td><td><strong>Access Type:</strong> Read Only</td></tr>
</table>
</div>

##### P 9.3.5 T4 Analog Output Value

**Description:** Shows the actual value of the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong> NA</td><td><strong>Parameter Type:</strong> Range (0 — 20)</td><td><strong>Parameter Number:</strong> 1622</td></tr>
<tr><td><strong>Unit:</strong> -</td><td><strong>Data Type:</strong> REAL</td><td><strong>Access Type:</strong> Read Only</td></tr>
</table>
</div>

##### P 9.3.6 T2 Temperature Value

**Description:** Shows the measured temperature of the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong> NA</td><td><strong>Parameter Type:</strong> Range (-1000 — 1000)</td><td><strong>Parameter Number:</strong> 4966</td></tr>
<tr><td><strong>Unit:</strong> °C</td><td><strong>Data Type:</strong> REAL</td><td><strong>Access Type:</strong> Read Only</td></tr>
</table>
</div>

##### P 9.3.7 T3 Temperature Value

**Description:** Shows the measured temperature of the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong> NA</td><td><strong>Parameter Type:</strong> Range (-1000 — 1000)</td><td><strong>Parameter Number:</strong> 4967</td></tr>
<tr><td><strong>Unit:</strong> °C</td><td><strong>Data Type:</strong> REAL</td><td><strong>Access Type:</strong> Read Only</td></tr>
</table>
</div>

<span id="page-79"></span>

### 7.5.2 Input T2 (Menu Index 9.4.1)

##### P 9.4.1.1 T2 Terminal Mode

**Description:** Select the mode for the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong> 0 [Inactive]</td><td><strong>Parameter Type:</strong> Selection</td><td><strong>Parameter Number:</strong> 4915</td></tr>
<tr><td><strong>Unit:</strong> -</td><td><strong>Data Type:</strong> UINT</td><td><strong>Access Type:</strong> Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection number</strong></th><th><strong>Selection name</strong></th></tr>
<tr><td>0</td><td>Inactive</td></tr>
<tr><td>6</td><td>Analog Input</td></tr>
<tr><td>7</td><td>Temperature input</td></tr>
</table>
</div>

##### P 9.4.1.2 T2 Terminal Type

**Description:** Select the type of the terminal. If voltage is selected, the unit is V. If current is selected, the unit is mA.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong> 1 [Voltage]</td><td><strong>Parameter Type:</strong> Selection</td><td><strong>Parameter Number:</strong> 4916</td></tr>
<tr><td><strong>Unit:</strong> -</td><td><strong>Data Type:</strong> UINT</td><td><strong>Access Type:</strong> Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection number</strong></th><th><strong>Selection name</strong></th></tr>
<tr><td>1</td><td>Voltage</td></tr>
<tr><td>2</td><td>Current</td></tr>
</table>
</div>

##### P 9.4.1.3 T2 Minimum Value

**Description:** Set the voltage or current representing 0% of the signal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong> 0</td><td><strong>Parameter Type:</strong> Range (-20 — 20)</td><td><strong>Parameter Number:</strong> 4917</td></tr>
<tr><td><strong>Unit:</strong> -</td><td><strong>Data Type:</strong> REAL</td><td><strong>Access Type:</strong> Read/Write</td></tr>
</table>
</div>

##### P 9.4.1.4 T2 Maximum Value

**Description:** Set the voltage or current representing 100% of the signal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong> 10</td><td><strong>Parameter Type:</strong> Range (-20 — 20)</td><td><strong>Parameter Number:</strong> 4918</td></tr>
<tr><td><strong>Unit:</strong> -</td><td><strong>Data Type:</strong> REAL</td><td><strong>Access Type:</strong> Read/Write</td></tr>
</table>
</div>

##### P 9.4.1.5 T2 Filter Time

**Description:** Set the filter time for the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong> 0</td><td><strong>Parameter Type:</strong> Range (0 — 60000.00)</td><td><strong>Parameter Number:</strong> 4919</td></tr>
<tr><td><strong>Unit:</strong> ms</td><td><strong>Data Type:</strong> REAL</td><td><strong>Access Type:</strong> Read/Write</td></tr>
</table>
</div>

<span id="page-80"></span>

##### P 9.4.1.6 T2 Live Zero Threshold Value

**Description:** Set the live zero threshold value for the terminal. The response to a live zero event is defined with parameter "5.2.15.2 Live Zero Response".

**Default Value:** -10 **Parameter Type:** Range (-20 — 20) **Parameter Number:** 4920 **Unit:** - **Data Type:** REAL **Access Type:** Read/Write

##### P 9.4.1.7 T2 Live Zero Timeout Value

**Description:** Set the live zero timeout value for the terminal. The response to a live zero event is defined with parameter "5.2.15.2 Live Zero Response".

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong> 0.0</td><td><strong>Parameter Type:</strong> Range (0.0 — 60.0)</td><td><strong>Parameter Number:</strong> 4921</td></tr>
<tr><td><strong>Unit:</strong> s</td><td><strong>Data Type:</strong> REAL</td><td><strong>Access Type:</strong> Read/Write</td></tr>
</table>
</div>

##### P 9.4.1.8 T2 Temperature Sensor type

**Description:** Select which type of temperature sensor is connected to the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong> 0 [No sensor]</td><td><strong>Parameter Type:</strong> Selection</td><td><strong>Parameter Number:</strong> 4922</td></tr>
<tr><td><strong>Unit:</strong> -</td><td><strong>Data Type:</strong> UINT</td><td><strong>Access Type:</strong> Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection number</strong></th><th><strong>Selection name</strong></th></tr>
<tr><td>0</td><td>No sensor</td></tr>
<tr><td>1</td><td>Pt100</td></tr>
<tr><td>2</td><td>2xPt100</td></tr>
<tr><td>3</td><td>3xPt100</td></tr>
<tr><td>4</td><td>Pt1000</td></tr>
<tr><td>5</td><td>Ni1000Tk5000</td></tr>
<tr><td>6</td><td>Ni1000Tk6180</td></tr>
<tr><td>7</td><td>KTY84-1x0</td></tr>
<tr><td>10</td><td>KTY81/82-1x0</td></tr>
<tr><td>11</td><td>KTY81/82-121</td></tr>
<tr><td>12</td><td>KTY81/82-122</td></tr>
</table>
</div>

### 7.5.3 Input T3 (Menu Index 9.4.2)

##### P 9.4.2.1 T3 Terminal Mode

**Description:** Select the mode for the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong> 0 [Inactive]</td><td><strong>Parameter Type:</strong> Selection</td><td><strong>Parameter Number:</strong> 4925</td></tr>
<tr><td><strong>Unit:</strong> -</td><td><strong>Data Type:</strong> UINT</td><td><strong>Access Type:</strong> Read/Write</td></tr>
</table>
</div>

<span id="page-81"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection number</strong></th><th><strong>Selection name</strong></th></tr>
<tr><td>0</td><td>Inactive</td></tr>
<tr><td>6</td><td>Analog Input</td></tr>
<tr><td>7</td><td>Temperature input</td></tr>
</table>
</div>

##### P 9.4.2.2 T3 Terminal Type

**Description:** Select the type of the terminal. If voltage is selected, the unit is V. If current is selected, the unit is mA.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong> 1 [Voltage]</td><td><strong>Parameter Type:</strong> Selection</td><td><strong>Parameter Number:</strong> 4926</td></tr>
<tr><td><strong>Unit:</strong> -</td><td><strong>Data Type:</strong> UINT</td><td><strong>Access Type:</strong> Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection number</strong></th><th><strong>Selection name</strong></th></tr>
<tr><td>1</td><td>Voltage</td></tr>
<tr><td>2</td><td>Current</td></tr>
</table>
</div>

##### P 9.4.2.3 T3 Minimum Value

**Description:** Set the voltage or current representing 0% of the signal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong> 0</td><td><strong>Parameter Type:</strong> Range (-20 — 20)</td><td><strong>Parameter Number:</strong> 4927</td></tr>
<tr><td><strong>Unit:</strong> -</td><td><strong>Data Type:</strong> REAL</td><td><strong>Access Type:</strong> Read/Write</td></tr>
</table>
</div>

##### P 9.4.2.4 T3 Maximum Value

**Description:** Set the voltage or current representing 100% of the signal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong> 10</td><td><strong>Parameter Type:</strong> Range (-20 — 20)</td><td><strong>Parameter Number:</strong> 4928</td></tr>
<tr><td><strong>Unit:</strong> -</td><td><strong>Data Type:</strong> REAL</td><td><strong>Access Type:</strong> Read/Write</td></tr>
</table>
</div>

##### P 9.4.2.5 T3 Filter Time

**Description:** Set the filter time for the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong> 0</td><td><strong>Parameter Type:</strong> Range (0 — 60000.00)</td><td><strong>Parameter Number:</strong> 4929</td></tr>
<tr><td><strong>Unit:</strong> ms</td><td><strong>Data Type:</strong> REAL</td><td><strong>Access Type:</strong> Read/Write</td></tr>
</table>
</div>

##### P 9.4.2.6 T3 Live Zero Threshold Value

**Description:** Set the live zero threshold value for the terminal. The response to a live zero event is defined with parameter "9.1.2 Live Zero Response".

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong> -10</td><td><strong>Parameter Type:</strong> Range (-20 — 20)</td><td><strong>Parameter Number:</strong> 4930</td></tr>
<tr><td><strong>Unit:</strong> -</td><td><strong>Data Type:</strong> REAL</td><td><strong>Access Type:</strong> Read/Write</td></tr>
</table>
</div>

##### P 9.4.2.7 T3 Live Zero Timeout Value

**Description:** Set the live zero timeout value for the terminal. The response to a live zero event is defined with parameter "9.1.2 Live Zero Response".

<span id="page-82"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong> 0.0</td><td><strong>Parameter Type:</strong> Range (0.0 — 60.0)</td><td><strong>Parameter Number:</strong> 4931</td></tr>
<tr><td><strong>Unit:</strong> s</td><td><strong>Data Type:</strong> REAL</td><td><strong>Access Type:</strong> Read/Write</td></tr>
</table>
</div>

##### P 9.4.2.8 T3 Temperature Sensor type

**Description:** Select which type of temperature sensor is connected to the terminal.

**Default Value:** 0 [No sensor] **Parameter Type:** Selection **Parameter Number:** 4932 **Unit:** - **Data Type:** UINT **Access Type:** Read/Write

The following are the selections for the parameter

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection number</strong></th><th><strong>Selection name</strong></th></tr>
<tr><td>0</td><td>No sensor</td></tr>
<tr><td>1</td><td>Pt100</td></tr>
<tr><td>2</td><td>2xPt100</td></tr>
<tr><td>3</td><td>3xPt100</td></tr>
<tr><td>4</td><td>Pt1000</td></tr>
<tr><td>5</td><td>Ni1000Tk5000</td></tr>
<tr><td>6</td><td>Ni1000Tk6180</td></tr>
<tr><td>7</td><td>KTY84-1x0</td></tr>
<tr><td>10</td><td>KTY81/82-1x0</td></tr>
<tr><td>11</td><td>KTY81/82-121</td></tr>
<tr><td>12</td><td>KTY81/82-122</td></tr>
</table>
</div>

### 7.5.4 Output T4 (Menu Index 9.4.3)

##### P 9.4.3.1 T4 Terminal Mode

**Description:** Select the mode for the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong> 0 [Inactive]</td><td><strong>Parameter Type:</strong> Selection</td><td><strong>Parameter Number:</strong> 4045</td></tr>
<tr><td><strong>Unit:</strong> -</td><td><strong>Data Type:</strong> UINT</td><td><strong>Access Type:</strong> Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection number</strong></th><th><strong>Selection name</strong></th></tr>
<tr><td>0</td><td>Inactive</td></tr>
<tr><td>5</td><td>Analog Output</td></tr>
</table>
</div>

##### P 9.4.3.2 T4 Terminal Type

**Description:** Select the type of the terminal. If voltage is selected, the unit is V. If current is selected, the unit is mA.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong> 0 [Off]</td><td><strong>Parameter Type:</strong> Selection</td><td><strong>Parameter Number:</strong> 4936</td></tr>
<tr><td><strong>Unit:</strong> -</td><td><strong>Data Type:</strong> UINT</td><td><strong>Access Type:</strong> Read/Write</td></tr>
</table>
</div>

<span id="page-83"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection number</strong></th><th><strong>Selection name</strong></th></tr>
<tr><td>0</td><td>Off</td></tr>
<tr><td>1</td><td>Voltage</td></tr>
<tr><td>2</td><td>Current</td></tr>
</table>
</div>

##### P 9.4.3.3 T4 Minimum Value

**Description:** Set the voltage or current representing 0% of the signal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong> 0</td><td><strong>Parameter Type:</strong> Range (0 — 20)</td><td><strong>Parameter Number:</strong> 4937</td></tr>
<tr><td><strong>Unit:</strong> -</td><td><strong>Data Type:</strong> REAL</td><td><strong>Access Type:</strong> Read/Write</td></tr>
</table>
</div>

##### P 9.4.3.4 T4 Maximum Value

**Description:** Set the voltage or current representing 100% of the signal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong> 10</td><td><strong>Parameter Type:</strong> Range (0 — 20)</td><td><strong>Parameter Number:</strong> 4938</td></tr>
<tr><td><strong>Unit:</strong> -</td><td><strong>Data Type:</strong> REAL</td><td><strong>Access Type:</strong> Read/Write</td></tr>
</table>
</div>

### 7.5.5 Output T7 (Menu Index 9.5.1)

##### P 9.5.1.1 T7 Terminal Mode

**Description:** Select the mode for the terminal.

**Default Value:** 0 [Inactive] **Parameter Type:** Selection **Parameter Number:** 4940 **Unit:** - **Data Type:** UINT **Access Type:** Read/Write

The following are the selections for the parameter

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection number</strong></th><th><strong>Selection name</strong></th></tr>
<tr><td>0</td><td>Inactive</td></tr>
<tr><td>1</td><td>Digital Output</td></tr>
<tr><td>2</td><td>Pulse Output</td></tr>
</table>
</div>

##### P 9.5.1.2 T7 Digital Output Type

**Description:** Select the operating logic for the digital output.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong> 0 [Tri state]</td><td><strong>Parameter Type:</strong> Selection</td><td><strong>Parameter Number:</strong> 4941</td></tr>
<tr><td><strong>Unit:</strong> -</td><td><strong>Data Type:</strong> UINT</td><td><strong>Access Type:</strong> Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection number</strong></th><th><strong>Selection name</strong></th></tr>
<tr><td>0</td><td>Tri state</td></tr>
<tr><td>1</td><td>Open collector sink (NPN)</td></tr>
<tr><td>2</td><td>Open collector source (PNP)</td></tr>
<tr><td>3</td><td>Push pull</td></tr>
</table>
</div>

<span id="page-84"></span>

##### P 9.5.1.3 T7 Pulse Out Min. Frequency

|**Description:**Set the frequency representing 0% of the signal.||
|---|---|
|**Default Value:**0<br>**Parameter Type:**Range (0 — 100000)|**Parameter Number:**4942|
|**Unit:**Hz<br>**Data Type:**REAL<br>P 9.5.1.4 T7 Pulse Out Max. Frequency|**Access Type:**Read/Write|
|**Description:**Set the frequency representing 100% of the signal.||
|**Default Value:**100000<br>**Parameter Type:**Range (0 — 100000)|**Parameter Number:**4943|
|**Unit:**Hz<br>**Data Type:**REAL|**Access Type:**Read/Write|

### 7.5.6 Output T8 (Menu Index 9.5.2)

##### P 9.5.2.1 T8 Terminal Mode

**Description:** Select the mode for the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong> 0 [Inactive]</td><td><strong>Parameter Type:</strong> Selection</td><td><strong>Parameter Number:</strong> 4944</td></tr>
<tr><td><strong>Unit:</strong> -</td><td><strong>Data Type:</strong> UINT</td><td><strong>Access Type:</strong> Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection number</strong></th><th><strong>Selection name</strong></th></tr>
<tr><td>0</td><td>Inactive</td></tr>
<tr><td>1</td><td>Digital Output</td></tr>
<tr><td>2</td><td>Pulse Output</td></tr>
</table>
</div>

##### P 9.5.2.2 T8 Digital Output Type

**Description:** Select the operating logic for the digital output.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong> 0 [Tri state]</td><td><strong>Parameter Type:</strong> Selection</td><td><strong>Parameter Number:</strong> 4945</td></tr>
<tr><td><strong>Unit:</strong> -</td><td><strong>Data Type:</strong> UINT</td><td><strong>Access Type:</strong> Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection number</strong></th><th><strong>Selection name</strong></th></tr>
<tr><td>0</td><td>Tri state</td></tr>
<tr><td>1</td><td>Open collector sink (NPN)</td></tr>
<tr><td>2</td><td>Open collector source (PNP)</td></tr>
<tr><td>3</td><td>Push pull</td></tr>
</table>
</div>

##### P 9.5.2.3 T8 Pulse Out Min. Frequency

**Description:** Set the frequency representing 0% of the signal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong> 0</td><td><strong>Parameter Type:</strong> Range (0 — 100000)</td><td><strong>Parameter Number:</strong> 4946</td></tr>
<tr><td><strong>Unit:</strong> Hz</td><td><strong>Data Type:</strong> REAL</td><td><strong>Access Type:</strong> Read/Write</td></tr>
</table>
</div>

<span id="page-85"></span>

##### P 9.5.2.4 T8 Pulse Out Max. Frequency

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong> 100000</td><td><strong>Parameter Type:</strong> Range (0 — 100000)</td><td><strong>Parameter Number:</strong> 4947</td></tr>
<tr><td><strong>Unit:</strong> Hz</td><td><strong>Data Type:</strong> REAL</td><td><strong>Access Type:</strong> Read/Write</td></tr>
</table>
</div>

### 7.5.7 Input T11 (Menu Index 9.5.3)

##### P 9.5.3.1 T11 Terminal Mode

**Description:** Select the mode for the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong> 0 [Inactive]</td><td><strong>Parameter Type:</strong> Selection</td><td><strong>Parameter Number:</strong> 4948</td></tr>
<tr><td><strong>Unit:</strong> -</td><td><strong>Data Type:</strong> UINT</td><td><strong>Access Type:</strong> Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection number</strong></th><th><strong>Selection name</strong></th></tr>
<tr><td>0</td><td>Inactive</td></tr>
<tr><td>3</td><td>Digital input</td></tr>
<tr><td>4</td><td>Pulse input</td></tr>
</table>
</div>

##### P 9.5.3.2 T11 Signal Inversion

**Description:** Select whether the signal of the terminal is inverted.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong> 0 [Non-Inverted]</td><td><strong>Parameter Type:</strong> Selection</td><td><strong>Parameter Number:</strong> 4949</td></tr>
<tr><td><strong>Unit:</strong> -</td><td><strong>Data Type:</strong> UINT</td><td><strong>Access Type:</strong> Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection number</strong></th><th><strong>Selection name</strong></th></tr>
<tr><td>0</td><td>Non-Inverted</td></tr>
<tr><td>1</td><td>Inverted</td></tr>
</table>
</div>

##### P 9.5.3.3 T11 Fast Debounce Filtering Time

**Description:** Set the fast debounce filtering time for the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong> 0</td><td><strong>Parameter Type:</strong> Range (0 — 63.50)</td><td><strong>Parameter Number:</strong> 4950</td></tr>
<tr><td><strong>Unit:</strong> μs</td><td><strong>Data Type:</strong> REAL</td><td><strong>Access Type:</strong> Read/Write</td></tr>
</table>
</div>

##### P 9.5.3.4 T11 Standard Debounce Filtering Time

**Description:** Set the standard debounce filtering time for the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong> 0</td><td><strong>Parameter Type:</strong> Range (0 — 127.00)</td><td><strong>Parameter Number:</strong> 4951</td></tr>
<tr><td><strong>Unit:</strong> ms</td><td><strong>Data Type:</strong> REAL</td><td><strong>Access Type:</strong> Read/Write</td></tr>
</table>
</div>

##### P 9.5.3.5 T11 Pulse Min Frequency

<span id="page-86"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong> 0</td><td><strong>Parameter Type:</strong> Range (0 — 100000)</td><td><strong>Parameter Number:</strong> 4952</td></tr>
<tr><td><strong>Unit:</strong> Hz</td><td><strong>Data Type:</strong> REAL</td><td><strong>Access Type:</strong> Read/Write</td></tr>
</table>
</div>

P 9.5.3.6 T11 Pulse Max Frequency

**Description:** Set the frequency representing 100% of the signal. **Default Value:** 100000 **Parameter Type:** Range (0 — 100000) **Parameter Number:** 4953 **Unit:** Hz **Data Type:** REAL **Access Type:** Read/Write

### 7.5.8 Input T12 (Menu Index 9.5.4)

##### P 9.5.4.1 T12 Terminal Mode

**Description:** Select the mode for the terminal.

**Default Value:** 0 [Inactive] **Parameter Type:** Selection **Parameter Number:** 4053 **Unit:** - **Data Type:** UINT **Access Type:** Read/Write

The following are the selections for the parameter

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection number</strong></th><th><strong>Selection name</strong></th></tr>
<tr><td>0</td><td>Inactive</td></tr>
<tr><td>3</td><td>Digital input</td></tr>
<tr><td>4</td><td>Pulse input</td></tr>
</table>
</div>

##### P 9.5.4.2 T12 Signal Inversion

**Description:** Select whether the signal of the terminal is inverted.

**Default Value:** 0 [Non-Inverted] **Parameter Type:** Selection **Parameter Number:** 4955 **Unit:** - **Data Type:** UINT **Access Type:** Read/Write

The following are the selections for the parameter

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection number</strong></th><th><strong>Selection name</strong></th></tr>
<tr><td>0</td><td>Non-Inverted</td></tr>
<tr><td>1</td><td>Inverted</td></tr>
</table>
</div>

##### P 9.5.4.3 T12 Fast Debounce Filtering Time

**Description:** Set the fast debounce filtering time for the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong> 0</td><td><strong>Parameter Type:</strong> Range (0 — 63.50)</td><td><strong>Parameter Number:</strong> 4956</td></tr>
<tr><td><strong>Unit:</strong> μs</td><td><strong>Data Type:</strong> REAL</td><td><strong>Access Type:</strong> Read/Write</td></tr>
</table>
</div>

##### P 9.5.4.4 T12 Standard Debounce Filtering Time

**Description:** Set the standard debounce filtering time for the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong> 0</td><td><strong>Parameter Type:</strong> Range (0 — 127.00)</td><td><strong>Parameter Number:</strong> 4957</td></tr>
<tr><td><strong>Unit:</strong> ms</td><td><strong>Data Type:</strong> REAL</td><td><strong>Access Type:</strong> Read/Write</td></tr>
</table>
</div>

![](_img/p0086-21.png){width=701px}

<span id="page-87"></span>

##### P 9.5.4.5 T12 Pulse Min. Frequency

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong> 0</td><td><strong>Parameter Type:</strong> Range (0 — 100000)</td><td><strong>Parameter Number:</strong> 4958</td></tr>
<tr><td><strong>Unit:</strong> Hz</td><td><strong>Data Type:</strong> REAL</td><td><strong>Access Type:</strong> Read/Write</td></tr>
</table>
</div>

P 9.5.4.6 T12 Pulse Max. Frequency

**Description:** Set the frequency representing 100% of the signal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong> 100000</td><td><strong>Parameter Type:</strong> Range (0 — 100000)</td><td><strong>Parameter Number:</strong> 4959</td></tr>
<tr><td><strong>Unit:</strong> Hz</td><td><strong>Data Type:</strong> REAL</td><td><strong>Access Type:</strong> Read/Write</td></tr>
</table>
</div>

7.5.9 Input T13 (Menu Index 9.5.5) P 9.5.5.1 T13 Terminal Mode

**Description:** Select the mode for the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong> 0 [Inactive]</td><td><strong>Parameter Type:</strong> Selection</td><td><strong>Parameter Number:</strong> 2015</td></tr>
<tr><td><strong>Unit:</strong> -</td><td><strong>Data Type:</strong> UINT</td><td><strong>Access Type:</strong> Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection number</strong></th><th><strong>Selection name</strong></th></tr>
<tr><td>0</td><td>Inactive</td></tr>
<tr><td>3</td><td>Digital input</td></tr>
<tr><td>4</td><td>Pulse input</td></tr>
</table>
</div>

##### P 9.5.5.2 T13 Signal Inversion

**Description:** Select whether the signal of the terminal is inverted.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong> 0 [Non-Inverted]</td><td><strong>Parameter Type:</strong> Selection</td><td><strong>Parameter Number:</strong> 2291</td></tr>
<tr><td><strong>Unit:</strong> -</td><td><strong>Data Type:</strong> UINT</td><td><strong>Access Type:</strong> Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection number</strong></th><th><strong>Selection name</strong></th></tr>
<tr><td>0</td><td>Non-Inverted</td></tr>
<tr><td>1</td><td>Inverted</td></tr>
</table>
</div>

##### P 9.5.5.3 T13 Fast Debounce Filtering Time

**Description:** Set the fast debounce filtering time for the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong> 0</td><td><strong>Parameter Type:</strong> Range (0 — 63.50)</td><td><strong>Parameter Number:</strong> 2285</td></tr>
<tr><td><strong>Unit:</strong> μs</td><td><strong>Data Type:</strong> REAL</td><td><strong>Access Type:</strong> Read/Write</td></tr>
</table>
</div>

##### P 9.5.5.4 T13 Standard Debounce Filtering Time

**Description:** Set the standard debounce filtering time for the terminal.

<span id="page-88"></span>

|**Default Value:**0|**Parameter Type:**Range (0 — 127.00)|**Parameter Number:**2024|
|---|---|---|
|**Unit:**ms|**Data Type:**REAL|**Access Type:**Read/Write|
|P 9.5.5.5 T13 Pulse Min. Frequency|||
|Description:Set the frequency representing 0% of the signal.|||
|**Default Value:**0|**Parameter Type:**Range (0 — 100000)|**Parameter Number:**2027|
|**Unit:**Hz|**Data Type:**REAL|**Access Type:**Read/Write|
|P 9.5.5.6 T13 Pulse Max. Frequency|||
|Description:Set the frequency representing 100% of the signal.|||
|**Default Value:**100000|**Parameter Type:**Range (0 — 100000)|**Parameter Number:**2028|
|**Unit:**Hz|**Data Type:**REAL|**Access Type:**Read/Write|

<span id="page-89"></span>
