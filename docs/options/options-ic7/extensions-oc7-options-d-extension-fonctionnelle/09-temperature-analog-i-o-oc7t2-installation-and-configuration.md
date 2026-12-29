# 9 Temperature & Analog I/O OC7T2 Installation and Configuration

## 9.1 Overview

The Temperature & Analog I/O OC7T2 option adds 3 analog inputs, 3 analog outputs, and support for 3 temperature measurements. For detailed specifications, see <u>9.3.1 Temperature & Analog I/O OC7T2 Specifications.</u>

## 9.2 Pin Assignment

![](_img/p0102-05.png){width=682px}

**Figure 53: Temperature & Analog I/O Option Terminals (X16)**

**Table 63: Pin Assignment and Function for Temperature & Analog I/O OC7T2**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numbering</strong></th><th><strong>Functions</strong></th><th><strong>Numbering</strong></th><th><strong>Functions</strong><sup>(1)</sup></th></tr>
<tr><td>1</td><td>+ 10 V</td><td>2</td><td>Analog input 1 (T2)</td></tr>
<tr><td>3</td><td>GND</td><td>4</td><td>Analog input 2 (T4)</td></tr>
<tr><td>5</td><td>GND</td><td>6</td><td>Analog input 3 (T6)</td></tr>
<tr><td>7</td><td>GND</td><td>8</td><td>Temperature input 1 (T8)</td></tr>
<tr><td>9</td><td>GND</td><td>10</td><td>Temperature input 2 (T10)</td></tr>
<tr><td>11</td><td>GND</td><td>12</td><td>Temperature input 3 (T12)</td></tr>
<tr><td>13</td><td>GND</td><td>14</td><td>Analog output 1 (T14)</td></tr>
<tr><td>15</td><td>GND</td><td>16</td><td>Analog output 2 (T16)</td></tr>
<tr><td>17</td><td>GND</td><td>18</td><td>Analog output 3 (T18)</td></tr>
</table>
</div>

_1) The designations in parentheses indicate terminal addressing in software._

## 9.3 Specifications

### 9.3.1 Temperature & Analog I/O OC7T2 Specifications

**Table 64: Technical Specifications for Temperature & Analog I/O OC7T2**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Functions</strong></th><th><strong>Data</strong></th></tr>
<tr><td>Cable type</td><td>Cu, 75 °C (167 °F)</td></tr>
<tr><td>Flexible/rigid wire without cable end sleeves</td><td>0.2–1.5 mm<sup>2</sup> (24–16 AWG)</td></tr>
<tr><td>Flexible wire without cable end sleeves</td><td>0.2–1.5 mm<sup>2</sup> (24–16 AWG)</td></tr>
<tr><td>Maximum altitude</td><td>4400 m (14400 ft)</td></tr>
</table>
</div>

<span id="page-103"></span>

Functional Extension Options > Operating Guide > Temperature & Analog I/O OC7T2 Installation and Configuration

**Table 64: Technical Specifications for Temperature & Analog I/O OC7T2 -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Functions</strong></th><th><strong>Data</strong></th></tr>
<tr><td>Protection rating</td><td>IP00/UL Open Type</td></tr>
<tr><td>Ambient temperature</td><td>-30 °C…60 °C (-22 °F…140 °F)</td></tr>
<tr><td>Weight</td><td>0.113 kg (0.25 lb)</td></tr>
</table>
</div>

### 9.3.2 I/O Specifications

#### 9.3.2.1 Analog Input

Control inputs and outputs are PELV galvanically isolated from supply voltage and other high-voltage terminals, unless otherwise specified.

**Table 65: Analog Input**

|**Function**|**Data**|
|---|---|
|Input modes|Current or Voltage<sup>(1)(1)</sup>|
|Voltage mode|l<br>Voltage range: -10 V to 10 V (scalable)<br>l<br>Input impedance: 10 kΩ<br>l<br>Maximum voltage: +12 V/-12 V|
|Current mode|l<br>Current range: 0/4-20 mA (scalable)<br>l<br>Input impedance: 200 Ω<br>l<br>Maximum current: 24 mA|
|Resolution|0.1% of full scale|
|Accuracy|1% of full scale|
|Bandwidth|440 Hz|
|Reaction time|1 ms|

_1) The selection is made in the software. For more information, refer to the application guide._

#### 9.3.2.2 Analog Output

Control inputs and outputs are PELV galvanically isolated from supply voltage and other high-voltage terminals, unless otherwise specified.

**Table 66: Analog Output**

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

<span id="page-104"></span>

#### 9.3.2.3 Temperature Input

Control inputs and outputs are PELV galvanically isolated from supply voltage and other high-voltage terminals, unless otherwise specified.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Function</strong></th><th><strong>Data</strong></th></tr>
<tr><td>Sensor type</td><td>3K or 10K or PT1000<sup>(1)</sup></td></tr>
<tr><td>Connection type</td><td>2-wire</td></tr>
<tr><td>Temperature measurement range</td><td>0–100 °C (32–212 °F)</td></tr>
<tr><td>Resolution</td><td>0.1 °C (0.18 °F)</td></tr>
<tr><td>Accuracy</td><td>±0.5 °C (0.9 °F)</td></tr>
<tr><td>Reaction time</td><td>500 ms</td></tr>
<tr><td>Customer calibration offset feature</td><td>Yes</td></tr>
</table>
</div>

_1) The selection is made in the software. For more information, refer to the application guide._

##### Cable selection for accurate temperature measurement

The Temperature & Analog I/O option measures the resistance between the input terminal and ground using a 2-wire measurement method. In a 2-wire measurement, cable resistance adds to the sensor resistance measured by the option. The cable resistance adds an error in the measured temperature and directly affects accuracy. Select the cable size based on the required accuracy, installation environment, and cost.

<u>Table 67 shows the temperature measurement error for Class 2 copper conductors at 20 °C (68 °F) with a loop length of 50 m (164 ft) and</u> a total conductor length of 100 m (328 ft), and compares cables with different cross-sectional areas to demonstrate how cable thickness affects accuracy. Shorter cables have a lower resistance, which reduces the error in the measured temperature. Using thicker cables also results in lower cable resistance and reduces the temperature measurement error.

**Table 67: Cable Diameter and Measurement Accuracy**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Sensor type</strong></th><th rowspan="2"><strong>Measurement range [°C (°F)]</strong></th><th colspan="5"><strong>Cable diameter</strong></th></tr>
<tr><td><strong>0.25 mm<sup>2</sup></strong><br><strong>(24 AWG)</strong></td><td><strong>0.50 mm<sup>2</sup></strong><br><strong>(22 AWG)</strong></td><td><strong>0.75 mm<sup>2</sup></strong><br><strong>(20 AWG)</strong></td><td><strong>1.00 mm<sup>2</sup></strong><br><strong>(18 AWG)</strong></td><td><strong>1.50 mm<sup>2</sup></strong><br><strong>(16 AWG)</strong></td></tr>
<tr><td>3K thermistor</td><td>0–100 (32–212)</td><td>0.0–1.1 °C</td><td>0.0–0.5 °C</td><td>0.0–0.4 °C</td><td>0.0–0.3 °C</td><td>0.0–0.2 °C</td></tr>
<tr><td>10K thermistor</td><td>0–100 (32–212)</td><td>0.0–0.3 °C</td><td>0.0–0.2 °C</td><td>0.0–0.1 °C</td><td>0.0–0.1 °C</td><td>0.0–0.1 °C</td></tr>
<tr><td>PT1000</td><td>0–100 (32–212)</td><td>≤2.0 °C</td><td>≤0.9 °C</td><td>≤0.6 °C</td><td>≤0.5 °C</td><td>≤0.3 °C</td></tr>
</table>
</div>

Observe the following guidelines:

- 3K and 10K thermistors vary significantly in resistance per °C. The measurement error changes across the range.

- Cable resistance increases with ambient temperature. The values in Table 67 are calculated at 20 °C (68 °F).

- Shorter cables reduce errors for the same thickness.

- Cable aging and corrosion increase cable resistance over time, leading to more errors.

Select the cable size to match the required accuracy based on the values in <u>Table 67. For high-precision applications, always consider the</u> effect of the cable ambient temperature when selecting cables.

<span id="page-105"></span>

## 9.4 Setup and Connection Examples

![](_img/p0105-02.png){width=682px}

**Figure 54: Wiring Configuration for Temperature & Analog I/O Option OC7T2, Terminal X16**

All the ground pins are internally shorted.

9.5 Parameter Descriptions 9.5.1 Temperature Analog I/O Status (Menu Index 9.3) P 9.3.1 T2 Analog Input Value Shows the actual value of the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (-20 — 20)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1620</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

P 9.3.2 T4 Analog Input Value Shows the actual value of the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (-20 — 20)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>8055</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

##### P 9.3.3 T6 Analog Input Value

Shows the actual value of the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (-20 — 20)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>8056</td><td><strong>Unit:</strong></td><td>–</td></tr>
</table>
</div>

![](_img/p0105-12.png){width=720px}

<span id="page-106"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

##### P 9.3.4 T14 Analog Output Value

Terminal 14 physical measurement.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 20)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>8067</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

##### P 9.3.5 T16 Analog Output Value

###### Terminal 16 physical measurement.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 20)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>8068</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

##### P 9.3.6 T18 Analog Output Value

Terminal 18 physical measurement.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 20)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>8073</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

##### P 9.3.7 T8 Temperature Value

Shows the measured temperature of the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 100)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4041</td><td><strong>Unit:</strong></td><td>°C</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

##### P 9.3.8 T10 Temperature Value

Shows the measured temperature of the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 100)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>8076</td><td><strong>Unit:</strong></td><td>°C</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

##### P 9.3.9 T12 Temperature Value

Shows the measured temperature of the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 100)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4042</td><td><strong>Unit:</strong></td><td>°C</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

<span id="page-107"></span>

### 9.5.2 Analog Inputs/Outputs (Menu Index 9.4)

#### 9.5.2.1 Input T2 (Menu Index 9.4.1)

##### P 9.4.1.1 T2 Terminal Mode

Select the mode for the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>6 (Analog Input)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4915</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Inactive</td><td>The terminal is not used.</td></tr>
<tr><td>6</td><td>Analog Input</td><td>Configures the terminal as analog input.</td></tr>
</table>
</div>

##### P 9.4.1.2 T2 Terminal Type

Select the type of the terminal. If voltage is selected, the unit is V. If current is selected, the unit is mA.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1 (Voltage)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4916</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>1</td><td>Voltage</td><td>Terminal set to voltage mode.</td></tr>
<tr><td>2</td><td>Current</td><td>Terminal set to current mode.</td></tr>
</table>
</div>

##### P 9.4.1.3 T2 Minimum Value

Set the voltage or current representing 0% of the signal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (-20 — 20)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4917</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

##### P 9.4.1.4 T2 Maximum Value

Set the voltage or current representing 100% of the signal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>10</td><td><strong>Parameter Type:</strong></td><td>Range (-20 — 20)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4918</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

##### P 9.4.1.5 T2 Filter Time

Set the filter time for the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0.00 — 60000.00)</td></tr>
</table>
</div>

<span id="page-108"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Parameter Number:</strong></td><td>4919</td><td><strong>Unit:</strong></td><td>ms</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

##### P 9.4.1.6 T2 Live Zero Threshold Value

Set the live zero threshold value for the terminal. The response to a live zero event is defined with parameter Live Zero Response, number 4555.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>-10</td><td><strong>Parameter Type:</strong></td><td>Range (-20 — 20)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4920</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

##### P 9.4.1.7 T2 Live Zero Timeout Value

Set the live zero timeout value for the terminal. The response to a live zero event is defined with parameter Live Zero Response, number 4555.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 60)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4921</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### 9.5.2.2 Input T4 (Menu Index 9.4.2)

##### P 9.4.2.1 T4 Terminal Mode

Select the mode for the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>6 (Analog Input)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4045</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Inactive</td><td>The terminal is not used.</td></tr>
<tr><td>6</td><td>Analog Input</td><td>Configures the terminal as analog input.</td></tr>
</table>
</div>

##### P 9.4.2.2 T4 Terminal Type

Select the Analog Input type.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1 (Voltage)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>8061</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>1</td><td>Voltage</td><td>Terminal set to voltage mode.</td></tr>
<tr><td>2</td><td>Current</td><td>Terminal set to current mode.</td></tr>
</table>
</div>

<span id="page-109"></span>

##### P 9.4.2.3 T4 Minimum Value

Set the voltage or current representing 0% of the signal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (-20 — 20)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>8054</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

##### P 9.4.2.4 T4 Maximum Value

Set the voltage or current representing 100% of the signal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>10</td><td><strong>Parameter Type:</strong></td><td>Range (-20 — 20)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>8052</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

##### P 9.4.2.5 T4 Filter Time

Set the filter time for the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0.00 — 60000.00)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>8050</td><td><strong>Unit:</strong></td><td>ms</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

##### P 9.4.2.6 T4 Live Zero Threshold Value

Set the live zero threshold value for the terminal. The response to a live zero event is defined with parameter Live Zero Response, number 4555.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>-10</td><td><strong>Parameter Type:</strong></td><td>Range (-20 — 20)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>8057</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

##### P 9.4.2.7 T4 Live Zero Timeout Value

Set the timeout value for the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 60)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>8059</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### 9.5.2.3 Input T6 (Menu Index 9.4.3)

##### P 9.4.3.1 T6 Terminal Mode

Select the mode for the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>6 (Analog Input)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>8079</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

<span id="page-110"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Inactive</td><td>The terminal is not used.</td></tr>
<tr><td>6</td><td>Analog Input</td><td>Configures the terminal as analog input.</td></tr>
</table>
</div>

##### P 9.4.3.2 T6 Terminal Type

Select the Analog Input type.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1 (Voltage)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>8062</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>1</td><td>Voltage</td><td>Terminal set to voltage mode.</td></tr>
<tr><td>2</td><td>Current</td><td>Terminal set to current mode.</td></tr>
</table>
</div>

##### P 9.4.3.3 T6 Minimum Value

Set the voltage or current representing 0% of the signal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (-20 — 20)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5085</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

##### P 9.4.3.4 T6 Maximum Value

Set the voltage or current representing 100% of the signal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>10</td><td><strong>Parameter Type:</strong></td><td>Range (-20 — 20)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>8053</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

##### P 9.4.3.5 T6 Filter Time

Set the filter time for the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0.00 — 60000.00)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>8051</td><td><strong>Unit:</strong></td><td>ms</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

##### P 9.4.3.6 T6 Live Zero Threshold Value

Set the threshold value for terminal 06.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>-10</td><td><strong>Parameter Type:</strong></td><td>Range (-20 — 20)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>8058</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

##### P 9.4.3.7 T6 Live Zero Timeout Value

<span id="page-111"></span>

Set the timeout value for the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 60)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>8060</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### 9.5.2.4 Output T14 (Menu Index 9.4.4)

##### P 9.4.4.1 T14 Terminal Mode

Select the mode for the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>5 (Analog Output)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2016</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Inactive</td><td>The terminal is not used.</td></tr>
<tr><td>5</td><td>Analog Output</td><td>Configures the terminal as an analog output.</td></tr>
</table>
</div>

##### P 9.4.4.2 T14 Terminal Type

Select the Analog Output type.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Off)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>8069</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Off</td><td></td></tr>
<tr><td>1</td><td>Voltage</td><td>Terminal set to voltage mode.</td></tr>
<tr><td>2</td><td>Current</td><td>Terminal set to current mode.</td></tr>
</table>
</div>

##### P 9.4.4.3 T14 Minimum Value

Set the minimum value of the physical terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 20)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>8065</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

##### P 9.4.4.4 T14 Maximum Value

Set the maximum value of the physical terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>10</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 20)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>8063</td><td><strong>Unit:</strong></td><td>–</td></tr>
</table>
</div>

![](_img/p0111-20.png){width=720px}

<span id="page-112"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### 9.5.2.5 Output T16 (Menu Index 9.4.5)

##### P 9.4.5.1 T16 Terminal Mode

Select the mode for the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>5 (Analog Output)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2298</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Inactive</td><td>The terminal is not used.</td></tr>
<tr><td>5</td><td>Analog Output</td><td>Configures the terminal as an analog output.</td></tr>
</table>
</div>

##### P 9.4.5.2 T16 Terminal Type

Select the Analog Output type.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Off)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>8070</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Off</td><td></td></tr>
<tr><td>1</td><td>Voltage</td><td>Terminal set to voltage mode.</td></tr>
<tr><td>2</td><td>Current</td><td>Terminal set to current mode.</td></tr>
</table>
</div>

##### P 9.4.5.3 T16 Minimum Value

Set the minimum value of the physical terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 20)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>8066</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

##### P 9.4.5.4 T16 Maximum Value

Set the maximum value of the physical terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>10</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 20)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>8064</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### 9.5.2.6 Output T18 (Menu Index 9.4.6)

##### P 9.4.6.1 T18 Terminal Mode

<span id="page-113"></span>

Select the mode for the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>5 (Analog Output)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2018</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Inactive</td><td>The terminal is not used.</td></tr>
<tr><td>5</td><td>Analog Output</td><td>Configures the terminal as an analog output.</td></tr>
</table>
</div>

##### P 9.4.6.2 T18 Terminal Type

Select the Analog Output type.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Off)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>8074</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Off</td><td></td></tr>
<tr><td>1</td><td>Voltage</td><td>Terminal set to voltage mode.</td></tr>
<tr><td>2</td><td>Current</td><td>Terminal set to current mode.</td></tr>
</table>
</div>

##### P 9.4.6.3 T18 Minimum Value

Set the minimum value of the physical terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 20)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>8072</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

##### P 9.4.6.4 T18 Maximum Value

Set the maximum value of the physical terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>10</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 20)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>8071</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### 9.5.3 Temperature inputs (Menu Index 9.6)

#### 9.5.3.1 Input T8 (Menu Index 9.6.1)

##### P 9.6.1.1 T8 Terminal Mode

Select the mode for the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>7 (Temperature input)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
</table>
</div>

<span id="page-114"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Parameter Number:</strong></td><td>4049</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Inactive</td><td>The terminal is not used.</td></tr>
<tr><td>7</td><td>Temperature input</td><td>Configures the terminal as temperature sensor input.</td></tr>
</table>
</div>

##### P 9.6.1.2 T8 Temperature Sensor Type

Select which type of temperature sensor is connected to the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (No sensor)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4051</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>No sensor</td><td>No sensor selected.</td></tr>
<tr><td>4</td><td>Pt1000</td><td>Pt1000 temperature sensor (1kΩ at 0°C ambient).</td></tr>
<tr><td>20</td><td>Ntc3k</td><td>Ntc3k temperature sensor (3kΩ at 25°C ambient).</td></tr>
<tr><td>21</td><td>Ntc10k</td><td>Ntc10k temperature sensor (10kΩ at 25°C ambient).</td></tr>
</table>
</div>

##### P 9.6.1.3 T8 Offset

Set the offset of the temperature measured.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (-100 — 100)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4052</td><td><strong>Unit:</strong></td><td>°C</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### 9.5.3.2 Input T10 (Menu Index 9.6.2)

##### P 9.6.2.1 T10 Terminal Mode

Select the mode for the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>7 (Temperature input)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>8078</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Inactive</td><td>The terminal is not used.</td></tr>
<tr><td>7</td><td>Temperature input</td><td>Configures the terminal as temperature sensor input.</td></tr>
</table>
</div>

##### P 9.6.2.2 T10 Temperature Sensor Type

<span id="page-115"></span>

Select which type of temperature sensor is connected to the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (No sensor)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>8077</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>No sensor</td><td>No sensor selected.</td></tr>
<tr><td>4</td><td>Pt1000</td><td>Pt1000 temperature sensor (1kΩ at 0°C ambient).</td></tr>
<tr><td>20</td><td>Ntc3k</td><td>Ntc3k temperature sensor (3kΩ at 25°C ambient).</td></tr>
<tr><td>21</td><td>Ntc10k</td><td>Ntc10k temperature sensor (10kΩ at 25°C ambient).</td></tr>
</table>
</div>

##### P 9.6.2.3 T10 Offset

Set the offset of the temperature measured.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (-100 — 100)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>8075</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### 9.5.3.3 Input T12 (Menu Index 9.6.3)

##### P 9.6.3.1 T12 Terminal Mode

Select the mode for the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>7 (Temperature input)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4053</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Inactive</td><td>The terminal is not used.</td></tr>
<tr><td>7</td><td>Temperature input</td><td>Configures the terminal as temperature sensor input.</td></tr>
</table>
</div>

##### P 9.6.3.2 T12 Temperature Sensor Type

Select which type of temperature sensor is connected to the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (No sensor)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4055</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

<span id="page-116"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>No sensor</td><td>No sensor selected.</td></tr>
<tr><td>4</td><td>Pt1000</td><td>Pt1000 temperature sensor (1kΩ at 0°C ambient).</td></tr>
<tr><td>20</td><td>Ntc3k</td><td>Ntc3k temperature sensor (3kΩ at 25°C ambient).</td></tr>
<tr><td>21</td><td>Ntc10k</td><td>Ntc10k temperature sensor (10kΩ at 25°C ambient).</td></tr>
</table>
</div>

##### P 9.6.3.3 T12 Offset

Set the offset of the temperature measured.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (-100 — 100)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4056</td><td><strong>Unit:</strong></td><td>°C</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

<span id="page-117"></span>
