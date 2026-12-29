# 4 Control Installation

## 4.1 Assembling the Control Unit Mounting Plates

Use these instructions to assemble the mounting plate of the modular control unit. All the parts can be found in the accessories bag.

1. Assemble the mounting plate as shown in the illustration.

   - a. Attach the base grounding plate into the mounting plate.

   - b. Align the cable clamps in the holes in a wave-like form and attach with screws.

   - c. Attach the grounding plate extension onto the base grounding plate with 2 screws.

   - d. Attach the cable clamps with screws.

![](_img/p0039-09.png){width=638px}

**Figure 50: Assembling the Mounting Plate**

## 4.2 Installing the Control Unit

Install the control unit to the selected location. Use the 4 mounting holes in the corners of the mounting plate.

## 4.3 Connecting the Fieldbus Cable and the Fiber Cables

1. Connect the PLC to the Ethernet port X1 or X2 in the control board with a fieldbus cable.

2. Connect the terminal X80 in the control board to the terminal X90 in the star coupler board with a fiber cable.

3. Connect the terminals X301–X316 in the star coupler board to the power units with fiber cables.

<span id="page-40"></span>

![](_img/p0040-01.png){width=638px}

**Figure 51: Connecting the Fieldbus Cable and the Fiber Cables**

- 1 PLC (not included in the delivery) 3 Control board 5 Fiber cables

      - 2 Fieldbus cable

      - 4 Star coupler board 6 Power units

- 4.4 Installing the Control Cables into the Control Terminals

   1. Install the control cables into the control terminals.

See the pin numbering of the I/O and Relay Option in 4.8 <u>I/O and Relay Option (OC7C1) Connections.</u>

![](_img/p0040-09.png){width=638px}

**Figure 52: Example of Installing the Control Cables**

![](_img/p0040-11.png){width=652px}

2. Strip the control cables. Attach the control cables to the cable clamps on the suitable grounding plate.

<span id="page-41"></span>

The lower part of the cable clamp fixes the cable to the plate and provides strain relief. The upper part provides ~360° grounding for the cable shield.

![](_img/p0041-02.png){width=652px}

*Figure 53: Stripping the Cable and Using the Grounding Plates*

## 4.5 Control Board Connections

**Table 2: Control Board Connections**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Terminal</strong></th><th><strong>Function</strong></th><th><strong>Connector type</strong></th></tr>
<tr><td>X1</td><td>Ethernet port (used for fieldbus)</td><td>RJ45</td></tr>
<tr><td>X2</td><td>Ethernet port (used for fieldbus)</td><td>RJ45</td></tr>
<tr><td>X0</td><td>Ethernet port (used for the PC tool)</td><td>RJ45</td></tr>
<tr><td>Micro SD</td><td>microSD card</td><td>Micro SD</td></tr>
<tr><td>X62</td><td>24 V DC supply</td><td>2 x 3 spring force connector 0.2–1.5 mm<sup>2</sup></td></tr>
<tr><td>X33 for inverter module</td><td>STO terminal</td><td>1 x 10 spring force connector 0.2–1.5 mm<sup>2</sup></td></tr>
<tr><td>Option bus</td><td>Option bus (internal connection)</td><td>Custom</td></tr>
<tr><td>X80</td><td>Fiber optic link to power unit or star coupler board</td><td>LC-duplex</td></tr>
<tr><td>X9</td><td>Control panel terminal</td><td>iX Industrial</td></tr>
<tr><td>RTC battery</td><td>RTC battery</td><td>Battery type:<br>• Panasonic BR1632A (3 V +125 °C)<br>• Jauch Quartz CR1632 (246335) (3 V, +85 °C)<br>• Renata Batteries CR1632 (3 V, +85 °C)</td></tr>
</table>
</div>

<span id="page-42"></span>

![](_img/p0042-01.png){width=682px}

**Figure 54: Control Board Terminal Block and Terminal Numbering**

- A Status indicators (FAULT, WARN, READY) B Fieldbus indicators (ST, X1, X2) and Ethernet port indicators (X0)

- 1 Control panel connector (X9) 2 Fiber optic link to power unit (X80) 3 24 V DC supply (X62) 4 microSD card 5 RTC battery holder 6 Ethernet port (X0) 7 Ethernet port (X1) 8 Ethernet port (X2)

**Table 3: STO Terminal Signals (X33) for the Inverter Module**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Terminal</strong></th><th><strong>Function</strong></th><th><strong>Description</strong></th></tr>
<tr><td>41A<sup>(1)(1)</sup></td><td>24 V</td><td>+ 24 V DC Output</td></tr>
<tr><td>41B<sup>(1)</sup></td><td>24 V</td><td>+ 24 V DC Output</td></tr>
<tr><td>42</td><td>S.INA+</td><td>+ Safe Input Channel A</td></tr>
<tr><td>43</td><td>S.INB+</td><td>+ Safe Input Channel B</td></tr>
<tr><td>44</td><td>S.FB+</td><td>+ STO Feedback</td></tr>
<tr><td>45A<sup>(1)</sup></td><td>GND</td><td>0 V/GND</td></tr>
<tr><td>45B<sup>(1)</sup></td><td>GND</td><td>0 V/GND</td></tr>
<tr><td>46</td><td>S.INA-</td><td>- Safe Input Channel A</td></tr>
<tr><td>47</td><td>S.INB-</td><td>- Safe Input Channel B</td></tr>
<tr><td>48</td><td>S.FB-</td><td>- STO Feedback</td></tr>
</table>
</div>

_1) Terminals 41A, 41B, 45A, and 45B have double pins to make connections easier._

<span id="page-43"></span>

**Table 4: 24 V DC Supply Signals (X62)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Terminal</strong></th><th><strong>Function</strong></th><th><strong>Description</strong></th></tr>
<tr><td>101</td><td>+24 V input</td><td>Internal +24 V DC, 60 W control supply</td></tr>
<tr><td>102</td><td>GND</td><td>Power supply ground</td></tr>
<tr><td>61</td><td>+24 V external input</td><td>External +24 V DC control supply, maximum 10 A.<br>Must be fuse-protected.<br>Possible to daisy chain for multiple controllers.</td></tr>
<tr><td>62</td><td>GND</td><td>Power supply ground</td></tr>
<tr><td>63</td><td>+24 V output</td><td>+24 V DC output for daisy chain, only available when the +24 V DC external input control supply is used.</td></tr>
<tr><td>64</td><td>GND</td><td>Power supply ground</td></tr>
</table>
</div>

For the circuit diagrams of the control unit, see the product-specific design guide.

## 4.6 Star Coupler Board

The star coupler board can be installed next to the control unit. The star coupler board can also be installed near the power units to make the cabling from the star coupler board to the power units easier.

![](_img/p0043-06.png){width=682px}

**Figure 55: Terminal and Indicator Light Locations on the 4-port Star Coupler Board**

<span id="page-44"></span>

![](_img/p0044-01.png){width=682px}

**Figure 56: Terminal and Indicator Light Locations on the 8-port Star Coupler Board**

- 1 Board configuration status indicator 2 +24 V power status indicator 3 Power unit connection status indicators 4 Fiber connection to the power unit (X301–X316) 5 +24 V power supply (X65) 6 Fiber connection to the control board (X90) 7 Control link status indicator 8 Ethernet speed indicator 9 Ethernet link activity indicator 10 Ethernet port (X7)

## 4.7 Star Coupler Board Connections

**Table 5: Star Coupler Board Connections**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Terminal</strong></th><th><strong>Function</strong></th><th><strong>Connector type</strong></th></tr>
<tr><td>X7</td><td>Ethernet port</td><td>RJ45</td></tr>
<tr><td>X65</td><td>24 V DC supply</td><td>2 x spring force connector 2.5 mm<sup>2</sup></td></tr>
<tr><td>X90</td><td>Fiber optic link to control board</td><td>LC-duplex</td></tr>
<tr><td>X301–X316</td><td>Fiber optic link to power unit</td><td>LC-duplex</td></tr>
</table>
</div>

**Table 6: 24 V DC Supply Signals (X65)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Terminal</strong></th><th><strong>Function</strong></th><th><strong>Description</strong></th></tr>
<tr><td>61</td><td>+24 V external input</td><td>External +24 V DC star coupler supply, maximum 10 A. Must be fuse-protected.</td></tr>
<tr><td>62</td><td>GND</td><td>Power supply ground</td></tr>
</table>
</div>

<span id="page-45"></span>

## 4.8 I/O and Relay Option (OC7C1) Connections

![](_img/p0045-02.png){width=682px}

**Figure 57: I/O and Relay Option Terminal Block and Terminal Numbering**

**Table 7: I/O and Relay Option (OC7C1) Signals**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Terminal</strong></th><th><strong>Function</strong></th><th><strong>Connector type</strong></th></tr>
<tr><td>X13</td><td>I/O terminal</td><td>2 x 11 spring force connector 0.2–1.5 mm<sup>2</sup></td></tr>
<tr><td>X51</td><td>Thermistor input</td><td>1 x 2 spring force connector 0.25–2.5 mm<sup>2</sup></td></tr>
<tr><td>X101</td><td>Relay 1</td><td>1 x 3 spring force connector 0.25–2.5 mm<sup>2</sup></td></tr>
<tr><td>X102</td><td>Relay 2</td><td>1 x 3 spring force connector 0.25–2.5 mm<sup>2</sup></td></tr>
<tr><td>X103</td><td>Relay 3</td><td>1 x 2 spring force connector 0.25–2.5 mm<sup>2</sup></td></tr>
</table>
</div>

**Table 8: I/O Terminal Signals (X13)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Terminal</strong></th><th><strong>Function</strong></th></tr>
<tr><td>11</td><td>+24 Vout</td></tr>
<tr><td>12</td><td>+24 Vout</td></tr>
<tr><td>13</td><td>DI 1</td></tr>
<tr><td>14</td><td>DI 2</td></tr>
<tr><td>15</td><td>DI 3</td></tr>
<tr><td>16</td><td>DI 4</td></tr>
<tr><td>17</td><td>DI 5</td></tr>
<tr><td>18</td><td>DI 6</td></tr>
<tr><td>19</td><td>DGND</td></tr>
<tr><td>20</td><td>DGND</td></tr>
<tr><td>21</td><td>DO 1</td></tr>
</table>
</div>

<span id="page-46"></span>

**Table 8: I/O Terminal Signals (X13) -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Terminal</strong></th><th><strong>Function</strong></th></tr>
<tr><td>22</td><td>DO 2</td></tr>
<tr><td>23</td><td>GND</td></tr>
<tr><td>24</td><td>GND</td></tr>
<tr><td>31</td><td>AO 1</td></tr>
<tr><td>32</td><td>+10 V ref.</td></tr>
<tr><td>33</td><td>AI 1</td></tr>
<tr><td>34</td><td>AI 2</td></tr>
<tr><td>35</td><td>GND</td></tr>
<tr><td>36</td><td>GND</td></tr>
<tr><td>37</td><td>GND</td></tr>
<tr><td>38</td><td>GND</td></tr>
</table>
</div>

**Table 9: Thermistor Input Signals (X51)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Terminal</strong></th><th><strong>Function</strong></th><th><strong>Description</strong></th></tr>
<tr><td>71</td><td>TI+</td><td rowspan="2">Thermistor input, galvanically isolated. Rtrip = 4 kΩ</td></tr>
<tr><td>72</td><td>TI-</td></tr>
</table>
</div>

**Table 10: Relay 1 Signals (X101)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Terminal</strong></th><th><strong>Function</strong></th><th><strong>Description</strong></th></tr>
<tr><td>1</td><td>COM</td><td rowspan="3">Configurable relay output.<br>Switching capacity:<br>• 24 V DC/8 A<br>• 250 V AC/8 A<br>• 125 V DC/0.4 A<br>Minimum switching load: 5 V/10 mA</td></tr>
<tr><td>2</td><td>NO</td></tr>
<tr><td>3</td><td>NC</td></tr>
</table>
</div>

**Table 11: Relay 2 Signals (X102)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Terminal</strong></th><th><strong>Function</strong></th><th><strong>Description</strong></th></tr>
<tr><td>4</td><td>COM</td><td rowspan="3">Configurable relay output.<br>Switching capacity:<br>• 24 V DC/8 A<br>• 250 V AC/8 A<br>• 125 V DC/0.4 A<br>Minimum switching load: 5 V/10 mA</td></tr>
<tr><td>5</td><td>NO</td></tr>
<tr><td>6</td><td>NC</td></tr>
</table>
</div>

<span id="page-47"></span>

**Table 12: Relay 3 Signals (X103)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Terminal</strong></th><th><strong>Function</strong></th><th><strong>Description</strong></th></tr>
<tr><td>7</td><td>COM</td><td rowspan="2">Configurable relay output.<br>Switching capacity:<br>• 24 V DC/8 A<br>• 250 V AC/8 A<br>• 125 V DC/0.4 A<br>Minimum switching load: 5 V/10 mA</td></tr>
<tr><td>8</td><td>NO</td></tr>
</table>
</div>

## 4.9 Connecting the Control Panel

1. Connect the control panel to the terminal X9 in the modular control unit with a panel cable adapter.

## 4.10 Installing the microSD Card

Supported microSD card types:

- SD

- SDHC

- SDXC

The microSC card must be formatted for the file system FAT32. It is recommended to use SDHC type cards as they are preformatted to FAT32.

1. Locate the microSD card hole on the control board of the control unit.

![](_img/p0047-12.png){width=638px}

**Figure 58: Location of the microSD Card**

   - 1 The microSD card

2. Push the new microSD card into the hole.

The contact area must face the text μSD on the right.

To remove the microSD card, push it. The microSD card pops out.

<span id="page-48"></span>
