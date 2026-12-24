# 8 Control Unit

## 8.1 Modular Control Unit

The maximum input power of the internal 24 V DC power supply is 60 W.

**NOTICE**

##### EXTERNAL 24 V DC POWER SUPPLY OPTIONAL

- The power units of the air-cooled system modules provide a 24 V DC power supply for the control unit. But it is also possible to provide an external 24 V DC +15%/-10% power supply for the control unit.

**NOTICE**

##### CABLE INSULATION

l Insulation between 2 circuits must be designed according to the circuit that has the highest voltage.

**NOTICE**

##### SEPARATE 24 V WIRES FROM 115/240 V CABLES

The 24 V wires must be separated from the 115 V/240 V cables. If they are not separated, all wirings must be made with shielded 115 V/240 V cables.

**NOTICE**

##### SIGNAL CABLES

l It is recommended to use shielded/twisted pair signal cables.

**Table 22: Maximum Power Consumption of the Control Unit Components**

|**Component**|**Power consumption [W]**|
|---|---|
|Control unit, including control panel|6|
|Star coupler board|4|
|I/O and Relay Option, 250 mA at 24 Vout|8|
|Any other option board, 1 pcs|4|

The system modules are controlled with the modular control unit. The control and I/O board circuits are DVC As circuits. The control unit and the system modules are connected via fiber optics. When 2 or more parallel system modules are used, a star coupler board is needed. The modular control unit provides an interface towards the customer's upper control system. The control unit includes 2 Ethernet ports for a fieldbus connection. Daisy chaining the fieldbus is supported for typical protocols, such as Modbus TCP and PROFINET RT. Additional functional extensions can be added to incorporate analog and digital inputs and outputs as well as other functionality such as temperature measurement or voltage measurement. A control panel is available for local control.

The modular control unit can be mounted nearby to or remotely from the power unit. The control unit consists of various boards installed on a mounting plate. The boards are connected to each other with option connectors. Several boards and mounting plates can be installed in parallel.

There are 3 different mechanical board types in the modular control unit:

- Control board

- Star coupler board

<span id="page-75"></span>

- Functional extensions, for example:

   - ¢ I/O and Relay Option OC7C1

   - ¢ Encoder/Resolver Option OC7M0

   - ¢ Temperature measurement option

   - ¢ Voltage measurement option

See more information on the option boards in the relevant installation guides and operating guides.

![](_img/p0075-07.png){width=682px}

**Figure 63: Example of the Modular Control Unit**

- 1 Mounting plate

- 3 Grounding plate extension

- 5 Control board

   - 2 Base grounding plate 4 I/O and Relay Option

   - 6 Option board

- 7 Option connector

## 8.2 Control Board

![](_img/p0075-16.png){width=375px}

**Figure 64: The Control Board**

<span id="page-76"></span>

|A|Status indicators (FAULT, WARN, READY)|B<br>Fieldbus indicators (ST, X1, X2) and Ethernet port<br>indicators (X0)|
|---|---|---|
|1|Control panel connector (X9)|2<br>Fiber optic link to power unit (X80)|
|3|24 V DC supply (X62)|4<br>microSD card|
|5|RTC battery holder|6<br>Ethernet port (X0)|
|7|Ethernet port (X1)|8<br>Ethernet port (X2)|

## 8.3 Definitions of the Indicator Lights on the Control Board

**Table 23: Definitions of the Indicator Lights on the Control Board**

|**Indicator name**|**Function (color)**|**Description**|
|---|---|---|
|Fault|On (red)|Fault active|
|Warn|On (yellow)|Warning active|
|Ready|On (white)|Ready for operation|
||Blinking 1 Hz (white)|Power on, not ready|
|Fault+Warn+Ready|Blinking (red + yellow + white)|Winking from an external application. Can be used for identifying where the<br>external application is wirelessly connected to.|
|X0 link activity|Off|No link|
||On (green)|Link OK, no data|
||Blinking (green)|Link OK, data communication|
|X0 link speed|Off|No link or 10 Mbps link|
||On (orange)|100 Mbps link|

For the description of the fieldbus indicators (ST, X1, X2), see the relevant application guide.

## 8.4 Control Board Connections

**Table 24: Control Board Connections**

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
|RTC battery|RTC battery|Battery type:<br>l<br>Panasonic BR1632A (3 V +125 °C)<br>l<br>Jauch Quartz CR1632 (246335) (3 V, +85 °C)<br>l<br>Renata Batteries CR1632 (3 V, +85 °C)|

<span id="page-77"></span>

![](_img/p0077-01.png){width=682px}

**Figure 65: Control Board Terminal Block and Terminal Numbering**

**Table 25: STO Terminal Signals (X33) for the Inverter Module**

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

**Table 26: 24 V DC Supply Signals (X62)**

|**Terminal**|**Function**|**Description**|
|---|---|---|
|101|+24 V input|Internal +24 V DC, 60 W control supply|
|102|GND|Power supply ground|
|61|+24 V external input|External +24 V DC control supply, maximum 10 A.<br>Must be fuse-protected.|
|||Possible to daisy chain for multiple controllers.|
|62|GND|Power supply ground|

<span id="page-78"></span>

**Table 26: 24 V DC Supply Signals (X62) -** (continued)

|**Terminal**|**Function**|**Description**|
|---|---|---|
|63|+24 V output|+24 V DC output for daisy chain, only available when the +24 V DC external input control|
|||supply is used.|
|64|GND|Power supply ground|

For the circuit diagrams of the control unit, see 10.3.13 <u>Wiring Diagrams of the +24 V Supply for the Control Unit.</u>

## 8.5 Star Coupler Board

System modules for high current ratings consist of multiple power units that are connected via a star coupler board to 1 control unit.

With the star coupler board, it is possible to connect up to 8 power units depending on voltage range and product type.

It is recommended to use an external 24 V power supply connected to the top of the star coupler board. The 24 V supply from the control board is supervised, so it is cut if consumption is exceeded due to external short circuits. The fiber connection is always needed between the control board and star coupler board.

The star coupler board can be installed next to the control unit. The star coupler board can also be installed near the power units to make the cabling from the star coupler board to the power units easier. See <u>Figure 69.</u>

![](_img/p0078-09.png){width=682px}

**Figure 66: Terminal and Indicator Light Locations on the 4-port Star Coupler Board**

<span id="page-79"></span>

![](_img/p0079-01.png){width=682px}

**Figure 67: Terminal and Indicator Light Locations on the 8-port Star Coupler Board**

- 1 Board configuration status indicator

- 3 Power unit connection status indicators

- 5 +24 V power supply (X65)

- 7 Control link status indicator

- 9 Ethernet link activity indicator

- 2 +24 V power status indicator

- 4 Fiber connection to the power unit (X301–X316)

- 6 Fiber connection to the control board (X90)

- 8 Ethernet speed indicator

- 10 Ethernet port (X7)

![](_img/p0079-13.png){width=682px}

**Figure 68: Control Connection**

![](_img/p0079-15.png){width=696px}

<span id="page-80"></span>

![](_img/p0080-01.png){width=682px}

**Figure 69: Example Control Connection with a Star Coupler Board: 3 Power Units in Parallel**

|1<br>Control board|2<br>Star coupler board|
|---|---|
|3<br>3 power units||

## 8.6 Definitions of the Indicator Lights on the Star Coupler Board

**Table 27: Definitions of the Indicator Lights on the Star Coupler Board**

|**Indicator name**|**Function (color)**|**Description**|
|---|---|---|
|Configuration status|Off|During booting, until the software configuration is executed.|
||Blinking 10 Hz<br>(green)|Software updating.|
||On (green)|Board configuration succeeded and all port communication works as intended.|
||On (red)|Board configuration failed or any port communication failed on startup or during<br>run.|
|24 V power status|On (white)|Star coupler board is powered.<sup>(1)</sup>|
|Power unit link status (X301–|Off|No link established.|
|X316)|On (green)|Link established.|
|Control link status|Off|No link established.|
||On (green)|Link established.|
|Ethernet speed|Off|No link or 10 Mbps link|
||On (orange)|100 Mbps link|
|Ethernet link activity|Off|No link|
||On (green)|Link OK, no data|
||Blinking (green)|Link OK, data communication|

_1) If there is no software on the star coupler board or the software cannot be executed, the indicator light does not turn on._

<span id="page-81"></span>

## 8.7 Star Coupler Board Connections

**Table 28: Star Coupler Board Connections**

|**Terminal**|**Function**|**Connector type**|
|---|---|---|
|X7|Ethernet port|RJ45|
|X65|24 V DC supply|2 x spring force connector 2.5 mm<sup>2</sup>|
|X90|Fiber optic link to control board|LC-duplex|
|X301–X316|Fiber optic link to power unit|LC-duplex|

**Table 29: 24 V DC Supply Signals (X65)**

|**Terminal**|**Function**|**Description**|
|---|---|---|
|61|+24 V external input|External +24 V DC star coupler supply, maximum 10 A. Must be fuse-protected.|
|62|GND|Power supply ground|

## 8.8 I/O and Relay Option (OC7C1) Connections

![](_img/p0081-07.png){width=682px}

**Figure 70: I/O and Relay Option Terminal Block and Terminal Numbering**

**Table 30: I/O and Relay Option (OC7C1) Signals**

|**Terminal**|**Function**|**Connector type**|
|---|---|---|
|X13|I/O terminal|2 x 11 spring-force connector 0.2–1.5 mm<sup>2</sup>|
|X51|Thermistor input|1 x 2 spring-force connector 0.25–2.5 mm<sup>2</sup>|
|X101|Relay 1|1 x 3 spring-force connector 0.25–2.5 mm<sup>2</sup>|
|X102|Relay 2|1 x 3 spring-force connector 0.25–2.5 mm<sup>2</sup>|
|X103|Relay 3|1 x 2 spring-force connector 0.25–2.5 mm<sup>2</sup>|

<span id="page-82"></span>

**Table 31: I/O Terminal Signals (X13)**

|**Terminal**|**Function**|**Description**|
|---|---|---|
|11|+24 Vout|Control voltage output.|
|12|+24 Vout|24 V DC (-15...+20%)<br>Maximum current 200 mA<br>Short-circuit protected|
|13|DI 1|Configurable digital input, galvanically isolated.|
|14|DI 2|24 V DC, 0 < 5 V, 1 > 15 V.|
|15|DI 3|Input load 7.5 mA constant current + 10 kΩresistive load, maximum pulse frequency 100 kHz.|
|16|DI 4||
|17|DI 5||
|18|DI 6||
|19|DGND|Digital input ground, not isolated by default.|
|20|DGND|When using the internal +24 Voutsupply, connect the external jump wire between DGND and GND.<br>When using the external +24 V DC supply, remove the external jump wire between DGND and GND.|
|21|DO 1|Configurable digital output.<sup>(1)</sup>|
|22|DO 2|Push-pull 24 V/50 mA<br>Open collector (NPN/PNP) 48 V/50 mA<br>Short-circuit protected|
|23|GND|I/O ground.|
|24|GND|Ground for digital outputs, +10 V Ref, +24 Vout, analog inputs, and analog outputs.|
|31|AO 1|Configurable analog output.<br>Voltage mode:<br>l<br>0...10 V<br>l<br>RL≥ 1 kΩ<br>l<br>Accuracy ≤ ± 0.5% of full scale<br>l<br>Short-circuit protected<br>Current mode:<br>l<br>0...20 mA<br>l<br>RL≤ 600Ω<br>l<br>Accuracy ≤ ± 0.5% of full scale|
|||l<br>Short-circuit protected|
|32|+10 V ref.|10 V (0...+3%), maximum current 10 mA|

<span id="page-83"></span>

**Table 31: I/O Terminal Signals (X13) -** (continued)

|**Terminal**|**Function**|**Description**|
|---|---|---|
|33|AI 1|Configurable analog input.|
|34|AI 2|Voltage mode:<br>l<br>0 ± 10 V|
|||l<br>Single-ended|
|||l<br>Ri~ 10 kΩ|
|||l<br>Accuracy ± 0.5% of full scale|
|||Current mode:|
|||l<br>0 ± 20 mA<br>l<br>Differential|
|||l<br>Ri~ 200Ω|
|||l<br>Accuracy ± 0.5% of full scale|
|35|GND|I/O ground.|
|36|GND|Ground for digital outputs, +10 V Ref, +24 Vout, analog inputs, and analog outputs.|
|37|GND||
|38|GND||

_1) Digital outputs are not recommended for main circuit breaker control, use relay outputs instead._

**Table 32: Thermistor Input Signals (X51)**

|**Terminal**|**Function**|**Description**|
|---|---|---|
|71|TI+|Thermistor input, galvanically isolated. Rtrip= 4 kΩ|
|72|TI-||

**Table 33: Relay 1 Signals (X101)**

|**Terminal**|**Function**|**Description**|
|---|---|---|
|1|COM|Configurable relay output.|
|2|NO|Switching capacity:|
|3|NC|l<br>24 V DC/8 A<br>l<br>250 V AC/8 A|
|||l<br>125 V DC/0.4 A|
|||Minimum switching load: 5 V/10 mA|

**Table 34: Relay 2 Signals (X102)**

|**Terminal**|**Function**|**Description**|
|---|---|---|
|4|COM|Configurable relay output.|
|5|NO|Switching capacity:|
|6|NC|l<br>24 V DC/8 A<br>l<br>250 V AC/8 A|
|||l<br>125 V DC/0.4 A<br>Minimum switching load: 5 V/10 mA|

<span id="page-84"></span>

**Table 35: Relay 3 Signals (X103)**

|**Terminal**|**Function**|**Description**|
|---|---|---|
|7|COM|Configurable relay output.|
|8|NO|Switching capacity:|
|||l<br>24 V DC/8 A|
|||l<br>250 V AC/8 A|
|||l<br>125 V DC/0.4 A|
|||Minimum switching load: 5 V/10 mA|

## 8.9 I/O and Relay Option Interface

### 8.9.1 Analog Inputs

The I/O and Relay Option has 2 analog inputs that can be configured with the software to voltage input or current input. Table 36 shows the specification for the analog inputs.

The analog inputs are protected in overvoltage conditions.

**Table 36: Analog Input Types, Values, and Tolerances**

|**Parameter**|**Value**|
|---|---|
|Measuring range: voltage mode|-10...+10 V|
|Measuring range: current mode|-20...+20 mA|
|Input impedance|Voltage mode ≈ 10 kΩ|
||Current mode ≈ 200Ω|
|Accuracy|0.5% of full scale|
|Reaction time|0...90% step: < 1 ms|
|Number of inputs|2|
|Overvoltage limit|+15/-15 V|
|Overcurrent limit|+32/-32 mA|
|Electrical fast transient (EFT)|2 kV|

### 8.9.2 Analog Outputs

The I/O and Relay Option has 1 analog output that can be configured with the software to voltage output or current output. Table 37 shows the specification for the analog output.

The analog output is protected in overvoltage conditions.

**Table 37: Analog Output Types and Values**

|**Parameter**|**Value**|
|---|---|
|Output voltage range|0...10 V|
|Output current range|0...20 mA|
|Accuracy|0.5% of full scale|
|Reaction time|0...90% step: <1 ms|
|Electrical fast transient (EFT)|2 kV|

<span id="page-85"></span>

![](_img/p0085-01.png){width=682px}

**Figure 71: Allowed Load Resistance of Analog Output in Current Mode**

![](_img/p0085-03.png){width=696px}

### 8.9.3 Digital Inputs

The I/O and Relay Option has 6 digital inputs. By default, the digital inputs are not isolated, because there is an external wire between the connector pins 19 (DGND) and 23 (GND). The digital inputs can be functionally isolated from the PCB ground of the I/O and Relay Option by removing the wire. The digital inputs are polarity free.

Digital inputs are overvoltage protected.

**Table 38: Digital Inputs Logic Levels and Other Requirements**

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

### 8.9.4 Digital Outputs

The I/O and Relay Option has 2 digital outputs. The digital outputs are the push-pull type. The digital outputs can also be used as the open collector type.

The digital outputs are short-circuit protected.

<span id="page-86"></span>

**Table 39: Digital Output Voltage and Current**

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

### 8.9.5 Relay Outputs

The I/O and Relay Option has 3 relay outputs. Relay 1 and Relay 2 have NO and NC contacts [1 form C (CO)]. Relay 3 has only an NO contact [1 form A (NO)]. The relay output interface is reinforced for system voltages ≤ 300 V. The lifetime for relays is 100.000 cycles.

**Table 40: Relay Output Values**

|**Parameter**|**Value**|
|---|---|
|Rated voltage|250 V AC|
|Maximum switching voltage|400 V AC|
|Rated current|8 A|
|Breaking capacity maximum|2000 VA|
|Operate time maximum|9 ms|
|Release time maximum|5 ms|
|DC breaking capacity|SeeFigure<br>72<br>.|

![](_img/p0086-08.png){width=682px}

**Figure 72: Maximum DC Load Breaking Capacity**

B DC voltage C DC current

### 8.9.6 Analog Reference Voltage Output

The I/O and Relay Option contains 1 analog reference voltage output.

<span id="page-87"></span>

iC7 Series Air-cooled System Modules > Design Guide > Control Unit

**Table 41: Analog Reference Voltage Output Values**

|**Parameter**|**Value**|
|---|---|
|Nominal voltage|10 V|
|Accuracy|-3...+3% of nominal voltage|
|Maximum output current|10 mA|
|Short-circuit current|13 mA|
|Electrical fast transient (EFT)|2 kV|

### 8.9.7 24 V DC Voltage Output

The I/O and Relay Option contains 1 voltage output of 24 V DC.

**Table 42: 24 V DC Voltage Output**

|**Parameter**|**Value**|
|---|---|
|Nominal voltage|24 V|
|Accuracy|-15...+20%|
|Maximum output current|200 mA|
|Short-circuit current|250 mA|
|Electrical fast transient (EFT)|2 kV|

### 8.9.8 Thermistor Input

The I/O and Relay Option contains 1 thermistor input. Thermistor input has basic isolation for system voltages ≤ 600 V and reinforced isolation for system voltages ≤ 300 V (OVC III 3000 m). For system voltage of 600 V, supplementary insulation is necessary at the motor end.

**Table 43: Thermistor Input**

|**Parameter**|**Value**|
|---|---|
|Electrical fast transient (EFT)|2 kV|
|Sensor|Rtrip4.0 kΩ (PTC)|

## 8.10 Assembling the Control Unit Mounting Plates

Use these instructions to assemble the mounting plate of the modular control unit. All the parts can be found in the accessories bag.

1. Assemble the mounting plate as shown in the illustration.

   - a. Attach the base grounding plate into the mounting plate.

   - b. Align the cable clamps in the holes in a wave-like form and attach with screws.

   - c. Attach the grounding plate extension onto the base grounding plate with 2 screws.

   - d. Attach the cable clamps with screws.

<span id="page-88"></span>

![](_img/p0088-01.png){width=638px}

**Figure 73: Assembling the Mounting Plate**

## 8.11 Attaching the Control Unit Mounting Plates

Use these instructions to attach 2 or several mounting plates to each other, and to install mounting plates to the cabinet. All the parts can be found in the accessories bag.

1. Install the mounting plates to each other by fitting the sides together.

![](_img/p0088-06.png){width=652px}

*Figure 74: Attaching Mounting Plates to Each Other*

<span id="page-89"></span>

2. Attach the mounting plates onto the cabinet with screws by the 4 mounting holes in the corners of the mounting plates.

The screws are not included in the delivery. Use an M4/M5 screw.

## 8.12 Installing the Control Unit

Install the control unit to the selected location. Use the 4 mounting holes in the corners of the mounting plate.

## 8.13 Installing Boards to the Modular Control Unit

**CAUTION**

##### DAMAGE TO OPTION BOARDS

Do not install, remove, or replace option boards on the drive or converter when the power is on. Doing this can damage the boards.

l Switch off the drive or converter before installing, removing, or replacing option boards.

IMPORTANT: It is recommended to install Option Extender OC7F2 in the 2nd slot on the right of the control unit.

1. Remove the screw that is pre-attached to the fixing point at the top of the mounting plate and keep it.

2. Slide the lower edge of the board to the mounting plate fixing point.

![](_img/p0089-13.png){width=342px}

![](_img/p0089-14.png){width=438px}

**Figure 75: Installing a Board to the Modular Control Unit Mounting Plate**

<span id="page-90"></span>

|1|Option connector|2<br>Option terminal cover|
|---|---|---|
|3|Option board|4<br>Fixing point at the top|
|5|Fixing point at the middle|6<br>Fixing point at the bottom|

3. Use the screw to attach the board to the fixing point at the top.

4. Attach an option connector to the installed board and the board next to it.

5. Attach option terminal covers to the empty terminals.

## 8.14 Connecting the Fieldbus Cable and the Fiber Cables

1. Connect the PLC to the Ethernet port X1 or X2 in the control board with a fieldbus cable.

2. Connect the terminal X80 in the control board to the terminal X90 in the star coupler board with a fiber cable.

3. Connect the terminals X301–X316 in the star coupler board to the power units with fiber cables.

![](_img/p0090-09.png){width=638px}

**Figure 76: Connecting the Fieldbus Cable and the Fiber Cables**

![](_img/p0090-11.png){width=652px}

## 8.15 Installing the Control Cables into the Control Terminals

1. Install the control cables into the control terminals.

See the pin numbering of the I/O and Relay Option in 8.8 <u>I/O and Relay Option (OC7C1) Connections.</u>

<span id="page-91"></span>

![](_img/p0091-01.png){width=638px}

**Figure 77: Example of Installing the Control Cables**

   - 1 Control cable 2 Cable clamp 3 Grounding plates

2. Strip the control cables. Attach the control cables to the cable clamps on the suitable grounding plate.

The lower part of the cable clamp fixes the cable to the plate and provides strain relief. The upper part provides ~360° grounding for the cable shield.

![](_img/p0091-06.png){width=652px}

*Figure 78: Stripping the Cable and Using the Grounding Plates*

## 8.16 Control Panel Mounting Kits and Cables

Control panels can also be mounted apart from the drives, for example, on a wall or panel, allowing remote control and monitoring of the drives. The protection rating of the mounting kits is IP55/UL Type 21.

The control panel requires a dedicated cable. The maximum supported length of the control panel cable is 10 m (33 ft). There are 2 types of mounting kits:

<span id="page-92"></span>

![](_img/p0092-01.png){width=129px}

![](_img/p0092-02.png){width=682px}

**Figure 79: Control Panel Mounted in Flush Mounting Kit (Left) and Surface Mounting Kit (Right)**

The available mounting kits and cable options are listed in <u>4.10 Options. For detailed information about installing mounting kits, refer to [iC7 Series Control Panel Mounting Kits Installation Guide (danfoss.com).](https://assets.danfoss.com/documents/latest/407807/AN458833916975en-000301.pdf)</u>

## 8.17 Fiber Cable Requirements

The required fiber cable type is LC duplex cable assembly 0.5NA SI‐POF.

The installation temperature of the fiber cable is -40...+85 °C (-40...+185 °F). The minimum bending radius is 25 mm (1.0 in).

![](_img/p0092-08.png){width=681px}

**Figure 80: Bending Radius of the Fiber Cables**

![](_img/p0092-10.png){width=696px}

<span id="page-93"></span>
