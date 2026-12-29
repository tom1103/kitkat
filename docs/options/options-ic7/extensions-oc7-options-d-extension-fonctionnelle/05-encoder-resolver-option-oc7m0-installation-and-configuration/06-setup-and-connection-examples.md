# 5.6 Setup and Connection Examples

## 5.6.1 Virtual Encoder Output

Virtual encoder output can represent position values such as Virtual Master, Demanded, or Actual Position provided by the drive. The output is scaled by parameter 9.5.2 Resolution Channel 2 which represents 1 motor rotation.

IMPORTANT: Virtual encoder output is supported only in the _Motion_ application software for iC7-Automation.

**Table 14: Parameters for Virtual Encoder Output**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter</strong></th><th><strong>Setting</strong></th></tr>
<tr><td>9.4.3 Interface Configuration Device 1</td><td>Select [0] Disabled.</td></tr>
<tr><td>9.4.6 Interface Configuration Device 2</td><td>Select [6] Virtual Out to represent the position of the source selected in parameter 5.16.2.4 Virtual Output Source Selection.<sup>(1)</sup></td></tr>
<tr><td>9.5.2 Resolution Channel 2</td><td>Set the number of pulses per revolution of the virtual encoder representing 1 rotation of device 1 or the motor.</td></tr>
</table>
</div>

_1) [For more information on the parameter, see iC7 Series Motion Application Guide (danfoss.com).](https://assets.danfoss.com/documents/latest/596775/AB318753549016en-010801.pdf)_

<span id="page-23"></span>

![](../_img/p0023-01.png){width=474px}

![](../_img/p0023-02.png){width=9px}

**Figure 6: Wiring Configuration for Virtual Encoder Output**

1 Controller

## 5.6.2 Incremental Encoder

With TTL and HTL incremental encoders, the actual position is 0 after power-up, and encoder pulses are counted to increment or decrement the actual position. For improved resolution with TTL and HTL encoders, both the positive and negative edge of A and B pulses are detected giving 4 quad counts per encoder pulse.

**Table 15: Parameters for Incremental Encoder**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter</strong></th><th><strong>Setting</strong></th></tr>
<tr><td>9.4.1 Encoder Supply Voltage</td><td>Set the appropriate supply voltage.<br><strong>NOTICE</strong><br>Voltage can be up to 24 V. Setting the voltage too high can damage the connected encoder.</td></tr>
<tr><td>9.4.3 Interface Configuration for Device 1</td><td>Select according to the type of connected encoder:<br>[1] 2 track incremental A,B<br>[3] 3 track incremental A,B,Z</td></tr>
<tr><td>9.5.1 Resolution Channel 1</td><td>Set the resolution of the encoder in pulses per revolution.</td></tr>
</table>
</div>

<span id="page-24"></span>

![](../_img/p0024-01.png){width=682px}

**Figure 7: Wiring Configuration for Incremental Encoder, 2 Differential Tracks (TTL, HTL)**

![](../_img/p0024-03.png){width=696px}

**Figure 8: Wiring Configuration for Incremental Encoder, 2 Single Tracks (TTL, HTL)**

![](../_img/p0024-05.png){width=696px}

<span id="page-25"></span>

![](../_img/p0025-01.png){width=472px}

![](../_img/p0025-02.png){width=11px}

**Figure 9: Wiring Configuration for Incremental Encoder, 3 Differential Tracks (TTL, HTL)**

![](../_img/p0025-04.png){width=696px}

**Figure 10: Wiring Configuration for Incremental Encoder, 3 Single Tracks (TTL, HTL)**

![](../_img/p0025-06.png){width=696px}

<span id="page-26"></span>

## 5.6.3 Two Incremental Encoders

It is possible to connect 2 2-track incremental encoders where channel 1 (A, B) supports TTL and HTL, and channel 2 (Z, D) supports only TTL.

**Table 16: Parameters for 2 Incremental Encoders**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter</strong></th><th><strong>Setting</strong></th></tr>
<tr><td>9.4.1 Encoder Supply Voltage</td><td>Set the appropriate supply voltage. If the power requirement exceeds the maximum power of the internal supply, the 2nd encoder may require an external supply.<br><strong>NOTICE</strong><br>Voltage can be up to 24 V. Setting the voltage too high can damage the connected encoder.</td></tr>
<tr><td>9.4.3 Interface Configuration for Device 1</td><td>Select [1] 2 track incremental A,B.</td></tr>
<tr><td>9.4.6 Interface Configuration for Device 2</td><td>Select [1] 2 track incremental.</td></tr>
<tr><td>9.5.1 Resolution Channel 1</td><td>Set the resolution of the encoder connected to A and B in pulses per revolution.</td></tr>
<tr><td>9.5.2 Resolution Channel 2</td><td>Set the resolution of the encoder connected to Z and D in pulses per revolution.</td></tr>
</table>
</div>

![](../_img/p0026-05.png){width=682px}

**Figure 11: Wiring Configuration for 2 Incremental Encoders**

![](../_img/p0026-07.png){width=696px}

## 5.6.4 Incremental Encoder with Virtual Output as Device 2

The encoder output as device 2 represents the position of device 1, the virtual master, or position values such as Demanded or Actual Position provided by the drive. The output is scaled by parameter 9.5.2 Resolution Channel 2 which represents 1 rotation of device 1 or 1 motor rotation for other position values.

<span id="page-27"></span>

**Table 17: Parameters for Incremental Encoder with Virtual Output as Device 2**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter</strong></th><th><strong>Setting</strong></th></tr>
<tr><td>9.4.1 Encoder Supply Voltage</td><td>Set the appropriate voltage for the connected encoder.</td></tr>
<tr><td>9.4.3 Interface Configuration for Device 1</td><td>Select [1] 2 track incremental A,B.</td></tr>
<tr><td>9.4.6 Interface Configuration for Device 2</td><td>Select 1 of the following options:<br>[4] Device 1 Out to represent the position of the encoder or resolver connected as device 1.<br>[6] Virtual Out to represent the position of the source selected in parameter 5.16.2.4 Virtual Output Source Selection<sup>(1)</sup>.</td></tr>
<tr><td>9.5.1 Resolution Channel 1</td><td>Set the resolution of the encoder in pulses per revolution.</td></tr>
<tr><td>9.5.2 Resolution Channel 2</td><td>Set the number of pulses per revolution of the virtual encoder representing 1 rotation of device 1 or the motor.</td></tr>
</table>
</div>

_1) For more information on the parameter, see iC7 Series Motion Application Guide._

![](../_img/p0027-04.png){width=682px}

**Figure 12: Wiring Configuration for Incremental Encoder with Virtual Output as Device 2**

![](../_img/p0027-06.png){width=696px}

## 5.6.5 Resolver

With a resolver, the actual position is set to the absolute value within 1 resolver pole pair based on the analog value of the sine and cosine signals. With a 2-pole resolver, this corresponds to the absolute position within 1 resolver revolution.

**Table 18: Parameters for Resolver**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter</strong></th><th><strong>Setting</strong></th></tr>
<tr><td>9.4.3 Interface Configuration for Device 1</td><td>Select [7] Resolver A,B.</td></tr>
<tr><td>9.7.1 Excitation Voltage</td><td>Set the excitation voltage according to the resolver specifications.</td></tr>
</table>
</div>

<span id="page-28"></span>

**Table 18: Parameters for Resolver -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter</strong></th><th><strong>Setting</strong></th></tr>
<tr><td>9.7.2 Excitation Frequency</td><td>Set the excitation frequency according to the resolver specifications.</td></tr>
<tr><td>9.7.3 Number of Pole Pairs</td><td>Set the number of poles for the connected resolver.</td></tr>
<tr><td>9.7.4 Transformation Ratio</td><td>Set according to the resolver specifications. The transformation ratio is used for verifica-tion of the voltage level of the resolver signals.</td></tr>
</table>
</div>

![](../_img/p0028-03.png){width=476px}

![](../_img/p0028-04.png){width=10px}

**Figure 13: Wiring Configuration for Resolver**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>1</td><td>Resolver</td></tr>
</table>
</div>

## 5.6.6 Resolver with Virtual Output as Device 2

The encoder output as device 2 represents the position of device 1 or position values such as Virtual Master, Demanded, or Actual Position provided by the drive. The output is scaled by parameter 9.5.2 Resolution Channel 2 which represents 1 rotation of device 1, or 1 motor rotation for other position values.

**Table 19: Parameters for Resolver with Virtual Output as Device 2**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter</strong></th><th><strong>Setting</strong></th></tr>
<tr><td>9.4.3 Interface Configuration for Device 1</td><td>Select [7] Resolver A,B.</td></tr>
<tr><td>9.4.6 Interface Configuration for Device 2</td><td>Select 1 of the following options:<br>[4] Device 1 Out to represent the position of the encoder or resolver connected as device 1.<br>[6] Virtual Out to represent the position of the source selected in parameter 5.16.2.4 Virtual Output Source Selection<sup>(1)</sup>.</td></tr>
<tr><td>9.5.2 Resolution Channel 2</td><td>Set the required number of pulses for the encoder output representing 1 rotation of the resolver.</td></tr>
</table>
</div>

<span id="page-29"></span>

**Table 19: Parameters for Resolver with Virtual Output as Device 2 -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter</strong></th><th><strong>Setting</strong></th></tr>
<tr><td>9.7.1 Excitation Voltage</td><td>Set the excitation voltage according to the resolver specifications.</td></tr>
<tr><td>9.7.2 Excitation Frequency</td><td>Set the excitation frequency according to the resolver specifications.</td></tr>
<tr><td>9.7.3 Number of Pole Pairs</td><td>Set the number of poles for the connected resolver.</td></tr>
<tr><td>9.4.7 Transformation Ratio</td><td>Set according to the resolver specifications. The transformation ratio is used for verifica-tion of the voltage level of the resolver signals.</td></tr>
</table>
</div>

_1) For more information on the parameter, see iC7 Series Motion Application Guide._

![](../_img/p0029-04.png){width=682px}

**Figure 14: Wiring Configuration for Resolver with Mirror Out**

![](../_img/p0029-06.png){width=696px}

## 5.6.7 Resolver and Incremental (TTL) Encoder

This example uses a resolver on A and B as channel 1 and a 2-track incremental TTL encoder on Z and D as channel 2. The internal supply of the option is used for resolver excitation. The encoder supply (pin 17) is inactive, so the incremental encoder must be supplied by an external power source.

**Table 20: Parameters for Resolver and Incremental (TTL) Encoder**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter</strong></th><th><strong>Setting</strong></th></tr>
<tr><td>9.4.3 Interface Configuration for Device 1</td><td>Select [7] Resolver A,B.</td></tr>
<tr><td>9.4.6 Interface Configuration for Device 2</td><td>Select [1] 2 track incremental.</td></tr>
<tr><td>9.5.2 Resolution Channel 2</td><td>Set the resolution of the encoder connected to Z and D in pulses per revolution.</td></tr>
<tr><td>9.7.1 Excitation Voltage</td><td>Set the excitation voltage according to the resolver specifications.</td></tr>
<tr><td>9.7.2 Excitation Frequency</td><td>Set the resolver excitation frequency according to the resolver specifications.</td></tr>
</table>
</div>

<span id="page-30"></span>

**Table 20: Parameters for Resolver and Incremental (TTL) Encoder -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter</strong></th><th><strong>Setting</strong></th></tr>
<tr><td>9.7.3 Number of Pole Pairs</td><td>Set the number of pole pairs for the connected resolver.</td></tr>
<tr><td>9.4.7 Transformation Ratio</td><td>Set according to the resolver specifications. The transformation ratio is used for verifica-tion of the voltage level of the resolver signals.</td></tr>
</table>
</div>

![](../_img/p0030-03.png){width=643px}

**Figure 15: Wiring Configuration for Resolver and Incremental (TTL) Encoder**

![](../_img/p0030-05.png){width=696px}

## 5.6.8 SinCos Encoder

This example shows the connection of a SinCos encoder on A and B as channel 1.

**Table 21: Parameters for SinCos Encoder**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter</strong></th><th><strong>Setting</strong></th></tr>
<tr><td>9.4.1 Encoder Supply Voltage</td><td>Set the appropriate supply voltage.<br><strong>NOTICE</strong><br>Voltage can be up to 24 V. Setting the voltage too high can damage the connected encoder.</td></tr>
<tr><td>9.4.3 Interface Configuration for Device 1</td><td>Select [10] SinCos A,B.</td></tr>
<tr><td>9.5.1 Resolution Device 1</td><td>Set the resolution of the encoder in pulses per revolution.</td></tr>
</table>
</div>

<span id="page-31"></span>

![](../_img/p0031-01.png){width=474px}

![](../_img/p0031-02.png){width=10px}

**Figure 16: Wiring Configuration for SinCos Encoder**

## 1 SinCos encoder

## 5.6.9 SinCos and Incremental (TTL) Encoder

This example shows the connection of a SinCos encoder on A and B as channel 1, and a 2 track incremental TTL encoder on Z and D as channel 2.

**Table 22: Parameters for SinCos and Incremental (TTL) Encoder**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter</strong></th><th><strong>Setting</strong></th></tr>
<tr><td>9.4.1 Encoder Supply Voltage</td><td>Set the appropriate voltage for 1 or more connected encoders. An external power supply might be needed if the power requirement exceeds the maximum power of the encoder supply (pin 17) or if the 2 encoders require different supply voltage.</td></tr>
<tr><td>9.4.3 Interface Configuration for Device 1</td><td>Select [10] SinCos A,B.</td></tr>
<tr><td>9.4.6 Interface Configuration for Device 2</td><td>Select [1] 2 track incremental.</td></tr>
<tr><td>9.5.1 Resolution Channel 1</td><td>Set the resolution of the SinCos encoder connected to A and B in pulses per revolution.</td></tr>
<tr><td>9.5.2 Resolution Channel 2</td><td>Set the resolution of the TTL encoder connected to Z and D in pulses per revolution.</td></tr>
</table>
</div>

<span id="page-32"></span>

![](../_img/p0032-01.png){width=682px}

**Figure 17: Wiring Configuration for SinCos and Incremental (TTL) Encoder**

![](../_img/p0032-03.png){width=696px}

## 5.6.10 SinCos Encoder with Virtual Output as Device 2

The encoder output as device 2 represents the position of device 1 or position values such as Virtual Master, Demanded, or Actual Position provided by the drive. The output is scaled by parameter 9.5.2 Resolution Channel 2 which represents 1 rotation of device 1, or 1 motor rotation for other position values.

**Table 23: Parameters for SinCos Encoder with Virtual Output as Device 2**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter</strong></th><th><strong>Setting</strong></th></tr>
<tr><td>9.4.1 Encoder Supply Voltage</td><td>Set the appropriate voltage for the connected encoder.</td></tr>
<tr><td>9.4.3 Interface Configuration for Device 1</td><td>Select [10] SinCos A, B.</td></tr>
<tr><td>9.4.6 Interface Configuration for Device 2</td><td>Select 1 of the following options:<br>[4] Device 1 Out to represent the position of the encoder or resolver connected as device 1.<br>[6] Virtual Out to represent the position of the source selected in parameter 5.16.2.4 Virtual Output Source Selection<sup>(1)</sup>.</td></tr>
<tr><td>9.5.1 Resolution Channel 1</td><td>Set the resolution of the encoder in pulses per revolution.</td></tr>
<tr><td>9.5.2 Resolution Channel 2</td><td>Set the number of pulses per revolution of the virtual encoder representing 1 rotation of Device 1 or the motor.</td></tr>
</table>
</div>

<span id="page-33"></span>

![](../_img/p0033-01.png){width=643px}

**Figure 18: Wiring Configuration for SinCos Encoder with Virtual Output as Device 2**

![](../_img/p0033-03.png){width=696px}

## 5.6.11 SSI Encoder

The absolute position is read from the encoder and used to set the actual position after power-up.

**Table 24: Parameters for SSI Encoder**

![](../_img/p0033-07.png){width=698px}

<span id="page-34"></span>

![](../_img/p0034-01.png){width=498px}

![](../_img/p0034-02.png){width=11px}

**Figure 19: Wiring Configuration for 2-Track SSI Encoder**

## 1 SSI encoder

## 5.6.12 SSI and Resolver

This example shows the connection of an SSI encoder on Z and D as channel 1, and a resolver on A and B as channel 2. The internal supply of the option is used for resolver excitation. The encoder supply (pin 17) is inactive, so the SSI encoder must be supplied by an external power source.

**Table 25: Parameters for SSI and Resolver**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter</strong></th><th><strong>Setting</strong></th></tr>
<tr><td>9.4.3 Interface Configuration for Device 1</td><td>Select [17] SSI Z,D.</td></tr>
<tr><td>9.4.6 Interface Configuration for Device 2</td><td>Select [7] Resolver A,B.</td></tr>
<tr><td>9.6.1 Singleturn Resolution</td><td>Set the number of bits used for 1 revolution of the connected SSI encoder.</td></tr>
<tr><td>9.6.2 Multiturn Resolution</td><td>Set the number of bits used for counting the revolutions of the connected SSI encoder.</td></tr>
<tr><td>9.6.4 SSI Data Format</td><td>Select the data format of the connected SSI encoder.</td></tr>
<tr><td>9.6.5 BiSS/SSI Clock Rate</td><td>Select the clock rate according to the specifications of the connected SSI encoder.</td></tr>
<tr><td>9.7.1 Excitation Voltage</td><td>Set the excitation voltage according to the specifications of the connected resolver.</td></tr>
<tr><td>9.7.2 Excitation Frequency</td><td>Set the resolver excitation frequency according to the specifications of the connected re-solver.</td></tr>
<tr><td>9.7.3 Number of Pole Pairs</td><td>Set the number of pole pairs of the connected resolver.</td></tr>
</table>
</div>

<span id="page-35"></span>

![](../_img/p0035-01.png){width=643px}

**Figure 20: Wiring Configuration for SSI and Resolver**

![](../_img/p0035-03.png){width=696px}

## 5.6.13 SSI and Incremental (TTL or HTL) or SinCos Encoder

This example shows the connection of an SSI encoder on Z and D as channel 1, and a 2-track incremental encoder or SinCos encoder on A and B as channel 2. An external supply may be needed if the power requirement exceeds the maximum power of the encoder supply (pin 17), or if the 2 encoders require different supply voltages.

**Table 26: Parameters for SSI and Incremental (TTL or HTL) or SinCos Encoder**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter</strong></th><th><strong>Setting</strong></th></tr>
<tr><td>9.4.1 Encoder Supply Voltage</td><td>Set the appropriate voltage.</td></tr>
<tr><td>9.4.3 Interface Configuration for Device 1</td><td>Select [17] SSI Z,D.</td></tr>
<tr><td>9.4.6 Interface Configuration for Device 2</td><td>Select 1 of the following options:<br>[1] 2 track incremental<br>[10] SinCos A,B</td></tr>
<tr><td>9.5.2 Resolution Channel 2</td><td>Set the resolution of the incremental or SinCos encoder connected to A and B in pulses per revolution.</td></tr>
<tr><td>9.6.1 Singleturn Resolution</td><td>Set the number of bits used for 1 revolution of the connected SSI encoder.</td></tr>
<tr><td>9.6.2 Multiturn Resolution</td><td>Set the number of bits used for counting the revolutions of the connected SSI encoder.</td></tr>
<tr><td>9.6.4 SSI Data Format</td><td>Select the data format of the connected SSI encoder.</td></tr>
<tr><td>9.6.5 BiSS/SSI Clock Rate</td><td>Select the clock rate according to the SSI encoder specifications.</td></tr>
</table>
</div>

<span id="page-36"></span>

![](../_img/p0036-01.png){width=682px}

**Figure 21: Wiring Configuration for SSI and Incremental (TTL or HTL) or SinCos Encoder**

![](../_img/p0036-03.png){width=696px}

## 5.6.14 SSI Encoder with Virtual Output as Device 2

The encoder output as device 2 represents the position of device 1 or position values such as Virtual Master, Demanded, or Actual Position provided by the drive. The output is scaled by parameter 9.5.2 Resolution Channel 2 which represents 1 rotation of device 1, or 1 motor rotation for other position values.

**Table 27: Parameters for SSI Encoder with Virtual Output as Device 2**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter</strong></th><th><strong>Setting</strong></th></tr>
<tr><td>9.4.1 Encoder Supply Voltage</td><td>Set the appropriate voltage for the connected encoder.</td></tr>
<tr><td>9.4.3 Interface Configuration for Device 1</td><td>Select [17] SSI Z,D.</td></tr>
<tr><td>9.4.6 Interface Configuration for Device 2</td><td>Select 1 of the following options:<br>• [4] Device 1 Out to represent the position of the encoder or resolver connected as device 1.<br>• [6] Virtual Out to represent the position of the source selected in parameter<br>5.16.2.4 Virtual Output Source Selection<sup>(1)</sup>.</td></tr>
<tr><td>9.5.2 Resolution Channel 2</td><td>Set the number of pulses per revolution of the virtual encoder representing 1 rotation of device 1 or the motor.</td></tr>
<tr><td>9.6.1 Singleturn Resolution</td><td>Set the number of bits used for 1 revolution of the connected SSI encoder.</td></tr>
<tr><td>9.6.2 Multiturn Resolution</td><td>Set the number of bits used for counting the revolutions of the connected SSI encoder.</td></tr>
<tr><td>9.6.4 SSI Data Format</td><td>Select the data format of the connected SSI encoder.</td></tr>
<tr><td>9.6.5 BiSS/SSI Clock Rate</td><td>Select the clock rate according to the specifications of the connected SSI encoder.</td></tr>
</table>
</div>

<span id="page-37"></span>

![](../_img/p0037-01.png){width=682px}

**Figure 22: Wiring Configuration for SSI Encoder with Virtual output as Device 2**

![](../_img/p0037-03.png){width=696px}

## 5.6.15 SSI Encoder with Incremental or SinCos Track

This example shows the connection of an SSI encoder with incremental (TTL, HTL) or SinCos track on Z and D, and A and B as channel 1. The absolute position is read from the encoder and used as the actual position. The incremental/SinCos track is used to compensate for communication delay and too few absolute position readings due to communication speed.

**Table 28: Parameters for SSI Encoder with Incremental or SinCos Track**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter</strong></th><th><strong>Setting</strong></th></tr>
<tr><td>9.4.1 Encoder Supply Voltage</td><td>Set the appropriate voltage.<br><strong>NOTICE</strong><br>Voltage can be up to 24 V. Setting the voltage too high can damage the connected encoder.</td></tr>
<tr><td>9.4.3 Interface Configuration for Device 1</td><td>Select 1 of the following options:<br>[33] SSI with 2 track incremental Z,D,A,B<br>[34] SSI with SinCos Z,D,A,B</td></tr>
<tr><td>9.5.1 Resolution Channel 1</td><td>Set the resolution of the incremental or SinCos encoder connected to A and B in pulses per revolution.</td></tr>
<tr><td>9.6.1 Singleturn Resolution</td><td>Set the number of bits used for 1 revolution of the connected SSI encoder.</td></tr>
<tr><td>9.6.2 Multiturn Resolution</td><td>Set the number of bits used for counting the revolutions of the connected SSI encoder.</td></tr>
<tr><td>9.6.4 SSI Data Format</td><td>Select the data format of the connected SSI encoder.</td></tr>
<tr><td>9.6.5 BiSS/SSI Clock Rate</td><td>Select the clock rate according to the SSI encoder specifications.</td></tr>
</table>
</div>

<span id="page-38"></span>

![](../_img/p0038-01.png){width=682px}

**Figure 23: Wiring Configuration for SSI Encoder with Incremental or SinCos Track**

1 Encoder

## 5.6.16 EnDat Encoder

The absolute position is read from the encoder and used to set the actual position after power-up.

**Table 29: Parameters for EnDat Encoder**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter</strong></th><th><strong>Setting</strong></th></tr>
<tr><td>9.4.1 Encoder Supply Voltage</td><td>Set the appropriate supply voltage.<br><strong>NOTICE</strong><br>Voltage can be up to 24 V. Setting the voltage too high can damage the connected encoder.</td></tr>
<tr><td>9.4.3 Interface Configuration for Device 1</td><td>Select [22] EnDat Z,D.</td></tr>
<tr><td>9.6.1 Singleturn Resolution</td><td>Set the number of bits used for 1 revolution.</td></tr>
<tr><td>9.6.2 Multiturn Resolution</td><td>Set the number of bits used for the revolution count.</td></tr>
<tr><td>9.6.3 EnDat Clock Rate</td><td>Set the rate for the clock signal according to the encoder specifications.</td></tr>
</table>
</div>

<span id="page-39"></span>

![](../_img/p0039-01.png){width=498px}

![](../_img/p0039-02.png){width=11px}

**Figure 24: Wiring Configuration for 2-Track EnDat Encoder**

1 EnDat encoder

## 5.6.17 EnDat and Resolver

This example shows the connection of an EnDat encoder on Z and D as channel 1, and a resolver on A and B as channel 2. The internal supply of the option is used for resolver excitation. The encoder supply (pin 17) is inactive, so the SSI encoder must be supplied by an external power source.

**Table 30: Parameters for EnDat and Resolver**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter</strong></th><th><strong>Setting</strong></th></tr>
<tr><td>9.4.3 Interface Configuration for Device 1</td><td>Select [22] EnDat Z,D.</td></tr>
<tr><td>9.4.6 Interface Configuration for Device 2</td><td>Select [7] Resolver A,B.</td></tr>
<tr><td>9.6.1 Singleturn Resolution</td><td>Set the number of bits used for 1 revolution of the connected EnDat encoder.</td></tr>
<tr><td>9.6.2 Multiturn Resolution</td><td>Set the number of bits used for counting the revolutions of the connected EnDat en-coder.</td></tr>
<tr><td>9.6.3 EnDat Clock Rate</td><td>Select the clock rate according to the specifications of the connected EnDat encoder.</td></tr>
<tr><td>9.7.1 Excitation Voltage</td><td>Set the excitation voltage according to the specifications of the connected resolver.</td></tr>
<tr><td>9.7.2 Excitation Frequency</td><td>Set the resolver excitation frequency according to the specifications of the connected re-solver.</td></tr>
<tr><td>9.7.3 Number of Pole Pairs</td><td>Set the number of pole pairs of the connected resolver.</td></tr>
</table>
</div>

<span id="page-40"></span>

![](../_img/p0040-01.png){width=643px}

**Figure 25: Wiring Configuration for EnDat and Resolver**

![](../_img/p0040-03.png){width=696px}

## 5.6.18 EnDat and Incremental (TTL or HTL) or SinCos Encoder

This example shows the connection of an EnDat encoder on Z and D as channel 1, and a 2-track incremental encoder or SinCos encoder on A and B as channel 2. An external supply may be needed if the power requirement exceeds the maximum power of the encoder supply (pin 17), or if the 2 encoders require different supply voltage.

**Table 31: Parameters for EnDat and Incremental (TTL or HTL) or SinCos Encoder**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter</strong></th><th><strong>Setting</strong></th></tr>
<tr><td>9.4.1 Encoder Supply Voltage</td><td>Set the appropriate voltage.<br><strong>NOTICE</strong><br>Voltage can be up to 24 V. Setting the voltage too high can damage the connected encoder.</td></tr>
<tr><td>9.4.3 Interface Configuration for Device 1</td><td>Select [22] EnDat Z,D.</td></tr>
<tr><td>9.4.6 Interface Configuration for Device 2</td><td>Select 1 of the following options:<br>[1] 2 track incremental<br>[10] SinCos A,B</td></tr>
<tr><td>9.5.2 Resolution Channel 2</td><td>Set the resolution of the incremental or SinCos encoder connected to A and B in pulses per revolution.</td></tr>
<tr><td>9.6.1 Singleturn Resolution</td><td>Set the number of bits used for 1 revolution of the connected EnDat encoder.</td></tr>
</table>
</div>

<span id="page-41"></span>

**Table 31: Parameters for EnDat and Incremental (TTL or HTL) or SinCos Encoder -** (continued)

![](../_img/p0041-02.png){width=698px}

**Figure 26: EnDat and Incremental (TTL or HTL) or SinCos Encoder**

![](../_img/p0041-04.png){width=696px}

## 5.6.19 EnDat Encoder with Virtual Output as Device 2

The encoder output as device 2 represents the position of device 1 or position values such as Virtual Master, Demanded, or Actual Position provided by the drive. The output is scaled by parameter 9.5.2 Resolution Channel 2 which represents 1 rotation of device 1, or 1 motor rotation for other position values.

**Table 32: Parameter Settings for EnDat Encoder with Virtual Output as Device 2**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter</strong></th><th><strong>Setting</strong></th></tr>
<tr><td>9.4.1 Encoder Supply Voltage</td><td>Set the appropriate voltage for the connected encoder.</td></tr>
<tr><td>9.4.3 Interface Configuration for Device 1</td><td>Select [22] EnDat Z,D.</td></tr>
<tr><td>9.4.6 Interface Configuration for Device 2</td><td>Select 1 of the following options:<br>[4] Device 1 Out to represent the position of the encoder or resolver connected as device 1.<br>[6] Virtual Out to represent the position of the source selected in parameter 5.16.2.4 Virtual Output Source Selection<sup>(1)</sup>.</td></tr>
</table>
</div>

<span id="page-42"></span>

**Table 32: Parameter Settings for EnDat Encoder with Virtual Output as Device 2 -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter</strong></th><th><strong>Setting</strong></th></tr>
<tr><td>9.5.2 Resolution Channel 2</td><td>Set the number of pulses per revolution of the virtual encoder representing 1 rotation of device 1 or the motor.</td></tr>
<tr><td>9.6.1 Singleturn Resolution</td><td>Set the number of bits used for 1 revolution of the connected SSI encoder.</td></tr>
<tr><td>9.6.2 Multiturn Resolution</td><td>Set the number of bits used for counting the revolutions of the connected SSI encoder.</td></tr>
</table>
</div>

_1) For more information on the parameter, see iC7 Series Motion Application Guide._

![](../_img/p0042-04.png){width=682px}

**Figure 27: Wiring Configuration for EnDat Encoder with Virtual Output as Device 2**

![](../_img/p0042-06.png){width=696px}

## 5.6.20 EnDat with Incremental or SinCos Track

This example shows the connection of an SSI encoder with incremental (TTL, HTL) or SinCos track on Z and D, and A and B as channel 1. The absolute position is read from the encoder and used as the actual position. The incremental or SinCos track is used to compensate for communication delay and too few absolute position readings due to communication speed.

<span id="page-43"></span>

**Table 33: Parameters for EnDat with Incremental or SinCos Track**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter</strong></th><th><strong>Setting</strong></th></tr>
<tr><td>9.4.1 Encoder Supply Voltage</td><td>Set the appropriate voltage for the connected encoder.<br><strong>NOTICE</strong><br>Voltage can be up to 24 V. Setting the voltage too high can damage the connected encoder.</td></tr>
<tr><td>9.4.3 Interface Configuration for Device 1</td><td>Select 1 of the following options:<br>[21] EnDat with 2 track incremental Z,D,A,B<br>[20] EnDat with SinCos Z,D,A,B</td></tr>
<tr><td>9.5.1 Resolution Channel 1</td><td>Set the resolution of the incremental/SinCos track connected to A and B in pulses per rev-olution.</td></tr>
<tr><td>9.6.1 Singleturn Resolution</td><td>Set the number of bits used for 1 revolution of the connected EnDat encoder.</td></tr>
<tr><td>9.6.2 Multiturn Resolution</td><td>Set the number of bits used for counting the revolutions of the connected EnDat en-coder.</td></tr>
<tr><td>9.6.3 EnDat Clock Rate</td><td>Select the clock rate according to the specifications of the connected EnDat encoder.</td></tr>
</table>
</div>

![](../_img/p0043-03.png){width=583px}

**Figure 28: Wiring Configuration for EnDat with Incremental or SinCos Track**

## 1 EnDat encoder

## 5.6.21 HIPERFACE®

This example shows the connection of a dual-channel HIPERFACE® with data channel on D, and SinCos channel on A and B.

<span id="page-44"></span>

**Table 34: Parameters for HIPERFACE®**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter</strong></th><th><strong>Setting</strong></th></tr>
<tr><td>9.4.1 Encoder Supply Voltage</td><td>Set the appropriate voltage.<br><strong>NOTICE</strong><br>Voltage can be up to 24 V. Setting the voltage too high can damage the connected encoder.</td></tr>
<tr><td>9.4.3 Interface Configuration for Device 1</td><td>Select [25] HIPERFACE A,B,D.</td></tr>
<tr><td>9.6.1 Singleturn Resolution</td><td>Set the number of bits used for 1 revolution of the connected HIPERFACE® encoder.</td></tr>
<tr><td>9.6.2 Multiturn Resolution</td><td>Set the number of bits used for counting the revolutions of the connected HIPERFACE® encoder.</td></tr>
<tr><td>9.6.6 HIPERFACE Baud Rate</td><td>Select the appropriate baud rate.</td></tr>
<tr><td>9.6.7 HIPERFACE Parity</td><td>Select the appropriate parity.</td></tr>
</table>
</div>

![](../_img/p0044-03.png){width=473px}

![](../_img/p0044-04.png){width=9px}

**Figure 29: Wiring Configuration for HIPERFACE®**

![](../_img/p0044-06.png){width=696px}

## 5.6.22 HIPERFACE DSL®

The absolute position is read from the encoder and used to set the actual position after power-up.

<span id="page-45"></span>

**Table 35: Parameters for HIPERFACE DSL®**

![](../_img/p0045-02.png){width=698px}

**Figure 30: Wiring Configuration for HIPERFACE DSL® Encoder**

1 HIPERFACE DSL® encoder

## 5.6.23 HIPERFACE DSL® and Incremental (TTL or HTL) or SinCos Encoder

This example shows the connection of a HIPERFACE DSL® encoder on D as channel/feedback device 1, and a 2-track or 3-track incremental encoder or SinCos encoder on A and B as channel/feedback device 2. The encoder supply (pin 17) is inactive, so the incremental or SinCos encoder must be supplied by an external power source.

**Table 36: Parameters for HIPERFACE DSL® and Incremental (TTL or HTL) or SinCos Encoder**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter</strong></th><th><strong>Setting</strong></th></tr>
<tr><td>9.4.3 Interface Configuration for Device 1</td><td>Select [26] HIPERFACE DSL D.</td></tr>
<tr><td>9.4.6 Interface Configuration for Device 2</td><td>Select 1 of the following options:<br>[1] 2 track incremental<br>[3] 3 track incremental A,B,Z<br>[10] SinCos A,B<br>[14] SinCos A,B,Z</td></tr>
<tr><td>9.5.2 Resolution Channel 2</td><td>Set the resolution of the incremental or SinCos encoder connected to A and B in pulses per revolution.</td></tr>
</table>
</div>

<span id="page-46"></span>

**Table 36: Parameters for HIPERFACE DSL® and Incremental (TTL or HTL) or SinCos Encoder -** (continued)

![](../_img/p0046-02.png){width=698px}

**Figure 31: Wiring Configuration for HIPERFACE DSL® and Incremental (TTL or HTL) or SinCos Encoder**

![](../_img/p0046-04.png){width=696px}

<span id="page-47"></span>

![](../_img/p0047-01.png){width=643px}

**Figure 32: Wiring Configuration for HIPERFACE DSL® and 3-track Incremental or SinCos Encoder**

![](../_img/p0047-03.png){width=696px}

## 5.6.24 HIPERFACE DSL® Encoder with Virtual Output as Device 2

The encoder output as device 2 represents the position of device 1 or position values such as Virtual Master, Demanded, or Actual Position provided by the drive. The output is scaled by parameter 9.5.2 Resolution Channel 2 which represents 1 rotation of device 1, or 1 motor rotation for other position values.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter</strong></th><th><strong>Setting</strong></th></tr>
<tr><td>9.4.3 Interface Configuration for Device 1</td><td>Select [26] HIPERFACE DSL D.</td></tr>
<tr><td>9.4.6 Interface Configuration for Device 2</td><td>Select 1 of the following options:<br>[4] Device 1 Out to represent the position of the encoder or resolver connected as device 1.<br>[6] Virtual Out to represent the position of the source selected in parameter 5.16.2.4 Virtual Output Source Selection<sup>(1)</sup>.</td></tr>
<tr><td>9.5.2 Resolution Channel 2</td><td>Set the number of pulses per revolution of the virtual encoder representing 1 rotation of device 1 or the motor.</td></tr>
<tr><td>9.6.1 Singleturn Resolution</td><td>Set the number of bits used for 1 revolution of the connected SSI encoder.</td></tr>
<tr><td>9.6.2 Multiturn Resolution</td><td>Set the number of bits used for counting the revolutions of the connected SSI encoder.</td></tr>
</table>
</div>

<span id="page-48"></span>

![](../_img/p0048-01.png){width=643px}

**Figure 33: Wiring Configuration for HIPERFACE DSL® Encoder with Virtual Output as Device 2**

![](../_img/p0048-03.png){width=696px}

## 5.6.25 BiSS Encoder

The absolute position is read from the encoder and used to set the actual position after power-up.

**Table 37: Parameters for BiSS Encoder**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter</strong></th><th><strong>Setting</strong></th></tr>
<tr><td>9.4.1 Encoder Supply Voltage</td><td>Set the appropriate supply voltage.<br><strong>NOTICE</strong><br>Voltage can be up to 24 V. Setting the voltage too high can damage the connected encoder.</td></tr>
<tr><td>9.4.3 Interface Configuration for Device 1</td><td>Select [29] BiSS Z,D.</td></tr>
<tr><td>9.6.1 Singleturn Resolution</td><td>Set the number of bits used for 1 revolution.</td></tr>
<tr><td>9.6.2 Multiturn Resolution</td><td>Set the number of bits used for the revolution count.</td></tr>
<tr><td>9.6.5 BiSS/SSI Clock Rate</td><td>Set the rate for the clock signal according to the encoder specifications.</td></tr>
</table>
</div>

<span id="page-49"></span>

![](../_img/p0049-01.png){width=498px}

![](../_img/p0049-02.png){width=11px}

**Figure 34: Wiring Configuration for 2-Track BiSS Encoder**

1 BiSS encoder

## 5.6.26 BiSS and Resolver

This example shows the connection of a BiSS encoder on Z and D as channel 1, and a resolver on A and B as channel 2. The internal supply of the option is used for resolver excitation. The encoder supply (pin 17) is inactive, so the BiSS encoder must be supplied by an external power source.

**Table 38: Parameters for BiSS and Resolver**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter</strong></th><th><strong>Setting</strong></th></tr>
<tr><td>9.4.3 Interface Configuration for Device 1</td><td>Select [29] BiSS Z,D.</td></tr>
<tr><td>9.4.6 Interface Configuration for Device 2</td><td>Select [7] Resolver A,B.</td></tr>
<tr><td>9.6.1 Singleturn Resolution</td><td>Set the number of bits used for 1 revolution of the connected BiSS encoder.</td></tr>
<tr><td>9.6.2 Multiturn Resolution</td><td>Set the number of bits used for counting the revolutions of the connected BiSS encoder.</td></tr>
<tr><td>9.6.5 BiSS/SSI Clock Rate</td><td>Select the clock rate according to the specifications of the connected BiSS encoder.</td></tr>
<tr><td>9.7.1 Excitation Voltage</td><td>Set the excitation voltage according to the specifications of the connected resolver.</td></tr>
<tr><td>9.7.2 Excitation Frequency</td><td>Set the resolver excitation frequency according to the specifications of the connected re-solver.</td></tr>
<tr><td>9.7.3 Number of Pole Pairs</td><td>Set the number of pole pairs of the connected resolver.</td></tr>
</table>
</div>

<span id="page-50"></span>

![](../_img/p0050-01.png){width=643px}

**Figure 35: Wiring Configuration for BiSS and Resolver**

![](../_img/p0050-03.png){width=696px}

## 5.6.27 BiSS and Incremental (TTL or HTL) or SinCos Encoder

This example shows the connection of a BiSS encoder on Z and D as channel/feedback device 1, and a 2-track incremental encoder or SinCos encoder on A and B as channel/feedback device 2. An external supply might be needed if the power requirement exceeds the maximum power of the encoder supply (pin 17), or if the 2 encoders require different supply voltages.

**Table 39: Parameters for BiSS and Incremental (TTL or HTL) or SinCos Encoder**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter</strong></th><th><strong>Setting</strong></th></tr>
<tr><td>9.4.1 Encoder Supply Voltage</td><td>Set the appropriate voltage.<br><strong>NOTICE</strong><br>Voltage can be up to 24 V. Setting the voltage too high can damage the connected encoder.</td></tr>
<tr><td>9.4.3 Interface Configuration for Device 1</td><td>Select [29] BiSS Z,D.</td></tr>
<tr><td>9.4.6 Interface Configuration for Device 2</td><td>Select 1 of the following options:<br>[1] 2 track incremental<br>[10] SinCos A,B</td></tr>
<tr><td>9.5.2 Resolution Channel 2</td><td>Set the resolution of the incremental or SinCos encoder connected to A and B in pulses per revolution.</td></tr>
<tr><td>9.6.1 Singleturn Resolution</td><td>Set the number of bits used for 1 revolution of the connected BiSS encoder.</td></tr>
</table>
</div>

<span id="page-51"></span>

**Table 39: Parameters for BiSS and Incremental (TTL or HTL) or SinCos Encoder -** (continued)

![](../_img/p0051-02.png){width=698px}

**Figure 36: Wiring Configuration for BiSS and Incremental (TTL or HTL) or SinCos Encoder**

![](../_img/p0051-04.png){width=696px}

## 5.6.28 BiSS Encoder with Virtual Output as Device 2

The encoder output as device 2 represents the position of device 1 or position values such as Virtual Master, Demanded, or Actual Position provided by the drive. The output is scaled by parameter 9.5.2 Resolution Channel 2 which represents 1 rotation of device 1, or 1 motor rotation for other position values.

**Table 40: Parameters for BiSS Encoder with Virtual Output as Device 2**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter</strong></th><th><strong>Setting</strong></th></tr>
<tr><td>9.4.1 Encoder Supply Voltage</td><td>Set the appropriate voltage for the connected encoder.</td></tr>
<tr><td>9.4.3 Interface Configuration for Device 1</td><td>Select [29] BiSS Z,D.</td></tr>
<tr><td>9.4.6 Interface Configuration for Device 2</td><td>Select 1 of the following options:<br>[4] Device 1 Out to represent the position of the encoder or resolver connected as device 1.<br>[6] Virtual Out to represent the position of the source selected in parameter<br>5.16.2.4 Virtual Output Source Selection<sup>(1)</sup>.</td></tr>
</table>
</div>

<span id="page-52"></span>

**Table 40: Parameters for BiSS Encoder with Virtual Output as Device 2 -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter</strong></th><th><strong>Setting</strong></th></tr>
<tr><td>9.5.2 Resolution Channel 2</td><td>Set the number of pulses per revolution of the virtual encoder representing 1 rotation of device 1 or the motor.</td></tr>
<tr><td>9.6.1 Singleturn Resolution</td><td>Set the number of bits used for 1 revolution of the connected SSI encoder.</td></tr>
<tr><td>9.6.2 Multiturn Resolution</td><td>Set the number of bits used for counting the revolutions of the connected SSI encoder.</td></tr>
<tr><td>9.6.5 BiSS/SSI Clock Rate</td><td>Select the clock rate according to the specifications of the connected SSI encoder.</td></tr>
</table>
</div>

_1) For more information on the parameter, see iC7 Series Motion Application Guide._

![](../_img/p0052-04.png){width=682px}

**Figure 37: Wiring Configuration for BiSS Encoder with Virtual Output as Device 2**

![](../_img/p0052-06.png){width=696px}

## 5.6.29 BiSS Encoder with Incremental or SinCos Track

This example shows the connection of a BiSS encoder with incremental (TTL, HTL) or SinCos track on Z and D, and A and B as channel 1. The absolute position is read from the encoder and used as the actual position. The incremental/SinCos track is used to compensate for communication delay and too few absolute position readings due to communication speed.

<span id="page-53"></span>

**Table 41: Parameters for BiSS Encoder with Incremental or SinCos Track**

![](../_img/p0053-02.png){width=698px}

![](../_img/p0053-03.png){width=583px}

![](../_img/p0053-04.png){width=8px}

**Figure 38: BiSS Encoder with Incremental or SinCos Track**

- 1 BiSS encoder
