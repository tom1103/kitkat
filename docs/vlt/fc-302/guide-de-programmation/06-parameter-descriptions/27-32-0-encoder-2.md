# 6.27 32-0* Encoder 2

### 32-00 Incremental Signal Type

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[1] RS422 (5V TTL)</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>None</td><td></td></tr>
<tr><td>[1]*</td><td>RS422 (5V TTL)</td><td></td></tr>
</table>
</div>

![](../_img/p0637-14.png){width=720px}

<span id="page-638"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[2]</td><td>Sinusoidal 1Vpp</td><td></td></tr>
<tr><td>[3]</td><td>CAN encoder</td><td></td></tr>
</table>
</div>

### 32-01 Incremental Resolution

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>1024</td><td><strong>Parameter type:</strong></td><td>Range, 1 - 1073741823</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the resolution of the incremental encoder connected to terminal X55. The maximum frequency must not exceed 410 kHz.

### 32-02 Absolute Protocol

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] None</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>None</td><td></td></tr>
<tr><td>[1]</td><td>HIPERFACE</td><td></td></tr>
<tr><td>[2]</td><td>EnDat</td><td></td></tr>
<tr><td>[4]</td><td>SSI</td><td></td></tr>
<tr><td>[5]</td><td>SSI with filter</td><td></td></tr>
<tr><td>[6]</td><td>BiSS-C</td><td></td></tr>
<tr><td>[7]</td><td>BiSS-B</td><td></td></tr>
</table>
</div>

### 32-03 Absolute Resolution

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>8192</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 1073741823</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The encoder resolution is used for calculating velocity in RPM. Set the resolution of the absolute encoder connected to terminal X55 in positions per revolution. Find the encoder resolution on the encoder nameplate.

### 32-04 Absolute Encoder Baudrate X55

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[4] 9600</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Select the baud rate of the attached encoder.

<span id="page-639"></span>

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

### 32-05 Absolute Encoder Data Length

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>25</td><td><strong>Parameter type:</strong></td><td>Range, 8 - 37</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Specify the number of data bits for the connected absolute encoder, see encoder datasheet. This specification is required for VLT® Motion Control Option MCO 305 and VLT® Motion Control Option MCO 302 to generate the correct number of clock bits.

### 32-06 Absolute Encoder Clock Frequency

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>262</td><td><strong>Parameter type:</strong></td><td>Range, 78.125 - 2000 kHz</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Specifies the frequency of the absolute encoder clock signal generated by VLT® Motion Control Option MCO 305 and VLT® Motion Control Option MCO 302. Set a frequency appropriate for the connected encoder.

### 32-07 Absolute Encoder Clock Generation

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[1] On</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Off</td><td>Select [0] Off when more MCOs are connected to the same absolute encoder. Only 1 MCO is allowed to generate the clock signal when multiple MCOs are interconnected.</td></tr>
<tr><td>[1]*</td><td>On</td><td>Select [1] On when 1 MCO is connected to 1 absolute encoder.</td></tr>
</table>
</div>

32-08 Absolute Encoder Cable Length

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 m</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 300 m</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<span id="page-640"></span>

Set the total cable length (in meters) to avoid that the absolute encoder (SSI) signals come out of synchronization due to signal delays caused by long encoder cables. VLT® Motion Control Option MCO 305 and VLT® Motion Control Option MCO 302 compensate for the cable delay when the cable length is known.

### 32-09 Encoder Monitoring

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Off</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Off</td><td></td></tr>
<tr><td>[1]</td><td>3 channels</td><td></td></tr>
<tr><td>[2]</td><td>2 channels</td><td></td></tr>
<tr><td>[3]</td><td>Warning</td><td></td></tr>
<tr><td>[4]</td><td>Alarm</td><td></td></tr>
</table>
</div>

### 32-10 Rotational Direction

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[1] No action</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Normally, a positive reference value brings about a positive change of the position. If this is not the case, the reference value can be reversed internally.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[1]*</td><td>No action</td><td></td></tr>
<tr><td>[2]</td><td>Reference reversed</td><td></td></tr>
<tr><td>[3]</td><td>User units reserved</td><td></td></tr>
<tr><td>[4]</td><td>Uu and ref reversed</td><td></td></tr>
</table>
</div>

### 32-11 User Unit Denominator

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>1</td><td><strong>Parameter type:</strong></td><td>Range, 1 - 1073741823</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

All target positions are made in user units and are converted to quad-counts internally. By selecting scaling units, it is possible to work with any measurement unit (for example mm). This factor consists of a numerator and denominator.

### 32-12 User Units Numerator

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>1</td><td><strong>Parameter type:</strong></td><td>1 - 1073741823</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

![](../_img/p0640-13.png){width=701px}

<span id="page-641"></span>

All target positions are made in user units and are converted to quad-counts internally. By selecting scaling units, it is possible to work with any measurement unit (for example mm). This factor consists of a numerator and denominator.

### 32-13 Enc.2 Control

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] No soft changing</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enables bump-less changing of feedback encoder in software while running and setting position to 0 without loosing the actual position.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>No soft changing</td><td></td></tr>
<tr><td>[1]</td><td>Encoder soft changing enable</td><td></td></tr>
<tr><td>[2]</td><td>Soft zero setting enable</td><td></td></tr>
<tr><td>[3]</td><td>Encoder soft changing and soft zero enable</td><td></td></tr>
</table>
</div>

### 32-14 Enc.2 Node ID

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>127</td><td><strong>Parameter type:</strong></td><td>Range, 1 - 127</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the node ID for the feedback CAN encoder.

### 32-15 Enc.2 CAN Guard

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Off</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select if the feedback CAN encoder guardians should be off or on.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Off</td><td></td></tr>
<tr><td>[1]</td><td>On</td><td></td></tr>
</table>
</div>
