# 8 Temperature Measurement OC7T0 Installation and Configuration

## 8.1 Overview

The Temperature Measurement OC7T0 option adds 5 temperature sensor inputs to measure and monitor application temperatures or to protect the motor from being overheated by monitoring the temperature of 2 motor bearings and 3 motor windings.

Temperature Measurement option features:

- Sensor inputs: 5 channels

- Sensor connection: 2-wire, 3-wire, or 4-wire

- Sensor support: Pt100, Pt1000, Ni1000, KTY types

- Support for 2 x Pt100 and 3 x Pt100 in series in the same measurement channel

- Temperature range: -50 °C...200 °C (-58 °F...392 °F)

**NOTICE**

##### SUPPLEMENTARY INSULATION REQUIRED

Temperature Measurement OC7T0 has basic isolation for system voltages smaller than or equal to 600 V and reinforced isolation for system voltages smaller than or equal to 300 V (OVC III 3000 m).

- Supplementary insulation is needed to provide additional basic isolation for the temperature sensor when using system voltages smaller than or equal to 600 V, and if temperature measurement inputs exceed 800 Vrms voltages to CHGND when there is an active fault or warning in the drive.

## 8.2 Pin Assignment

**NOTICE**

##### TEMPERATURE ACCURACY

The ±1°C accuracy is for all sensor wiring types and for the full temperature range.

l If the connection type is 4-wire, the accuracy is ±0.5 °C for the full temperature range.

**Table 61: Pin Assignment and Function for Temperature Measurement OC7T0**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Terminal</strong></th><th><strong>Signal</strong></th><th><strong>Technical information</strong></th></tr>
<tr><td>1</td><td>Return 1</td><td rowspan="4">Temperature sensor input 1, -50…200 °C, accuracy ±1 °C</td></tr>
<tr><td>2</td><td>Source 1</td></tr>
<tr><td>3</td><td>Sensor 1 -</td></tr>
<tr><td>4</td><td>Sensor 1 +</td></tr>
<tr><td>5</td><td>Return 2</td><td rowspan="4">Temperature sensor input 2, -50…200 °C, accuracy ±1 °C</td></tr>
<tr><td>6</td><td>Source 2</td></tr>
<tr><td>7</td><td>Sensor 2 -</td></tr>
<tr><td>8</td><td>Sensor 2 +</td></tr>
<tr><td>9</td><td>Return 3</td><td rowspan="4">Temperature sensor input 3, -50…200 °C, accuracy ±1 °C</td></tr>
<tr><td>10</td><td>Source 3</td></tr>
<tr><td>11</td><td>Sensor 3 -</td></tr>
<tr><td>12</td><td>Sensor 3 +</td></tr>
</table>
</div>

<span id="page-90"></span>

**Table 61: Pin Assignment and Function for Temperature Measurement OC7T0 -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Terminal</strong></th><th><strong>Signal</strong></th><th><strong>Technical information</strong></th></tr>
<tr><td>13</td><td>Return 4</td><td rowspan="4">Temperature sensor input 4, -50…200 °C, accuracy ±1 °C</td></tr>
<tr><td>14</td><td>Source 4</td></tr>
<tr><td>15</td><td>Sensor 4 -</td></tr>
<tr><td>16</td><td>Sensor 4 +</td></tr>
<tr><td>17</td><td>Return 5</td><td rowspan="4">Temperature sensor input 5, -50…200 °C, accuracy ±1 °C</td></tr>
<tr><td>18</td><td>Source 5</td></tr>
<tr><td>19</td><td>Sensor 5-</td></tr>
<tr><td>20</td><td>Sensor 5+</td></tr>
</table>
</div>

## 8.3 Specifications

**Table 62: Cable Specifications for Temperature Measurement OC7T0**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Cable type</strong></th><th><strong>Cross section [mm2 (AWG)]</strong></th><th><strong>Minimum stripping length [mm (in)]</strong></th></tr>
<tr><td>Flexible/rigid wire without cable end sleeves</td><td>0.2–1.5 (26–16)</td><td rowspan="2">10 (0.4)</td></tr>
<tr><td>Flexible wire with cable end sleeves with collar</td><td>0.2–0.75 (26–18)</td></tr>
</table>
</div>

## 8.4 Setup and Connection Examples

For better EMC protection, use shielded cables, and connect the cable shield to the grounding clamp in the drive. The allowed sensor configurations for Temperature Measurement OC7T0 are:

- 2-wire configuration

- 3-wire configuration

- 4-wire configuration

![](_img/p0090-11.png){width=682px}

**Figure 50: 2-wire Configuration for Temperature Measurement OC7T0**

<span id="page-91"></span>

![](_img/p0091-01.png){width=682px}

**Figure 52: 4-wire Configuration for Temperature Measurement OC7T0**

## 8.5 Parameter Descriptions

### 8.5.1 Status (Menu Index 9.3)

##### P 9.3.2 T4 Temperature Value

**Description:** Shows the measured temperature of the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong> NA</td><td><strong>Parameter Type:</strong> Range (-1000 — 1000)</td><td><strong>Parameter Number:</strong> 4040</td></tr>
<tr><td><strong>Unit:</strong> °C</td><td><strong>Data Type:</strong> REAL</td><td><strong>Access Type:</strong> Read Only</td></tr>
</table>
</div>

##### P 9.3.3 T8 Temperature Value

**Description:** Shows the measured temperature of the terminal.

<span id="page-92"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong> NA</td><td><strong>Parameter Type:</strong> Range (-1000 — 1000)</td><td><strong>Parameter Number:</strong> 4041</td></tr>
<tr><td><strong>Unit:</strong> °C</td><td><strong>Data Type:</strong> REAL</td><td><strong>Access Type:</strong> Read Only</td></tr>
</table>
</div>

##### P 9.3.4 T12 Temperature Value

**Description:** Shows the measured temperature of the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong> NA</td><td><strong>Parameter Type:</strong> Range (-1000 — 1000)</td><td><strong>Parameter Number:</strong> 4042</td></tr>
<tr><td><strong>Unit:</strong> °C</td><td><strong>Data Type:</strong> REAL</td><td><strong>Access Type:</strong> Read Only</td></tr>
</table>
</div>

P 9.3.5 T16 Temperature Value

**Description:** Shows the measured temperature of the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong> NA</td><td><strong>Parameter Type:</strong> Range (-1000 — 1000)</td><td><strong>Parameter Number:</strong> 4043</td></tr>
<tr><td><strong>Unit:</strong> °C</td><td><strong>Data Type:</strong> REAL</td><td><strong>Access Type:</strong> Read Only</td></tr>
</table>
</div>

##### P 9.3.6 T20 Temperature Value

**Description:** Shows the measured temperature of the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong> NA</td><td><strong>Parameter Type:</strong> Range (-1000 — 1000)</td><td><strong>Parameter Number:</strong> 4044</td></tr>
<tr><td><strong>Unit:</strong> °C</td><td><strong>Data Type:</strong> REAL</td><td><strong>Access Type:</strong> Read Only</td></tr>
</table>
</div>

### 8.5.2 Input T4 (Menu Index 9.4.1)

##### P 9.4.1.1 T4 Terminal Mode

**Description:** Select the mode for the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong> 0 [Inactive]</td><td><strong>Parameter Type:</strong> Selection</td><td><strong>Parameter Number:</strong> 4045</td></tr>
<tr><td><strong>Unit:</strong> -</td><td><strong>Data Type:</strong> UINT</td><td><strong>Access Type:</strong> Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Inactive</td><td></td></tr>
<tr><td>7</td><td>Temperature input</td><td>Configures the terminal as temperature sensor input.</td></tr>
</table>
</div>

##### P 9.4.1.2 T4 Connection Type

**Description:** Select the connection type for the sensor.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong> 0 [No sensor]</td><td><strong>Parameter Type:</strong> Selection</td><td><strong>Parameter Number:</strong> 4046</td></tr>
<tr><td><strong>Unit:</strong> -</td><td><strong>Data Type:</strong> UINT</td><td><strong>Access Type:</strong> Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>No sensor</td><td>No sensor selected.</td></tr>
<tr><td>2</td><td>2-wire</td><td>2-wire connection to sensor.</td></tr>
</table>
</div>

![](_img/p0092-22.png){width=701px}

<span id="page-93"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>3</td><td>3-wire</td><td>3-wire connection to sensor.</td></tr>
<tr><td>4</td><td>4-wire</td><td>4-wire connection to sensor.</td></tr>
</table>
</div>

##### P 9.4.1.3 T4 Temperature Sensor Type

**Description:** Select which type of temperature sensor is connected to the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong> 0 [No sensor]</td><td><strong>Parameter Type:</strong> Selection</td><td><strong>Parameter Number:</strong> 4047</td></tr>
<tr><td><strong>Unit:</strong> -</td><td><strong>Data Type:</strong> UINT</td><td><strong>Access Type:</strong> Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>No sensor</td><td>No sensor selected.</td></tr>
<tr><td>1</td><td>Pt100</td><td>Pt100 temperature sensor connected.</td></tr>
<tr><td>2</td><td>2xPt100</td><td>2 x Pt100 temperature sensors connected.</td></tr>
<tr><td>3</td><td>3xPt100</td><td>3 x Pt100 temperature sensors connected.</td></tr>
<tr><td>4</td><td>Pt1000</td><td>Pt1000 temperature sensor connected.</td></tr>
<tr><td>5</td><td>Ni1000Tk5000</td><td>Ni1000Tk5000 temperature sensor connected.</td></tr>
<tr><td>6</td><td>Ni1000Tk6180</td><td>Ni1000Tk6180 temperature sensor connected.</td></tr>
<tr><td>7</td><td>KTY84-1x0</td><td>KTY84-1x0 temperature sensor connected.</td></tr>
<tr><td>8</td><td>KTY84-151</td><td>KTY84-151 temperature sensor connected.</td></tr>
<tr><td>9</td><td>KTY84-152</td><td>KTY84-152 temperature sensor connected.</td></tr>
<tr><td>10</td><td>KTY81/82-1x0</td><td>KTY81/82-1x0 temperature sensor connected.</td></tr>
<tr><td>11</td><td>KTY81/82-121</td><td>KTY81/82-121 temperature sensor connected.</td></tr>
<tr><td>12</td><td>KTY81/82-122</td><td>KTY81/82-122 temperature sensor connected.</td></tr>
<tr><td>13</td><td>KTY81/82-151</td><td>KTY81/82-151 temperature sensor connected.</td></tr>
<tr><td>14</td><td>KTY81/82-152</td><td>KTY81/82-152 temperature sensor connected.</td></tr>
<tr><td>15</td><td>KTY81/82-2x0</td><td>KTY81/82-2x0 temperature sensor connected.</td></tr>
<tr><td>16</td><td>KTY81/82-221</td><td>KTY81/82-221 temperature sensor connected.</td></tr>
<tr><td>17</td><td>KTY81/82-222</td><td>KTY81/82-222 temperature sensor connected.</td></tr>
</table>
</div>

<span id="page-94"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>18</td><td>KTY81/82-251</td><td>KTY81/82-251 temperature sensor connected.</td></tr>
<tr><td>19</td><td>KTY81/82-252</td><td>KTY81/82-252 temperature sensor connected.</td></tr>
</table>
</div>

##### P 9.4.1.4 T4 Offset

**Description:** Set the offset of the temperature measured.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong> 0</td><td><strong>Parameter Type:</strong> Range (-50 — 50)</td><td><strong>Parameter Number:</strong> 4048</td></tr>
<tr><td><strong>Unit:</strong> °C</td><td><strong>Data Type:</strong> REAL</td><td><strong>Access Type:</strong> Read/Write</td></tr>
</table>
</div>

### 8.5.3 Input T8 (Menu Index 9.4.2)

P 9.4.2.1 T8 Terminal Mode

**Description:** Select the mode for the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong> 0 [Inactive]</td><td><strong>Parameter Type:</strong> Selection</td><td><strong>Parameter Number:</strong> 4049</td></tr>
<tr><td><strong>Unit:</strong> -</td><td><strong>Data Type:</strong> UINT</td><td><strong>Access Type:</strong> Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Inactive</td><td></td></tr>
<tr><td>7</td><td>Temperature input</td><td>Configures the terminal as temperature sensor input.</td></tr>
</table>
</div>

##### P 9.4.2.2 T8 Connection Type

**Description:** Select the connection type for the sensor.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong> 0 [No sensor]</td><td><strong>Parameter Type:</strong> Selection</td><td><strong>Parameter Number:</strong> 4050</td></tr>
<tr><td><strong>Unit:</strong> -</td><td><strong>Data Type:</strong> UINT</td><td><strong>Access Type:</strong> Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>No sensor</td><td>No sensor selected.</td></tr>
<tr><td>2</td><td>2-wire</td><td>2-wire connection to sensor.</td></tr>
<tr><td>3</td><td>3-wire</td><td>3-wire connection to sensor.</td></tr>
<tr><td>4</td><td>4-wire</td><td>4-wire connection to sensor.</td></tr>
</table>
</div>

##### P 9.4.2.3 T8 Temperature Sensor Type

**Description:** Select which type of temperature sensor is connected to the terminal.

**Default Value:** 0 [No sensor] **Parameter Type:** Selection **Parameter Number:** 4051 **Unit:** - **Data Type:** UINT **Access Type:** Read/Write

<span id="page-95"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>No sensor</td><td>No sensor selected.</td></tr>
<tr><td>1</td><td>Pt100</td><td>Pt100 temperature sensor connected.</td></tr>
<tr><td>2</td><td>2xPt100</td><td>2 x Pt100 temperature sensors connected.</td></tr>
<tr><td>3</td><td>3xPt100</td><td>3 x Pt100 temperature sensors connected.</td></tr>
<tr><td>4</td><td>Pt1000</td><td>Pt1000 temperature sensor connected.</td></tr>
<tr><td>5</td><td>Ni1000Tk5000</td><td>Ni1000Tk5000 temperature sensor connected.</td></tr>
<tr><td>6</td><td>Ni1000Tk6180</td><td>Ni1000Tk6180 temperature sensor connected.</td></tr>
<tr><td>7</td><td>KTY84-1x0</td><td>KTY84-1x0 temperature sensor connected.</td></tr>
<tr><td>8</td><td>KTY84-151</td><td>KTY84-151 temperature sensor connected.</td></tr>
<tr><td>9</td><td>KTY84-152</td><td>KTY84-152 temperature sensor connected.</td></tr>
<tr><td>10</td><td>KTY81/82-1x0</td><td>KTY81/82-1x0 temperature sensor connected.</td></tr>
<tr><td>11</td><td>KTY81/82-121</td><td>KTY81/82-121 temperature sensor connected.</td></tr>
<tr><td>12</td><td>KTY81/82-122</td><td>KTY81/82-122 temperature sensor connected.</td></tr>
<tr><td>13</td><td>KTY81/82-151</td><td>KTY81/82-151 temperature sensor connected.</td></tr>
<tr><td>14</td><td>KTY81/82-152</td><td>KTY81/82-152 temperature sensor connected.</td></tr>
<tr><td>15</td><td>KTY81/82-2x0</td><td>KTY81/82-2x0 temperature sensor connected.</td></tr>
<tr><td>16</td><td>KTY81/82-221</td><td>KTY81/82-221 temperature sensor connected.</td></tr>
<tr><td>17</td><td>KTY81/82-222</td><td>KTY81/82-222 temperature sensor connected.</td></tr>
<tr><td>18</td><td>KTY81/82-251</td><td>KTY81/82-251 temperature sensor connected.</td></tr>
<tr><td>19</td><td>KTY81/82-252</td><td>KTY81/82-252 temperature sensor connected.</td></tr>
</table>
</div>

##### P 9.4.2.4 T8 Offset

**Description:** Set the offset of the temperature measured.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong> 0</td><td><strong>Parameter Type:</strong> Range (-50 — 50)</td><td><strong>Parameter Number:</strong> 4052</td></tr>
<tr><td><strong>Unit:</strong> °C</td><td><strong>Data Type:</strong> REAL</td><td><strong>Access Type:</strong> Read/Write</td></tr>
</table>
</div>

<span id="page-96"></span>

### 8.5.4 Input T12 (Menu Index 9.4.3)

##### P 9.4.3.1 T12 Terminal Mode

**Description:** Select the mode for the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong> 0 [Inactive]</td><td><strong>Parameter Type:</strong> Selection</td><td><strong>Parameter Number:</strong> 4053</td></tr>
<tr><td><strong>Unit:</strong> -</td><td><strong>Data Type:</strong> UINT</td><td><strong>Access Type:</strong> Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Inactive</td><td></td></tr>
<tr><td>7</td><td>Temperature input</td><td>Configures the terminal as temperature sensor input.</td></tr>
</table>
</div>

##### P 9.4.3.2 T12 Connection Type

**Description:** Select the connection type for the sensor.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong> 0 [No sensor]</td><td><strong>Parameter Type:</strong> Selection</td><td><strong>Parameter Number:</strong> 4054</td></tr>
<tr><td><strong>Unit:</strong> -</td><td><strong>Data Type:</strong> UINT</td><td><strong>Access Type:</strong> Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>No sensor</td><td>No sensor selected.</td></tr>
<tr><td>2</td><td>2-wire</td><td>2-wire connection to sensor.</td></tr>
<tr><td>3</td><td>3-wire</td><td>3-wire connection to sensor.</td></tr>
<tr><td>4</td><td>4-wire</td><td>4-wire connection to sensor.</td></tr>
</table>
</div>

##### P 9.4.3.3 T12 Temperature Sensor Type

**Description:** Select which type of temperature sensor is connected to the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong> 0 [No sensor]</td><td><strong>Parameter Type:</strong> Selection</td><td><strong>Parameter Number:</strong> 4055</td></tr>
<tr><td><strong>Unit:</strong> -</td><td><strong>Data Type:</strong> UINT</td><td><strong>Access Type:</strong> Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>No sensor</td><td>No sensor selected.</td></tr>
<tr><td>1</td><td>Pt100</td><td>Pt100 temperature sensor connected.</td></tr>
<tr><td>2</td><td>2xPt100</td><td>2 x Pt100 temperature sensors connected.</td></tr>
<tr><td>3</td><td>3xPt100</td><td>3 x Pt100 temperature sensors connected.</td></tr>
<tr><td>4</td><td>Pt1000</td><td>Pt1000 temperature sensor connected.</td></tr>
<tr><td>5</td><td>Ni1000Tk5000</td><td>Ni1000Tk5000 temperature sensor connected.</td></tr>
</table>
</div>

<span id="page-97"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>6</td><td>Ni1000Tk6180</td><td>Ni1000Tk6180 temperature sensor connected.</td></tr>
<tr><td>7</td><td>KTY84-1x0</td><td>KTY84-1x0 temperature sensor connected.</td></tr>
<tr><td>8</td><td>KTY84-151</td><td>KTY84-151 temperature sensor connected.</td></tr>
<tr><td>9</td><td>KTY84-152</td><td>KTY84-152 temperature sensor connected.</td></tr>
<tr><td>10</td><td>KTY81/82-1x0</td><td>KTY81/82-1x0 temperature sensor connected.</td></tr>
<tr><td>11</td><td>KTY81/82-121</td><td>KTY81/82-121 temperature sensor connected.</td></tr>
<tr><td>12</td><td>KTY81/82-122</td><td>KTY81/82-122 temperature sensor connected.</td></tr>
<tr><td>13</td><td>KTY81/82-151</td><td>KTY81/82-151 temperature sensor connected.</td></tr>
<tr><td>14</td><td>KTY81/82-152</td><td>KTY81/82-152 temperature sensor connected.</td></tr>
<tr><td>15</td><td>KTY81/82-2x0</td><td>KTY81/82-2x0 temperature sensor connected.</td></tr>
<tr><td>16</td><td>KTY81/82-221</td><td>KTY81/82-221 temperature sensor connected.</td></tr>
<tr><td>17</td><td>KTY81/82-222</td><td>KTY81/82-222 temperature sensor connected.</td></tr>
<tr><td>18</td><td>KTY81/82-251</td><td>KTY81/82-251 temperature sensor connected.</td></tr>
<tr><td>19</td><td>KTY81/82-252</td><td>KTY81/82-252 temperature sensor connected.</td></tr>
</table>
</div>

##### P 9.4.3.4 T12 Offset

**Description:** Set the offset of the temperature measured.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong> 0</td><td><strong>Parameter Type:</strong> Range (-50 — 50)</td><td><strong>Parameter Number:</strong> 4056</td></tr>
<tr><td><strong>Unit:</strong> °C</td><td><strong>Data Type:</strong> REAL</td><td><strong>Access Type:</strong> Read/Write</td></tr>
</table>
</div>

### 8.5.5 Input T16 (Menu Index 9.4.4)

##### P 9.4.4.1 T16 Terminal Mode

**Description:** Select the mode for the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong> 0 [Inactive]</td><td><strong>Parameter Type:</strong> Selection</td><td><strong>Parameter Number:</strong> 2298</td></tr>
<tr><td><strong>Unit:</strong> -</td><td><strong>Data Type:</strong> UINT</td><td><strong>Access Type:</strong> Read/Write</td></tr>
</table>
</div>

<span id="page-98"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Inactive</td><td></td></tr>
<tr><td>7</td><td>Temperature input</td><td>Configures the terminal as temperature sensor input.</td></tr>
</table>
</div>

##### P 9.4.4.2 T16 Connection Type

**Description:** Select the connection type for the sensor.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong> 0 [No sensor]</td><td><strong>Parameter Type:</strong> Selection</td><td><strong>Parameter Number:</strong> 4058</td></tr>
<tr><td><strong>Unit:</strong> -</td><td><strong>Data Type:</strong> UINT</td><td><strong>Access Type:</strong> Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>No sensor</td><td>No sensor selected.</td></tr>
<tr><td>2</td><td>2-wire</td><td>2-wire connection to sensor.</td></tr>
<tr><td>3</td><td>3-wire</td><td>3-wire connection to sensor.</td></tr>
<tr><td>4</td><td>4-wire</td><td>4-wire connection to sensor.</td></tr>
</table>
</div>

##### P 9.4.4.3 T16 Temperature Sensor Type

**Description:** Select which type of temperature sensor is connected to the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong> 0 [No sensor]</td><td><strong>Parameter Type:</strong> Selection</td><td><strong>Parameter Number:</strong> 4059</td></tr>
<tr><td><strong>Unit:</strong> -</td><td><strong>Data Type:</strong> UINT</td><td><strong>Access Type:</strong> Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>No sensor</td><td>No sensor selected.</td></tr>
<tr><td>1</td><td>Pt100</td><td>Pt100 temperature sensor connected.</td></tr>
<tr><td>2</td><td>2xPt100</td><td>2 x Pt100 temperature sensors connected.</td></tr>
<tr><td>3</td><td>3xPt100</td><td>3 x Pt100 temperature sensors connected.</td></tr>
<tr><td>4</td><td>Pt1000</td><td>Pt1000 temperature sensor connected.</td></tr>
<tr><td>5</td><td>Ni1000Tk5000</td><td>Ni1000Tk5000 temperature sensor connected.</td></tr>
<tr><td>6</td><td>Ni1000Tk6180</td><td>Ni1000Tk6180 temperature sensor connected.</td></tr>
<tr><td>7</td><td>KTY84-1x0</td><td>KTY84-1x0 temperature sensor connected.</td></tr>
<tr><td>8</td><td>KTY84-151</td><td>KTY84-151 temperature sensor connected.</td></tr>
<tr><td>9</td><td>KTY84-152</td><td>KTY84-152 temperature sensor connected.</td></tr>
<tr><td>10</td><td>KTY81/82-1x0</td><td>KTY81/82-1x0 temperature sensor connected.</td></tr>
<tr><td>11</td><td>KTY81/82-121</td><td>KTY81/82-121 temperature sensor connected.</td></tr>
</table>
</div>

![](_img/p0098-12.png){width=701px}

<span id="page-99"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>12</td><td>KTY81/82-122</td><td>KTY81/82-122 temperature sensor connected.</td></tr>
<tr><td>13</td><td>KTY81/82-151</td><td>KTY81/82-151 temperature sensor connected.</td></tr>
<tr><td>14</td><td>KTY81/82-152</td><td>KTY81/82-152 temperature sensor connected.</td></tr>
<tr><td>15</td><td>KTY81/82-2x0</td><td>KTY81/82-2x0 temperature sensor connected.</td></tr>
<tr><td>16</td><td>KTY81/82-221</td><td>KTY81/82-221 temperature sensor connected.</td></tr>
<tr><td>17</td><td>KTY81/82-222</td><td>KTY81/82-222 temperature sensor connected.</td></tr>
<tr><td>18</td><td>KTY81/82-251</td><td>KTY81/82-251 temperature sensor connected.</td></tr>
<tr><td>19</td><td>KTY81/82-252</td><td>KTY81/82-252 temperature sensor connected.</td></tr>
</table>
</div>

##### P 9.4.4.4 T16 Offset

**Description:** Set the offset of the temperature measured.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong> 0</td><td><strong>Parameter Type:</strong> Range (-50 — 50)</td><td><strong>Parameter Number:</strong> 4060</td></tr>
<tr><td><strong>Unit:</strong> °C</td><td><strong>Data Type:</strong> REAL</td><td><strong>Access Type:</strong> Read/Write</td></tr>
</table>
</div>

### 8.5.6 Input T20 (Menu Index 9.4.5)

##### P 9.4.5.1 T20 Terminal Mode

**Description:** Select the mode for the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong> 0 [Inactive]</td><td><strong>Parameter Type:</strong> Selection</td><td><strong>Parameter Number:</strong> 4017</td></tr>
<tr><td><strong>Unit:</strong> -</td><td><strong>Data Type:</strong> UINT</td><td><strong>Access Type:</strong> Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Inactive</td><td></td></tr>
<tr><td>7</td><td>Temperature input</td><td>Configures the terminal as temperature sensor input.</td></tr>
</table>
</div>

##### P 9.4.5.2 T20 Connection Type

**Description:** Select the connection type for the sensor.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong> 0 [No sensor]</td><td><strong>Parameter Type:</strong> Selection</td><td><strong>Parameter Number:</strong> 4062</td></tr>
<tr><td><strong>Unit:</strong> -</td><td><strong>Data Type:</strong> UINT</td><td><strong>Access Type:</strong> Read/Write</td></tr>
</table>
</div>

<span id="page-100"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>No sensor</td><td>No sensor selected.</td></tr>
<tr><td>2</td><td>2-wire</td><td>2-wire connection to sensor.</td></tr>
<tr><td>3</td><td>3-wire</td><td>3-wire connection to sensor.</td></tr>
<tr><td>4</td><td>4-wire</td><td>4-wire connection to sensor.</td></tr>
</table>
</div>

##### P 9.4.5.3 T20 Temperature Sensor Type

**Description:** Select which type of temperature sensor is connected to the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong> 0 [No sensor]</td><td><strong>Parameter Type:</strong> Selection</td><td><strong>Parameter Number:</strong> 4063</td></tr>
<tr><td><strong>Unit:</strong> -</td><td><strong>Data Type:</strong> UINT</td><td><strong>Access Type:</strong> Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>No sensor</td><td>No sensor selected.</td></tr>
<tr><td>1</td><td>Pt100</td><td>Pt100 temperature sensor connected.</td></tr>
<tr><td>2</td><td>2xPt100</td><td>2 x Pt100 temperature sensors connected.</td></tr>
<tr><td>3</td><td>3xPt100</td><td>3 x Pt100 temperature sensors connected.</td></tr>
<tr><td>4</td><td>Pt1000</td><td>Pt1000 temperature sensor connected.</td></tr>
<tr><td>5</td><td>Ni1000Tk5000</td><td>Ni1000Tk5000 temperature sensor connected.</td></tr>
<tr><td>6</td><td>Ni1000Tk6180</td><td>Ni1000Tk6180 temperature sensor connected.</td></tr>
<tr><td>7</td><td>KTY84-1x0</td><td>KTY84-1x0 temperature sensor connected.</td></tr>
<tr><td>8</td><td>KTY84-151</td><td>KTY84-151 temperature sensor connected.</td></tr>
<tr><td>9</td><td>KTY84-152</td><td>KTY84-152 temperature sensor connected.</td></tr>
<tr><td>10</td><td>KTY81/82-1x0</td><td>KTY81/82-1x0 temperature sensor connected.</td></tr>
<tr><td>11</td><td>KTY81/82-121</td><td>KTY81/82-121 temperature sensor connected.</td></tr>
<tr><td>12</td><td>KTY81/82-122</td><td>KTY81/82-122 temperature sensor connected.</td></tr>
<tr><td>13</td><td>KTY81/82-151</td><td>KTY81/82-151 temperature sensor connected.</td></tr>
<tr><td>14</td><td>KTY81/82-152</td><td>KTY81/82-152 temperature sensor connected.</td></tr>
<tr><td>15</td><td>KTY81/82-2x0</td><td>KTY81/82-2x0 temperature sensor connected.</td></tr>
<tr><td>16</td><td>KTY81/82-221</td><td>KTY81/82-221 temperature sensor connected.</td></tr>
<tr><td>17</td><td>KTY81/82-222</td><td>KTY81/82-222 temperature sensor connected.</td></tr>
</table>
</div>

![](_img/p0100-07.png){width=701px}

<span id="page-101"></span>

Functional Extension Options > Operating Guide > Temperature Measurement OC7T0 Installation and Configuration

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>18</td><td>KTY81/82-251</td><td>KTY81/82-251 temperature sensor connected.</td></tr>
<tr><td>19</td><td>KTY81/82-252</td><td>KTY81/82-252 temperature sensor connected.</td></tr>
</table>
</div>

##### P 9.4.5.4 T20 Offset

**Description:** Set the offset of the temperature measured.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong> 0</td><td><strong>Parameter Type:</strong> Range (-50 — 50)</td><td><strong>Parameter Number:</strong> 4064</td></tr>
<tr><td><strong>Unit:</strong> °C</td><td><strong>Data Type:</strong> REAL</td><td><strong>Access Type:</strong> Read/Write</td></tr>
</table>
</div>

<span id="page-102"></span>
