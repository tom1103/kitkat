# 9 Temperature & Analog I/O OC7T2 Installation and Configuration

## 9.1 Overview

The Temperature & Analog I/O OC7T2 option adds 3 analog inputs, 3 analog outputs, and support for 3 temperature measurements. For detailed specifications, see <u>9.3.1 Temperature & Analog I/O OC7T2 Specifications.</u>

## 9.2 Pin Assignment

![](_img/p0102-05.png){width=682px}

**Figure 53: Temperature & Analog I/O Option Terminals (X16)**

**Table 63: Pin Assignment and Function for Temperature & Analog I/O OC7T2**

|**Numbering**|**Functions**|**Numbering**|**Functions**<sup>(1)</sup>|
|---|---|---|---|
|1|+ 10 V|2|Analog input 1 (T2)|
|3|GND|4|Analog input 2 (T4)|
|5|GND|6|Analog input 3 (T6)|
|7|GND|8|Temperature input 1 (T8)|
|9|GND|10|Temperature input 2 (T10)|
|11|GND|12|Temperature input 3 (T12)|
|13|GND|14|Analog output 1 (T14)|
|15|GND|16|Analog output 2 (T16)|
|17|GND|18|Analog output 3 (T18)|

_1) The designations in parentheses indicate terminal addressing in software._

## 9.3 Specifications

### 9.3.1 Temperature & Analog I/O OC7T2 Specifications

**Table 64: Technical Specifications for Temperature & Analog I/O OC7T2**

|**Functions**|**Data**|
|---|---|
|Cable type|Cu, 75 °C (167 °F)|
|Flexible/rigid wire without cable end sleeves|0.2–1.5 mm<sup>2</sup>(24–16 AWG)|
|Flexible wire without cable end sleeves|0.2–1.5 mm<sup>2</sup>(24–16 AWG)|
|Maximum altitude|4400 m (14400 ft)|

<span id="page-103"></span>

Functional Extension Options > Operating Guide > Temperature & Analog I/O OC7T2 Installation and Configuration

**Table 64: Technical Specifications for Temperature & Analog I/O OC7T2 -** (continued)

|**Functions**|**Data**|
|---|---|
|Protection rating|IP00/UL Open Type|
|Ambient temperature|-30 °C…60 °C (-22 °F…140 °F)|
|Weight|0.113 kg (0.25 lb)|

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

|**Function**|**Data**|
|---|---|
|Output modes|Current or Voltage<sup>(1)</sup>|
|Current mode|Current 0/4-20 mA (scalable)<br>Minimum load resistor to GND: 500 Ω|
|Voltage mode|Voltage 0–10 V (scalable)|
|Resolution|0.1% of full scale|
|Accuracy|1% of full scale|
|Bandwidth|440 Hz|
|Reaction time|1 ms|

_1) The selection is made in the software. For more information, refer to the application guide._

<span id="page-104"></span>

#### 9.3.2.3 Temperature Input

Control inputs and outputs are PELV galvanically isolated from supply voltage and other high-voltage terminals, unless otherwise specified.

|**Function**|**Data**|
|---|---|
|Sensor type|3K or 10K or PT1000<sup>(1)</sup>|
|Connection type|2-wire|
|Temperature measurement range|0–100 °C (32–212 °F)|
|Resolution|0.1 °C (0.18 °F)|
|Accuracy|±0.5 °C (0.9 °F)|
|Reaction time|500 ms|
|Customer calibration offset feature|Yes|

_1) The selection is made in the software. For more information, refer to the application guide._

##### Cable selection for accurate temperature measurement

The Temperature & Analog I/O option measures the resistance between the input terminal and ground using a 2-wire measurement method. In a 2-wire measurement, cable resistance adds to the sensor resistance measured by the option. The cable resistance adds an error in the measured temperature and directly affects accuracy. Select the cable size based on the required accuracy, installation environment, and cost.

<u>Table 67 shows the temperature measurement error for Class 2 copper conductors at 20 °C (68 °F) with a loop length of 50 m (164 ft) and</u> a total conductor length of 100 m (328 ft), and compares cables with different cross-sectional areas to demonstrate how cable thickness affects accuracy. Shorter cables have a lower resistance, which reduces the error in the measured temperature. Using thicker cables also results in lower cable resistance and reduces the temperature measurement error.

**Table 67: Cable Diameter and Measurement Accuracy**

|**Sensor type**|**Measurement**|**Cable diamete**|**r**||||
|---|---|---|---|---|---|---|
||**range [°C (°F)]**|**0.25 mm**<sup>**2**</sup>|**0.50 mm**<sup>**2**</sup>|**0.75 mm**<sup>**2**</sup>|**1.00 mm**<sup>**2**</sup>|**1.50 mm**<sup>**2**</sup>|
|||**(24 AWG)**|**(22 AWG)**|**(20 AWG)**|**(18 AWG)**|**(16 AWG)**|
|3K thermistor|0–100 (32–212)|0.0–1.1 °C|0.0–0.5 °C|0.0–0.4 °C|0.0–0.3 °C|0.0–0.2 °C|
|10K thermistor|0–100 (32–212)|0.0–0.3 °C|0.0–0.2 °C|0.0–0.1 °C|0.0–0.1 °C|0.0–0.1 °C|
|PT1000|0–100 (32–212)|≤2.0 °C|≤0.9 °C|≤0.6 °C|≤0.5 °C|≤0.3 °C|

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

|**Default Value:**|NA|**Parameter Type:**|Range (-20 — 20)|
|---|---|---|---|
|**Parameter Number:**|1620|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read Only|

P 9.3.2 T4 Analog Input Value Shows the actual value of the terminal.

|**Default Value:**|NA|**Parameter Type:**|Range (-20 — 20)|
|---|---|---|---|
|**Parameter Number:**|8055|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read Only|

##### P 9.3.3 T6 Analog Input Value

Shows the actual value of the terminal.

|**Default Value:**<br>NA|**Parameter Type:**|Range (-20 — 20)|
|---|---|---|
|**Parameter Number:**<br>8056|**Unit:**|–|

![](_img/p0105-12.png){width=720px}

<span id="page-106"></span>

|**Data Type:**<br>REAL<br>9.3.4 T14 Analog Output Value<br>erminal 14 physical measurement.|**Access Type:**|Read Only|
|---|---|---|
|**Default Value:**<br>NA|**Parameter Type:**|Range (0 — 20)|
|**Parameter Number:**<br>8067|**Unit:**|–|
|**Data Type:**<br>REAL|**Access Type:**|Read Only|

##### P 9.3.4 T14 Analog Output Value

Terminal 14 physical measurement.

##### P 9.3.5 T16 Analog Output Value

###### Terminal 16 physical measurement.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — 20)|
|---|---|---|---|
|**Parameter Number:**|8068|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read Only|

##### P 9.3.6 T18 Analog Output Value

Terminal 18 physical measurement.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — 20)|
|---|---|---|---|
|**Parameter Number:**|8073|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read Only|

##### P 9.3.7 T8 Temperature Value

Shows the measured temperature of the terminal.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — 100)|
|---|---|---|---|
|**Parameter Number:**|4041|**Unit:**|°C|
|**Data Type:**|REAL|**Access Type:**|Read Only|

##### P 9.3.8 T10 Temperature Value

Shows the measured temperature of the terminal.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — 100)|
|---|---|---|---|
|**Parameter Number:**|8076|**Unit:**|°C|
|**Data Type:**|REAL|**Access Type:**|Read Only|

##### P 9.3.9 T12 Temperature Value

Shows the measured temperature of the terminal.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — 100)|
|---|---|---|---|
|**Parameter Number:**|4042|**Unit:**|°C|
|**Data Type:**|REAL|**Access Type:**|Read Only|

<span id="page-107"></span>

### 9.5.2 Analog Inputs/Outputs (Menu Index 9.4)

#### 9.5.2.1 Input T2 (Menu Index 9.4.1)

##### P 9.4.1.1 T2 Terminal Mode

Select the mode for the terminal.

|**Default Value:**|6 (Analog Input)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|4915|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Inactive|The terminal is not used.|
|6|Analog Input|Configures the terminal as analog input.|

##### P 9.4.1.2 T2 Terminal Type

Select the type of the terminal. If voltage is selected, the unit is V. If current is selected, the unit is mA.

|**Default Value:**|1 (Voltage)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|4916|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|1|Voltage|Terminal set to voltage mode.|
|2|Current|Terminal set to current mode.|

##### P 9.4.1.3 T2 Minimum Value

Set the voltage or current representing 0% of the signal.

|**Default Value:**|–|**Parameter Type:**|Range (-20 — 20)|
|---|---|---|---|
|**Parameter Number:**|4917|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

##### P 9.4.1.4 T2 Maximum Value

Set the voltage or current representing 100% of the signal.

|**Default Value:**|10|**Parameter Type:**|Range (-20 — 20)|
|---|---|---|---|
|**Parameter Number:**|4918|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

##### P 9.4.1.5 T2 Filter Time

Set the filter time for the terminal.

|**Default Value:**<br>–|**Parameter Type:**|Range (0.00 — 60000.00)|
|---|---|---|

<span id="page-108"></span>

|**Parameter Number:**|4919|**Unit:**|ms|
|---|---|---|---|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

##### P 9.4.1.6 T2 Live Zero Threshold Value

Set the live zero threshold value for the terminal. The response to a live zero event is defined with parameter Live Zero Response, number 4555.

|**Default Value:**|-10|**Parameter Type:**|Range (-20 — 20)|
|---|---|---|---|
|**Parameter Number:**|4920|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

##### P 9.4.1.7 T2 Live Zero Timeout Value

Set the live zero timeout value for the terminal. The response to a live zero event is defined with parameter Live Zero Response, number 4555.

|**Default Value:**|–|**Parameter Type:**|Range (0 — 60)|
|---|---|---|---|
|**Parameter Number:**|4921|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

#### 9.5.2.2 Input T4 (Menu Index 9.4.2)

##### P 9.4.2.1 T4 Terminal Mode

Select the mode for the terminal.

|**Default Value:**|6 (Analog Input)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|4045|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Inactive|The terminal is not used.|
|6|Analog Input|Configures the terminal as analog input.|

##### P 9.4.2.2 T4 Terminal Type

Select the Analog Input type.

|**Default Value:**|1 (Voltage)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|8061|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|1|Voltage|Terminal set to voltage mode.|
|2|Current|Terminal set to current mode.|

<span id="page-109"></span>

##### P 9.4.2.3 T4 Minimum Value

Set the voltage or current representing 0% of the signal.

|**Default Value:**|–|**Parameter Type:**|Range (-20 — 20)|
|---|---|---|---|
|**Parameter Number:**|8054|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

##### P 9.4.2.4 T4 Maximum Value

Set the voltage or current representing 100% of the signal.

|**Default Value:**|10|**Parameter Type:**|Range (-20 — 20)|
|---|---|---|---|
|**Parameter Number:**|8052|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

##### P 9.4.2.5 T4 Filter Time

Set the filter time for the terminal.

|**Default Value:**|–|**Parameter Type:**|Range (0.00 — 60000.00)|
|---|---|---|---|
|**Parameter Number:**|8050|**Unit:**|ms|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

##### P 9.4.2.6 T4 Live Zero Threshold Value

Set the live zero threshold value for the terminal. The response to a live zero event is defined with parameter Live Zero Response, number 4555.

|**Default Value:**|-10|**Parameter Type:**|Range (-20 — 20)|
|---|---|---|---|
|**Parameter Number:**|8057|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

##### P 9.4.2.7 T4 Live Zero Timeout Value

Set the timeout value for the terminal.

|**Default Value:**|–|**Parameter Type:**|Range (0 — 60)|
|---|---|---|---|
|**Parameter Number:**|8059|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

#### 9.5.2.3 Input T6 (Menu Index 9.4.3)

##### P 9.4.3.1 T6 Terminal Mode

Select the mode for the terminal.

|**Default Value:**|6 (Analog Input)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|8079|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

<span id="page-110"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Inactive|The terminal is not used.|
|6|Analog Input|Configures the terminal as analog input.|

##### P 9.4.3.2 T6 Terminal Type

Select the Analog Input type.

|**Default Value:**|1 (Voltage)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|8062|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|1|Voltage|Terminal set to voltage mode.|
|2|Current|Terminal set to current mode.|

##### P 9.4.3.3 T6 Minimum Value

Set the voltage or current representing 0% of the signal.

|**Default Value:**|–|**Parameter Type:**|Range (-20 — 20)|
|---|---|---|---|
|**Parameter Number:**|5085|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

##### P 9.4.3.4 T6 Maximum Value

Set the voltage or current representing 100% of the signal.

|**Default Value:**|10|**Parameter Type:**|Range (-20 — 20)|
|---|---|---|---|
|**Parameter Number:**|8053|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

##### P 9.4.3.5 T6 Filter Time

Set the filter time for the terminal.

|**Default Value:**|–|**Parameter Type:**|Range (0.00 — 60000.00)|
|---|---|---|---|
|**Parameter Number:**|8051|**Unit:**|ms|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

##### P 9.4.3.6 T6 Live Zero Threshold Value

Set the threshold value for terminal 06.

|**Default Value:**|-10|**Parameter Type:**|Range (-20 — 20)|
|---|---|---|---|
|**Parameter Number:**|8058|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

##### P 9.4.3.7 T6 Live Zero Timeout Value

<span id="page-111"></span>

Set the timeout value for the terminal.

|**Default Value:**|–|**Parameter Type:**|Range (0 — 60)|
|---|---|---|---|
|**Parameter Number:**|8060|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

#### 9.5.2.4 Output T14 (Menu Index 9.4.4)

##### P 9.4.4.1 T14 Terminal Mode

Select the mode for the terminal.

|**Default Value:**|5 (Analog Output)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2016|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Inactive|The terminal is not used.|
|5|Analog Output|Configures the terminal as an analog output.|

##### P 9.4.4.2 T14 Terminal Type

Select the Analog Output type.

|**Default Value:**|0 (Off)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|8069|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Off||
|1|Voltage|Terminal set to voltage mode.|
|2|Current|Terminal set to current mode.|

##### P 9.4.4.3 T14 Minimum Value

Set the minimum value of the physical terminal.

|**Default Value:**|–|**Parameter Type:**|Range (0 — 20)|
|---|---|---|---|
|**Parameter Number:**|8065|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

##### P 9.4.4.4 T14 Maximum Value

Set the maximum value of the physical terminal.

|**Default Value:**<br>10|**Parameter Type:**|Range (0 — 20)|
|---|---|---|
|**Parameter Number:**<br>8063|**Unit:**|–|

![](_img/p0111-20.png){width=720px}

<span id="page-112"></span>

|**Data Type:**<br>REAL<br>**Access Type:**|Read/Write|
|---|---|

#### 9.5.2.5 Output T16 (Menu Index 9.4.5)

##### P 9.4.5.1 T16 Terminal Mode

Select the mode for the terminal.

|**Default Value:**|5 (Analog Output)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2298|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Inactive|The terminal is not used.|
|5|Analog Output|Configures the terminal as an analog output.|

##### P 9.4.5.2 T16 Terminal Type

Select the Analog Output type.

|**Default Value:**|0 (Off)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|8070|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Off||
|1|Voltage|Terminal set to voltage mode.|
|2|Current|Terminal set to current mode.|

##### P 9.4.5.3 T16 Minimum Value

Set the minimum value of the physical terminal.

|**Default Value:**|–|**Parameter Type:**|Range (0 — 20)|
|---|---|---|---|
|**Parameter Number:**|8066|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

##### P 9.4.5.4 T16 Maximum Value

Set the maximum value of the physical terminal.

|**Default Value:**|10|**Parameter Type:**|Range (0 — 20)|
|---|---|---|---|
|**Parameter Number:**|8064|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

#### 9.5.2.6 Output T18 (Menu Index 9.4.6)

##### P 9.4.6.1 T18 Terminal Mode

<span id="page-113"></span>

Select the mode for the terminal.

|**Default Value:**|5 (Analog Output)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2018|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Inactive|The terminal is not used.|
|5|Analog Output|Configures the terminal as an analog output.|

##### P 9.4.6.2 T18 Terminal Type

Select the Analog Output type.

|**Default Value:**|0 (Off)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|8074|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Off||
|1|Voltage|Terminal set to voltage mode.|
|2|Current|Terminal set to current mode.|

##### P 9.4.6.3 T18 Minimum Value

Set the minimum value of the physical terminal.

|**Default Value:**|–|**Parameter Type:**|Range (0 — 20)|
|---|---|---|---|
|**Parameter Number:**|8072|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

##### P 9.4.6.4 T18 Maximum Value

Set the maximum value of the physical terminal.

|**Default Value:**|10|**Parameter Type:**|Range (0 — 20)|
|---|---|---|---|
|**Parameter Number:**|8071|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### 9.5.3 Temperature inputs (Menu Index 9.6)

#### 9.5.3.1 Input T8 (Menu Index 9.6.1)

##### P 9.6.1.1 T8 Terminal Mode

Select the mode for the terminal.

|**Default Value:**<br>7 (Temperature input)|**Parameter Type:**|Selection|
|---|---|---|

<span id="page-114"></span>

|**Parameter Number:**|4049|**Unit:**|–|
|---|---|---|---|
|**Data Type:**<br>he following are the s|UINT<br>elections for the parameter.|**Access Type:**|Read/Write|
|**Selection Number**|**Selection Name**|**Selection Description**||
|0|Inactive|The terminal is not used.||
|7|Temperature input|Configures the terminal as te|mperature sensor input.|

The following are the selections for the parameter.

##### P 9.6.1.2 T8 Temperature Sensor Type

Select which type of temperature sensor is connected to the terminal.

|**Default Value:**|0 (No sensor)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|4051|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|No sensor|No sensor selected.|
|4|Pt1000|Pt1000 temperature sensor (1kΩ at 0°C ambient).|
|20|Ntc3k|Ntc3k temperature sensor (3kΩ at 25°C ambient).|
|21|Ntc10k|Ntc10k temperature sensor (10kΩ at 25°C ambient).|

##### P 9.6.1.3 T8 Offset

Set the offset of the temperature measured.

|**Default Value:**|–|**Parameter Type:**|Range (-100 — 100)|
|---|---|---|---|
|**Parameter Number:**|4052|**Unit:**|°C|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

#### 9.5.3.2 Input T10 (Menu Index 9.6.2)

##### P 9.6.2.1 T10 Terminal Mode

Select the mode for the terminal.

|**Default Value:**|7 (Temperature input)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|8078|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Inactive|The terminal is not used.|
|7|Temperature input|Configures the terminal as temperature sensor input.|

##### P 9.6.2.2 T10 Temperature Sensor Type

<span id="page-115"></span>

Select which type of temperature sensor is connected to the terminal.

|**Default Value:**|0 (No sensor)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|8077|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|No sensor|No sensor selected.|
|4|Pt1000|Pt1000 temperature sensor (1kΩ at 0°C ambient).|
|20|Ntc3k|Ntc3k temperature sensor (3kΩ at 25°C ambient).|
|21|Ntc10k|Ntc10k temperature sensor (10kΩ at 25°C ambient).|

##### P 9.6.2.3 T10 Offset

Set the offset of the temperature measured.

|**Default Value:**|–|**Parameter Type:**|Range (-100 — 100)|
|---|---|---|---|
|**Parameter Number:**|8075|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

#### 9.5.3.3 Input T12 (Menu Index 9.6.3)

##### P 9.6.3.1 T12 Terminal Mode

Select the mode for the terminal.

|**Default Value:**|7 (Temperature input)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|4053|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Inactive|The terminal is not used.|
|7|Temperature input|Configures the terminal as temperature sensor input.|

##### P 9.6.3.2 T12 Temperature Sensor Type

Select which type of temperature sensor is connected to the terminal.

|**Default Value:**|0 (No sensor)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|4055|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

<span id="page-116"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|No sensor|No sensor selected.|
|4|Pt1000|Pt1000 temperature sensor (1kΩ at 0°C ambient).|
|20|Ntc3k|Ntc3k temperature sensor (3kΩ at 25°C ambient).|
|21|Ntc10k|Ntc10k temperature sensor (10kΩ at 25°C ambient).|

##### P 9.6.3.3 T12 Offset

Set the offset of the temperature measured.

|**Default Value:**<br>–|**Parameter Type:**|Range (-100 — 100)|
|---|---|---|
|**Parameter Number:**<br>4056|**Unit:**|°C|
|**Data Type:**<br>REAL|**Access Type:**|Read/Write|

<span id="page-117"></span>
