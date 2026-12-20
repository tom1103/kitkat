# 5.8 Parameter Descriptions

## 5.8.1 Automatic Readout of Absolute Encoder Data

If the connected encoder supports the readout of encoder data, the data is automatically read out when connecting an EnDat, HIPERFACE®, HIPERFACE DSL®, or BiSS absolute encoder. Automatic readout is only supported for rotary absolute encoders and cannot be used with linear encoders. The encoder type, rotary or linear, is detected and the parameter 9.4.5 Encoder Type for Device 1 is set accordingly.

The basic encoder type is selected in parameter 9.4.3 Interface Configuration for Device 1, and the appropriate supply voltage is set in parameter 9.4.1 Encoder Supply Voltage. The encoder data is then read out, and the corresponding parameters are updated with the value read from the connected encoder. Other relevant parameters must be set manually.

As some absolute encoders might not support automatic readout of data, settings must be verified after connecting the encoder. If the automatic readout is not possible, the configuration parameters are not updated, and must be set manually.

See <u>Table 46 for the available data for automatic readout and corresponding parameters for each encoder type.</u>

**Table 46: Automatic Readout Parameters**

|**Parameter**9.4.3 Interface Configuration for|**Automatic setting**|**Manual setting**|
|---|---|---|
|Device 1|||
|EnDat Z,D|9.6.1 Singleturn Resolution|9.4.1 Encoder Supply Voltage|
||9.6.2 Multiturn Resolution|9.6.3 EnDat Clock Rate|
|EnDat with 2 track incremental or SinCos|9.6.1 Singleturn Resolution|9.4.1 Encoder Supply Voltage|
|Z,D,A,B|9.6.2 Multiturn Resolution|9.6.3 EnDat Clock Rate|
||9.5.1 Resolution for Device 1||

<span id="page-56"></span>

**Table 46: Automatic Readout Parameters -** (continued)

|**Parameter**9.4.3 Interface Configuration for|**Automatic setting**|**Manual setting**|
|---|---|---|
|Device 1|||
|HIPERFACE A,B,D|9.6.1 Singleturn Resolution|9.4.1 Encoder Supply Voltage|
||9.6.2 Multiturn Resolution||
||9.5.1 Resolution for Device 1||
||9.6.6 HIPERFACE Baud Rate<br>9.6.7 HIPERFACE Parity||
|HIPERFACE DSL D|9.6.1 Singleturn Resolution|–|
||9.6.2 Multiturn Resolution||
|BiSS Z,D|9.6.1 Singleturn Resolution|9.4.1 Encoder Supply Voltage|
||9.6.2 Multiturn Resolution|9.6.5 BiSS/SSI Clock Rate|
|BiSS with 2 track incremental or SinCos|9.6.1 Singleturn Resolution|9.4.1 Encoder Supply Voltage|
|Z,D,A,B|9.6.2 Multiturn Resolution|9.5.1 Resolution for Device 1|
|||9.6.5 BiSS/SSI Clock Rate|

## 5.8.2 Encoder/Resolver Status (Menu Index 9.1)

#### P 9.1.1 Channel 1 Singleturn Angle

Shows the raw singleturn angle of the encoder connected to channel 1. The value is scaled from 0 to 2³²-1.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — 4294967295)|
|---|---|---|---|
|**Parameter Number:**|4065|**Unit:**|–|
|**Data Type:**|UDINT|**Access Type:**|Read Only|

#### P 9.1.2 Channel 1 Revolutions

Shows the number of multiturn revolutions for channel 1.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — 4294967295)|
|---|---|---|---|
|**Parameter Number:**|4066|**Unit:**|–|
|**Data Type:**|UDINT|**Access Type:**|Read Only|

#### P 9.1.3 Channel 1 Zero Angle

Shows the raw singleturn angle at the latest zero pulse on channel 1. The value is scaled from 0 to 2³²-1.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — 4294967295)|
|---|---|---|---|
|**Parameter Number:**|4067|**Unit:**|–|
|**Data Type:**|UDINT|**Access Type:**|Read Only|

#### P 9.1.4 Channel 1 Encoder Status Word

Shows a status indication for the encoder connected to channel 1.

|**Default Value:**<br>NA|**Parameter Type:**|Range (\* — \*)|
|---|---|---|
|**Parameter Number:**<br>4068|**Unit:**|–|

![](../_img/p0056-16.png){width=701px}

<span id="page-57"></span>

|**Data Type:**<br>WORD|**Access Type:**|Read Only|
|---|---|---|

**Table 47: Channel 1 Encoder Status Word Bit Descriptions**

|**Bit**|**Description**|
|---|---|
|0|Shows that a general problem has been detected, see parameter9.1.9 Encoder Status Wordfor details.|
|2|No valid position from the connected absolute encoder. Can be caused by supply voltage, wiring issues, electri-<br>cal noise, or defective encoder. Check supply voltage, clock and data signals. Reducing clock/baud rate might<br>help especially in case of long encoder cable.|
|3|No valid position from the connected absolute encoder. Can be caused by supply voltage, wiring issues, electri-<br>cal noise, or defective encoder. Check supply voltage, clock and data signals. Reducing clock/baud rate might<br>help especially in case of long encoder cable.|
|7|An absolute encoder has not yet been configured or encoder initialization is in progress. This is just a status bit<br>showing that the encoder is not yet ready to provide valid position information.|
|8|Absolute encoder or resolver signal error. Check wiring and encoder.|
|9|Shows that invalid data has been received on the absolute channel. Check wiring and encoder, might be caused<br>by electrical noise disturbing the data transmission.|
|10|No valid position from the connected absolute encoder. Can be caused by supply voltage, wiring issues, electri-<br>cal noise, or defective encoder. Check supply voltage, clock and data signals. Reducing clock/baud rate might<br>help especially in case of long encoder cable.|
|12|Shows that the absolute and incremental tracks count opposite on an absolute encoder with incremental track.<br>Invert the incremental direction by swapping A and B.|
|13|Shows a mismatch between the incremental track and the absolute track or the zero pulse. Indicates that the set<br>incremental resolution is wrong.|
|14|SinCos encoder signal error - indicates too low signal voltage. The combined voltage on A and B at standstill<br>must be at least 0.35 V: UA<br>2+ UB<br>2≥ 0.352V2.|
|15|Shows that no zero pulse has been detected after moving a full rotation. Check wiring and encoder.|

#### P 9.1.5 Channel 2 Singleturn Angle

Shows the raw singleturn angle of the encoder connected to channel 2. The value is scaled from 0 to 2³²-1.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — 4294967295)|
|---|---|---|---|
|**Parameter Number:**|4006|**Unit:**|–|
|**Data Type:**|UDINT|**Access Type:**|Read Only|

#### P 9.1.6 Channel 2 Revolutions

Shows the number of multiturn revolutions for channel 2.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — 4294967295)|
|---|---|---|---|
|**Parameter Number:**|4007|**Unit:**|–|
|**Data Type:**|UDINT|**Access Type:**|Read Only|

#### P 9.1.7 Channel 2 Zero Angle

Shows the raw singleturn angle at the latest zero pulse on channel 2. The value is scaled from 0 to 2³²-1.

|**Default Value:**<br>NA|**Parameter Type:**|Range (0 — 4294967295)|
|---|---|---|

<span id="page-58"></span>

|**Parameter Number:**<br>4012|**Unit:**|–|
|---|---|---|
|**Data Type:**<br>UDINT<br>9.1.8 Channel 2 Encoder Status Word|**Access Type:**|Read Only|
|hows a status indication for the encoder connected to channel 2.<br>**Default Value:**<br>NA|**Parameter Type:**|Range (\* — \*)|
|**Parameter Number:**<br>4018|**Unit:**|–|
|**Data Type:**<br>WORD|**Access Type:**|Read Only|

#### P 9.1.8 Channel 2 Encoder Status Word

Shows a status indication for the encoder connected to channel 2.

**Table 48: Channel 2 Encoder Status Word Bit Descriptions**

|**Bit**|**Description**|
|---|---|
|7|An absolute encoder has not yet been configured or encoder initialization is in progress. This is just a status bit<br>showing that the encoder is not yet ready to provide valid position information.|
|12|Shows that the absolute and incremental tracks count opposite on an absolute encoder with incremental track.<br>Invert the incremental direction by swapping A and B.|
|13|Shows a mismatch between the incremental track and the absolute track or the zero pulse. Indicates that the set<br>incremental resolution is wrong.|
|14|SinCos encoder signal error - indicates too low signal voltage. The combined voltage on A and B at standstill<br>must be at least 0.35 V: UA<br>2+ UB<br>2≥ 0.352V2|
|15|Shows that no zero pulse has been detected after moving a full rotation. Check wiring and encoder.|

#### P 9.1.9 Encoder Status Word

Shows an overall status indication represented in the following bits: Bit 0: Plug detect; Bit 1: Encoder supply; Bit 2: Resolver; Bit 3: Short protect; Bit 15: Encoder data not ready.

|**Default Value:**|NA|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|4019|**Unit:**|–|
|**Data Type:**|WORD|**Access Type:**|Read Only|

**Table 49: Encoder Status Word Bit Descriptions**

|**Bit**|**Description**|
|---|---|
|0|Shows that the “Plug Detect” connection between pin 11 and 13 is interrupted. Check the connection and that<br>the plug is correctly inserted.|
|1|Shows that the encoder power supply is overloaded. Check the load connected to pin 7 and 9.|
|2|Shows that the resolver signal is missing or invalid. Check the resolver signal, might be a wiring problem or a de-<br>fective resolver.|
|3|Shows that a short circuit has been detected on one or more of the 4 tracks A, B, Z and D. Check the wiring.|
|4|Signal error on track A. Might be open wire, short to GND, short to supply or short between A+ and A.-|
|5|Signal error on track B. Might be open wire, short to GND, short to supply or short between B+ and B-.|
|6|Signal error on track Z. Might be open wire, short to GND, short to supply or short between Z+ and Z-.|
|7|Signal error on track D. Might be open wire, short to GND, short to supply or short between D+ and D-.|
|8|Termination resistor overload track A. Reduce voltage or disable termination.|

<span id="page-59"></span>

**Table 49: Encoder Status Word Bit Descriptions -** (continued)

|**Bit**|**Description**|
|---|---|
|9|Termination resistor overload track B. Reduce voltage or disable termination.|
|10|Termination resistor overload track C. Reduce voltage or disable termination.|
|11|Termination resistor overload track D. Reduce voltage or disable termination.|
|15|Shows that no valid data has been received from a connected absolute encoder. Check that the encoder config-<br>uration matches the encoder specifications. Next check the wiring and the encoder.|

## 5.8.3 Configuration (Menu Index 9.4)

#### P 9.4.1 Encoder Supply Voltage

Set the supply voltage level according to the specifications of the connected encoder.

|**Default Value:**|5|**Parameter Type:**|Range (3 — 24)|
|---|---|---|---|
|**Parameter Number:**|4002|**Unit:**|V|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

IMPORTANT: Encoder supply voltage is 24 V when the setting is 19 V and above.

#### P 9.4.2 Supply Sense

Enable power supply cable drop compensation.

|**Default Value:**|False|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|4035|**Unit:**|–|
|**Data Type:**|BOOL|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Disabled|Disables the function.|
|1|Enabled|Enables the function.|

#### P 9.4.3 Interface Configuration for Device 1

Select the required configuration of the interface for device 1.

|**Default Value:**|0 (Disabled)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|4000|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Disabled|Interface is inactive.|
|1|2 track incremental A,B|Incremental encoder (TTL, HTL).|

![](../_img/p0059-18.png){width=720px}

<span id="page-60"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|3|3 track incremental A,B,Z|Incremental encoder with zero pulse (TTL, HTL).|
|7|Resolver A,B|Resolver.|
|10|SinCos A,B|SinCos encoder.|
|14|SinCos A,B,Z|SinCos encoder with zero pulse.|
|17|SSI Z,D|SSI encoder.|
|33|SSI with 2 track incremental Z,D,A,B|SSI encoder including 2 track incremental part.|
|34|SSI with SinCos Z,D,A,B|SSI encoder including SinCos part.|
|22|EnDat Z,D|EnDat encoder labelled EnDat21 or EnDat22.|
|21|EnDat with 2 track incremental Z,D,A,B|EnDat encoder labelled EnDatT or EnDatH.|
|20|EnDat with SinCos Z,D,A,B|EnDat encoder labelled EnDat01 or EnDat02.|
|25|HIPERFACE A,B,D|HIPERFACE encoder.|
|26|HIPERFACE DSL D|HIPERFACE DSL encoder.|
|29|BiSS Z,D|BiSS encoder.|
|31|BiSS with 2 track incremental Z,D,A,B|BiSS encoder including 2 track incremental part.|
|32|BiSS with SinCos Z,D,A,B|BiSS encoder including SinCos part.|

#### P 9.4.4 Invert Direction for Device 1

Select whether the signal for device 1 is inverted. For dual output channel encoders, this parameter affects the entire encoder information (absolute and incremental parts).

|**Default Value:**|False|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|4092|**Unit:**|–|
|**Data Type:**|BOOL|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Disabled|Disables the function.|
|1|Enabled|Enables the function.|

#### P 9.4.5 Encoder Type for Device 1

Select the type of encoder connected to channel 1.

|**Default Value:**|0 (Rotary)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|4110|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Rotary|Rotary encoder.|
|1|Linear|Linear encoder.|

![](../_img/p0060-12.png){width=701px}

<span id="page-61"></span>

#### P 9.4.6 Interface Configuration for Device 2

Select the required configuration of the interface for device 2.

|**Default Value:**|0 (Disabled)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|4001|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Disabled|Interface is inactive.|
|1|2 track incremental|Incremental encoder (A,B: TTL, HTL; Z,D: TTL).|
|3|3 track incremental A,B,Z|Incremental encoder with zero pulse (TTL, HTL).|
|7|Resolver A,B|Resolver.|
|10|SinCos A,B|SinCos encoder.|
|14|SinCos A,B,Z|SinCos encoder with zero pulse.|
|4|Device 1 Out|Output: Reproduces device 1 as incremental output (TTL).|
|6|Virtual Out|Output: Application configured value as incremental output (TTL).|

#### P 9.4.7 Invert Direction for Channel 2

Select whether the signal on channel 2 is inverted. For dual channel encoders, this parameter only affects the incremental part, to be used if the A and B signal inputs are switched.

|**Default Value:**|False|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|4093|**Unit:**|–|
|**Data Type:**|BOOL|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Disabled|Disables the function.|
|1|Enabled|Enables the function.|

#### P 9.4.8 Encoder Type for Device 2

Select the type of encoder connected to channel 2.

|**Default Value:**|0 (Rotary)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|4111|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Rotary|Rotary encoder.|
|1|Linear|Linear encoder.|

![](../_img/p0061-16.png){width=720px}

<span id="page-62"></span>

## 5.8.4 Incremental Settings (Menu Index 9.5)

#### P 9.5.1 Resolution for Device 1

Set the resolution of the incremental encoder for device 1.

|**Default Value:**|1024|**Parameter Type:**|Range (0 — 65535)|
|---|---|---|---|
|**Parameter Number:**|4008|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

#### P 9.5.2 Encoder Termination for Device 1

Termination resistors can be enabled or disabled for device 1.

|**Default Value:**|1 (Enabled)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|4160|**Unit:**|–|
|**Data Type:**|BOOL|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Disabled|Disables the function.|
|1|Enabled|Enables the function.|

#### P 9.5.3 Resolution for Device 2

Set the resolution of the incremental encoder for device 2.

|**Default Value:**|1024|**Parameter Type:**|Range (0 — 65535)|
|---|---|---|---|
|**Parameter Number:**|4009|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

#### P 9.5.4 Encoder Termination for Device 2

Termination resistors can be enabled or disabled for device 2.

|**Default Value:**|1 (Enabled)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|4161|**Unit:**|–|
|**Data Type:**|BOOL|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Disabled|Disables the function.|
|1|Enabled|Enables the function.|

#### P 9.5.5 Output Filter

Moving average filter for the incremental output modes. Increase for smoother speed output at the cost of additional position latency.

|**Default Value:**<br>1|**Parameter Type:**|Range (1 — 32)|
|---|---|---|
|**Parameter Number:**<br>4097|**Unit:**|ms|

![](../_img/p0062-21.png){width=701px}

<span id="page-63"></span>

|**Data Type:**<br>UINT|**Access Type:**|Read/Write|
|---|---|---|

## 5.8.5 Absolute Settings (Menu Index 9.6)

#### P 9.6.1 Singleturn Resolution

Set the number of bits used for 1 revolution.

|**Default Value:**|13|**Parameter Type:**|Range (1 — 32)|
|---|---|---|---|
|**Parameter Number:**|4010|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

#### P 9.6.2 Multiturn Resolution

Set the number of bits used for counting the revolutions.

|**Default Value:**|12|**Parameter Type:**|Range (0 — 32)|
|---|---|---|---|
|**Parameter Number:**|4011|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

#### P 9.6.3 EnDat Clock Rate

Select the clock rate used for EnDat.

|**Default Value:**|13 (1 MHz)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|4036|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|8.33 MHz|–|
|6|4.16 MHz|–|
|12|2.08 MHz|–|
|13|1 MHz|–|
|14|0.2 MHz|–|
|15|0.1 MHz|–|

#### P 9.6.4 SSI Data Format

Select the SSI data coding according to the specifications of the connected SSI encoder.

|**Default Value:**|1 (Gray)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|4034|**Unit:**|–|
|**Data Type:**|BOOL|**Access Type:**|Read/Write|

<span id="page-64"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Binary|Use binary coding.|
|1|Gray|Use gray coding.|

#### P 9.6.5 BiSS/SSI Clock Rate

Select the clock rate used for SSI or BiSS.

|**Default Value:**|18 (833 kHz)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|4037|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|2|8.33 MHz|–|
|3|6.25 MHz|–|
|4|5.00 MHz|–|
|5|4.16 MHz|–|
|6|3.57 MHz|–|
|7|3.13 MHz|–|
|8|2.78 MHz|–|
|9|2.50 MHz|–|
|10|2.27 MHz|–|
|11|2.08 MHz|–|
|12|1.92 MHz|–|
|13|1.79 MHz|–|
|14|1.67 MHz|–|
|15|1.56 MHz|–|
|17|1.25 MHz|–|
|18|833 kHz|–|
|19|625 kHz|–|
|20|500 kHz|–|
|21|417 kHz|–|
|22|357 kHz|–|
|23|313 kHz|–|
|24|278 kHz|–|
|25|250 kHz|–|
|26|227 kHz|–|
|27|208 kHz|–|
|28|192 kHz|–|

![](../_img/p0064-07.png){width=701px}

<span id="page-65"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|29|179 kHz|–|
|30|167 kHz|–|
|31|156 kHz|–|

#### P 9.6.6 HIPERFACE Baud Rate

Select the baud rate for the HIPERFACE encoder.

|**Default Value:**|4 (9600 bits/s)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|4094|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|4|9600 bits/s|–|
|5|19200 bits/s|–|
|6|38400 bits/s|–|

#### P 9.6.7 HIPERFACE Parity

Select the HIPERFACE parity.

|**Default Value:**|2 (Even)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|4095|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|None|–|
|2|Even|–|
|3|Odd|–|

## 5.8.6 Resolver Settings (Menu Index 9.7)

#### P 9.7.1 Excitation Voltage

Set the excitation voltage according to the specifications of the connected resolver (RMS).

|**Default Value:**|5|**Parameter Type:**|Range (2 — 8)|
|---|---|---|---|
|**Parameter Number:**|4005|**Unit:**|V|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

#### P 9.7.2 Excitation Frequency

Set the excitation frequency according to the specifications of the connected resolver.

|**Default Value:**<br>5000|**Parameter Type:**|Range (2000 — 20000)|
|---|---|---|

<span id="page-66"></span>

|**Parameter Number:**<br>4004|**Unit:**|Hz|
|---|---|---|
|**Data Type:**<br>UINT<br>9.7.3 Number of Pole Pairs<br>et the number of pole pairs of the connected resolver.|**Access Type:**|Read/Write|
|**Default Value:**<br>1|**Parameter Type:**|Range (1 — 255)|
|**Parameter Number:**<br>4003|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

#### P 9.7.3 Number of Pole Pairs

Set the number of pole pairs of the connected resolver.

#### P 9.7.4 Tranformation Ratio

Set the transformation ratio according to the specification of the connected resolver.

|**Default Value:**|0.5|**Parameter Type:**|Range (0.1 — 2)|
|---|---|---|---|
|**Parameter Number:**|4096|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## 5.8.7 Linear Encoder Settings (Menu Index 9.8)

#### P 9.8.1 Distance per Motor Revolution for Device 1

Set the linear distance per motor revolution.

|**Default Value:**|0.000001|**Parameter Type:**|Range (-10000000 — 10000000)|
|---|---|---|---|
|**Parameter Number:**|4112|**Unit:**|mm|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

#### P 9.8.2 Absolute Encoder Data Length

Set the number of data bits representing the absolute linear position.

|**Default Value:**|25|**Parameter Type:**|Range (1 — 64)|
|---|---|---|---|
|**Parameter Number:**|4118|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

#### P 9.8.3 Absolute Encoder Resolution

Set the resolution of the linear position in position units/bit.

|**Default Value:**|0.000001|**Parameter Type:**|Range (0.000001 — 1000)|
|---|---|---|---|
|**Parameter Number:**|4119|**Unit:**|mm|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

#### P 9.8.4 Incremental Encoder Range for Device 1

Set the measurement range for the linear encoder.

|**Default Value:**|0.000000001|**Parameter Type:**|Range (0.000000001 — 10000)|
|---|---|---|---|
|**Parameter Number:**|4114|**Unit:**|m|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

![](../_img/p0066-20.png){width=701px}

<span id="page-67"></span>

#### P 9.8.5 Incremental Encoder Pulse Width for Device 1

Set the pulse width of the linear incremental/SinCos encoder.

|**Default Value:**|0.000001|**Parameter Type:**|Range (0.000001 — 1000)|
|---|---|---|---|
|**Parameter Number:**|4116|**Unit:**|mm|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

#### P 9.8.6 Distance per Motor Revolution for Device 2

Set the linear distance per motor revolution.

|**Default Value:**|0.000001|**Parameter Type:**|Range (-10000000 — 10000000)|
|---|---|---|---|
|**Parameter Number:**|4113|**Unit:**|mm|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

#### P 9.8.7 Incremental Encoder Range for Device 2

Set the measurement range for the linear encoder.

|**Default Value:**|0.000000001|**Parameter Type:**|Range (0.000000001 — 10000)|
|---|---|---|---|
|**Parameter Number:**|4115|**Unit:**|m|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

#### P 9.8.8 Incremental Encoder Pulse Width for Device 2

Set the pulse width of the linear incremental/SinCos encoder.

|**Default Value:**|0.000001|**Parameter Type:**|Range (0.000001 — 1000)|
|---|---|---|---|
|**Parameter Number:**|4117|**Unit:**|mm|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

<span id="page-68"></span>
