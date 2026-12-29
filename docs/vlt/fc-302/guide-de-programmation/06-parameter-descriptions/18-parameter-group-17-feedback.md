# 6.18 Parameter Group 17- Feedback

## 6.18.1 17-0* Encoder Interface

### 17-00 Encoders Connected

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] One encoder</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

NOTE: This parameter is only available in FC 302 with IMC software version 48.3X or newer.

NOTE: This parameter is only available with VLT® Encoder Option MCB 102 version 4.00 or newer.

Select if 1 or 2 encoders are connected to MCB 102.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>One encoder</td><td>Only 1 encoder is connected. The encoder can be any of the supported encoder types.</td></tr>
<tr><td>[1]</td><td>Two encoders</td><td>Two encoders are connected. The encoders must be 1 incremental (TTL or SinCos) and 1 absolute (SSI or Endat) without incremental channel.</td></tr>
</table>
</div>

### 17-01 Standby Encoder

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] None</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
</table>
</div>

<span id="page-562"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Select the source for the standby encoder which will be used as feedback if the primary encoder fails.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>None</td><td>No standby encoder.</td></tr>
<tr><td>[1]</td><td>Standby encoder to T32/33</td><td>Standby encoder connected to terminals 32 and 33.</td></tr>
<tr><td>[2]</td><td>Standby encoder to T27/29</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.6X or newer.<br>Standby encoder connected to terminals 27 and 29.</td></tr>
</table>
</div>

## 6.18.2 17-1* Inc. Enc. Interface

NOTE: Do not use incremental encoders with PM motors. In a closed-loop control, consider absolute encoders or resolvers.

NOTE: These parameters cannot be adjusted while the motor is running.

This parameter group contains parameters for configuring the incremental interface of the VLT® Encoder Input MCB 102. Both the incremental and absolute interfaces are active at the same time.

### 17-10 Signal Type

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[1] RS422 (5V TTL)</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Select this parameter if 1 or 2 encoders are connected to MCB 102.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>None</td><td></td></tr>
<tr><td>[1]*</td><td>RS422 (5V TTL)</td><td></td></tr>
<tr><td>[2]</td><td>Sinosoidal 1Vpp</td><td></td></tr>
</table>
</div>

### 17-11 Resolution (PPR)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>1024</td><td><strong>Parameter type:</strong></td><td>Range, 10 - 16384</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Enter the number of pulses or periods per revolution (the incremental track).

<span id="page-563"></span>

## 6.18.3 17-2* Abs. Enc. Interface

This parameter group contains parameters for configuring the absolute interface of the VLT® Encoder Input MCB 102. Both the incremental and absolute interfaces are active at the same time.

### 17-20 Protocol Selection

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] None</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

NOTE: This parameter cannot be changed while the motor is running.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>None</td><td>Select [0] None if the feedback sensor is an incremental encoder only.</td></tr>
<tr><td>[1]</td><td>HIPERFACE</td><td>Select [1] HIPERFACE if the encoder is absolute only.</td></tr>
<tr><td>[2]</td><td>EnDat</td><td></td></tr>
<tr><td>[4]</td><td>SSI</td><td></td></tr>
<tr><td>[8]</td><td>Z pulse</td><td>Select 0 pulse as "absolute" track when using incremental encoder with 0 pulse.</td></tr>
</table>
</div>

### 17-21 Resolution (Positions/Rev)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 4 - 1073741824</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the resolution of the absolute encoder, that is the number of counts per revolution. The value depends on setting in parameter 17-20 Protocol Selection.

### 17-22 Multiturn Revolutions

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>1</td><td><strong>Parameter type:</strong></td><td>Range, 1 - 16777216</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Select the number of multi-turn revolutions. Select value 1 for single-turn type encoders.

### 17-24 SSI Data Length

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>13</td><td><strong>Parameter type:</strong></td><td>Range, 1 - 32</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Set the number of bits for the SSI telegram. Select 13 bits for singleturn encoders and 25 bits for multiturn encoders.

<span id="page-564"></span>

### 17-25 Clock Rate

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>260 kHz</td><td><strong>Parameter type:</strong></td><td>Range, 100 - 260 kHz</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index.</strong></td><td>3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Set the SSI clock rate. With long encoder cables, the clock rate must be reduced.

### 17-26 SSI Data Format

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Gray code</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Gray code</td><td></td></tr>
<tr><td>[1]</td><td>Binary code</td><td>Set the data format of the SSI data.</td></tr>
</table>
</div>

### 17-28 SSI Status Bits

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 8</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Set the number of status/error bits for the SSI telegram.

### 17-34 HIPERFACE Baudrate

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[4] 9600</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

NOTE: This parameter cannot be adjusted while the motor is running.

Select the baud rate of the attached encoder. The parameter is only accessible when parameter 17-20 Protocol Selection is set to [1] HIPERFACE.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>600</td><td></td></tr>
<tr><td>[1]</td><td>1200</td><td></td></tr>
<tr><td>[2]</td><td>2400</td><td></td></tr>
<tr><td>[3]</td><td>4800</td><td></td></tr>
<tr><td>[4]*</td><td>9600</td><td></td></tr>
<tr><td>[5]</td><td>19200</td><td></td></tr>
<tr><td>[6]</td><td>38400</td><td></td></tr>
</table>
</div>

![](../_img/p0564-14.png){width=701px}

<span id="page-565"></span>

## 6.18.4 17-4* Fieldbus Reference 2

17-40 Fieldbus Sync. Delta

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Range, -2147483648 -2147483647</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: This parameter is only available with software version 48.7X or newer.

Shows the fieldbus synchronizing master position change, which is master speed when transferred by PCD from fieldbus master.

17-41 Fieldbus Profile Velocity

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 pu/s</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 2147483647 pu/s</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: This parameter is only available with software version 48.8X or newer.

Velocity reference for the profile generator in positioning mode or when using Mode of operation and Profile positioning mode.

17-42 Fieldbus Velocity FF.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 pu/s</td><td><strong>Parameter type:</strong></td><td>Range, -2147483648 -2147483647 pu/s</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

NOTE: This parameter is only available with software version 48.8X or newer.

Velocity feedforward when running in cyclic sync. position mode.

17-43 Fieldbus Acceleration FF.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 pu/s<sup>2</sup></td><td><strong>Parameter type:</strong></td><td>Range, -2147483648 -2147483647 pu/s<sup>2</sup></td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Acceleration feedforward when running cyclic sync. position or cyclic sync. velocity mode.

<span id="page-566"></span>

### 17-44 Fieldbus Target Velocity

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 pu/s</td><td><strong>Parameter type:</strong></td><td>Range, -2147483648 -2147483647 pu/s</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: This parameter is only available with software version 48.8X or newer.

Velocity reference when running cyclic sync. velocity mode.

## 6.18.5 17-5* Resolver Interface

This parameter group is used for setting parameters for the VLT® Resolver Input MCB 103. Usually, the resolver feedback is used as motor feedback from permanent magnet motors with parameter 1-01 Motor Control Principleset to [3] Flux w/motor feedback. Resolver parameters cannot be adjusted while the motor is running.

### 17-50 Poles

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>2</td><td><strong>Parameter type:</strong></td><td>Range, 2 - 64</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Set the pole number on the resolver. The value is stated in the datasheet for resolvers.

### 17-51 Input Voltage

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>7 V</td><td><strong>Parameter type:</strong></td><td>Range, 2 - 8 V</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Set the input voltage to the resolver. The voltage is stated as RMS value. The value is stated in the datasheet for resolvers.

### 17-52 Input Frequency

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>10 kHz</td><td><strong>Parameter type:</strong></td><td>Range, 2 - 15 kHz</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Set the input frequency to the resolver. The value is stated in the datasheet for resolvers.

### 17-53 Transformation Ratio

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0.5</td><td><strong>Parameter type:</strong></td><td>Range, 0.1 - 1.1</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Set the transformation ratio for the resolver. The transformation ratio is:

![](../_img/p0566-19.png){width=701px}

<span id="page-567"></span>

The value is stated in the datasheet for resolvers.

### 17-56 Encoder Sim. Resolution

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Disabled</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Set the resolution and activate the encoder emulation function (generation of encoder signals from the measured position from a resolver). Use this function to transfer the speed or position information from 1 drive to another. To disable the function, select [0] Disabled.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Disabled</td><td></td></tr>
<tr><td>[1]</td><td>512</td><td></td></tr>
<tr><td>[2]</td><td>1024</td><td></td></tr>
<tr><td>[3]</td><td>2048</td><td></td></tr>
<tr><td>[4]</td><td>4096</td><td></td></tr>
<tr><td>[5]</td><td>Enable encoder sim. adv.</td><td>Set the encoder simulation resolution via parameter 17-58 Encoder Sim. Resolution Adv.</td></tr>
</table>
</div>

### 17-58 Encoder Sim. Resolution Adv.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 16384</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Set the encoder simulation resolution as a continuous value in steps of 1. This parameter is only active when [5] Enable encoder sim. adv. is selected in parameter 17-56 Encoder Sim. Resolution.

### 17-59 Resolver Interface

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Disabled</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Activate the VLT® Resolver Input MCB 103 when the resolver parameters are selected. To avoid damage to resolvers, adjust parameter 17-50 Poles and parameter 17-53 Transformation Ratio before enabling this parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Disabled</td><td></td></tr>
<tr><td>[1]</td><td>Enabled</td><td></td></tr>
</table>
</div>

<span id="page-568"></span>

## 6.18.6 17-6* Monitoring and Application

NOTE: The following parameters are only available in FC 302:

- Parameter 17-67 Raw Inc. Quad Counter

- Parameter 17-68 Raw Abs. Pos. Low

- Parameter 17-69 Raw Abs. Pos. High

This parameter group is for selecting extra functions when VLT® Encoder Input MCB 102 or VLT® Resolver Input MCB 103 is fitted into option B slot as speed feedback. Monitoring and application parameters cannot be adjusted while the motor is running.

### 17-60 Feedback Direction

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Clockwise</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: This parameter cannot be adjusted while the motor is running.

Change the detected encoder rotation direction without changing the wiring to the encoder.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Clockwise</td><td></td></tr>
<tr><td>[1]</td><td>Counter clockwise</td><td></td></tr>
</table>
</div>

### 17-61 Feedback Signal Monitoring

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[1] Warning</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Select which action the drive should take if a faulty encoder signal is detected. The encoder function in parameter 17-61 Feedback Signal Monitoring is an electrical check of the hardware circuit in the encoder system.

- **Option Name Description** [0] Disabled [1]* Warning [2] Trip [3] Jog [4] Freeze output [5] Max speed [6] Switch to open loop [7] Select setup 1 [8] Select setup 2 [9] Select setup 3

![](../_img/p0568-16.png){width=701px}

<span id="page-569"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[10]</td><td>Select setup 4</td><td></td></tr>
<tr><td>[11]</td><td>Stop &amp; trip</td><td></td></tr>
<tr><td>[12]</td><td>Trip/warning</td><td></td></tr>
<tr><td>[13]</td><td>Trip/catch</td><td></td></tr>
</table>
</div>

### 17-66 SSI Status

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter shows a readout of the SSI status/error bits on VLT® Encoder Input MCB 102.

### 17-67 Raw Inc. Quad Counter

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Shows the raw incremental counter value in quad counts (4 times pulse count) of an encoder connected to VLT® Encoder Input MCB 102. It can be an incremental encoder or the incremental part of a dual-channel absolute encoder. MCB 102 must be selected as feedback source in parameter 1-02 Flux Motor Feedback Source, parameter 7-00 Speed PID Feedback Source, or parameter 7-90 Position PI Feedback Source.

### 17-68 Raw Abs. Pos. Low

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

This parameter shows the least significant 32 bits of the position value read from an absolute encoder connected to VLT® Encoder Input MCB 102. MCB 102 must be selected as feedback source in parameter 1-02 Flux Motor Feedback Source, parameter 7-00 Speed PID Feedback Source, or parameter 7-90 Position PI Feedback Source.

17-69 Raw Abs. Pos. High

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

This parameter shows the most significant 32 bits of the position value read from an absolute encoder connected to VLT® Encoder Input MCB 102. MCB 102 must be selected as feedback source in parameter 1-02 Flux Motor Feedback Source, parameter 7-00 Speed PID Feedback Source, or parameter 7-90 Position PI Feedback Source.

## 6.18.7 17-7* Position Scaling

Parameters in this group define how the drive scales and handles the position values.

<span id="page-570"></span>

### 17-70 Position Unit

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] pu</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Select the physical unit for showing the position values on the LCP.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>pu</td><td>Position unit.</td></tr>
<tr><td>[1]</td><td>m</td><td>Meters.</td></tr>
<tr><td>[2]</td><td>mm</td><td>Millimeters</td></tr>
<tr><td>[3]</td><td>inc</td><td>Increments.</td></tr>
<tr><td>[4]</td><td>°</td><td>Degrees.</td></tr>
<tr><td>[5]</td><td>rad</td><td>Radian.</td></tr>
<tr><td>[6]</td><td>%</td><td>Percent.</td></tr>
<tr><td>[7]</td><td>qc</td><td>Quad count, which is ¼ of an encoder pulse when using quadrature encoder signal.</td></tr>
</table>
</div>

### 17-71 Position Unit Scale

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Array [4]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Enter the scaling factor for the position values. The scaling function multiplies the readout values by 10<sup>x</sup> , where x is the value of this parameter. For example, if x = 2, the value 5 is shown as 500. The elements of the array are:

- Index 0 is the scaling factor for readout and settings of position values in parameters or in a fieldbus. Index 1 contains exceptions.

- Index 1 is the scaling factor for readout of position error (parameter 16-08 Position Error) and for the value of parameter 3-08 On Target Window.

### 17-72 Position Unit Numerator

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>1024</td><td><strong>Parameter type:</strong></td><td>Range, -2147483648 -2147483647</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

This parameter is the numerator in the equation which defines the relation between 1 motor revolution and physical movement of machine. Example: Consider a turn table application. The motor makes 10 revolutions when the table makes 1 revolution. The position unit is a degree. For this setup, enter the following values:

- Parameter 17-72 Position Unit Numerator = 360

- Parameter 17-73 Position Unit Denominator = 10

Set the physical unit for position values in parameter 17-70 Position Unit.

<span id="page-571"></span>

### 17-73 Position Unit Denominator

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>1</td><td><strong>Parameter type:</strong></td><td>Range, -2147483648 -2147483647</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

See parameter 17-72 Position Unit Numerator.

### 17-74 Position Offset

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Range, -2147483648 -2147483647</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Enter the absolute encoder position offset. Use this parameter to adjust the 0 position of the encoder without physically moving the encoder. Set the physical unit for position values in parameter 17-70 Position Unit.

### 17-75 Position Recovery at Power-up

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Off</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

NOTE: This parameter is only available with software version 48.0X or newer.

Select the actual position after power-up when using open loop or incremental encoders.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Off</td><td>The actual position is 0 after power-up.</td></tr>
<tr><td>[1]</td><td>On</td><td>This drive stores the actual position at power-down and uses it as the actual position when powered up.</td></tr>
</table>
</div>

### 17-76 Position Axis Mode

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Linear axis</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Select the axis type for position counting.

<span id="page-572"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Linear axis</td><td>The motion is within a position range defined by parameter 3-06 Minimum Position and parameter 3-07 Maximum Position.</td></tr>
<tr><td>[1]</td><td>Rotary 0 - Max</td><td>Continuous motion, where the position changes between 0 and parameter 3-07 Maximum Position. When passing the maximum position, the reading restarts from 0.</td></tr>
<tr><td>[2]</td><td>Rotary min - max</td><td>NOTE: This option is available only with software version 48.20<br>and newer.<br>Continuous motion, where the position changes between parameter 3-06 Minimum Position and parameter 3-07 Maximum Position. When passing the maximum position, the reading restarts from the minimum position.</td></tr>
</table>
</div>

### 17-77 Position Feedback Mode

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Relative</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

NOTE: This parameter is only available with software version 48.20.

Select the mode for handling absolute encoders. Select [0] Relative if the application requires tracking the position when the position value exceeds the measuring range of the encoder, for example, when using single-turn encoders for linear motion. Select [1] Absolute if the position values are always within the measuring range of the encoder, for example, when using a laser distance-measuring device.

<span id="page-573"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Relative</td><td>The actual position is set to the absolute position read from the encoder at power-up, and then the drive uses only the position changes for calculating the actual position. In this mode, the actual position values are between -2147483648 and 2147483647 even when the values exceed the measuring range of the encoder. To save and use the absolute position values outside the measuring range of the encoder after power-down, set parameter 17-75 Position Recovery at Power-up to [1] On. The position value is accurate if the encoder does not move by more than half of the encoder measuring range when the drive is powered down.</td></tr>
<tr><td>[1]</td><td>Absolute</td><td>The drive uses the absolute position from the encoder as actual position continuously. In this mode, the actual position values are between 0 and the maximum position of the encoder. The maximum position is determined by the number of bits, for example, the SSI encoder has 25 bits and its maximum value is 2<sup>25</sup> = 33554432. Set parameter 3-07 Maximum Position to the maximum value of the encoder scaled according to parameter 7-94 Position PI Feedback Scale Numerator, parameter 7-95 Position PI Feedback Scale Denominator, parameter 17-72 Position Unit Numerator, and parameter 17-73 Position Unit Denominator. If the position exceeds the measuring range of the encoder, the absolute position reference is lost. For example, use this option if there is a laser distance-measuring device and there is a risk that some external objects may occasionally interfere with the laser beam. In this case, the absolute positioning will work correctly when the external disturbance disappears.</td></tr>
</table>
</div>

### 17-78 Active Position Counter

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Counter 0</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

The drive has 4 individual position counters. Only the selected counter is updated. Allows tracking position of up to 4 motors controlled by 1 drive, 1 motor at a time. The active counter can be selected by this parameter in the same setup or by setup change when selecting between motors.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Counter 0</td><td></td></tr>
<tr><td>[1]</td><td>Counter 1</td><td></td></tr>
<tr><td>[2]</td><td>Counter 2</td><td></td></tr>
<tr><td>[3]</td><td>Counter 3</td><td></td></tr>
</table>
</div>

### 17-79 Fieldbus Pos. Vel. Accel. Ref. Type

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] DINT</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
</table>
</div>

<span id="page-574"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

When parameter 8-02 Control Word Source is set to [35] Option A fast, the fieldbus position, velocity, and acceleration can be sent as a standard 32-bit signed integer, DINT, or a IEEE 754-2008 32-bit floating point, REAL.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>DINT</td><td>Standard 32-bit signed integer.</td></tr>
<tr><td>[1]</td><td>REAL</td><td>IEEE 754-2008 32-bit floating point.</td></tr>
</table>
</div>

## 6.18.8 17-8* Position Homing

This parameter group contains parameters for configuring the homing function. The homing function creates a reference in the physical machine.

### 17-80 Homing Function

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] No homing</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

NOTE: This parameter is only available in FC 302 with IMC software version 48.0X.

Select the homing function. The homing function creates a position reference in the physical machine. The selected homing function can be activated with a digital input or a fieldbus bit. Homing is not required when using absolute encoders. All homing functions except [2] Home Sync Function require a start homing signal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>No homing</td><td>No homing function. The actual position is 0 after power-up, independent of the physical machine position.</td></tr>
<tr><td>[1]</td><td>Home position</td><td>Actual position is set to the value of parameter 17-82 Home Position, index 0.</td></tr>
<tr><td>[2]</td><td>Home sync function</td><td>Homing position is synchronized with the homing sensor according to the setting in parameter 17-81 Home Sync Function. Manual homing is done with 1 of the 3 homing-on-sensor functions, [9] Direction with sensor, [10] Forward with sensor, or [11] Reverse with sensor. The direction follows the selection in parameter 17-81 Home Sync Function. When home sync in both directions is selected, the direction follows the reversing signal.</td></tr>
<tr><td>[3]</td><td>Analog input 53</td><td>Use the value of analog input 53 as the actual position. The value is scaled according to parameter 3-06 Minimum Position and parameter 3-07 Maximum Position.</td></tr>
<tr><td>[4]</td><td>Analog input 54</td><td>Same as [3] Analog input 53, but for analog input 54.</td></tr>
<tr><td>[5]</td><td>Home latch function</td><td>Only latching of the actual position every time the home sensor is detected without executing any homing function. The result is updated in parameter 18-25 latched Actual Pos.</td></tr>
</table>
</div>

<span id="page-575"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[9]</td><td>Direction with sensor</td><td>Perform a search for the homing sensor in the direction defined by the forward/reverse signal on a digital input or fieldbus, using the settings in parameter 17-83 Homing Speed and parameter 17-84 Homing Torque Limit. When the drive detects the homing sensor input (configured in parameter group 5-1* Digital Inputs), it sets the actual position to the value of parameter 17-82 Home Position, index 0. The drive then switches to the positioning mode with a target defined in parameter 17-82 Home Position, index 0 + index 1. If reversing is required for going to the target position, set parameter 4-10 Motor Speed Direction to [2] Both directions.</td></tr>
<tr><td>[10]</td><td>Forward with sensor</td><td>Perform a search for the homing sensor in forward direction using the settings in parameter 17-83 Homing Speed and parameter 17-84 Homing Torque Limit. When the drive detects the homing sensor input (configured in parameter group 5-1* Digital Inputs), it sets the actual position to the value of parameter 17-82 Home Position, index 0. The drive thparameter en switches to the positioning mode with a target defined in 17-82 Home Position, index 0 + index 1. If reversing is required for going to the target position, set parameter 4-10 Motor Speed Direction to [2] Both directions.</td></tr>
<tr><td>[11]</td><td>Reverse with sensor</td><td>Same as [10] Forward with sensor, but with the search in the reverse direction. Set parameter 4-10 Motor Speed Direction to [1] Counter clockwise or [2] Both directions.</td></tr>
<tr><td>[12]</td><td>Forward torque limit</td><td>With this option selected, the drive does the following:<br>• Runs forward with the set homing speed (parameter 17-83 Homing Speed).<br>• When the torque reaches the limit set in parameter 17-84 Homing Torque Limit, and the speed is lower than the value in parameter 3-05 On Reference Window, the actual position is set to the value of parameter 17-82 Home Position, index 0.<br>• The drive positions to the target defined in parameter 17-82 Home Position, index 0 + index 1.<br>Only available in flux closed loop. See also parameter 17-85 Homing Timeout.</td></tr>
<tr><td>[13]</td><td>Reverse torque limit</td><td>Same as [12] Forward Torque Limit but in reverse direction. Set parameter 4-10 Motor Speed Direction to [1] Counter clockwise or [2] Both directions. Only available in flux closed loop.</td></tr>
<tr><td>[14]</td><td>Direction with Z pulse</td><td>Same as [9] Direction with Sensor but with encoder zero pulse as home sensor.</td></tr>
<tr><td>[15]</td><td>Forward with Z pulse</td><td>Same as [10] Forward with Sensor but with encoder zero pulse as home sensor.</td></tr>
<tr><td>[16]</td><td>Reverse with Z pulse</td><td>Same as [11] Reverse with Sensor but with encoder zero pulse as home sensor.</td></tr>
<tr><td>[17]</td><td>Direction with S &amp; Z</td><td>Same as [9] Direction with Sensor but moving to encoder zero pulse after finding the home sensor.</td></tr>
<tr><td>[18]</td><td>Forward with S &amp; Z</td><td>Same as [10] Forward with Sensor but moving to encoder zero pulse after finding the home sensor.</td></tr>
</table>
</div>

![](../_img/p0575-02.png){width=720px}

<span id="page-576"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[19]</td><td>Reverse with S &amp; Z</td><td>Same as [11] Reverse with Sensor but moving to encoder zero pulse after finding the home sensor.</td></tr>
<tr><td>[20]</td><td>Fwd. II with sensor</td><td>When on the correct side of the home sensor, performs a search for home sensor in forward direction using the settings in parameter 17-83 Homing Speed, and then reverses with 10% of Homing Speed when home sensor is detected. The falling edge of home sensor signal is set to the value defined in parameter 17-82 Home Position, index 0. When on the wrong side of the home sensor, the positive end limit switch is reached without detecting the home sensor, the drive reverses until home sensor is passed. After the home sensor is detected, the search for home sensor is performed in forward direction, as described.</td></tr>
<tr><td>[21]</td><td>Rev. II with sensor</td><td>When on the correct side of the home sensor, perparameter forms a search for home sensor in the reverse direction using<br>the settings in 17-83 Homing Speed, and then moves forward with 10% of Homing Speed when home sensor is detected. The falling edge of home sensor signal is set to the value defined in parameter 17-82 Home Position, index 0. When on the wrong side of the home sensor, a negative end limit switch is reached without detecting the home sensor, the drive operates in forward direction until home sensor is passed. After the home sensor is detected, the search for home sensor is performed in reverse, as described.</td></tr>
<tr><td>[22]</td><td>Home sync II function</td><td>NOTE: This option is only available in IMC software version 48.93 and newer.<br>The function is the same as in [2] Home sync function, but the manual homing differs. Manual homing is done with 1 of the 2 homing II-on-sensor functions, [20] Fwd. II with sensor or [21] Rev. II with sensor where the direction follows the selection in parameter 17-81 Home Sync. Function. When home sync in both directions is selected, the direction follows the reversing signal.</td></tr>
<tr><td>[23]</td><td>Fwd. only with sensor</td><td>NOTE: This option is only available in IMC software version 48.96<br>or newer.<br>For rotary mode only running in 1 direction. Perform home sensor search in forward direction with set homing speed. When home sensor is found, movement continues in the same direction with 10% of homing speed. At the same time, the actual position is<br>set to the home position at the falling edge of the home sensor. Moving back can be avoided by setting a home offset.</td></tr>
<tr><td>[24]</td><td>Rev. only with sensor</td><td>NOTE: This option is only available in IMC software version 48.96<br>or newer.<br>This works as in [23] Fwd. only with sensor, but in reverse direction.</td></tr>
</table>
</div>

<span id="page-577"></span>

### 17-81 Home Sync Function

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] 1st time after power</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

NOTE: This parameter is only available in FC 302 with IMC software version 48.0X.

Select the trigger for the homing synchronization function. Only active when [2] Home Sync Function is selected in parameter 17-80 Homing Function. The homing synchronization function sets the actual position to the value of parameter 17-82 Home Position:

- Index 0 if the homing sensor is approached in the forward direction.

- Index 1 if the homing sensor is approached in the reverse direction.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>1st time after power</td><td>After power-up, the 1st detection of the homing sensor triggers the function.</td></tr>
<tr><td>[1]</td><td>1st t. aft.pow. forward</td><td>After power-up, the 1st detection of the homing sensor in the forward direction triggers the function.</td></tr>
<tr><td>[2]</td><td>1st t. aft.pow. reverse</td><td>After power-up, the 1st detection of the homing sensor in the reverse direction triggers the function.</td></tr>
<tr><td>[3]</td><td>1st time after start</td><td>After start, the 1st detection of the homing sensor triggers the function.</td></tr>
<tr><td>[4]</td><td>1st t. aft.str. forward</td><td>After start, the 1st detection of the homing sensor in the forward direction triggers the function.</td></tr>
<tr><td>[5]</td><td>1st t. aft.str. reverse</td><td>After start, the 1st detection of the homing sensor in the reverse direction triggers the function.</td></tr>
<tr><td>[6]</td><td>Every time</td><td>Every detection of the homing sensor triggers the function.</td></tr>
<tr><td>[7]</td><td>Every time forward</td><td>Every detection of the homing sensor in the forward direction triggers the function.</td></tr>
<tr><td>[8]</td><td>Every time reverse</td><td>Every detection of the homing sensor in the reverse direction triggers the function.</td></tr>
</table>
</div>

### 17-82 Home Position

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 AbsolutePositionUnit</td><td><strong>Parameter type:</strong></td><td>Array [2]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: This parameter is only available in FC 302 with IMC software version 48.0X.

Set the homing position in position units defined in parameter group 17-7* Position Scaling. This is an array parameter with 2 elements. Indices in this parameter have a different meaning in the following situations:

- If parameter 17-80 Homing Function is set to options [10]–[13], index 0 of this parameter defines the actual home position and index 1 is used as the homing offset, which defines where to stop.

<span id="page-578"></span>

- If parameter 17-80 Homing Function is set to [2] Home Sync Function, and parameter 17-81 Home Sync Function is set to [0] 1st time after power, [3] 1st time after start, or [6] Every time, then indices have the following meaning:

   - ¢ Index 0 is the homing position when the homing sensor is approached in the forward direction.

   - ¢ Index 1 is the homing position when the homing sensor is approached in the reverse direction.

### 17-83 Homing Speed

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>150 RPM</td><td><strong>Parameter type:</strong></td><td>Range,m -32000 - 32000 RPM</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>67</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: This parameter is only available in FC 302 with IMC software version 48.0X.

Enter the speed for the homing functions (parameter 17-80 Homing Function, options [10]–[13]).

### 17-84 Homing Torque Limit

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>160%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 500%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: This parameter is only available in FC 302 with IMC software version 48.0X.

Enter the torque limit for the homing functions (parameter 17-80 Homing Function, options [10]–[13]).

### 17-85 Homing Timeout

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>60.0 s</td><td><strong>Parameter type:</strong></td><td>Range, -0.1 - 6000.0 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: This parameter is only available in FC 302 with IMC software version 48.0X.

Enter the timeout for the homing functions (parameter 17-80 Homing Function, options [10]–[13]). If the drive does not detect the homing sensor or does not reach the torque limit within the timeout time, it aborts the homing process and trips.

### 17-86 Homing Flag Behavior

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Clear at power-up</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

NOTE: This parameter is only available in FC 302 with IMC software version 48.4X and newer.

Select when the Homing OK signal is cleared.

<span id="page-579"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Clear at power-up</td><td>Homing Ok is cleared at power-up and a new homing is needed for subsequent positioning operations. The option is a typical selection when using an incremental encoder and the position tracking is lost at power-down only.</td></tr>
<tr><td>[1]</td><td>Clear at coast</td><td>Homing Ok is cleared at every motor coast and a new homing is needed. The option is a typical selection for sensorless control as position tracking is lost when the motor is coasted.</td></tr>
<tr><td>[2]</td><td>Clear at coast running</td><td>Homing Ok is cleared at motor coast only while motor is running and a new homing is needed. The option is a typical selection for sensorless control with a mechanical brake holding the position at stand still.</td></tr>
<tr><td>[3]</td><td>Clear at homing only</td><td>Homing Ok is only cleared at new start of the selected homing function. The option is a typical selection for absolute encoders. After completing the selected homing function, parameter 17-74 Position Offset is automatically set to the offset calculated by: Parameter 17-74 Position Offset = (Parameter 17-82.0 Home Position) - (Position value read from encoder). Start a new homing to recalculate parameter 17-74 Position Offset, for example, after replacing the encoder.</td></tr>
<tr><td>[4]</td><td>Clear at coast running or homing</td><td>NOTE: This option is only available in IMC software version 48.98<br>or newer.<br>Combines [2] Clear at coast running and [3] Clear at homing only. Homing OK is cleared when coasting while running and when starting a new homing. This is a typical selection for sensorless control with mechanical holding brake and using parameter 17-75 Position Recovery at Power-up to store the actual position at power-down.</td></tr>
</table>
</div>

### 17-87 Homing Activation

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Manual</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: This parameter is only available in FC 302 with IMC software version 48.4X.

Activation manner of drive homing and master homing. Master homing can be activated by a _Set Master Home_ signal or the _Start Homing_ signal by selecting options [2] Manual and Master and [3] Auto and Master.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Manual</td><td>Activates homing function selected in parameter 17-80 Homing Function using the Start Homing signal.</td></tr>
<tr><td>[1]</td><td>Auto</td><td>Homing function selected in parameter 17-80 Homing Function is activated automatically when the Homing OK signal is low and start signal is applied.</td></tr>
</table>
</div>

![](../_img/p0579-07.png){width=720px}

<span id="page-580"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[2]</td><td>Manual and master</td><td>Activates homing function selected in parameter 17-80 Homing Function and sets the actual master position as defined in parameter 17-88 Master Home Position, using Start Homing signal.</td></tr>
<tr><td>[3]</td><td>Auto and master</td><td>Homing function selected in parameter 17-80 Homing Function is activated automatically when the Homing OK signal is low and start signal is applied. The actual master position is set as defined in parameter 17-88 Master Home Position.</td></tr>
</table>
</div>

### 17-88 Master Home Position

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 AbsolutePositionUnit</td><td><strong>Parameter type:</strong></td><td>Range, -2147483648<br>- 2147483647 AbsolutePositionUnit</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: This parameter is only available in FC 302 with IMC software version 48.4X.

Set the master home position in position units which are used by master homing function.

## 6.18.9 17-9* Position Configuration

### 17-90 Absolute Position Mode

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Standard</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

NOTE: This parameter is only available in FC 302 with IMC software version 48.0X.

Select the behavior when executing consecutive absolute positioning commands.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Standard</td><td>When the drive receives a new absolute positioning command while the previous command is still in progress, it executes the new positioning command immediately without completing the previous positioning.</td></tr>
<tr><td>[1]</td><td>Buffered</td><td>When the drive receives a new absolute positioning command while the previous positioning command is still in progress, it completes the previous command and then executes the new positioning command. Only 1 positioning command can be buffered at a time.</td></tr>
</table>
</div>

### 17-91 Relative Position Mode

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Target position</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
</table>
</div>

<span id="page-581"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

NOTE: This parameter is only available in FC 302 with IMC software version 48.0X.

Select which reference to use for relative positioning commands.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Target position</td><td>The drive uses the latest target position as reference for the new positioning command. The drive executes the new positioning command immediately without completing the previous positioning. The new target is calculated with the formula: New target = previous target + position reference.</td></tr>
<tr><td>[1]</td><td>Buffered target pos.</td><td>The drive uses the latest target position as reference for the new positioning command. The drive executes the new positioning command when it completes the previous command. Only 1 positioning command can be buffered at a time.</td></tr>
<tr><td>[2]</td><td>Commanded position</td><td>The drive uses the commanded position as reference for the new positioning command. The drive executes the new positioning command immediately without completing the previous positioning. The new target is calculated with the formula: New target = commanded position + position reference.</td></tr>
<tr><td>[3]</td><td>Actual position</td><td>The drive uses the actual position as reference for the new positioning command. The drive executes the new positioning command immediately without completing the previous positioning. The new target is calculated with the formula: New target = actual position + position reference.</td></tr>
</table>
</div>

### 17-92 Position Control Selection

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] No operation</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

This parameter allows to select the position control mode without using a digital input signal or a fieldbus bit.

<span id="page-582"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>No operation</td><td>Use a digital input signal or a fieldbus bit to activate the enable-reference mode and the relative position mode.</td></tr>
<tr><td>[1]</td><td>Relative position</td><td>This option selects the relative position mode permanently. All positioning commands are considered to be relative. Toggling option [113] Enable Reference on a digital input or the enable reference fieldbus bit triggers relative positioning.</td></tr>
<tr><td>[2]</td><td>Enable reference</td><td>This option selects the enable-reference mode permanently. Any new position reference triggers an absolute positioning command with the selected position reference as target. This option cannot be used with relative positioning.</td></tr>
</table>
</div>

### 17-93 Master Offset Selection

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Absolute enabled</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

NOTE: This parameter is only available in FC 302 with IMC software version 48.1X.

Select the behavior of the master offset in synchronization mode.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Absolute enabled</td><td>The drive adds the master offset (parameter 3-26 Master Offset) to the position at synchronization start. The offset command is executed at every new synchronization start.</td></tr>
<tr><td>[1]</td><td>Absolute</td><td>The drive adds the master offset (parameter 3-26 Master Offset) to the position at synchronization start. The offset command is executed with every enable master offset signal.</td></tr>
<tr><td>[2]</td><td>Relative</td><td>The drive adds the master offset (parameter 3-26 Master Offset) to the actual synchronization position with every enable master offset signal.</td></tr>
<tr><td>[3]</td><td>Selection</td><td>The master offset (parameter 3-26 Master Offset) is relative or absolute depending on the relative position signal on a digital input or the fieldbus bit.</td></tr>
<tr><td>[4]</td><td>Relative home sensor</td><td>The master offset (parameter 3-26 Master Offset) is relative to the home sensor signal. The offset command is executed with the next home sensor signal when the enable master offset signal is active.</td></tr>
<tr><td>[5]</td><td>Relative touch sensor</td><td>The master offset (parameter 3-26 Master Offset) is relative to the touch sensor signal. The offset command is executed with the next touch sensor signal when the enable master offset signal is active.</td></tr>
</table>
</div>

### 17-94 Rotary Absolute Direction

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Shortest</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
</table>
</div>

<span id="page-583"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Converison index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

NOTE: This parameter is only available in FC 302 with IMC software version 48.4X.

Select the rotation direction for the absolute position mode when parameter 17-76 Position Axis Mode is set to [1] Rotary Axis. To use this parameter, set parameter 4-10 Motor Speed Direction to [2] Both directions.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Shortest</td><td>The drive selects the rotation direction that provides the shortest route to the target position.</td></tr>
<tr><td>[1]</td><td>Forward</td><td>Move to the target position in the forward direction.</td></tr>
<tr><td>[2]</td><td>Reverse</td><td>Move to the target position in the reverse direction.</td></tr>
<tr><td>[3]</td><td>Direction</td><td>The forward/reverse signal on a digital input or fieldbus determines the rotation direction.</td></tr>
</table>
</div>

### 17-95 Offset Execution Distance

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 AbsolutePositionUnit</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 2147483647 AbsolutePositionUnit</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: This parameter is only available in FC 302 with IMC software version 48.9X.

With the dynamic offset feature, it is possible to distribute execution of relative master offset and marker correction while synchronizing over a specific distance instead of using Ramp 1 (parameter group 3-4* Ramp 1) and parameter 3-28 Master Offset Speed Ref. With this feature, an offset execution profile is calculated based on:

- Offset execution distance

- Parameter 4-24 Max Speed

- Actual master speed

- Parameter 7-99 Min Ramp Time

The offset execution distance can be related to the distance traveled by the master or the follower, selected in parameter 17-96 Execution Distance Relation. The execution distance relation is automatically extended if required due to speed/ramp limitation. This situation can be signaled in the fieldbus status word by selecting [22] Execution distance extended in parameter 8-13 Configurable Status Word STW.

### 17-96 Execution Distance Relation

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Master related</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<span id="page-584"></span>

Select whether the value set in parameter 17-95 Offset Execution Distance is related to the distance traveled by the master or by the follower.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Master related</td><td>Offset execution is distributed over the offset execution distance traveled by the master.</td></tr>
<tr><td>[1]</td><td>Follower related</td><td>Offset execution is distributed over the offset execution distance traveled by the follower.</td></tr>
</table>
</div>

17-97 Number of CAM Cycles

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 65535</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: This parameter is only available in FC 302 with IMC software version 48.96 and newer.

Set the number of CAM cycles which is executed by the Activate CAM cycles signal on a digital input or fieldbus control word bit.

### 17-98 CAM Cycles Start Delay

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 AbsolutePositionUnit</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 2147483647 AbsolutePositionUnit</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: This parameter is only available in FC 302 with IMC software version 48.96 and newer.

Set a delay in absolute position units for the Activate CAM cycles signal.
