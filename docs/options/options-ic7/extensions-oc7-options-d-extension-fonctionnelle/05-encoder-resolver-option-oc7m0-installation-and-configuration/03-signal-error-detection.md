# 5.3 Signal Error Detection

## 5.3.1 Overview

The detection of wire breaks and short circuits depend on the device type.

## 5.3.2 Resolver and SinCos Encoder

A missing excitation signal is indicated by bit 2 of the Encoder Status Word shown in parameter 9.1.9 Encoder Status Word. Errors that can be detected on the sine and cosine tracks are listed in Table 6.

**Table 6: Resolver/SinCos Signal Errors**

|**Error**|**Standstill**|**In rotation**|
|---|---|---|
|Single track open wire|No|Yes|
|Single track short to GND|No|Yes|
|Single track short to supply|No|Yes|
|Single track short between P and N wire|No|Yes|
|Both tracks open wire|Yes|Yes|
|Both tracks short to GND|Yes|Yes|
|Both tracks short to supply|Yes|Yes|
|Both tracks short between P and N wire|Yes|Yes|

Signal errors are indicated by the following bits of the Encoder Status Word shown in parameter 9.1.9 Encoder Status Word:

- Bit 2: Resolver/SinCos signal error

- Bit 4: Signal error on track A (sine)

- Bit 5: Signal error on track B (cosine)

## 5.3.3 Incremental Encoder

Depending on encoder termination and signal type, short and open circuits can be detected on A, B, Z, and D tracks for:

- 2-track encoder on A and B

- 3-track encoder on A, B, and Z

- 2-track encoder on Z and D

<span id="page-19"></span>

<u>Table 7</u> shows the detectable errors when encoder termination is enabled (parameters 9.5.2 Encoder Termination for Device 1 and 9.5.4 Encoder Termination for Device 2) for differential TTL encoders.

<u>Table 8</u> shows the detectable errors when encoder termination is disabled (parameters 9.5.2 Encoder Termination for Device 1 and 9.5.4 Encoder Termination for Device 2) for differential HTL encoders.

<u>Table 9</u> shows the detectable errors when encoder termination is disabled (parameters 9.5.2 Encoder Termination for Device 1 and 9.5.4 Encoder Termination for Device 2) for single-line TTL and HTL encoders.

A single wire break on each track is not detected as an error, because both single-wire and differential signals are supported.

**Table 7: Differential TTL Encoder: Encoder Termination Enabled**

|**Error**|**Standstill**|**In rotation**|
|---|---|---|
|Single open wire|Yes|Yes|
|Single short to GND|Yes|Yes|
|Single short to supply|Yes|Yes|
|Both wires open|Yes|Yes|
|Both wires short to GND|Yes|Yes|
|Both wires short to supply|Yes|Yes|
|Short between P and N wire|Yes|Yes|

**Table 8: Differential HTL Encoder: Encoder Termination Disabled**

|**Error**|**Standstill**|**In rotation**|
|---|---|---|
|Single open wire|No|No|
|Single short to GND|No|Yes|
|Single short to supply|No|Yes|
|Both wires open|Yes|Yes|
|Both wires short to GND|Yes|Yes|
|Both wires short to supply|Yes|Yes|
|Short between P and N wire|Yes|Yes|

**Table 9: HTL and TTL Single Line Encoder: Encoder Termination Disabled**

|**Error**|**Standstill**|**In rotation**|
|---|---|---|
|Open wire|Yes|Yes|
|Short to GND|No|Yes|
|Short to supply|No|Yes|

Signal errors are indicated by the following bits of the Encoder Status Word shown in parameter 9.1.9 Encoder Status Word:

- Bit 3: Short circuit on 1 or more of the 4 tracks

- Bit 4: Signal error on track A

- Bit 5: Signal error on track B

- Bit 6: Signal error on track Z

- Bit 7: Signal error on track D

<span id="page-20"></span>

## 5.3.4 SinCos Encoder

There is no direct detection of wire break and short circuit but the combined signal voltage level on A and B is monitored. Bit 14 of parameter 9.1.4 Channel 1 Encoder Status Word or parameter 9.1.8 Channel 2 Encoder Status Word is set to SinCos calibration/voltage error if the voltage level is too low at startup.

## 5.3.5 Absolute Encoder

There is no direct detection of wire break and short circuit. The error handling is protocol-specific and depends on the absolute encoder type. If the absolute protocol is able to detect errors, for example, by using checksums, bits 2, 3, 8, and 9 of parameter 9.1.4 Channel 1 Encoder Status Word are set to the following values to indicate bad signals which could be caused by wiring, supply, or noise problems:

- Bit 2, 8: Absolute encoder error

- Bit 3: Absolute encoder timeout

- Bit 9: Invalid data/checksum error
