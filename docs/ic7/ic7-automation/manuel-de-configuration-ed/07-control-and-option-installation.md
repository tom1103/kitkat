# 7 Control and Option Installation

## 7.1 General Information of the Control Compartment

The enclosed drive has a door-mounted control compartment for the control terminals, separated from the cabinet section. The control compartment is accessed through a separate door on the cabinet door.

Make sure that the control cables are long enough. This prevents tight bends in the cables between the control compartment and the frame of the drive and ensures that the control compartment can be fully opened during module maintenance.

The 2 first I/O option boards are wired into the terminal blocks on the control compartment, and the next ones directly into the option board terminals. The wiring of the boards:

- I/O and Relay Option OC7C1 as standard I/O: on the terminal block on the control compartment

- Relay Option OC7R0: on the terminal block on the control compartment

- General Purpose I/O OC7C0: on the terminal block on the control compartment

- I/O and Relay Option OC7C1 as an option: on the option board

## 7.2 Control Compartment Door Elements

![](_img/p0066-11.png){width=682px}

**Figure 61: Control Compartment Door Elements, FE9, FE10**

- 1 Control panel, -PGA

- 3 Run, ready, and fault lights (+IICD), -PF3, -PF4, -PF5

- 5 Mains contactor Local/Remote switch, -SF6

   - 2 Ethernet port, RJ45

   - 4 Mains contactor push button Open/Close, -SF7.1, -SF7.2

   - 6 Emergency stop button (+ILSS), -SFG

- 7 Filter cover and optional IP54 filter (+IP54)

<span id="page-67"></span>

![](_img/p0067-01.png){width=682px}

**Figure 62: Control Compartment Door Elements, AE10/11, IE10/11**

- 1 Filter cover and optional IP54 filter (+IP54) 2 Control panel (for the inverter module), -PGA 3 Ethernet port (for the inverter module), RJ45 4 Run, ready, and fault lights (+IICD), -PF3, -PF4, -PF5 5 Mains 0–enable switch, -SF11 6 Pre-charging MAN–AUTO switch, -SF12 7 Control panel (for the AFE module), -PGA2 8 Emergency stop button (+ILSS), -SFG

<span id="page-68"></span>

## 7.3 Control Compartment Internal Elements

![](_img/p0068-02.png){width=682px}

**Figure 63: Elements inside the Control Compartment, FE9**

- 1 Mains contactor terminals (+GAC0) -XD0

- 3 Grounding terminals, -PE

- 5 Option Extender OC7F2

- 7 230 V AC socket (CEE 7/3, +IGS0), or 115 V AC socket (US, +IGS1), or 230 V AC socket (UK, +IGS2), -XD10

- 9 Auxiliary AC supply terminals (+IHAS), or auxiliary AC voltage transformer terminals (+IHAT), -XD1

- 11 Auxiliary relay (+IBCH, +IAMH), -QAM

- 13 Option slots

- 15 Spring-type terminals, -XD2.1, -XD2.2

   - 2 Circuit breakers

   - 4 24 V DC power supply (TB7, TB7.1)

   - 6 I/O and Relay Option OC7C1

   - 8 Ethernet ports for fieldbus X1 and X2

   - 10 Cabinet heater terminals (+IBCH), -XD4

   - 12 Door fan thermostat, -BT4

   - 14 24 V DC terminals, -XD3

   - 16 Door device terminals, -XDJ

- 17 Terminals for I/O and relay options

<span id="page-69"></span>

![](_img/p0069-01.png){width=367px}

**Figure 64: Elements inside the Control Compartment, FE10**

- 1 24 V DC power supply (TB7, TB7.1)

- 3 Mains contactor terminals (+GACO), -XD0

- 5 Terminals for the cabinet heater option (+IBCH), -XD4

- 7 230 V AC socket (CEE 7/3, +IGS0), or 115 V AC socket (US, +IGS1), or 230 V AC socket (UK, +IGS2), -XD10

- 9 Option Extender OC7F2

- 11 I/O and Relay Option OC7C1

- 13 24 V DC terminals, -XD3

- 15 Door device terminals, -XDJ

   - 2 Grounding terminals, -PE

   - 4 Auxiliary AC supply terminals (+IHAS), or auxiliary AC voltage transformer terminals (+IHAT), -XD1

   - 6 Auxiliary relay (+IBCH, +IAMH), -QAM

   - 8 Circuit breakers

   - 10 Option slots

   - 12 Ethernet ports for fieldbus X1 and X2

   - 14 Spring-type terminals, -XD2.1, -XD2.2

   - 16 Terminals for I/O and relay options

- 17 Motor fan control/supply terminals (+ICF1...+ICF4), -FCK, - QA9

<span id="page-70"></span>

![](_img/p0070-01.png){width=682px}

**Figure 65: Elements inside the Control Compartment, AE10/11, IE10/11**

- 1 AFE terminals, -XD12.1 2 24 V DC power supply (+IFCS), -TB7 3 Grounding terminals, -PE 4 Fixed air circuit breaker terminals (+GACB), or withdrawable air circuit breaker terminals (+GACW), or mains contactor terminals (+GAC0) -XD0

- 5 Auxiliary AC supply terminals (+IHAS), or auxiliary AC 6 Terminals for the cabinet heater option, -XD4 voltage transformer terminals (+IHAT), -XD1

- 7 230 V AC socket (CEE 7/3, +IGS0), or 115 V AC socket (US, 8 Strain relief and EMC grounding +IGS1), or 230 V AC socket (UK, +IGS2), -XD10

- 9 Motor fan control/supply terminals (+ICF1...+ICF4), -FCK, - 10 Option slots for the inverter module: AA1 = I/O and Relay QA9 Option OC7C1, AA2 = control board, AA3 + AA4 = option boards

- 11 Option slots for the inverter module: AA5, AA6, AA7 = 12 Options slots for the AFE module: AB2 =control board, AB3 option boards. Option slot for the AFE module: AB1 = I/O = option board and Relay Option OC7C1.

![](_img/p0070-04.png){width=701px}

<span id="page-71"></span>

- 13 Options slot AB4 = star coupler board for AFE, AA8 = star 14 24 V DC terminals, -XD3 coupler board for inverter

- 15 Spring-type terminals, -XD2.1, -XD2.2, -XD2.3 16 Door device terminals, -XDJ 17 Reserved for option terminals, for example, option slot AA3 terminals or insulation monitoring terminals (+IMIF)

   - 16 Door device terminals, -XDJ

## 7.4 Control Compartment Connections

**Table 12: Control Compartment Connections**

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

**Table 13: STO Terminal Signals (X33, XD2.2)**

|**Terminal on the**<br>**control board**|**Function**|**Terminal block**|**Description**|
|---|---|---|---|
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

<span id="page-72"></span>

**Table 14: 24 V DC Supply Signals (X62, XD2.3)**

|**Terminal on the**<br>**control board**|**Function**|**Terminal block**|**Description**|
|---|---|---|---|
|101|+24 V input|-XD2.3:101|Internal +24 V DC, 60 W control sup-<br>ply|
|102|GND|-XD2.3:102|Power supply ground|
|61|+24 V external input|-XD2.3:61|External +24 V DC control supply,<br>maximum 10 A.<br>Must be fuse-protected.<br>Possible to daisy chain for multiple<br>controllers.|
|62|GND|-XD2.3:62|Power supply ground|
|63|+24 V output|-XD2.3:63|+24 V DC output for daisy chain, only<br>available when the +24 V DC exter-<br>nal input control supply is used.|
|64|GND|-XD2.3:64|Power supply ground|

## 7.5 Star Coupler Board

Enclosed drives consist of multiple power units that are connected via a star coupler board to 1 control unit.

![](_img/p0072-05.png){width=682px}

**Figure 66: Terminal and Indicator Light Locations on the 4-port Star Coupler Board**

<span id="page-73"></span>

![](_img/p0073-01.png){width=682px}

**Figure 67: Terminal and Indicator Light Locations on the 8-port Star Coupler Board**

- 1 Board configuration status indicator 2 +24 V power status indicator 3 Power unit connection status indicators 4 Fiber connection to the power unit (X301–X316) 5 +24 V power supply (X65) 6 Fiber connection to the control board (X90) 7 Control link status indicator 8 Ethernet speed indicator 9 Ethernet link activity indicator 10 Ethernet port (X7)

<span id="page-74"></span>

## 7.6 I/O and Relay Option Connections

![](_img/p0074-02.png){width=682px}

**Figure 68: I/O and Relay Option Terminal Block and Terminal Numbering**

**Table 15: I/O and Relay Option Signals**

|**Terminal**|**Function**|**Connector type**|
|---|---|---|
|X13|I/O terminal|2 x 11 spring force connector 0.2–1.5 mm<sup>2</sup>|
|X51|Thermistor input|1 x 2 spring force connector 0.25–2.5 mm<sup>2</sup>|
|X101|Relay 1|1 x 3 spring force connector 0.25–2.5 mm<sup>2</sup>|
|X102|Relay 2|1 x 3 spring force connector 0.25–2.5 mm<sup>2</sup>|
|X103|Relay 3|1 x 2 spring force connector 0.25–2.5 mm<sup>2</sup>|

**Table 16: I/O Terminal Signals (X13)**

|**Terminal**|**Function**|**Terminal block**|**Description**|
|---|---|---|---|
|11|+24 Vout|XD2.1:11|Control voltage output.|
|12|+24 Vout|XD2.1:12|24 V DC (-15...+20%)<br>Maximum current 200 mA|
||||Short-circuit protected|
|13|DI 1|XD2.1:13|Configurable digital input, galvanically isolated.|
|14<br>15|DI 2<br>DI 3|XD2.1:14<br>XD2.1:15|24 V DC, 0 < 5 V, 1 > 15 V.<br>Input load 7.5 mA constant current + 10 kΩresistive load, maximum pulse fre-<br>quency 100 kHz.|
|16|DI 4|XD2.1:16||
|17|DI 5|XD2.1:17||
|18|DI 6|XD2.1:18||

<span id="page-75"></span>

**Table 16: I/O Terminal Signals (X13) -** (continued)

|**Terminal**|**Function**|**Terminal block**|**Description**|
|---|---|---|---|
|19|DGND|XD2.1:19|Digital input ground, not isolated by default.|
|20|DGND|XD2.1:20|When using the internal +24 Voutsupply, connect the external jump wire be-<br>tween DGND and GND.<br>When using the external +24 V DC supply, remove the external jump wire be-<br>tween DGND and GND.|
|21|DO 1|XD2.1:21|Configurable digital output.<sup>(1)</sup>|
|22|DO 2|XD2.1:22|Push-pull 24 V/50 mA<br>Open collector (NPN/PNP) 48 V/50 mA<br>Short-circuit protected|
|23|GND|XD2.1:23|I/O ground.|
|24|GND|XD2.1:24|Ground for digital outputs, +10 V Ref, +24 Vout, analog inputs, and analog out-<br>puts.|
|31|AO 1|XD2.1:31|Configurable analog output.<br>Voltage mode:<br>l<br>0...10 V<br>l<br>RL≥ 1 kΩ<br>l<br>accuracy ≤ ± 0.5% of full scale<br>l<br>short-circuit protected<br>Current mode:<br>l<br>0...20 mA<br>l<br>RL≤ 600Ω<br>l<br>accuracy ≤ ± 0.5% of full scale<br>l<br>short-circuit protected|
|32|+10 V ref.|XD2.1:32|10 V (0...+3%), maximum current 10 mA|
|33|AI 1|XD2.1:33|Configurable analog input.|
|34|AI 2|XD2.1:34|Voltage mode:<br>l<br>0 ± 10 V<br>l<br>single-ended<br>l<br>Ri~ 10 kΩ<br>l<br>accuracy ± 0.5% of full scale<br>Current mode:<br>l<br>0 ± 20 mA<br>l<br>differential<br>l<br>Ri~ 200Ω<br>l<br>accuracy ± 0.5% of full scale|
|35|GND|XD2.1:35|I/O ground.|
|36|GND|XD2.1:36|Ground for digital outputs, +10 V Ref, +24 Vout, analog inputs, and analog out-<br>uts|
|37|GND|XD2.1:37|p.|
|38|GND|XD2.1:38||

_1) Digital outputs are not recommended for main circuit breaker control, use relay outputs instead._

<span id="page-76"></span>

**Table 17: Thermistor Input Signals (X51)**

|**Terminal**|**Function**|**Terminal block**|**Description**|
|---|---|---|---|
|71|TI+|XD2.1:71|Thermistor input, galvanically isolated. Rtrip= 4 kΩ|
|72|TI-|XD2.1:72||

**Table 18: Relay 1 Signals (X101)**

|**Terminal**|**Function**|**Terminal block**|**Description**|
|---|---|---|---|
|1|COM|XD2.1:1|Configurable relay output.|
|2|NO|XD2.1:2|Switching capacity:|
|3|NC|XD2.1:3|l<br>24 V DC/8 A<br>l<br>250 V AC/8 A|
||||l<br>125 V DC/0.4 A|
||||Minimum switching load: 5 V/10 mA|

**Table 19: Relay 2 Signals (X102)**

|**Terminal**|**Function**|**Terminal block**|**Description**|
|---|---|---|---|
|4|COM|XD2.1:4|Configurable relay output.|
|5|NO|XD2.1:5|Switching capacity:|
|6|NC|XD2.1:6|l<br>24 V DC/8 A<br>l<br>250 V AC/8 A|
||||l<br>125 V DC/0.4 A<br>Minimum switching load: 5 V/10 mA|

**Table 20: Relay 3 Signals (X103)**

|**Terminal**|**Function**|**Terminal block**|**Description**|
|---|---|---|---|
|7|COM|XD2.1:7|Configurable relay output.|
|8|NO|XD2.1:8|Switching capacity:|
||||l<br>24 V DC/8 A|
||||l<br>250 V AC/8 A|
||||l<br>125 V DC/0.4 A|
||||Minimum switching load: 5 V/10 mA|

## 7.7 I/O and Relay Option Interface

### 7.7.1 Analog Inputs

The I/O and Relay Option has 2 analog inputs that can be configured with the software to voltage input or current input. The Table 21 shows the specification for the analog inputs.

The analog inputs are protected in overvoltage conditions.

**Table 21: Analog Input Types, Values, and Tolerances**

|**Parameter**|**Value**|
|---|---|
|Measuring range: voltage mode|-10...+10 V|
|Measuring range: current mode|-20...+20 mA|

<span id="page-77"></span>

iC7-Automation Air-cooled Enclosed Drives > Design Guide > Control and Option Installation

**Table 21: Analog Input Types, Values, and Tolerances -** (continued)

|**Parameter**|**Value**|
|---|---|
|Input impedance|Voltage mode ≈ 10 kΩ|
||Current mode ≈ 200Ω|
|Accuracy|0.5% of full scale|
|Reaction time|0...90% step: < 1 ms|
|Number of inputs|2|
|Overvoltage limit|+15/-15 V|
|Overcurrent limit|+32/-32 mA|
|Electrical fast transient (EFT)|2 kV|

### 7.7.2 Analog Outputs

The I/O and Relay Option has 1 analog output that can be configured with the software to voltage output or current output. Table 22 shows the specification for the analog output.

The analog output is protected in overvoltage conditions.

**Table 22: Analog Output Types and Values**

|**Parameter**|**Value**|
|---|---|
|Output voltage range|0...10 V|
|Output current range|0...20 mA|
|Accuracy|0.5% of full scale|
|Reaction time|0...90% step: <1 ms|
|Electrical fast transient (EFT)|2 kV|

![](_img/p0077-08.png){width=682px}

**Figure 69: Allowed Load Resistance of Analog Output in Current Mode**

A Load resistance B Allowed load resistance C Output current

![](_img/p0077-11.png){width=720px}

<span id="page-78"></span>

### 7.7.3 Digital Inputs

The I/O and Relay Option has 6 digital inputs. By default, the digital inputs are not isolated, because there is an external wire between the connector pins 19 (DGND) and 23 (GND). The digital inputs can be functionally isolated from the PCB ground of the I/O and Relay Option by removing the wire. The digital inputs are polarity free.

Digital inputs are overvoltage protected.

**Table 23: Digital Inputs Logic Levels and Other Requirements**

|**Parameter**|**Value**|
|---|---|
|Recommended operation voltage|0...24 V +20%/-10%|
|Overvoltage limit|33 V|
|Logic level|0 = VTL≤ 5 V|
||1 = VTH≥ 15 V|
|Input load|7.5 mA constant current and 10 kΩresistive load|
|Reaction time|< 5 µs|
|Maximum frequency|100 kHz|
|Electrical fast transient (EFT)|2 kV|

### 7.7.4 Digital Outputs

The I/O and Relay Option has 2 digital outputs. The digital outputs are the push-pull type. The digital outputs can also be used as the open collector type.

The digital outputs are short-circuit protected.

**Table 24: Digital Output Voltage and Current**

|**Parameter**|**Value**|
|---|---|
|Output voltage|0 = max 2 V|
||1 = min 20 V|
|Rated current|±50 mA|
|Overcurrent limit|±80 mA|
|Maximum voltage when used as open collector output|48 V|
|Maximum frequency|100 kHz|
|Electrical fast transient (EFT)|2 kV|

_1) Control unit power supply 24 V +20%/-10% and I_ load _max 50 mA_

### 7.7.5 Relay Outputs

The I/O and Relay Option has 3 relay outputs. Relay 1 and Relay 2 have NO and NC contacts [1 form C (CO)]. Relay 3 has only an NO contact [1 form A (NO)]. The relay output interface is reinforced for system voltages ≤ 300 V. The lifetime for relays is 100.000 cycles.

**Table 25: Relay Output Values**

|**Parameter**|**Value**|
|---|---|
|Rated voltage|250 V AC|
|Maximum switching voltage|400 V AC|
|Rated current|8 A|
|Breaking capacity maximum|2000 VA|

<span id="page-79"></span>

**Table 25: Relay Output Values -** (continued)

|**Parameter**|**Value**|
|---|---|
|Operate time maximum|9 ms|
|Release time maximum|5 ms|
|DC breaking capacity|SeeFigure<br>70<br>.|

![](_img/p0079-03.png){width=682px}

**Figure 70: Maximum DC Load Breaking Capacity**

![](_img/p0079-05.png){width=696px}

### 7.7.6 Analog Reference Voltage Output

The I/O and Relay Option contains 1 analog reference voltage output.

**Table 26: Analog Reference Voltage Output Values**

|**Parameter**|**Value**|
|---|---|
|Nominal voltage|10 V|
|Accuracy|-3...+3% of nominal voltage|
|Maximum output current|10 mA|
|Short-circuit current|13 mA|
|Electrical fast transient (EFT)|2 kV|

### 7.7.7 24 V DC Voltage Output

The I/O and Relay Option contains 1 voltage output of 24 V DC.

**Table 27: 24 V DC Voltage Output**

|**Parameter**|**Value**|
|---|---|
|Nominal voltage|24 V|
|Accuracy|-15...+20%|
|Maximum output current|200 mA|
|Short-circuit current|250 mA|
|Electrical fast transient (EFT)|2 kV|

<span id="page-80"></span>

### 7.7.8 Thermistor Input

The I/O and Relay Option contains 1 thermistor input. Thermistor input has basic isolation for system voltages ≤ 600 V and reinforced isolation for system voltages ≤ 300 V (OVC III 3000 m). For system voltage of 600 V, supplementary insulation is necessary at the motor end.

**Table 28: Thermistor Input**

|**Parameter**|**Value**|
|---|---|
|Electrical fast transient (EFT)|2 kV|
|Sensor|Rtrip4.0 kΩ (PTC)|

## 7.8 Control Cable Routing

Use the control cable grommets and tubes to route the control cables into the control compartment. There are control cable grommets at the top and at the bottom of the cabinet. After installation, make sure that the grommet is tight.

![](_img/p0080-07.png){width=682px}

**Figure 71: Routing of Control Cables from the Top, FE9, FE10**

|1<br>Control cable grommets|2<br>Tubes|
|---|---|

<span id="page-81"></span>

![](_img/p0081-01.png){width=682px}

**Figure 72: Routing of Control Cables from the Top, AE10/11, IE10/11**

- 1 Control cable grommets 2 Two corks, to be removed when routing control cables from the top

- 3 Tubes, internal diameter 32 mm (1.3 in)

<span id="page-82"></span>

![](_img/p0082-01.png){width=682px}

**Figure 73: Routing of Control Cables from the Bottom, FE9, FE10**

- 1 Cable clamps 2 Protection plate 3 Control cable grommets

<span id="page-83"></span>

![](_img/p0083-01.png){width=696px}

*Figure 74: Routing of Control Cables from the Bottom, AE10/11, IE10/11*

## 7.9 Installing Boards to the Modular Control Unit

Use these instructions to install a board, for example an option board, to the mounting plate of the modular control unit.

**NOTICE**

##### DAMAGE TO OPTION BOARDS

Do not install, remove, or replace option boards on the drive when the power is on. Doing this can cause damage to the boards.

l Switch off the drive before installing, removing, or replacing option boards on the drive.

1. Remove the screw that is pre-attached to the fixing point at the top of the mounting plate and keep it.

2. Slide the lower edge of the board to the mounting plate fixing point.

<span id="page-84"></span>

![](_img/p0084-01.png){width=638px}

**Figure 75: Installing a Board to the Modular Control Unit Mounting Plate**

|1<br>Option connector|2<br>Option terminal cover|
|---|---|
|3<br>Option board|4<br>Fixing point at the top|
|5<br>Fixing point at the middle|6<br>Fixing point at the bottom|

3. Use the screw to attach the board to the fixing point at the top.

4. Attach an option connector to the newly installed board and the board next to it.

5. Attach option terminal covers to the empty terminals.

## 7.10 Installing the Control Cables

### 7.10.1 Requirements for the Control Cables

Requirements for the control cables:

- Wire size: 0.25–4 mm<sup>2</sup> (22–12 AWG)

- Wire size with end ferrule: 0.25–2.5 mm<sup>2</sup> (22–14 AWG)

- Wire stripping length: 10–12 mm (0.4–0.5 in)

Make sure that the control cables are long enough to prevent tight bends in the cables between the control compartment and the frame of the drive. Use a flexible cable with fine-stranded wires meant for mobile installation.

### 7.10.2 Installing the Control Cables

1. Install the control cables into the option board or the terminal block.

<span id="page-85"></span>

See the pin numbering of the I/O and Relay Option in 7.6 <u>I/O and Relay Option Connections and the pin numbering of the</u> terminal blocks in <u>7.4 Control Compartment Connections.</u>

![](_img/p0085-02.png){width=638px}

**Figure 76: Example of Installing the Control Cables on the Option Board**

![](_img/p0085-04.png){width=652px}

<span id="page-86"></span>

![](_img/p0086-01.png){width=638px}

**Figure 77: Example of Installing the Control Cables on Terminals Blocks**

![](_img/p0086-03.png){width=652px}

2. Strip the control cables. Attach the control cables to the cable clamps on the control compartment.

The lower part of the cable clamp fixes the cable to the plate and provides strain relief. The upper part provides ~360° grounding for the cable shield.

![](_img/p0086-06.png){width=638px}

**Figure 78: Stripping the Cable and Using the Grounding Plates**

<span id="page-87"></span>

|1<br>Stripping length, 10 mm (0.4 in)<br>3<br>Grounding|2<br>Strain relief|
|---|---|

<span id="page-88"></span>
