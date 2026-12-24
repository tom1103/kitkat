# 4 Control and Option Installation

## 4.1 Control Compartment Connections

**Table 2: Control Compartment Connections**

|**Terminal**|**Function**|**Connector type**|
|---|---|---|
|X1|Ethernet port|RJ45|
|X2|Ethernet port|RJ45|
|X0|Ethernet port (used for the PC tool)|RJ45 (Cabled to the door -XD3.1 Ethernet terminal)|
|Micro SD|MicroSD card|Micro SD|
|X62|24 V DC supply|2 x 3 spring force connector 0.2–1.5 mm<sup>2</sup>|
|X33|STO terminal|1 x 10 spring force connector 0.2–1.5 mm<sup>2</sup>|
|OptionBus|OptionBus (internal connection)|Custom|
|X80|Fiber optic link to power unit or star coupler board|LC-duplex|
|X9|Control panel terminal|iX Industrial|
|RTC battery|RTC battery|BR1632 (battery type)|

**Table 3: STO Terminal Signals (X33, XD2.2)**

|**Terminal on the**|**Function**|**Terminal block**|**Description**|
|---|---|---|---|
|**control board**||||
|41A<sup>(1)(1)</sup>|24 V|-XD2.2:41|+ 24 V DC Output|
|41B<sup>(1)</sup>|24 V|-XD2.2:41|+ 24 V DC Output|
|42|S.INA+|-XD2.2:42|+ Safe Input Channel A|
|43|S.INB+|-XD2.2:43|+ Safe Input Channel B|
|44|S.FB+|-XD2.2:44|+ STO Feedback|
|45A<sup>(1)</sup>|GND|-XD2.2:45|0 V/GND|
|45B<sup>(1)</sup>|GND|-XD2.2:45|0 V/GND|
|46|S.INA-|-XD2.2:46|- Safe Input Channel A|
|47|S.INB-|-XD2.2:47|- Safe Input Channel B|
|48|S.FB-|-XD2.2:48|- STO Feedback|

_1) Terminals 41A, 41B, 45A, and 45B have double pins to make connections easier._

For more information on the STO safety function, see _the iC7 Series Functional Safety Operating Guide, Air-cooled and Liquid-cooled System Modules_ (AE10, AE11, IE10, and IE11) or _the iC7-Automation Functional Safety Operating Guide, Frequency Converters_ (FE9 and FE10).

**Table 4: 24 V DC Supply Signals (X62, XD2.3)**

|**Terminal on the**|**Function**|**Terminal block**|**Description**|
|---|---|---|---|
|**control board**||||
|101|+24 V input|-XD2.3:101|Internal +24 V DC, 60 W control sup-|
||||ply|
|102|GND|-XD2.3:102|Power supply ground|

<span id="page-39"></span>

**Table 4: 24 V DC Supply Signals (X62, XD2.3) -** (continued)

|**Terminal on the**<br>**control board**|**Function**|**Terminal block**|**Description**|
|---|---|---|---|
|61|+24 V external input|-XD2.3:61|External +24 V DC control supply,<br>maximum 10 A.<br>Must be fuse-protected.<br>Possible to daisy chain for multiple<br>controllers.|
|62|GND|-XD2.3:62|Power supply ground|
|63|+24 V output|-XD2.3:63|+24 V DC output for daisy chain, only<br>available when the +24 V DC exter-<br>nal input control supply is used.|
|64|GND|-XD2.3:64|Power supply ground|

## 4.2 I/O and Relay Option Connections

![](_img/p0039-04.png){width=682px}

**Figure 46: I/O and Relay Option Terminal Block and Terminal Numbering**

**Table 5: I/O and Relay Option Signals**

|**Terminal**|**Function**|**Connector type**|
|---|---|---|
|X13|I/O terminal|2 x 11 spring force connector 0.2–1.5 mm<sup>2</sup>|
|X51|Thermistor input|1 x 2 spring force connector 0.25–2.5 mm<sup>2</sup>|
|X101|Relay 1|1 x 3 spring force connector 0.25–2.5 mm<sup>2</sup>|
|X102|Relay 2|1 x 3 spring force connector 0.25–2.5 mm<sup>2</sup>|
|X103|Relay 3|1 x 2 spring force connector 0.25–2.5 mm<sup>2</sup>|

<span id="page-40"></span>

**Table 6: I/O Terminal Signals (X13)**

|**Terminal**|**Function**|**Terminal block**|**Description**|
|---|---|---|---|
|11|+24 Vout|XD2.1:11|Control voltage output.|
|12|+24 Vout|XD2.1:12|24 V DC (-15...+20%)<br>Maximum current 200 mA<br>Short-circuit protected|
|13|DI 1|XD2.1:13|Configurable digital input, galvanically isolated.|
|14|DI 2|XD2.1:14|24 V DC, 0 < 5 V, 1 > 15 V.<br>|
|15|DI 3|XD2.1:15|Input load 7.5 mA constant current + 10 kΩresistive load, maximum pulse fre-<br>quency 100 kHz.|
|16|DI 4|XD2.1:16||
|17|DI 5|XD2.1:17||
|18|DI 6|XD2.1:18||
|19|DGND|XD2.1:19|Digital input ground, not isolated by default.|
|20|DGND|XD2.1:20|When using the internal +24 Voutsupply, connect the external jump wire be-<br>tween DGND and GND.<br>When using the external +24 V DC supply, remove the external jump wire be-<br>tween DGND and GND.|
|21|DO 1|XD2.1:21|Configurable digital output.<sup>(1)</sup>|
|22|DO 2|XD2.1:22|Push-pull 24 V/50 mA<br>Open collector (NPN/PNP) 48 V/50 mA<br>Short-circuit protected|
|23|GND|XD2.1:23|I/O ground.|
|24|GND|XD2.1:24|Ground for digital outputs, +10 V Ref, +24 Vout, analog inputs, and analog out-<br>puts.|
|31|AO 1|XD2.1:31|Configurable analog output.<br>Voltage mode:<br>l<br>0...10 V<br>l<br>RL≥ 1 kΩ<br>l<br>accuracy ≤ ± 0.5% of full scale<br>l<br>short-circuit protected<br>Current mode:<br>l<br>0...20 mA<br>l<br>RL≤ 600Ω<br>l<br>accuracy ≤ ± 0.5% of full scale<br>l<br>short-circuit protected|
|32|+10 V ref.|XD2.1:32|10 V (0...+3%), maximum current 10 mA|

<span id="page-41"></span>

**Table 6: I/O Terminal Signals (X13) -** (continued)

|**Terminal**|**Function**|**Terminal block**|**Description**|
|---|---|---|---|
|33|AI 1|XD2.1:33|Configurable analog input.|
|34|AI 2|XD2.1:34|Voltage mode:<br>l<br>0 ± 10 V<br>l<br>single-ended<br>l<br>Ri~ 10 kΩ|
||||l<br>accuracy ± 0.5% of full scale<br>Current mode:<br>l<br>0 ± 20 mA<br>l<br>differential<br>l<br>Ri~ 200Ω<br>l<br>accuracy ± 0.5% of full scale|
|35|GND|XD2.1:35|I/O ground.|
|36|GND|XD2.1:36|Ground for digital outputs, +10 V Ref, +24 Vout, analog inputs, and analog out-<br>t|
|37|GND|XD2.1:37|pus.|
|38|GND|XD2.1:38||

_1) Digital outputs are not recommended for main circuit breaker control, use relay outputs instead._

**Table 7: Thermistor Input Signals (X51)**

|**Terminal**|**Function**|**Terminal block**|**Description**|
|---|---|---|---|
|71|TI+|XD2.1:71|Thermistor input, galvanically isolated. Rtrip= 4 kΩ|
|72|TI-|XD2.1:72||

**Table 8: Relay 1 Signals (X101)**

|**Terminal**|**Function**|**Terminal block**|**Description**|
|---|---|---|---|
|1|COM|XD2.1:1|Configurable relay output.|
|2|NO|XD2.1:2|Switching capacity:|
|3|NC|XD2.1:3|l<br>24 V DC/8 A<br>l<br>250 V AC/8 A|
||||l<br>125 V DC/0.4 A|
||||Minimum switching load: 5 V/10 mA|

**Table 9: Relay 2 Signals (X102)**

|**Terminal**|**Function**|**Terminal block**|**Description**|
|---|---|---|---|
|4|COM|XD2.1:4|Configurable relay output.|
|5|NO|XD2.1:5|Switching capacity:|
|6|NC|XD2.1:6|l<br>24 V DC/8 A<br>l<br>250 V AC/8 A|
||||l<br>125 V DC/0.4 A<br>Minimum switching load: 5 V/10 mA|

<span id="page-42"></span>

**Table 10: Relay 3 Signals (X103)**

|**Terminal**|**Function**|**Terminal block**|**Description**|
|---|---|---|---|
|7|COM|XD2.1:7|Configurable relay output.|
|8|NO|XD2.1:8|Switching capacity:<br>l<br>24 V DC/8 A|
||||l<br>250 V AC/8 A|
||||l<br>125 V DC/0.4 A|
||||Minimum switching load: 5 V/10 mA|

## 4.3 Control Cable Routing

Use the control cable grommets and tubes to route the control cables into the control compartment. There are control cable grommets at the top and at the bottom of the cabinet. After installation, make sure that the grommet is tight.

![](_img/p0042-05.png){width=682px}

**Figure 47: Routing of Control Cables from the Top, FE9, FE10**

|1<br>Control cable grommets|2<br>Tubes|
|---|---|

<span id="page-43"></span>

![](_img/p0043-01.png){width=682px}

**Figure 48: Routing of Control Cables from the Top, AE10/11, IE10/11**

- 1 Control cable grommets 2 Two corks, to be removed when routing control cables from the top

- 3 Tubes, internal diameter 32 mm (1.3 in)

<span id="page-44"></span>

![](_img/p0044-01.png){width=682px}

**Figure 49: Routing of Control Cables from the Bottom, FE9, FE10**

- 1 Cable clamps 2 Protection plate 3 Control cable grommets

<span id="page-45"></span>

![](_img/p0045-01.png){width=696px}

*Figure 50: Routing of Control Cables from the Bottom, AE10/11, IE10/11*

## 4.4 Installing Boards to the Control Compartment

Use these instructions to install a board, for example an option board, to the mounting plate on the control compartment.

**NOTICE**

##### DAMAGE TO OPTION BOARDS

Do not install, remove, or replace option boards on the drive when the power is on. Doing this can cause damage to the boards.

l Switch off the drive before installing, removing, or replacing option boards on the drive.

1. Remove the screw that is pre-attached to the fixing point at the top of the mounting plate and keep it.

2. Slide the lower edge of the board to the mounting plate fixing point.

<span id="page-46"></span>

![](_img/p0046-01.png){width=638px}

**Figure 51: Installing a Board to the Control Compartment Mounting Plate**

![](_img/p0046-03.png){width=652px}

3. Use the screw to attach the board to the fixing point at the top.

4. Attach an option connector to the newly installed board and the board next to it.

5. Attach option terminal covers to the empty terminals.

## 4.5 Wiring of the I/O and Relay Options

The 2 first I/O option boards are wired into the terminal blocks on the control compartment, and the next ones directly into the option board terminals. The wiring of the boards:

- I/O and Relay Option OC7C1 as standard I/O: on the terminal block on the control compartment

- Relay Option OC7R0: on the terminal block on the control compartment

- General Purpose I/O OC7C0: on the terminal block on the control compartment

- I/O and Relay Option OC7C1 as an option: on the option board

## 4.6 Installing the Control Cables

1. Install the control cables into the option board or the terminal block.

<span id="page-47"></span>

See the pin numbering of the I/O and Relay Option in 4.2 <u>I/O and Relay Option Connections and the pin numbering of the</u> terminal blocks in <u>4.1 Control Compartment Connections.</u>

![](_img/p0047-02.png){width=638px}

**Figure 52: Example of Installing the Control Cables on the Option Board**

![](_img/p0047-04.png){width=652px}

<span id="page-48"></span>

![](_img/p0048-01.png){width=638px}

**Figure 53: Example of Installing the Control Cables on Terminals Blocks**

![](_img/p0048-03.png){width=652px}

2. Strip the control cables. Attach the control cables to the cable clamps on the control compartment.

The lower part of the cable clamp fixes the cable to the plate and provides strain relief. The upper part provides ~360° grounding for the cable shield.

![](_img/p0048-06.png){width=638px}

**Figure 54: Stripping the Cable and Using the Grounding Plates**

<span id="page-49"></span>

- 1 Stripping length, 10 mm (0.4 in) 2 Strain relief 3 Grounding

## 4.7 Installing the microSD Card

Supported microSD card types:

- SD

- SDHC

- SDXC

The microSC card must be formatted for the file system FAT32. It is recommended to use SDHC type cards as they are preformatted to FAT32.

1. Locate the microSD card hole on the control board of the control unit.

![](_img/p0049-09.png){width=638px}

**Figure 55: Location of the microSD Card**

   - 1 The microSD card

2. Push the new microSD card into the hole.

The contact area must face the text μSD on the right.

To remove the microSD card, push it. The microSD card pops out.

<span id="page-50"></span>
