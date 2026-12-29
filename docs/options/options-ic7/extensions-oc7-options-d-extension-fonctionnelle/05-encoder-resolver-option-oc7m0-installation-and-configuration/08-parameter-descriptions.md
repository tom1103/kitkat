# 5.8 Parameter Descriptions

## 5.8.1 Automatic Readout of Absolute Encoder Data

If the connected encoder supports the readout of encoder data, the data is automatically read out when connecting an EnDat, HIPERFACE®, HIPERFACE DSL®, or BiSS absolute encoder. Automatic readout is only supported for rotary absolute encoders and cannot be used with linear encoders. The encoder type, rotary or linear, is detected and the parameter 9.4.5 Encoder Type for Device 1 is set accordingly.

The basic encoder type is selected in parameter 9.4.3 Interface Configuration for Device 1, and the appropriate supply voltage is set in parameter 9.4.1 Encoder Supply Voltage. The encoder data is then read out, and the corresponding parameters are updated with the value read from the connected encoder. Other relevant parameters must be set manually.

As some absolute encoders might not support automatic readout of data, settings must be verified after connecting the encoder. If the automatic readout is not possible, the configuration parameters are not updated, and must be set manually.

See <u>Table 46 for the available data for automatic readout and corresponding parameters for each encoder type.</u>

**Table 46: Automatic Readout Parameters**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter</strong> 9.4.3 Interface Configuration for Device 1</th><th><strong>Automatic setting</strong></th><th><strong>Manual setting</strong></th></tr>
<tr><td>EnDat Z,D</td><td>9.6.1 Singleturn Resolution<br>9.6.2 Multiturn Resolution</td><td>9.4.1 Encoder Supply Voltage<br>9.6.3 EnDat Clock Rate</td></tr>
<tr><td>EnDat with 2 track incremental or SinCos Z,D,A,B</td><td>9.6.1 Singleturn Resolution<br>9.6.2 Multiturn Resolution<br>9.5.1 Resolution for Device 1</td><td>9.4.1 Encoder Supply Voltage<br>9.6.3 EnDat Clock Rate</td></tr>
</table>
</div>

<span id="page-56"></span>

**Table 46: Automatic Readout Parameters -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter</strong> 9.4.3 Interface Configuration for Device 1</th><th><strong>Automatic setting</strong></th><th><strong>Manual setting</strong></th></tr>
<tr><td>HIPERFACE A,B,D</td><td>9.6.1 Singleturn Resolution<br>9.6.2 Multiturn Resolution<br>9.5.1 Resolution for Device 1<br>9.6.6 HIPERFACE Baud Rate<br>9.6.7 HIPERFACE Parity</td><td>9.4.1 Encoder Supply Voltage</td></tr>
<tr><td>HIPERFACE DSL D</td><td>9.6.1 Singleturn Resolution<br>9.6.2 Multiturn Resolution</td><td>–</td></tr>
<tr><td>BiSS Z,D</td><td>9.6.1 Singleturn Resolution<br>9.6.2 Multiturn Resolution</td><td>9.4.1 Encoder Supply Voltage<br>9.6.5 BiSS/SSI Clock Rate</td></tr>
<tr><td>BiSS with 2 track incremental or SinCos Z,D,A,B</td><td>9.6.1 Singleturn Resolution<br>9.6.2 Multiturn Resolution</td><td>9.4.1 Encoder Supply Voltage<br>9.5.1 Resolution for Device 1<br>9.6.5 BiSS/SSI Clock Rate</td></tr>
</table>
</div>

## 5.8.2 Encoder/Resolver Status (Menu Index 9.1)

#### P 9.1.1 Channel 1 Singleturn Angle

Shows the raw singleturn angle of the encoder connected to channel 1. The value is scaled from 0 to 2³²-1.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 4294967295)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4065</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UDINT</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

#### P 9.1.2 Channel 1 Revolutions

Shows the number of multiturn revolutions for channel 1.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 4294967295)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4066</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UDINT</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

#### P 9.1.3 Channel 1 Zero Angle

Shows the raw singleturn angle at the latest zero pulse on channel 1. The value is scaled from 0 to 2³²-1.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 4294967295)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4067</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UDINT</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

#### P 9.1.4 Channel 1 Encoder Status Word

Shows a status indication for the encoder connected to channel 1.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4068</td><td><strong>Unit:</strong></td><td>–</td></tr>
</table>
</div>

![](../_img/p0056-16.png){width=701px}

<span id="page-57"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data Type:</strong></td><td>WORD</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

**Table 47: Channel 1 Encoder Status Word Bit Descriptions**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Shows that a general problem has been detected, see parameter 9.1.9 Encoder Status Word for details.</td></tr>
<tr><td>2</td><td>No valid position from the connected absolute encoder. Can be caused by supply voltage, wiring issues, electri-cal noise, or defective encoder. Check supply voltage, clock and data signals. Reducing clock/baud rate might help especially in case of long encoder cable.</td></tr>
<tr><td>3</td><td>No valid position from the connected absolute encoder. Can be caused by supply voltage, wiring issues, electri-cal noise, or defective encoder. Check supply voltage, clock and data signals. Reducing clock/baud rate might help especially in case of long encoder cable.</td></tr>
<tr><td>7</td><td>An absolute encoder has not yet been configured or encoder initialization is in progress. This is just a status bit showing that the encoder is not yet ready to provide valid position information.</td></tr>
<tr><td>8</td><td>Absolute encoder or resolver signal error. Check wiring and encoder.</td></tr>
<tr><td>9</td><td>Shows that invalid data has been received on the absolute channel. Check wiring and encoder, might be caused by electrical noise disturbing the data transmission.</td></tr>
<tr><td>10</td><td>No valid position from the connected absolute encoder. Can be caused by supply voltage, wiring issues, electri-cal noise, or defective encoder. Check supply voltage, clock and data signals. Reducing clock/baud rate might help especially in case of long encoder cable.</td></tr>
<tr><td>12</td><td>Shows that the absolute and incremental tracks count opposite on an absolute encoder with incremental track. Invert the incremental direction by swapping A and B.</td></tr>
<tr><td>13</td><td>Shows a mismatch between the incremental track and the absolute track or the zero pulse. Indicates that the set incremental resolution is wrong.</td></tr>
<tr><td>14</td><td>SinCos encoder signal error - indicates too low signal voltage. The combined voltage on A and B at standstill must be at least 0.35 V: UA2 + UB2 ≥ 0.352 V2.</td></tr>
<tr><td>15</td><td>Shows that no zero pulse has been detected after moving a full rotation. Check wiring and encoder.</td></tr>
</table>
</div>

#### P 9.1.5 Channel 2 Singleturn Angle

Shows the raw singleturn angle of the encoder connected to channel 2. The value is scaled from 0 to 2³²-1.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 4294967295)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4006</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UDINT</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

#### P 9.1.6 Channel 2 Revolutions

Shows the number of multiturn revolutions for channel 2.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 4294967295)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4007</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UDINT</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

#### P 9.1.7 Channel 2 Zero Angle

Shows the raw singleturn angle at the latest zero pulse on channel 2. The value is scaled from 0 to 2³²-1.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 4294967295)</td></tr>
</table>
</div>

<span id="page-58"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Parameter Number:</strong></td><td>4012</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UDINT</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

#### P 9.1.8 Channel 2 Encoder Status Word

Shows a status indication for the encoder connected to channel 2.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4018</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>WORD</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

**Table 48: Channel 2 Encoder Status Word Bit Descriptions**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Description</strong></th></tr>
<tr><td>7</td><td>An absolute encoder has not yet been configured or encoder initialization is in progress. This is just a status bit showing that the encoder is not yet ready to provide valid position information.</td></tr>
<tr><td>12</td><td>Shows that the absolute and incremental tracks count opposite on an absolute encoder with incremental track. Invert the incremental direction by swapping A and B.</td></tr>
<tr><td>13</td><td>Shows a mismatch between the incremental track and the absolute track or the zero pulse. Indicates that the set incremental resolution is wrong.</td></tr>
<tr><td>14</td><td>SinCos encoder signal error - indicates too low signal voltage. The combined voltage on A and B at standstill must be at least 0.35 V: UA2 + UB2 ≥ 0.352 V2</td></tr>
<tr><td>15</td><td>Shows that no zero pulse has been detected after moving a full rotation. Check wiring and encoder.</td></tr>
</table>
</div>

#### P 9.1.9 Encoder Status Word

Shows an overall status indication represented in the following bits: Bit 0: Plug detect; Bit 1: Encoder supply; Bit 2: Resolver; Bit 3: Short protect; Bit 15: Encoder data not ready.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4019</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>WORD</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

**Table 49: Encoder Status Word Bit Descriptions**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Shows that the “Plug Detect” connection between pin 11 and 13 is interrupted. Check the connection and that the plug is correctly inserted.</td></tr>
<tr><td>1</td><td>Shows that the encoder power supply is overloaded. Check the load connected to pin 7 and 9.</td></tr>
<tr><td>2</td><td>Shows that the resolver signal is missing or invalid. Check the resolver signal, might be a wiring problem or a de-fective resolver.</td></tr>
<tr><td>3</td><td>Shows that a short circuit has been detected on one or more of the 4 tracks A, B, Z and D. Check the wiring.</td></tr>
<tr><td>4</td><td>Signal error on track A. Might be open wire, short to GND, short to supply or short between A+ and A.-</td></tr>
<tr><td>5</td><td>Signal error on track B. Might be open wire, short to GND, short to supply or short between B+ and B-.</td></tr>
<tr><td>6</td><td>Signal error on track Z. Might be open wire, short to GND, short to supply or short between Z+ and Z-.</td></tr>
<tr><td>7</td><td>Signal error on track D. Might be open wire, short to GND, short to supply or short between D+ and D-.</td></tr>
<tr><td>8</td><td>Termination resistor overload track A. Reduce voltage or disable termination.</td></tr>
</table>
</div>

<span id="page-59"></span>

**Table 49: Encoder Status Word Bit Descriptions -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Description</strong></th></tr>
<tr><td>9</td><td>Termination resistor overload track B. Reduce voltage or disable termination.</td></tr>
<tr><td>10</td><td>Termination resistor overload track C. Reduce voltage or disable termination.</td></tr>
<tr><td>11</td><td>Termination resistor overload track D. Reduce voltage or disable termination.</td></tr>
<tr><td>15</td><td>Shows that no valid data has been received from a connected absolute encoder. Check that the encoder config-uration matches the encoder specifications. Next check the wiring and the encoder.</td></tr>
</table>
</div>

## 5.8.3 Configuration (Menu Index 9.4)

#### P 9.4.1 Encoder Supply Voltage

Set the supply voltage level according to the specifications of the connected encoder.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>5</td><td><strong>Parameter Type:</strong></td><td>Range (3 — 24)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4002</td><td><strong>Unit:</strong></td><td>V</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

IMPORTANT: Encoder supply voltage is 24 V when the setting is 19 V and above.

#### P 9.4.2 Supply Sense

Enable power supply cable drop compensation.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>False</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4035</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>BOOL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Disabled</td><td>Disables the function.</td></tr>
<tr><td>1</td><td>Enabled</td><td>Enables the function.</td></tr>
</table>
</div>

#### P 9.4.3 Interface Configuration for Device 1

Select the required configuration of the interface for device 1.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Disabled)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4000</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Disabled</td><td>Interface is inactive.</td></tr>
<tr><td>1</td><td>2 track incremental A,B</td><td>Incremental encoder (TTL, HTL).</td></tr>
</table>
</div>

![](../_img/p0059-18.png){width=720px}

<span id="page-60"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>3</td><td>3 track incremental A,B,Z</td><td>Incremental encoder with zero pulse (TTL, HTL).</td></tr>
<tr><td>7</td><td>Resolver A,B</td><td>Resolver.</td></tr>
<tr><td>10</td><td>SinCos A,B</td><td>SinCos encoder.</td></tr>
<tr><td>14</td><td>SinCos A,B,Z</td><td>SinCos encoder with zero pulse.</td></tr>
<tr><td>17</td><td>SSI Z,D</td><td>SSI encoder.</td></tr>
<tr><td>33</td><td>SSI with 2 track incremental Z,D,A,B</td><td>SSI encoder including 2 track incremental part.</td></tr>
<tr><td>34</td><td>SSI with SinCos Z,D,A,B</td><td>SSI encoder including SinCos part.</td></tr>
<tr><td>22</td><td>EnDat Z,D</td><td>EnDat encoder labelled EnDat21 or EnDat22.</td></tr>
<tr><td>21</td><td>EnDat with 2 track incremental Z,D,A,B</td><td>EnDat encoder labelled EnDatT or EnDatH.</td></tr>
<tr><td>20</td><td>EnDat with SinCos Z,D,A,B</td><td>EnDat encoder labelled EnDat01 or EnDat02.</td></tr>
<tr><td>25</td><td>HIPERFACE A,B,D</td><td>HIPERFACE encoder.</td></tr>
<tr><td>26</td><td>HIPERFACE DSL D</td><td>HIPERFACE DSL encoder.</td></tr>
<tr><td>29</td><td>BiSS Z,D</td><td>BiSS encoder.</td></tr>
<tr><td>31</td><td>BiSS with 2 track incremental Z,D,A,B</td><td>BiSS encoder including 2 track incremental part.</td></tr>
<tr><td>32</td><td>BiSS with SinCos Z,D,A,B</td><td>BiSS encoder including SinCos part.</td></tr>
</table>
</div>

#### P 9.4.4 Invert Direction for Device 1

Select whether the signal for device 1 is inverted. For dual output channel encoders, this parameter affects the entire encoder information (absolute and incremental parts).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>False</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4092</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>BOOL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Disabled</td><td>Disables the function.</td></tr>
<tr><td>1</td><td>Enabled</td><td>Enables the function.</td></tr>
</table>
</div>

#### P 9.4.5 Encoder Type for Device 1

Select the type of encoder connected to channel 1.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Rotary)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4110</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Rotary</td><td>Rotary encoder.</td></tr>
<tr><td>1</td><td>Linear</td><td>Linear encoder.</td></tr>
</table>
</div>

![](../_img/p0060-12.png){width=701px}

<span id="page-61"></span>

#### P 9.4.6 Interface Configuration for Device 2

Select the required configuration of the interface for device 2.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Disabled)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4001</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Disabled</td><td>Interface is inactive.</td></tr>
<tr><td>1</td><td>2 track incremental</td><td>Incremental encoder (A,B: TTL, HTL; Z,D: TTL).</td></tr>
<tr><td>3</td><td>3 track incremental A,B,Z</td><td>Incremental encoder with zero pulse (TTL, HTL).</td></tr>
<tr><td>7</td><td>Resolver A,B</td><td>Resolver.</td></tr>
<tr><td>10</td><td>SinCos A,B</td><td>SinCos encoder.</td></tr>
<tr><td>14</td><td>SinCos A,B,Z</td><td>SinCos encoder with zero pulse.</td></tr>
<tr><td>4</td><td>Device 1 Out</td><td>Output: Reproduces device 1 as incremental output (TTL).</td></tr>
<tr><td>6</td><td>Virtual Out</td><td>Output: Application configured value as incremental output (TTL).</td></tr>
</table>
</div>

#### P 9.4.7 Invert Direction for Channel 2

Select whether the signal on channel 2 is inverted. For dual channel encoders, this parameter only affects the incremental part, to be used if the A and B signal inputs are switched.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>False</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4093</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>BOOL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Disabled</td><td>Disables the function.</td></tr>
<tr><td>1</td><td>Enabled</td><td>Enables the function.</td></tr>
</table>
</div>

#### P 9.4.8 Encoder Type for Device 2

Select the type of encoder connected to channel 2.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Rotary)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4111</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Rotary</td><td>Rotary encoder.</td></tr>
<tr><td>1</td><td>Linear</td><td>Linear encoder.</td></tr>
</table>
</div>

![](../_img/p0061-16.png){width=720px}

<span id="page-62"></span>

## 5.8.4 Incremental Settings (Menu Index 9.5)

#### P 9.5.1 Resolution for Device 1

Set the resolution of the incremental encoder for device 1.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1024</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 65535)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4008</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 9.5.2 Encoder Termination for Device 1

Termination resistors can be enabled or disabled for device 1.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1 (Enabled)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4160</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>BOOL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Disabled</td><td>Disables the function.</td></tr>
<tr><td>1</td><td>Enabled</td><td>Enables the function.</td></tr>
</table>
</div>

#### P 9.5.3 Resolution for Device 2

Set the resolution of the incremental encoder for device 2.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1024</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 65535)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4009</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 9.5.4 Encoder Termination for Device 2

Termination resistors can be enabled or disabled for device 2.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1 (Enabled)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4161</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>BOOL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Disabled</td><td>Disables the function.</td></tr>
<tr><td>1</td><td>Enabled</td><td>Enables the function.</td></tr>
</table>
</div>

#### P 9.5.5 Output Filter

Moving average filter for the incremental output modes. Increase for smoother speed output at the cost of additional position latency.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1</td><td><strong>Parameter Type:</strong></td><td>Range (1 — 32)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4097</td><td><strong>Unit:</strong></td><td>ms</td></tr>
</table>
</div>

![](../_img/p0062-21.png){width=701px}

<span id="page-63"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## 5.8.5 Absolute Settings (Menu Index 9.6)

#### P 9.6.1 Singleturn Resolution

Set the number of bits used for 1 revolution.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>13</td><td><strong>Parameter Type:</strong></td><td>Range (1 — 32)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4010</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 9.6.2 Multiturn Resolution

Set the number of bits used for counting the revolutions.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>12</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 32)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4011</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 9.6.3 EnDat Clock Rate

Select the clock rate used for EnDat.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>13 (1 MHz)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4036</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>8.33 MHz</td><td>–</td></tr>
<tr><td>6</td><td>4.16 MHz</td><td>–</td></tr>
<tr><td>12</td><td>2.08 MHz</td><td>–</td></tr>
<tr><td>13</td><td>1 MHz</td><td>–</td></tr>
<tr><td>14</td><td>0.2 MHz</td><td>–</td></tr>
<tr><td>15</td><td>0.1 MHz</td><td>–</td></tr>
</table>
</div>

#### P 9.6.4 SSI Data Format

Select the SSI data coding according to the specifications of the connected SSI encoder.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1 (Gray)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4034</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>BOOL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

<span id="page-64"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Binary</td><td>Use binary coding.</td></tr>
<tr><td>1</td><td>Gray</td><td>Use gray coding.</td></tr>
</table>
</div>

#### P 9.6.5 BiSS/SSI Clock Rate

Select the clock rate used for SSI or BiSS.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>18 (833 kHz)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4037</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>2</td><td>8.33 MHz</td><td>–</td></tr>
<tr><td>3</td><td>6.25 MHz</td><td>–</td></tr>
<tr><td>4</td><td>5.00 MHz</td><td>–</td></tr>
<tr><td>5</td><td>4.16 MHz</td><td>–</td></tr>
<tr><td>6</td><td>3.57 MHz</td><td>–</td></tr>
<tr><td>7</td><td>3.13 MHz</td><td>–</td></tr>
<tr><td>8</td><td>2.78 MHz</td><td>–</td></tr>
<tr><td>9</td><td>2.50 MHz</td><td>–</td></tr>
<tr><td>10</td><td>2.27 MHz</td><td>–</td></tr>
<tr><td>11</td><td>2.08 MHz</td><td>–</td></tr>
<tr><td>12</td><td>1.92 MHz</td><td>–</td></tr>
<tr><td>13</td><td>1.79 MHz</td><td>–</td></tr>
<tr><td>14</td><td>1.67 MHz</td><td>–</td></tr>
<tr><td>15</td><td>1.56 MHz</td><td>–</td></tr>
<tr><td>17</td><td>1.25 MHz</td><td>–</td></tr>
<tr><td>18</td><td>833 kHz</td><td>–</td></tr>
<tr><td>19</td><td>625 kHz</td><td>–</td></tr>
<tr><td>20</td><td>500 kHz</td><td>–</td></tr>
<tr><td>21</td><td>417 kHz</td><td>–</td></tr>
<tr><td>22</td><td>357 kHz</td><td>–</td></tr>
<tr><td>23</td><td>313 kHz</td><td>–</td></tr>
<tr><td>24</td><td>278 kHz</td><td>–</td></tr>
<tr><td>25</td><td>250 kHz</td><td>–</td></tr>
<tr><td>26</td><td>227 kHz</td><td>–</td></tr>
<tr><td>27</td><td>208 kHz</td><td>–</td></tr>
<tr><td>28</td><td>192 kHz</td><td>–</td></tr>
</table>
</div>

![](../_img/p0064-07.png){width=701px}

<span id="page-65"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>29</td><td>179 kHz</td><td>–</td></tr>
<tr><td>30</td><td>167 kHz</td><td>–</td></tr>
<tr><td>31</td><td>156 kHz</td><td>–</td></tr>
</table>
</div>

#### P 9.6.6 HIPERFACE Baud Rate

Select the baud rate for the HIPERFACE encoder.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>4 (9600 bits/s)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4094</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>4</td><td>9600 bits/s</td><td>–</td></tr>
<tr><td>5</td><td>19200 bits/s</td><td>–</td></tr>
<tr><td>6</td><td>38400 bits/s</td><td>–</td></tr>
</table>
</div>

#### P 9.6.7 HIPERFACE Parity

Select the HIPERFACE parity.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>2 (Even)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4095</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>None</td><td>–</td></tr>
<tr><td>2</td><td>Even</td><td>–</td></tr>
<tr><td>3</td><td>Odd</td><td>–</td></tr>
</table>
</div>

## 5.8.6 Resolver Settings (Menu Index 9.7)

#### P 9.7.1 Excitation Voltage

Set the excitation voltage according to the specifications of the connected resolver (RMS).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>5</td><td><strong>Parameter Type:</strong></td><td>Range (2 — 8)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4005</td><td><strong>Unit:</strong></td><td>V</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 9.7.2 Excitation Frequency

Set the excitation frequency according to the specifications of the connected resolver.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>5000</td><td><strong>Parameter Type:</strong></td><td>Range (2000 — 20000)</td></tr>
</table>
</div>

<span id="page-66"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Parameter Number:</strong></td><td>4004</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 9.7.3 Number of Pole Pairs

Set the number of pole pairs of the connected resolver.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1</td><td><strong>Parameter Type:</strong></td><td>Range (1 — 255)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4003</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 9.7.4 Tranformation Ratio

Set the transformation ratio according to the specification of the connected resolver.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0.5</td><td><strong>Parameter Type:</strong></td><td>Range (0.1 — 2)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4096</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## 5.8.7 Linear Encoder Settings (Menu Index 9.8)

#### P 9.8.1 Distance per Motor Revolution for Device 1

Set the linear distance per motor revolution.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0.000001</td><td><strong>Parameter Type:</strong></td><td>Range (-10000000 — 10000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4112</td><td><strong>Unit:</strong></td><td>mm</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 9.8.2 Absolute Encoder Data Length

Set the number of data bits representing the absolute linear position.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>25</td><td><strong>Parameter Type:</strong></td><td>Range (1 — 64)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4118</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 9.8.3 Absolute Encoder Resolution

Set the resolution of the linear position in position units/bit.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0.000001</td><td><strong>Parameter Type:</strong></td><td>Range (0.000001 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4119</td><td><strong>Unit:</strong></td><td>mm</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 9.8.4 Incremental Encoder Range for Device 1

Set the measurement range for the linear encoder.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0.000000001</td><td><strong>Parameter Type:</strong></td><td>Range (0.000000001 — 10000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4114</td><td><strong>Unit:</strong></td><td>m</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

![](../_img/p0066-20.png){width=701px}

<span id="page-67"></span>

#### P 9.8.5 Incremental Encoder Pulse Width for Device 1

Set the pulse width of the linear incremental/SinCos encoder.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0.000001</td><td><strong>Parameter Type:</strong></td><td>Range (0.000001 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4116</td><td><strong>Unit:</strong></td><td>mm</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 9.8.6 Distance per Motor Revolution for Device 2

Set the linear distance per motor revolution.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0.000001</td><td><strong>Parameter Type:</strong></td><td>Range (-10000000 — 10000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4113</td><td><strong>Unit:</strong></td><td>mm</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 9.8.7 Incremental Encoder Range for Device 2

Set the measurement range for the linear encoder.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0.000000001</td><td><strong>Parameter Type:</strong></td><td>Range (0.000000001 — 10000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4115</td><td><strong>Unit:</strong></td><td>m</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 9.8.8 Incremental Encoder Pulse Width for Device 2

Set the pulse width of the linear incremental/SinCos encoder.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0.000001</td><td><strong>Parameter Type:</strong></td><td>Range (0.000001 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4117</td><td><strong>Unit:</strong></td><td>mm</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

<span id="page-68"></span>
