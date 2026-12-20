# 7 General Purpose I/O OC7C0 Installation and Configuration

## 7.1 Overview

The General Purpose I/O option adds 3 digital inputs, 2 digital outputs, 2 analog inputs, 1 analog output, and temperature measurement support.

For detailed specifications, see <u>7.3.1 General Purpose I/O OC7C0 Specifications.</u>

## 7.2 Pin Assignment

![](_img/p0073-06.png){width=682px}

**Figure 45: General Purpose I/O Option Terminals**

**Table 53: Pin Assignment and Function for General Purpose I/O**

|**Numbering**|**Functions**<sup>(1)(1)</sup>|**Numbering**|**Functions**|
|---|---|---|---|
|1|+ 10 V|2|Analog input 1 (T2)|
|3|Analog input 2 (T3)|4|Analog output (T4)|
|5|GND|6|GND|
|7|Digital output 1 (T7)|8|Digital output 2 (T8)|
|9|24 V|10|DGND|
|11|Digital input 1 (T11)|12|Digital input 2 (T12)|
|13|Digital input 3 (T13)|14|DGND|

_1) The designations in brackets indicate terminal addressing in software._

## 7.3 Specifications

### 7.3.1 General Purpose I/O OC7C0 Specifications

**Table 54: Technical Specifications for General Purpose I/O OC7C0**

|**Functions**|**Data**|
|---|---|
|Cable type|Cu, 75 °C (167 °F)|
|Flexible/rigid wire without cable end sleeves|0.2–1.5 mm² (24–16 AWG)|
|Flexible wire without cable end sleeves|0.2–1.5 mm² (24–16 AWG)|
|Maximum altitude|4400 m (14400 ft)|
|Protection rating|IP00/UL Open Type|

<span id="page-74"></span>

Functional Extension Options > Operating Guide > General Purpose I/O OC7C0 Installation and Configuration

**Table 54: Technical Specifications for General Purpose I/O OC7C0 -** (continued)

|**Functions**|**Data**|
|---|---|
|Ambient temperature|-30 °C…60 °C (-22 °F…140 °F)|
|Weight|0.113 kg (0.25 lb)|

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

|**Function**|**Data**|
|---|---|
|Output modes|Current or Voltage<sup>(1)</sup>|
|Current mode|Current 0/4-20 mA (scalable)|
||Minimum load resistor to GND: 500 Ω|
|Voltage mode|Voltage 0–10 V (scalable)|
|Resolution|0.1% of full scale|
|Accuracy|1% of full scale|
|Bandwidth|440 Hz|
|Reaction time|1 ms|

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

|**Function**|**Data**|
|---|---|
|Voltage level|0/24 V|
|Maximum output load (sink/source)|50 mA|
|Frequency range - Pulse output|1–100 kHz|
|Maximum load|1 kΩ|
|Maximum capacitive load at maximum frequency|10 nF|
|Pulse output accuracy|0.1% of full scale|
|Resolution of pulse output|>12 bit|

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

|**Default Value:**NA|**Parameter Type:**Range (0 — 65535)|**Parameter Number:**1614|
|---|---|---|
|**Unit:**-|**Data Type:**WORD|**Access Type:**Read Only|

**Table 59: Bit Descriptions for Digital Input**

|**Bit number**|**Bit name**|**Description**|
|---|---|---|
|0|DigIn1 (T11)|Digital Input T11|
|1|DigIn2 (T12)|Digital Input T12|

<span id="page-78"></span>

**Table 59: Bit Descriptions for Digital Input -** (continued)

|**Bit number**|**Bit name**|**Description**|
|---|---|---|
|2|DigIn3 (T13)|Digital Input T13|
|3–15|Not in use|–|

##### P 9.3.2 Digital Output Status

**Description:** Shows the digital output I/O word. Each bit represents the status of a digital output.

|**Default Value:**NA|**Parameter Type:**Range (0 — 65535)|**Parameter Number:**1615|
|---|---|---|
|**Unit:**-|**Data Type:**WORD|**Access Type:**Read Only|

**Table 60: Bit Descriptions for Digital Output**

|**Bit number**|**Bit name**|**Description**|
|---|---|---|
|0|DigOut07 (T7|Digital Output T7|
|1|DigOut08 (T8)|Digital Output T8|
|2–15|Not in use|–|

##### P 9.3.3 T2 Analog Input Value

**Description:** Shows the actual value of the terminal.

|**Default Value:**NA|**Parameter Type:**Range (-20 — 20)|**Parameter Number:**1620|
|---|---|---|
|**Unit:**-|**Data Type:**REAL|**Access Type:**Read Only|

##### P 9.3.4 T3 Analog Input Value

**Description:** Shows the actual value of the terminal.

|**Default Value:**NA|**Parameter Type:**Range (-20 — 20)|**Parameter Number:**1621|
|---|---|---|
|**Unit:**-|**Data Type:**REAL|**Access Type:**Read Only|

##### P 9.3.5 T4 Analog Output Value

**Description:** Shows the actual value of the terminal.

|**Default Value:**NA|**Parameter Type:**Range (0 — 20)|**Parameter Number:**1622|
|---|---|---|
|**Unit:**-|**Data Type:**REAL|**Access Type:**Read Only|

##### P 9.3.6 T2 Temperature Value

**Description:** Shows the measured temperature of the terminal.

|**Default Value:**NA|**Parameter Type:**Range (-1000 — 1000)|**Parameter Number:**4966|
|---|---|---|
|**Unit:**°C|**Data Type:**REAL|**Access Type:**Read Only|

##### P 9.3.7 T3 Temperature Value

**Description:** Shows the measured temperature of the terminal.

|**Default Value:**NA|**Parameter Type:**Range (-1000 — 1000)|**Parameter Number:**4967|
|---|---|---|
|**Unit:**°C|**Data Type:**REAL|**Access Type:**Read Only|

<span id="page-79"></span>

### 7.5.2 Input T2 (Menu Index 9.4.1)

##### P 9.4.1.1 T2 Terminal Mode

**Description:** Select the mode for the terminal.

|**Default Value:**0 [Inactive]|**Parameter Type:**Selection|**Parameter Number:**4915|
|---|---|---|
|**Unit:**-|**Data Type:**UINT|**Access Type:**Read/Write|
|he following are the selections for th<br>**Selection number**|e parameter<br>**Selection name**||
|0|Inactive||
|6|Analog Input||
|7|Temperature input||

The following are the selections for the parameter

##### P 9.4.1.2 T2 Terminal Type

**Description:** Select the type of the terminal. If voltage is selected, the unit is V. If current is selected, the unit is mA.

|**Default Value:**1 [Voltage]|**Parameter Type:**Selection|**Parameter Number:**4916|
|---|---|---|
|**Unit:**-|**Data Type:**UINT|**Access Type:**Read/Write|

The following are the selections for the parameter

|**Selection number**|**Selection name**|
|---|---|
|1|Voltage|
|2|Current|

##### P 9.4.1.3 T2 Minimum Value

**Description:** Set the voltage or current representing 0% of the signal.

|**Default Value:**0|**Parameter Type:**Range (-20 — 20)|**Parameter Number:**4917|
|---|---|---|
|**Unit:**-|**Data Type:**REAL|**Access Type:**Read/Write|
|9.4.1.4 T2 Maximum Value<br>**escription:**Set the voltage or current<br>**Default Value:**10|representing 100% of the signal.<br>**Parameter Type:**Range (-20 — 20)|**Parameter Number:**4918|
|**Unit:**-<br>9.4.1.5 T2 Filter Time<br>**escription:**Set the filter time for the t|**Data Type:**REAL<br>erminal.|**Access Type:**Read/Write|
|**Default Value:**0|**Parameter Type:**Range (0 — 60000.00)|**Parameter Number:**4919|
|**Unit:**ms|**Data Type:**REAL|**Access Type:**Read/Write|

##### P 9.4.1.4 T2 Maximum Value

**Description:** Set the voltage or current representing 100% of the signal.

##### P 9.4.1.5 T2 Filter Time

**Description:** Set the filter time for the terminal.

<span id="page-80"></span>

##### P 9.4.1.6 T2 Live Zero Threshold Value

**Description:** Set the live zero threshold value for the terminal. The response to a live zero event is defined with parameter "5.2.15.2 Live Zero Response".

**Default Value:** -10 **Parameter Type:** Range (-20 — 20) **Parameter Number:** 4920 **Unit:** - **Data Type:** REAL **Access Type:** Read/Write

##### P 9.4.1.7 T2 Live Zero Timeout Value

**Description:** Set the live zero timeout value for the terminal. The response to a live zero event is defined with parameter "5.2.15.2 Live Zero Response".

|**Default Value:**0.0|**Parameter Type:**Range (0.0 — 60.0)|**Parameter Number:**4921|
|---|---|---|
|**Unit:**s|**Data Type:**REAL|**Access Type:**Read/Write|

##### P 9.4.1.8 T2 Temperature Sensor type

**Description:** Select which type of temperature sensor is connected to the terminal.

|**Default Value:**0 [No sensor]|**Parameter Type:**Selection|**Parameter Number:**4922|
|---|---|---|
|**Unit:**-|**Data Type:**UINT|**Access Type:**Read/Write|

The following are the selections for the parameter

|**Selection number**|**Selection name**|
|---|---|
|0|No sensor|
|1|Pt100|
|2|2xPt100|
|3|3xPt100|
|4|Pt1000|
|5|Ni1000Tk5000|
|6|Ni1000Tk6180|
|7|KTY84-1x0|
|10|KTY81/82-1x0|
|11|KTY81/82-121|
|12|KTY81/82-122|

### 7.5.3 Input T3 (Menu Index 9.4.2)

##### P 9.4.2.1 T3 Terminal Mode

**Description:** Select the mode for the terminal.

|**Default Value:**0 [Inactive]|**Parameter Type:**Selection|**Parameter Number:**4925|
|---|---|---|
|**Unit:**-|**Data Type:**UINT|**Access Type:**Read/Write|

<span id="page-81"></span>

|**Selection number**|**Selection name**|
|---|---|
|0|Inactive|
|6|Analog Input|
|7|Temperature input|

##### P 9.4.2.2 T3 Terminal Type

**Description:** Select the type of the terminal. If voltage is selected, the unit is V. If current is selected, the unit is mA.

|**Default Value:**1 [Voltage]|**Parameter Type:**Selection|**Parameter Number:**4926|
|---|---|---|
|**Unit:**-|**Data Type:**UINT|**Access Type:**Read/Write|

The following are the selections for the parameter

|**Selection number**|**Selection name**|
|---|---|
|1|Voltage|
|2|Current|

##### P 9.4.2.3 T3 Minimum Value

**Description:** Set the voltage or current representing 0% of the signal.

|**Default Value:**0|**Parameter Type:**Range (-20 — 20)|**Parameter Number:**4927|
|---|---|---|
|**Unit:**-|**Data Type:**REAL|**Access Type:**Read/Write|

##### P 9.4.2.4 T3 Maximum Value

**Description:** Set the voltage or current representing 100% of the signal.

|**Default Value:**10|**Parameter Type:**Range (-20 — 20)|**Parameter Number:**4928|
|---|---|---|
|**Unit:**-|**Data Type:**REAL|**Access Type:**Read/Write|

##### P 9.4.2.5 T3 Filter Time

**Description:** Set the filter time for the terminal.

|**Default Value:**0|**Parameter Type:**Range (0 — 60000.00)|**Parameter Number:**4929|
|---|---|---|
|**Unit:**ms|**Data Type:**REAL|**Access Type:**Read/Write|

##### P 9.4.2.6 T3 Live Zero Threshold Value

**Description:** Set the live zero threshold value for the terminal. The response to a live zero event is defined with parameter "9.1.2 Live Zero Response".

|**Default Value:**-10|**Parameter Type:**Range (-20 — 20)|**Parameter Number:**4930|
|---|---|---|
|**Unit:**-|**Data Type:**REAL|**Access Type:**Read/Write|

##### P 9.4.2.7 T3 Live Zero Timeout Value

**Description:** Set the live zero timeout value for the terminal. The response to a live zero event is defined with parameter "9.1.2 Live Zero Response".

<span id="page-82"></span>

|**Default Value:**0.0|**Parameter Type:**Range (0.0 — 60.0)|**Parameter Number:**4931|
|---|---|---|
|**Unit:**s|**Data Type:**REAL|**Access Type:**Read/Write|

##### P 9.4.2.8 T3 Temperature Sensor type

**Description:** Select which type of temperature sensor is connected to the terminal.

**Default Value:** 0 [No sensor] **Parameter Type:** Selection **Parameter Number:** 4932 **Unit:** - **Data Type:** UINT **Access Type:** Read/Write

The following are the selections for the parameter

|**Selection number**|**Selection name**|
|---|---|
|0|No sensor|
|1|Pt100|
|2|2xPt100|
|3|3xPt100|
|4|Pt1000|
|5|Ni1000Tk5000|
|6|Ni1000Tk6180|
|7|KTY84-1x0|
|10|KTY81/82-1x0|
|11|KTY81/82-121|
|12|KTY81/82-122|

### 7.5.4 Output T4 (Menu Index 9.4.3)

##### P 9.4.3.1 T4 Terminal Mode

**Description:** Select the mode for the terminal.

|**Default Value:**0 [Inactive]|**Parameter Type:**Selection|**Parameter Number:**4045|
|---|---|---|
|**Unit:**-|**Data Type:**UINT|**Access Type:**Read/Write|

The following are the selections for the parameter

|**Selection number**|**Selection name**|
|---|---|
|0|Inactive|
|5|Analog Output|

##### P 9.4.3.2 T4 Terminal Type

**Description:** Select the type of the terminal. If voltage is selected, the unit is V. If current is selected, the unit is mA.

|**Default Value:**0 [Off]|**Parameter Type:**Selection|**Parameter Number:**4936|
|---|---|---|
|**Unit:**-|**Data Type:**UINT|**Access Type:**Read/Write|

<span id="page-83"></span>

|**Selection number**|**Selection name**|
|---|---|
|0|Off|
|1|Voltage|
|2|Current|

##### P 9.4.3.3 T4 Minimum Value

**Description:** Set the voltage or current representing 0% of the signal.

|**Default Value:**0|**Parameter Type:**Range (0 — 20)|**Parameter Number:**4937|
|---|---|---|
|**Unit:**-|**Data Type:**REAL|**Access Type:**Read/Write|

##### P 9.4.3.4 T4 Maximum Value

**Description:** Set the voltage or current representing 100% of the signal.

|**Default Value:**10|**Parameter Type:**Range (0 — 20)|**Parameter Number:**4938|
|---|---|---|
|**Unit:**-|**Data Type:**REAL|**Access Type:**Read/Write|

### 7.5.5 Output T7 (Menu Index 9.5.1)

##### P 9.5.1.1 T7 Terminal Mode

**Description:** Select the mode for the terminal.

**Default Value:** 0 [Inactive] **Parameter Type:** Selection **Parameter Number:** 4940 **Unit:** - **Data Type:** UINT **Access Type:** Read/Write

The following are the selections for the parameter

|**Selection number**|**Selection name**|
|---|---|
|0|Inactive|
|1|Digital Output|
|2|Pulse Output|

##### P 9.5.1.2 T7 Digital Output Type

**Description:** Select the operating logic for the digital output.

|**Default Value:**0 [Tri state]|**Parameter Type:**Selection|**Parameter Number:**4941|
|---|---|---|
|**Unit:**-|**Data Type:**UINT|**Access Type:**Read/Write|

The following are the selections for the parameter

|**Selection number**|**Selection name**|
|---|---|
|0|Tri state|
|1|Open collector sink (NPN)|
|2|Open collector source (PNP)|
|3|Push pull|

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

|**Default Value:**0 [Inactive]|**Parameter Type:**Selection|**Parameter Number:**4944|
|---|---|---|
|**Unit:**-|**Data Type:**UINT|**Access Type:**Read/Write|

The following are the selections for the parameter

|**Selection number**|**Selection name**|
|---|---|
|0|Inactive|
|1|Digital Output|
|2|Pulse Output|

##### P 9.5.2.2 T8 Digital Output Type

**Description:** Select the operating logic for the digital output.

|**Default Value:**0 [Tri state]|**Parameter Type:**Selection|**Parameter Number:**4945|
|---|---|---|
|**Unit:**-|**Data Type:**UINT|**Access Type:**Read/Write|

The following are the selections for the parameter

|**Selection number**|**Selection name**|
|---|---|
|0|Tri state|
|1|Open collector sink (NPN)|
|2|Open collector source (PNP)|
|3|Push pull|

##### P 9.5.2.3 T8 Pulse Out Min. Frequency

**Description:** Set the frequency representing 0% of the signal.

|**Default Value:**0|**Parameter Type:**Range (0 — 100000)|**Parameter Number:**4946|
|---|---|---|
|**Unit:**Hz|**Data Type:**REAL|**Access Type:**Read/Write|

<span id="page-85"></span>

##### P 9.5.2.4 T8 Pulse Out Max. Frequency

|**Default Value:**100000|**Parameter Type:**Range (0 — 100000)|**Parameter Number:**4947|
|---|---|---|
|**Unit:**Hz|**Data Type:**REAL|**Access Type:**Read/Write|

### 7.5.7 Input T11 (Menu Index 9.5.3)

##### P 9.5.3.1 T11 Terminal Mode

**Description:** Select the mode for the terminal.

|**Default Value:**0 [Inactive]|**Parameter Type:**Selection|**Parameter Number:**4948|
|---|---|---|
|**Unit:**-|**Data Type:**UINT|**Access Type:**Read/Write|

The following are the selections for the parameter

|**Selection number**|**Selection name**|
|---|---|
|0|Inactive|
|3|Digital input|
|4|Pulse input|

##### P 9.5.3.2 T11 Signal Inversion

**Description:** Select whether the signal of the terminal is inverted.

|**Default Value:**0 [Non-Inverted]|**Parameter Type:**Selection|**Parameter Number:**4949|
|---|---|---|
|**Unit:**-|**Data Type:**UINT|**Access Type:**Read/Write|

The following are the selections for the parameter

|**Selection number**|**Selection name**|
|---|---|
|0|Non-Inverted|
|1|Inverted|

##### P 9.5.3.3 T11 Fast Debounce Filtering Time

**Description:** Set the fast debounce filtering time for the terminal.

|**Default Value:**0|**Parameter Type:**Range (0 — 63.50)|**Parameter Number:**4950|
|---|---|---|
|**Unit:**μs|**Data Type:**REAL|**Access Type:**Read/Write|

##### P 9.5.3.4 T11 Standard Debounce Filtering Time

**Description:** Set the standard debounce filtering time for the terminal.

|**Default Value:**0|**Parameter Type:**Range (0 — 127.00)|**Parameter Number:**4951|
|---|---|---|
|**Unit:**ms|**Data Type:**REAL|**Access Type:**Read/Write|

##### P 9.5.3.5 T11 Pulse Min Frequency

<span id="page-86"></span>

|**Default Value:**0|**Parameter Type:**Range (0 — 100000)|**Parameter Number:**4952|
|---|---|---|
|**Unit:**Hz|**Data Type:**REAL|**Access Type:**Read/Write|

P 9.5.3.6 T11 Pulse Max Frequency

**Description:** Set the frequency representing 100% of the signal. **Default Value:** 100000 **Parameter Type:** Range (0 — 100000) **Parameter Number:** 4953 **Unit:** Hz **Data Type:** REAL **Access Type:** Read/Write

### 7.5.8 Input T12 (Menu Index 9.5.4)

##### P 9.5.4.1 T12 Terminal Mode

**Description:** Select the mode for the terminal.

**Default Value:** 0 [Inactive] **Parameter Type:** Selection **Parameter Number:** 4053 **Unit:** - **Data Type:** UINT **Access Type:** Read/Write

The following are the selections for the parameter

|**Selection number**|**Selection name**|
|---|---|
|0|Inactive|
|3|Digital input|
|4|Pulse input|

##### P 9.5.4.2 T12 Signal Inversion

**Description:** Select whether the signal of the terminal is inverted.

**Default Value:** 0 [Non-Inverted] **Parameter Type:** Selection **Parameter Number:** 4955 **Unit:** - **Data Type:** UINT **Access Type:** Read/Write

The following are the selections for the parameter

|**Selection number**|**Selection name**|
|---|---|
|0|Non-Inverted|
|1|Inverted|

##### P 9.5.4.3 T12 Fast Debounce Filtering Time

**Description:** Set the fast debounce filtering time for the terminal.

|**Default Value:**0|**Parameter Type:**Range (0 — 63.50)|**Parameter Number:**4956|
|---|---|---|
|**Unit:**μs|**Data Type:**REAL|**Access Type:**Read/Write|

##### P 9.5.4.4 T12 Standard Debounce Filtering Time

**Description:** Set the standard debounce filtering time for the terminal.

|**Default Value:**0|**Parameter Type:**Range (0 — 127.00)|**Parameter Number:**4957|
|---|---|---|
|**Unit:**ms|**Data Type:**REAL|**Access Type:**Read/Write|

![](_img/p0086-21.png){width=701px}

<span id="page-87"></span>

##### P 9.5.4.5 T12 Pulse Min. Frequency

|**Default Value:**0<br>**Parameter Type:**Range (0 — 100000)|**Parameter Number:**4958|
|---|---|
|**Unit:**Hz<br>**Data Type:**REAL|**Access Type:**Read/Write|
|9.5.4.6 T12 Pulse Max. Frequency<br>**escription:**Set the frequency representing 100% of the signal.<br>**Default Value:**100000<br>**Parameter Type:**Range (0 — 100000)|**Parameter Number:**4959|
|**Unit:**Hz<br>**Data Type:**REAL|**Access Type:**Read/Write|

P 9.5.4.6 T12 Pulse Max. Frequency

**Description:** Set the frequency representing 100% of the signal.

7.5.9 Input T13 (Menu Index 9.5.5) P 9.5.5.1 T13 Terminal Mode

**Description:** Select the mode for the terminal.

|**Default Value:**0 [Inactive]|**Parameter Type:**Selection|**Parameter Number:**2015|
|---|---|---|
|**Unit:**-|**Data Type:**UINT|**Access Type:**Read/Write|

The following are the selections for the parameter

|**Selection number**|**Selection name**|
|---|---|
|0|Inactive|
|3|Digital input|
|4|Pulse input|

##### P 9.5.5.2 T13 Signal Inversion

**Description:** Select whether the signal of the terminal is inverted.

|**Default Value:**0 [Non-Inverted]|**Parameter Type:**Selection|**Parameter Number:**2291|
|---|---|---|
|**Unit:**-|**Data Type:**UINT|**Access Type:**Read/Write|

The following are the selections for the parameter

|**Selection number**|**Selection name**|
|---|---|
|0|Non-Inverted|
|1|Inverted|

##### P 9.5.5.3 T13 Fast Debounce Filtering Time

**Description:** Set the fast debounce filtering time for the terminal.

|**Default Value:**0|**Parameter Type:**Range (0 — 63.50)|**Parameter Number:**2285|
|---|---|---|
|**Unit:**μs|**Data Type:**REAL|**Access Type:**Read/Write|

##### P 9.5.5.4 T13 Standard Debounce Filtering Time

**Description:** Set the standard debounce filtering time for the terminal.

<span id="page-88"></span>

|**Default Value:**0|**Parameter Type:**Range (0 — 127.00)|**Parameter Number:**2024|
|---|---|---|
|**Unit:**ms|**Data Type:**REAL|**Access Type:**Read/Write|
|P 9.5.5.5 T13 Pulse Min. Frequency|||
|**Description:**Set the frequency representin|g 0% of the signal.||
|**Default Value:**0|**Parameter Type:**Range (0 — 100000)|**Parameter Number:**2027|
|**Unit:**Hz|**Data Type:**REAL|**Access Type:**Read/Write|
|P 9.5.5.6 T13 Pulse Max. Frequency|||
|**Description:**Set the frequency representin|g 100% of the signal.||
|**Default Value:**100000|**Parameter Type:**Range (0 — 100000)|**Parameter Number:**2028|
|**Unit:**Hz|**Data Type:**REAL|**Access Type:**Read/Write|

<span id="page-89"></span>
