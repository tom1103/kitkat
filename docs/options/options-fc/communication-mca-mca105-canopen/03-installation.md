# 3 Installation

## 3.1 Safety Instructions

See chapter 2 Safety for general safety instructions.

## 3.2 EMC-compliant Installation

To obtain an EMC-compliant installation, follow the instructions provided in the relevant frequency converter operating instructions and design guide. Refer to the fieldbus master manual from the PLC supplier for further installation guidelines.

## 3.3 Grounding

- Ensure that all stations connected to the fieldbus network are connected to the same ground potential. When there are long distances between the stations in a fieldbus network, connect the individual station to the same ground potential. Install equalising cables between the system components.

- Establish a grounding connection with low HF impedance, for example by mounting the frequency converter on a conductive back plate.

- Keep the ground wire connections as short as possible.

- Establish electrical contact between the cable screen and the frequency converter enclosure by using metal cable glands or by using the clamps provided on the equipment.

- Use high-strand wire to reduce electrical interference.

## 3.4 Cable Routing

**NOTICE**

#### EMC INTERFERENCE

**Use screened cables for motor and control wiring, and separate cables for fieldbus communication, motor wiring, and brake resistor. Failure to isolate fieldbus communication from motor and brake resistor cables can result in unintended behaviour or reduced performance. Minimum 200 mm (7.9 in) clearance between power, motor, and control cables is required. For power sizes above 315 kW, it is recommended to increase the minimum distance to 500 mm (20 in).**

**NOTICE**

**When the fieldbus cable crosses a motor cable or a brake resistor cable, ensure that the cables cross at an angle of 90°.**

![](_img/p0008-20.png){width=285px}

![](_img/p0008-21.png){width=7px}

![](_img/p0008-22.png){width=313px}

**Illustration 3.1 Cable Routing**

<span id="page-9"></span>

## 3.5 Mounting

1. Check whether the fieldbus option is already mounted in the frequency converter. If already mounted, go to step 6. If not mounted, go to step 2.

2. Remove the LCP or blind cover from the frequency converter.

3. Use a screwdriver to remove the front cover and the LCP cradle.

4. Mount the fieldbus option. Mount the option with the connector facing up for top cable entry (see Illustration 3.3), or with the connector facing down for bottom cable entry (see Illustration 3.4). If an MCB option is installed, only top cable entry is possible.

5. Remove the knock-out plate from the new LCP cradle.

6. Mount the new LCP cradle.

![](_img/p0009-09.png){width=313px}

**Illustration 3.2 Exploded View**

![](_img/p0009-11.png){width=9px}

![](_img/p0009-12.png){width=282px}

**Illustration 3.3 Top Cable Entry: Option Mounted with Connector Facing Up**

![](_img/p0009-14.png){width=9px}

![](_img/p0009-15.png){width=283px}

**Illustration 3.4 Bottom Cable Entry: Option Mounted with Connector Facing Down**

<span id="page-10"></span>

## 3.6 Setting Address Switches

**NOTICE**

**Switch off the power supply before changing the address switches. The address change comes into effect at the next power-up.**

The address switches enable setting of baudrate and node ID:

- Switches 8 and 7 arefor setting the baudrate for either: 125, 250, or 500 Kbps.

- Switches 6–1 are for setting the node address in the range 1–62.

||**Switch**||**Baudrate**|
|---|---|---|---|
|**8**||**7**||
|On||On|Parameter 10-01 Bau|
||||d Rate Select|
|On||Off|500 kbps|
|On||On|250 kbps|
|On||Off|125 kbps|

**Table 3.1 Switches 8 and 7**

|||**Switch**||||**Node ID**|
|---|---|---|---|---|---|---|
|**6**|**5**|**4**|**3**|**2**|**1**||
|On|On|On|On|On|On|Parameter|
|||||||10-02 MAC|
|||||||ID|
|On|On|On|On|On|Off|62|
|Off|Off|Off|Off|Off|On|1|

**Table 3.2 Switches 6–1**

When both switch 8 and 7are set to ON, select baudrates via parameter 10-01 Baud Rate Select: 10, 20, 50, 100, 125, 250, or 500 kbps.

When switches 6–1 are set to ON, select node ID via parameter 10-02 MAC ID in the range: 1–127

## 3.7 Electrical Installation

### 3.7.1 Cable Specifications

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Baudrate [kbps]</strong></th><th><strong>Maximum cable length [m]</strong></th><th><strong>Resistance [m</strong>Ω<strong>/m]</strong></th><th><strong>Cable cross-section [mm<sup>2</sup>]</strong></th><th><strong>Termination resistor [</strong>Ω<strong>]</strong></th></tr>
<tr><td>500</td><td>100</td><td>&lt;60</td><td>0.34–0.6</td><td rowspan="6">120</td></tr>
<tr><td>250</td><td>250</td><td rowspan="2">&lt;40</td><td rowspan="2">0.5–0.6</td></tr>
<tr><td>125</td><td>500</td></tr>
<tr><td>50</td><td>1000</td><td rowspan="3">&lt;26</td><td rowspan="3">0.75–0.8</td></tr>
<tr><td>20</td><td>2500</td></tr>
<tr><td>10</td><td>5000</td></tr>
</table>
</div>

### 3.7.2 Wiring Procedures

#### Wiring procedure for enclosure sizes A1–A3

1. Mount the fieldbus connector on the fieldbus option (CAN_L, Drain, CAN_H). For top cable entry, mount the supplied EMC bracket on top of the frequency converter with 2 screws.

2. Prepare the fieldbus cable by stripping a section of the cable insulation, so that the cable screen contacts the EMC bracket. Keep the unshielded wire as short as possible. For cable specifications, refer to chapter 3.7.1 Cable Specifications.

3. Connect the fieldbus cable wires to the terminals according to the colour code of the wires, see Illustration 3.6.

4. To establish mechanical fixation and electrical contact between cable screen and ground, position the stripped cable between the spring loaded metal clamps.

![](_img/p0010-24.png){width=306px}

![](_img/p0010-25.png){width=313px}

**Illustration 3.5 Wiring for Enclosure Sizes A1–A3**

**Table 3.3 Cable Specifications**

<span id="page-11"></span>

#### Wiring procedure for enclosure sizes A4–A5, B1–B4, and C1–C4

1. Push the cable through cable glands.

![](_img/p0011-05.png){width=310px}

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Pin no.</strong></th><th><strong>Terminal</strong></th><th><strong>Colour</strong></th><th><strong>Name</strong></th></tr>
<tr><td>1</td><td>–</td><td>–</td><td>Not used</td></tr>
<tr><td>2</td><td>CAN_L</td><td>Blue</td><td>CAN LOW</td></tr>
<tr><td>3</td><td>Drain</td><td>(bare)</td><td>Screen</td></tr>
<tr><td>4</td><td>CAN_H</td><td>White</td><td>CAN HIGH</td></tr>
<tr><td>5</td><td>–</td><td>–</td><td>Not used</td></tr>
</table>
</div>

**Illustration 3.6 Fieldbus Cable Terminal Connections**

#### CANopen termination

Install the termination resistors at each end of the bus line. Mount the resistor between terminal 2 (CAN_L) and terminal 4 (CAN_H).

The resistors have the following specification:

- 121 Ω

- 1% Metal film

- 1/4 W

![](_img/p0011-14.png){width=124px}

2. Mount the fieldbus connector on the fieldbus option ( CAN_L, Drain, CAN_H).

3. Prepare the fieldbus cable by stripping a section of the cable insulation. Keep the unshielded wire as short as possible. For cable specifications, refer to chapter 3.7.1 Cable Specifications.

4. Connect the fieldbus cable wires to the terminals according to the colour code of the wires, see Illustration 3.6.

5. Fix the cable screen to the metal base plate using cable clamp or cable tie, see Illustration 3.8.

6. Tighten cable glands securely.

![](_img/p0011-20.png){width=7px}

![](_img/p0011-21.png){width=294px}

**Illustration 3.8 Wiring for Enclosure Sizes A4–A5, B1–B4, and C1–C4**

**Illustration 3.7 Termination Resistor Mounted**

<span id="page-12"></span>

#### Wiring procedure for enclosure sizes D, E, and F

1. Mount the fieldbus connector on the fieldbus option (CAN_L, Drain, CAN_H).

2. Prepare the fieldbus cable by stripping a section of the cable insulation. Keep unshielded wire as short as possible. For cable specifications, refer to chapter 3.7.1 Cable Specifications.

3. Connect the fieldbus cable wires to the terminals according to the colour code of the wires, see Illustration 3.6.

4. Fix the cable screen to the metal base plate using cable clamp or cable tie, see Illustration 3.9.

5. Tie down the cable and route it with other control wires inside the unit, see Illustration 3.9.

![](_img/p0012-09.png){width=252px}

## 3.8 Reassembling Cover

1. Mount the new front cover and the LCP.

2. Attach the sticker with the correct product name to the front cover.

## 3.9 Applying Power

Follow the instructions in the frequency converter operating instructions to commission the frequency converter. The frequency converter automatically detects the CANopen interface. A new parameter group (Group 10) appears.

## 3.10 Checking Network Cabling

1. If the address has not been set via the address switches, go to parameter 10-02 MAC ID to set the address.

2. Connect to a running CANopen master.

3. Check that network cabling is correct or not.

**Illustration 3.9 Wiring for Enclosure Sizes D, E, and F**

<span id="page-13"></span>
