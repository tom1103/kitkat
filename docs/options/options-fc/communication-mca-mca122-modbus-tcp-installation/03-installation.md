# 3 Installation

## 3.1 Safety Instructions

See <u>2.3 Safety Precautions for general safety instructions.</u>

## 3.2 EMC-compliant Installation

To obtain an EMC-compliant installation, follow the instructions provided in the product-relevant operating guide and design guide. Refer to the fieldbus master manual from the PLC supplier for further installation guidelines.

## 3.3 Grounding Procedure

### 3.3.1 Grounding

- Ensure that all stations connected to the fieldbus network are connected to the same ground potential.

- When distances between the stations in a fieldbus network are long, connect the individual station to the same ground potential. Install equalizing cables between the system components.

- Establish a grounding connection with low HF impedance, for example, by mounting the drive on a conductive mounting plate.

- Keep the ground wire connections as short as possible.

- To establish electrical contact between the cable shield and the drive enclosure, use metal grommets or the clamps provided on the equipment.

- Use high-strand wire to reduce burst transient.

- Use shielded Ethernet cables for Ethernet interface to ensure proper shield termination and effective EMC performance.

### 3.3.2 EtherNet Shield-to-Chassis Ground Connection

- The Ethernet option design of the drive provides a defined grounding and shielding path between the shield of the connected shielded Ethernet cable and the drive chassis.

- This connection provides a low-impedance path for high-frequency (HF) interference currents and supports the EMC performance of the fieldbus interface.

- The shield of the Ethernet cable is electrically bonded to the metallic housing of the RJ45 connector. From the RJ45 metallic housing, the shield connection is routed through the RC filter provided on the drive Ethernet board.

- The metallic frame of the Ethernet board is in contact with the drive chassis, which is connected to the drive main Protective Earth (PE) connection.

- The RC network on the drive Ethernet board provides a frequency-dependent path for high-frequency electromagnetic interference between the Ethernet cable shield and the drive chassis. This helps manage interference currents and may reduce noise coupling to other devices

## 3.4 Cable Routing

For more information on cabling, refer to the product-specific design guide and installation guide included in the shipment.

<span id="page-11"></span>

**NOTICE**

##### EMC INTERFERENCE

Failure to isolate fieldbus communication, motor, and brake resistor cables can result in unintended behavior or reduced performance.

- Use shielded cables for motor and control wiring, and separate cables for fieldbus communication, motor wiring, and brake resistor.

- A minimum of 200 mm (7.9 in) clearance between power, motor, and control cables is required. For power sizes above 315 kW (450 hp), increase the minimum distance to 500 mm (20 in).

**NOTICE**

##### SYSTEM MALFUNCTION

Correct handling of the shield of the motor cable is vital for the overall performance of the system. Not following the rules and recommendations may lead to loss of control and system malfunction.

l Only let qualified personnel install the option, and ensure that they adhere to rules and recommendations.

|**NOTICE**|
|---|

##### CABLE ROUTING

- When the fieldbus cable intersects with a motor cable or a brake resistor cable, ensure that the cables intersect at an angle of 90°.

<span id="page-12"></span>

![](_img/p0012-01.png){width=682px}

**Figure 1: Cable Routing**

- 1 ≥200 mm (7.9 in) (≥ 500 mm (20 in) for power sizes >315 2 90° intersection kW (450 hp))

- 3 Fieldbus cable

## 3.5 Topology

### 3.5.1 Overview of Topology

The VLT® Modbus TCP MCA 122 module features a built-in Ethernet switch with 2 Ethernet RJ45 connectors. The fieldbus module enables the connection of several Modbus TCP options in a line topology as an alternative to a traditional star topology.

The 2 ports are equal. If only 1 connector is used, either port can be used.

<span id="page-13"></span>

### 3.5.2 Star Topology

![](_img/p0013-02.png){width=682px}

**Figure 2: Star Topology**

### 3.5.3 Line Topology

![](_img/p0013-05.png){width=682px}

**Figure 3: Line Topology**

In a line topology, all drives must be powered, either by mains or by their 24 V DC option cards for the built-in switch to work.

<span id="page-14"></span>

Mounting of different power sizes in a line topology may result in unwanted power-off behavior. Smaller drives discharge faster than bigger drives. This can result in loss of link in the line topology, which may lead to control word timeout. To avoid this timeout, mount the drive with the longest discharge time first in the topology.

### 3.5.4 Ring/Redundant Line Topology

Ring topology can increase the availability of an Ethernet network.

For ring topology:

- Install a special switch (redundancy manager) between the PLC and the drives.

- Configure the redundancy manager switch to define clearly the ports that connect to the ring.

When the ring is closed, the redundancy manager tests the ring for defects. If the redundancy manager detects a fault in the ring, it reconfigures the ring into 2 lines instead. The transition time from ring topology into 2 lines can vary from 200 ms up to several seconds depending on the components installed in the ring. Set the timing of the PLC controller to ensure that the transition time does not lead to a timeout fault.

IMPORTANT: For ring/redundant topology, ensure that the redundancy manager switch supports the detection of loss of line topology. The switch inside the Modbus TCP interface does not support this detection, as the redundancy manager has to perform this task.

![](_img/p0014-09.png){width=682px}

**Figure 4: Ring/Redundant Line Topology**

Recommended design rules

- Pay special attention to active network components when designing an Ethernet network.

- For line topology, a small delay is added with each additional switch in the line.

- Do not connect more than 32 drives in a series. Exceeding this limit can result in unstable or faulty communication.

<span id="page-15"></span>

![](_img/p0015-01.png){width=145px}

![](_img/p0015-02.png){width=9px}

![](_img/p0015-03.png){width=566px}

**Figure 5: Recommended Design Rules**

3.6 Mounting the Fieldbus Option

<span id="page-16"></span>

![](_img/p0016-01.png){width=682px}

**Figure 6: Exploded View of Drive and Fieldbus Option**

![](_img/p0016-03.png){width=696px}

![](_img/p0016-04.png){width=682px}

**Figure 7: Ethernet Connectors**

**Table 2: Connector Signals**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Signal</strong></th><th><strong>M12 PIN#</strong></th><th><strong>RJ45</strong></th></tr>
<tr><td>RX +</td><td>1</td><td>1</td></tr>
<tr><td>TX +</td><td>2</td><td>3</td></tr>
<tr><td>RX -</td><td>3</td><td>2</td></tr>
<tr><td>TX -</td><td>4</td><td>4</td></tr>
</table>
</div>

1. Check whether the fieldbus option is already mounted in the drive. If the option is already mounted, go to step 6.

2. Remove the LCP or blind cover from the drive.

3. Use a screwdriver to remove the front cover and the LCP cradle.

4. Mount the fieldbus option with the Ethernet port facing upwards for top cable entry (enclosure sizes A1–A3) or facing downwards (enclosure sizes A4–A5, B–E).

<span id="page-17"></span>

![](_img/p0017-01.png){width=638px}

**Figure 8: Option Mounted with the Ethernet Port Facing Upwards (A1–A3 Enclosures)**

![](_img/p0017-03.png){width=638px}

**Figure 9: Option Mounted with the Ethernet Port Facing Downwards (A4, A5, B, C, D, and E Enclosures)**

5. Remove the knockout plate from the new LCP cradle.

<span id="page-18"></span>

6. Mount the new LCP cradle.

## 3.7 Electrical Installation

### 3.7.1 Cabling Requirements

- Select cables suitable for Ethernet data transmission. Normally, CAT5e and CAT6e cables are recommended for industrial applications.

- Both types are available as unshielded twisted pair and shielded twisted pair. Shielded cables are recommended for use in industrial environments and with drives.

- A maximum cable length of 100 m (328 ft) is allowed between the switches.

- Use optical fibers for gapping longer distances and for providing galvanic isolation.

- For connecting Modbus TCP devices, both hubs and switches can be used. It is, however, always recommended to use suitable industrial graded Ethernet switches. For more information regarding IP switching, refer to the _VLT® Modbus TCP MCA 122 Programming Guide_ .

### 3.7.2 Wiring - Enclosure Sizes A1–A3

1. Mount the preconfigured cable wires with the connectors on the fieldbus option.

For A1 and A2 enclosures, mount the supplied strain relief on top of the drive with 2 screws, as shown in Figure 10. For cable specifications, refer to 3.7.1 <u>Cabling Requirements.</u>

![](_img/p0018-12.png){width=638px}

**Figure 10: Wiring of Enclosures A1–A3**

   - 1 Strain relief mounted with screws

2. Position the cable shield between the spring-loaded metal clamps to ensure mechanical fixation.

<span id="page-19"></span>

For grounding procedure, refer to 3.3.1 <u>Grounding.</u>

### 3.7.3 Wiring - Enclosure Sizes A4, A5, B1–B4, and C1–C4

1. Put the cable through the cable glands.

2. Mount the preconfigured cable wires with the connectors on the fieldbus option. For cable specifications, refer to 3.7.1 <u>Cabling Requirements.</u>

3. Fix the cable shield to the metal base plate using the springs.

![](_img/p0019-06.png){width=131px}

![](_img/p0019-07.png){width=161px}

**Figure 11: Wiring of Enclosure Sizes A4, A5, B1–B4, and C1–C4**

      - 1 Cable wires with connectors 2 Springs 3 Cable glands

   4. Tighten the cable glands securely.

- 3.7.4 Wiring - Enclosure Sizes D and E

IMPORTANT: Do not strip the Ethernet cable. Do not ground it via the strain relief plate. Ground the shielded Ethernet cables through the RJ45 connector on the Ethernet interface.

1. Mount the preconfigured cable wires with the connectors on the fieldbus option. For cable specifications, refer to <u>3.7.1 Cabling Requirements.</u>

2. Fix the cable to the metal base plate using the springs.

<span id="page-20"></span>

![](_img/p0020-01.png){width=638px}

**Figure 12: Wiring of Enclosure Sizes D and E**

3. Tie down the cable and route it with other control wires inside the unit as shown in <u>Figure 12.</u>

## 3.8 Reassembling the Cover

1. Mount the new front cover and the LCP.

2. Attach the sticker with the correct product name to the front cover.

## 3.9 Applying Power

Follow the instructions in the drive-specific operating guide to commission the drive. The drive automatically detects the Modbus TCP interface. Parameter group 12-4* Modbus TCP appears.

<span id="page-21"></span>
