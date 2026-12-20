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

|**Terminal**|**Signal**|**Technical information**|
|---|---|---|
|1|Return 1|Temperature sensor input 1, -50…200 °C, accuracy ±1 °C|
|2|Source 1||
|3|Sensor 1 -||
|4|Sensor 1 +||
|5|Return 2|Temperature sensor input 2, -50…200 °C, accuracy ±1 °C|
|6|Source 2||
|7|Sensor 2 -||
|8|Sensor 2 +||
|9|Return 3|Temperature sensor input 3, -50…200 °C, accuracy ±1 °C|
|10|Source 3||
|11|Sensor 3 -||
|12|Sensor 3 +||

<span id="page-90"></span>

**Table 61: Pin Assignment and Function for Temperature Measurement OC7T0 -** (continued)

|**Terminal**|**Signal**|**Technical information**|
|---|---|---|
|13|Return 4|Temperature sensor input 4, -50…200 °C, accuracy ±1 °C|
|14|Source 4||
|15|Sensor 4 -||
|16|Sensor 4 +||
|17|Return 5|Temperature sensor input 5, -50…200 °C, accuracy ±1 °C|
|18|Source 5||
|19|Sensor 5-||
|20|Sensor 5+||

## 8.3 Specifications

**Table 62: Cable Specifications for Temperature Measurement OC7T0**

|**Cable type**|**Cross section [mm2 (AWG)]**|**Minimum stripping length [mm (in)]**|
|---|---|---|
|Flexible/rigid wire without cable end|0.2–1.5 (26–16)|10 (0.4)|
|sleeves|||
|Flexible wire with cable end sleeves with<br>collar|0.2–0.75 (26–18)||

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

|**Default Value:**NA|**Parameter Type:**Range (-1000 — 1000)|**Parameter Number:**4040|
|---|---|---|
|**Unit:**°C|**Data Type:**REAL|**Access Type:**Read Only|

##### P 9.3.3 T8 Temperature Value

**Description:** Shows the measured temperature of the terminal.

<span id="page-92"></span>

|**Default Value:**NA|**Parameter Type:**Range (-1000 — 1000)|**Parameter Number:**4041|
|---|---|---|
|**Unit:**°C|**Data Type:**REAL|**Access Type:**Read Only|

##### P 9.3.4 T12 Temperature Value

**Description:** Shows the measured temperature of the terminal.

|**Default Value:**NA|**Parameter Type:**Range (-1000 — 1000)|**Parameter Number:**4042|
|---|---|---|
|**Unit:**°C|**Data Type:**REAL|**Access Type:**Read Only|

P 9.3.5 T16 Temperature Value

**Description:** Shows the measured temperature of the terminal.

|**Default Value:**NA|**Parameter Type:**Range (-1000 — 1000)|**Parameter Number:**4043|
|---|---|---|
|**Unit:**°C|**Data Type:**REAL|**Access Type:**Read Only|

##### P 9.3.6 T20 Temperature Value

**Description:** Shows the measured temperature of the terminal.

|**Default Value:**NA|**Parameter Type:**Range (-1000 — 1000)|**Parameter Number:**4044|
|---|---|---|
|**Unit:**°C|**Data Type:**REAL|**Access Type:**Read Only|

### 8.5.2 Input T4 (Menu Index 9.4.1)

##### P 9.4.1.1 T4 Terminal Mode

**Description:** Select the mode for the terminal.

|**Default Value:**0 [Inactive]|**Parameter Type:**Selection|**Parameter Number:**4045|
|---|---|---|
|**Unit:**-|**Data Type:**UINT|**Access Type:**Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Inactive||
|7|Temperature input|Configures the terminal as temperature<br>sensor input.|

##### P 9.4.1.2 T4 Connection Type

**Description:** Select the connection type for the sensor.

|**Default Value:**0 [No sensor]|**Parameter Type:**Selection|**Parameter Number:**4046|
|---|---|---|
|**Unit:**-|**Data Type:**UINT|**Access Type:**Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|No sensor|No sensor selected.|
|2|2-wire|2-wire connection to sensor.|

![](_img/p0092-22.png){width=701px}

<span id="page-93"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|3|3-wire|3-wire connection to sensor.|
|4|4-wire|4-wire connection to sensor.|

##### P 9.4.1.3 T4 Temperature Sensor Type

**Description:** Select which type of temperature sensor is connected to the terminal.

|**Default Value:**0 [No sensor]|**Parameter Type:**Selection|**Parameter Number:**4047|
|---|---|---|
|**Unit:**-|**Data Type:**UINT|**Access Type:**Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|No sensor|No sensor selected.|
|1|Pt100|Pt100 temperature sensor connected.|
|2|2xPt100|2 x Pt100 temperature sensors connected.|
|3|3xPt100|3 x Pt100 temperature sensors connected.|
|4|Pt1000|Pt1000 temperature sensor connected.|
|5|Ni1000Tk5000|Ni1000Tk5000 temperature sensor<br>connected.|
|6|Ni1000Tk6180|Ni1000Tk6180 temperature sensor<br>connected.|
|7|KTY84-1x0|KTY84-1x0 temperature sensor connected.|
|8|KTY84-151|KTY84-151 temperature sensor connected.|
|9|KTY84-152|KTY84-152 temperature sensor connected.|
|10|KTY81/82-1x0|KTY81/82-1x0 temperature sensor<br>connected.|
|11|KTY81/82-121|KTY81/82-121 temperature sensor<br>connected.|
|12|KTY81/82-122|KTY81/82-122 temperature sensor<br>connected.|
|13|KTY81/82-151|KTY81/82-151 temperature sensor<br>connected.|
|14|KTY81/82-152|KTY81/82-152 temperature sensor<br>connected.|
|15|KTY81/82-2x0|KTY81/82-2x0 temperature sensor<br>connected.|
|16|KTY81/82-221|KTY81/82-221 temperature sensor<br>connected.|
|17|KTY81/82-222|KTY81/82-222 temperature sensor<br>connected.|

<span id="page-94"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|18|KTY81/82-251|KTY81/82-251 temperature sensor<br>connected.|
|19|KTY81/82-252|KTY81/82-252 temperature sensor<br>connected.|

##### P 9.4.1.4 T4 Offset

**Description:** Set the offset of the temperature measured.

|**Default Value:**0|**Parameter Type:**Range (-50 — 50)|**Parameter Number:**4048|
|---|---|---|
|**Unit:**°C|**Data Type:**REAL|**Access Type:**Read/Write|

### 8.5.3 Input T8 (Menu Index 9.4.2)

P 9.4.2.1 T8 Terminal Mode

**Description:** Select the mode for the terminal.

|**Default Value:**0 [Inactive]|**Parameter Type:**Selection|**Parameter Number:**4049|
|---|---|---|
|**Unit:**-|**Data Type:**UINT|**Access Type:**Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Inactive||
|7|Temperature input|Configures the terminal as temperature|
|||sensor input.|

##### P 9.4.2.2 T8 Connection Type

**Description:** Select the connection type for the sensor.

|**Default Value:**0 [No sensor]|**Parameter Type:**Selection|**Parameter Number:**4050|
|---|---|---|
|**Unit:**-|**Data Type:**UINT|**Access Type:**Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|No sensor|No sensor selected.|
|2|2-wire|2-wire connection to sensor.|
|3|3-wire|3-wire connection to sensor.|
|4|4-wire|4-wire connection to sensor.|

##### P 9.4.2.3 T8 Temperature Sensor Type

**Description:** Select which type of temperature sensor is connected to the terminal.

**Default Value:** 0 [No sensor] **Parameter Type:** Selection **Parameter Number:** 4051 **Unit:** - **Data Type:** UINT **Access Type:** Read/Write

<span id="page-95"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|No sensor|No sensor selected.|
|1|Pt100|Pt100 temperature sensor connected.|
|2|2xPt100|2 x Pt100 temperature sensors connected.|
|3|3xPt100|3 x Pt100 temperature sensors connected.|
|4|Pt1000|Pt1000 temperature sensor connected.|
|5|Ni1000Tk5000|Ni1000Tk5000 temperature sensor<br>connected.|
|6|Ni1000Tk6180|Ni1000Tk6180 temperature sensor<br>connected.|
|7|KTY84-1x0|KTY84-1x0 temperature sensor connected.|
|8|KTY84-151|KTY84-151 temperature sensor connected.|
|9|KTY84-152|KTY84-152 temperature sensor connected.|
|10|KTY81/82-1x0|KTY81/82-1x0 temperature sensor<br>connected.|
|11|KTY81/82-121|KTY81/82-121 temperature sensor<br>connected.|
|12|KTY81/82-122|KTY81/82-122 temperature sensor<br>connected.|
|13|KTY81/82-151|KTY81/82-151 temperature sensor<br>connected.|
|14|KTY81/82-152|KTY81/82-152 temperature sensor<br>connected.|
|15|KTY81/82-2x0|KTY81/82-2x0 temperature sensor<br>connected.|
|16|KTY81/82-221|KTY81/82-221 temperature sensor<br>connected.|
|17|KTY81/82-222|KTY81/82-222 temperature sensor<br>connected.|
|18|KTY81/82-251|KTY81/82-251 temperature sensor<br>connected.|
|19<br>9.4.2.4 T8 Offset|KTY81/82-252|KTY81/82-252 temperature sensor<br>connected.|
|**escription:**Set the offset of the<br>**Default Value:**0|temperature measured.<br>**Parameter Type:**Range (-50 — 50)|**Parameter Number:**4052|
|**Unit:**°C|**Data Type:**REAL|**Access Type:**Read/Write|

##### P 9.4.2.4 T8 Offset

**Description:** Set the offset of the temperature measured.

<span id="page-96"></span>

### 8.5.4 Input T12 (Menu Index 9.4.3)

##### P 9.4.3.1 T12 Terminal Mode

**Description:** Select the mode for the terminal.

|**Default Value:**0 [Inactive]|**Parameter Type:**Selection|**Parameter Number:**4053|
|---|---|---|
|**Unit:**-|**Data Type:**UINT|**Access Type:**Read/Write|
|he following are the selections for th<br>**Selection Number**|e parameter.<br>**Selection Name**|**Selection Description**|
|0|Inactive||
|7|Temperature input|Configures the terminal as temperature<br>sensor input.|

The following are the selections for the parameter.

##### P 9.4.3.2 T12 Connection Type

**Description:** Select the connection type for the sensor.

|**Default Value:**0 [No sensor]|**Parameter Type:**Selection|**Parameter Number:**4054|
|---|---|---|
|**Unit:**-|**Data Type:**UINT|**Access Type:**Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|No sensor|No sensor selected.|
|2|2-wire|2-wire connection to sensor.|
|3|3-wire|3-wire connection to sensor.|
|4|4-wire|4-wire connection to sensor.|

##### P 9.4.3.3 T12 Temperature Sensor Type

**Description:** Select which type of temperature sensor is connected to the terminal.

|**Default Value:**0 [No sensor]|**Parameter Type:**Selection|**Parameter Number:**4055|
|---|---|---|
|**Unit:**-|**Data Type:**UINT|**Access Type:**Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|No sensor|No sensor selected.|
|1|Pt100|Pt100 temperature sensor connected.|
|2|2xPt100|2 x Pt100 temperature sensors connected.|
|3|3xPt100|3 x Pt100 temperature sensors connected.|
|4|Pt1000|Pt1000 temperature sensor connected.|
|5|Ni1000Tk5000|Ni1000Tk5000 temperature sensor<br>connected.|

<span id="page-97"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|6|Ni1000Tk6180|Ni1000Tk6180 temperature sensor<br>connected.|
|7|KTY84-1x0|KTY84-1x0 temperature sensor connected.|
|8|KTY84-151|KTY84-151 temperature sensor connected.|
|9|KTY84-152|KTY84-152 temperature sensor connected.|
|10|KTY81/82-1x0|KTY81/82-1x0 temperature sensor<br>connected.|
|11|KTY81/82-121|KTY81/82-121 temperature sensor<br>connected.|
|12|KTY81/82-122|KTY81/82-122 temperature sensor<br>connected.|
|13|KTY81/82-151|KTY81/82-151 temperature sensor<br>connected.|
|14|KTY81/82-152|KTY81/82-152 temperature sensor<br>connected.|
|15|KTY81/82-2x0|KTY81/82-2x0 temperature sensor<br>connected.|
|16|KTY81/82-221|KTY81/82-221 temperature sensor<br>connected.|
|17|KTY81/82-222|KTY81/82-222 temperature sensor<br>connected.|
|18|KTY81/82-251|KTY81/82-251 temperature sensor<br>connected.|
|19|KTY81/82-252|KTY81/82-252 temperature sensor<br>connected.|

##### P 9.4.3.4 T12 Offset

**Description:** Set the offset of the temperature measured.

|**Default Value:**0|**Parameter Type:**Range (-50 — 50)|**Parameter Number:**4056|
|---|---|---|
|**Unit:**°C|**Data Type:**REAL|**Access Type:**Read/Write|

### 8.5.5 Input T16 (Menu Index 9.4.4)

##### P 9.4.4.1 T16 Terminal Mode

**Description:** Select the mode for the terminal.

|**Default Value:**0 [Inactive]|**Parameter Type:**Selection|**Parameter Number:**2298|
|---|---|---|
|**Unit:**-|**Data Type:**UINT|**Access Type:**Read/Write|

<span id="page-98"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Inactive||
|7|Temperature input|Configures the terminal as temperature|
|||sensor input.|

##### P 9.4.4.2 T16 Connection Type

**Description:** Select the connection type for the sensor.

|**Default Value:**0 [No sensor]|**Parameter Type:**Selection|**Parameter Number:**4058|
|---|---|---|
|**Unit:**-|**Data Type:**UINT|**Access Type:**Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|No sensor|No sensor selected.|
|2|2-wire|2-wire connection to sensor.|
|3|3-wire|3-wire connection to sensor.|
|4|4-wire|4-wire connection to sensor.|

##### P 9.4.4.3 T16 Temperature Sensor Type

**Description:** Select which type of temperature sensor is connected to the terminal.

|**Default Value:**0 [No sensor]|**Parameter Type:**Selection|**Parameter Number:**4059|
|---|---|---|
|**Unit:**-|**Data Type:**UINT|**Access Type:**Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|No sensor|No sensor selected.|
|1|Pt100|Pt100 temperature sensor connected.|
|2|2xPt100|2 x Pt100 temperature sensors connected.|
|3|3xPt100|3 x Pt100 temperature sensors connected.|
|4|Pt1000|Pt1000 temperature sensor connected.|
|5|Ni1000Tk5000|Ni1000Tk5000 temperature sensor<br>connected.|
|6|Ni1000Tk6180|Ni1000Tk6180 temperature sensor<br>connected.|
|7|KTY84-1x0|KTY84-1x0 temperature sensor connected.|
|8|KTY84-151|KTY84-151 temperature sensor connected.|
|9|KTY84-152|KTY84-152 temperature sensor connected.|
|10|KTY81/82-1x0|KTY81/82-1x0 temperature sensor<br>connected.|
|11|KTY81/82-121|KTY81/82-121 temperature sensor<br>connected.|

![](_img/p0098-12.png){width=701px}

<span id="page-99"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|12|KTY81/82-122|KTY81/82-122 temperature sensor<br>connected.|
|13|KTY81/82-151|KTY81/82-151 temperature sensor<br>connected.|
|14|KTY81/82-152|KTY81/82-152 temperature sensor<br>connected.|
|15|KTY81/82-2x0|KTY81/82-2x0 temperature sensor<br>connected.|
|16|KTY81/82-221|KTY81/82-221 temperature sensor<br>connected.|
|17|KTY81/82-222|KTY81/82-222 temperature sensor<br>connected.|
|18|KTY81/82-251|KTY81/82-251 temperature sensor<br>connected.|
|19|KTY81/82-252|KTY81/82-252 temperature sensor<br>connected.|

##### P 9.4.4.4 T16 Offset

**Description:** Set the offset of the temperature measured.

|**Default Value:**0|**Parameter Type:**Range (-50 — 50)|**Parameter Number:**4060|
|---|---|---|
|**Unit:**°C|**Data Type:**REAL|**Access Type:**Read/Write|

### 8.5.6 Input T20 (Menu Index 9.4.5)

##### P 9.4.5.1 T20 Terminal Mode

**Description:** Select the mode for the terminal.

|**Default Value:**0 [Inactive]|**Parameter Type:**Selection|**Parameter Number:**4017|
|---|---|---|
|**Unit:**-|**Data Type:**UINT|**Access Type:**Read/Write|
|he following are the selections for the<br>**Selection Number**|parameter.<br>**Selection Name**|**Selection Description**|
|0|Inactive||
|7<br>9.4.5.2 T20 Connection Type<br>**escription:**Select the connection type|Temperature input<br>for the sensor.|Configures the terminal as temperature<br>sensor input.|
|**Default Value:**0 [No sensor]|**Parameter Type:**Selection|**Parameter Number:**4062|
|**Unit:**-|**Data Type:**UINT|**Access Type:**Read/Write|

The following are the selections for the parameter.

##### P 9.4.5.2 T20 Connection Type

**Description:** Select the connection type for the sensor.

<span id="page-100"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|No sensor|No sensor selected.|
|2|2-wire|2-wire connection to sensor.|
|3|3-wire|3-wire connection to sensor.|
|4|4-wire|4-wire connection to sensor.|

##### P 9.4.5.3 T20 Temperature Sensor Type

**Description:** Select which type of temperature sensor is connected to the terminal.

|**Default Value:**0 [No sensor]|**Parameter Type:**Selection|**Parameter Number:**4063|
|---|---|---|
|**Unit:**-|**Data Type:**UINT|**Access Type:**Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|No sensor|No sensor selected.|
|1|Pt100|Pt100 temperature sensor connected.|
|2|2xPt100|2 x Pt100 temperature sensors connected.|
|3|3xPt100|3 x Pt100 temperature sensors connected.|
|4|Pt1000|Pt1000 temperature sensor connected.|
|5|Ni1000Tk5000|Ni1000Tk5000 temperature sensor<br>connected.|
|6|Ni1000Tk6180|Ni1000Tk6180 temperature sensor<br>connected.|
|7|KTY84-1x0|KTY84-1x0 temperature sensor connected.|
|8|KTY84-151|KTY84-151 temperature sensor connected.|
|9|KTY84-152|KTY84-152 temperature sensor connected.|
|10|KTY81/82-1x0|KTY81/82-1x0 temperature sensor<br>connected.|
|11|KTY81/82-121|KTY81/82-121 temperature sensor<br>connected.|
|12|KTY81/82-122|KTY81/82-122 temperature sensor<br>connected.|
|13|KTY81/82-151|KTY81/82-151 temperature sensor<br>connected.|
|14|KTY81/82-152|KTY81/82-152 temperature sensor<br>connected.|
|15|KTY81/82-2x0|KTY81/82-2x0 temperature sensor<br>connected.|
|16|KTY81/82-221|KTY81/82-221 temperature sensor<br>connected.|
|17|KTY81/82-222|KTY81/82-222 temperature sensor<br>connected.|

![](_img/p0100-07.png){width=701px}

<span id="page-101"></span>

Functional Extension Options > Operating Guide > Temperature Measurement OC7T0 Installation and Configuration

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|18|KTY81/82-251|KTY81/82-251 temperature sensor<br>connected.|
|19<br>9.4.5.4 T20 Offset|KTY81/82-252|KTY81/82-252 temperature sensor<br>connected.|
|**escription:**Set the offset of the t<br>**Default Value:**0|emperature measured.<br>**Parameter Type:**Range (-50 — 50)|**Parameter Number:**4064|
|**Unit:**°C|**Data Type:**REAL|**Access Type:**Read/Write|

##### P 9.4.5.4 T20 Offset

**Description:** Set the offset of the temperature measured.

<span id="page-102"></span>
