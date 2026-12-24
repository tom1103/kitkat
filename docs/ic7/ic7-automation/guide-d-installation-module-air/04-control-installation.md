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

|**Terminal**|**Function**|**Connector type**|
|---|---|---|
|X1|Ethernet port (used for fieldbus)|RJ45|
|X2|Ethernet port (used for fieldbus)|RJ45|
|X0|Ethernet port (used for the PC tool)|RJ45|
|Micro SD|microSD card|Micro SD|
|X62|24 V DC supply|2 x 3 spring force connector 0.2–1.5 mm<sup>2</sup>|
|X33 for inverter module|STO terminal|1 x 10 spring force connector 0.2–1.5 mm<sup>2</sup>|
|Option bus|Option bus (internal connection)|Custom|
|X80|Fiber optic link to power unit or star coupler board|LC-duplex|
|X9|Control panel terminal|iX Industrial|
|RTC battery|RTC battery|Battery type:<br><br>Panasonic BR1632A (3 V +125 °C)<br><br>Jauch Quartz CR1632 (246335) (3 V, +85 °C)<br><br>Renata Batteries CR1632 (3 V, +85 °C)|

<span id="page-42"></span>

![](_img/p0042-01.png){width=682px}

**Figure 54: Control Board Terminal Block and Terminal Numbering**

- A Status indicators (FAULT, WARN, READY) B Fieldbus indicators (ST, X1, X2) and Ethernet port indicators (X0)

- 1 Control panel connector (X9) 2 Fiber optic link to power unit (X80) 3 24 V DC supply (X62) 4 microSD card 5 RTC battery holder 6 Ethernet port (X0) 7 Ethernet port (X1) 8 Ethernet port (X2)

**Table 3: STO Terminal Signals (X33) for the Inverter Module**

|**Terminal**|**Function**|**Description**|
|---|---|---|
|41A<sup>(1)(1)</sup>|24 V|+ 24 V DC Output|
|41B<sup>(1)</sup>|24 V|+ 24 V DC Output|
|42|S.INA+|+ Safe Input Channel A|
|43|S.INB+|+ Safe Input Channel B|
|44|S.FB+|+ STO Feedback|
|45A<sup>(1)</sup>|GND|0 V/GND|
|45B<sup>(1)</sup>|GND|0 V/GND|
|46|S.INA-|- Safe Input Channel A|
|47|S.INB-|- Safe Input Channel B|
|48|S.FB-|- STO Feedback|

_1) Terminals 41A, 41B, 45A, and 45B have double pins to make connections easier._

<span id="page-43"></span>

**Table 4: 24 V DC Supply Signals (X62)**

|**Terminal**|**Function**|**Description**|
|---|---|---|
|101|+24 V input|Internal +24 V DC, 60 W control supply|
|102|GND|Power supply ground|
|61|+24 V external input|External +24 V DC control supply, maximum 10 A.|
|||Must be fuse-protected.|
|||Possible to daisy chain for multiple controllers.|
|62|GND|Power supply ground|
|63|+24 V output|+24 V DC output for daisy chain, only available when the +24 V DC external input control<br>supply is used.|
|64|GND|Power supply ground|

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

|**Terminal**|**Function**|**Connector type**|
|---|---|---|
|X7|Ethernet port|RJ45|
|X65|24 V DC supply|2 x spring force connector 2.5 mm<sup>2</sup>|
|X90|Fiber optic link to control board|LC-duplex|
|X301–X316|Fiber optic link to power unit|LC-duplex|

**Table 6: 24 V DC Supply Signals (X65)**

|**Terminal**|**Function**|**Description**|
|---|---|---|
|61|+24 V external input|External +24 V DC star coupler supply, maximum 10 A. Must be fuse-protected.|
|62|GND|Power supply ground|

<span id="page-45"></span>

## 4.8 I/O and Relay Option (OC7C1) Connections

![](_img/p0045-02.png){width=682px}

**Figure 57: I/O and Relay Option Terminal Block and Terminal Numbering**

**Table 7: I/O and Relay Option (OC7C1) Signals**

|**Terminal**|**Function**|**Connector type**|
|---|---|---|
|X13|I/O terminal|2 x 11 spring force connector 0.2–1.5 mm<sup>2</sup>|
|X51|Thermistor input|1 x 2 spring force connector 0.25–2.5 mm<sup>2</sup>|
|X101|Relay 1|1 x 3 spring force connector 0.25–2.5 mm<sup>2</sup>|
|X102|Relay 2|1 x 3 spring force connector 0.25–2.5 mm<sup>2</sup>|
|X103|Relay 3|1 x 2 spring force connector 0.25–2.5 mm<sup>2</sup>|

**Table 8: I/O Terminal Signals (X13)**

|**Terminal**|**Function**|
|---|---|
|11|+24 Vout|
|12|+24 Vout|
|13|DI 1|
|14|DI 2|
|15|DI 3|
|16|DI 4|
|17|DI 5|
|18|DI 6|
|19|DGND|
|20|DGND|
|21|DO 1|

<span id="page-46"></span>

**Table 8: I/O Terminal Signals (X13) -** (continued)

|**Terminal**|**Function**|
|---|---|
|22|DO 2|
|23|GND|
|24|GND|
|31|AO 1|
|32|+10 V ref.|
|33|AI 1|
|34|AI 2|
|35|GND|
|36|GND|
|37|GND|
|38|GND|

**Table 9: Thermistor Input Signals (X51)**

|**Terminal**|**Function**|**Description**|
|---|---|---|
|71|TI+|Thermistor input, galvanically isolated. Rtrip= 4 kΩ|
|72|TI-||

**Table 10: Relay 1 Signals (X101)**

|**Terminal**|**Function**|**Description**|
|---|---|---|
|1|COM|Configurable relay output.|
|2|NO|Switching capacity:|
|3|NC|<br>24 V DC/8 A<br><br>250 V AC/8 A|
|||<br>125 V DC/0.4 A|
|||Minimum switching load: 5 V/10 mA|

**Table 11: Relay 2 Signals (X102)**

|**Terminal**|**Function**|**Description**|
|---|---|---|
|4|COM|Configurable relay output.|
|5|NO|Switching capacity:|
|6|NC|<br>24 V DC/8 A<br><br>250 V AC/8 A|
|||<br>125 V DC/0.4 A|
|||Minimum switching load: 5 V/10 mA|

<span id="page-47"></span>

**Table 12: Relay 3 Signals (X103)**

|**Terminal**|**Function**|**Description**|
|---|---|---|
|7|COM|Configurable relay output.|
|8|NO|Switching capacity:|
|||<br>24 V DC/8 A|
|||<br>250 V AC/8 A|
|||<br>125 V DC/0.4 A|
|||Minimum switching load: 5 V/10 mA|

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
