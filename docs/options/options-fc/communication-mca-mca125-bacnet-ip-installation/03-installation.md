# 3 Installation

## 3.1 Safety Instructions

See <u>2.3 Safety Precautions for general safety instructions.</u>

## 3.2 EMC-compliant Installation

To obtain an EMC-compliant installation, follow the instructions provided in the drive-specific operating guide and design guide. Refer to the master manual from the BMS supplier for further installation guidelines.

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

##### CABLE ROUTING

- When the fieldbus cable intersects with a motor cable or a brake resistor cable, ensure that the cables intersect at an angle of 90°.

![](_img/p0011-09.png){width=682px}

**Figure 1: Cable Routing**

![](_img/p0011-11.png){width=696px}

<span id="page-12"></span>

## 3.5 Topology

### 3.5.1 Overview of Topology

The VLT® BACnet/IP MCA 125 module features a built-in Ethernet switch with 2 Ethernet RJ45 connectors. Where the enclosure protection rating is higher than IP2x, the drive may be equipped with 2 M12 connectors instead. The fieldbus module enables the connection of several BACnet/IP options in a line topology as an alternative to a traditional star topology.

The 2 ports are equal. If only 1 connector is used, either port can be used.

### 3.5.2 Star Topology

![](_img/p0012-06.png){width=682px}

**Figure 2: Star Topology**

### 3.5.3 Line Topology

In many applications, line topology enables simpler cabling and the use of smaller or fewer Ethernet switches. The BACnet/IP interface supports line topology with its 2 ports and a built-in Ethernet switch.

When line topology is used, take precautions to avoid timeout in the BMS when more than 8 drives are installed in series. Each drive in the network adds a small delay to the communication due to the built-in Ethernet switch. When the update time is too short, the delay can lead to a timeout in the BMS. Set the update time as shown in <u>Table 2. The numbers given are typical values and can vary from</u> installation to installation.

**Table 2: Minimum Update Time**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Number of drives connected in series</strong></th><th><strong>Minimum update time [ms]</strong></th></tr>
<tr><td>&lt;8</td><td>2</td></tr>
<tr><td>8–16</td><td>4</td></tr>
<tr><td>16–32</td><td>8</td></tr>
<tr><td>&gt;32</td><td>Large jitter can occur</td></tr>
</table>
</div>

<span id="page-13"></span>

IMPORTANT: In line topology, activate the built-in switch by powering all drives, either by mains or a 24 V AC option card.

**NOTICE**

##### UNWANTED POWER-OFF

Installing drives of different power sizes in line topology pose a risk of unwanted power-off behavior when using control word timeout (in parameters 8-02 Control Word Source to 8-06 Control Word Timeout.

- Mount the drive with the longest discharge time first in the line topology. In normal operation, the drives with bigger power sizes have a longer discharge time.

**Figure 3: Line Topology**

### 3.5.4 Ring/Redundant Line Topology

Ring topology can increase the availability of an Ethernet network.

For ring topology:

- Install a special switch (redundancy manager) between the BMS and the drives.

- Configure the redundancy manager switch to define clearly the ports that connect to the ring.

When the ring is closed, the redundancy manager tests the ring for defects. If the redundancy manager detects a fault in the ring, it reconfigures the ring into 2 lines instead. The transition time from ring topology into 2 lines can vary from 200 ms up to several seconds depending on the components installed in the ring. Set the timing of the BMS controller to ensure that the transition time does not lead to a timeout fault.

IMPORTANT: For ring/redundant topology, ensure that the redundancy manager switch supports the detection of loss of line topology. The switch inside the BACnet/IP interface does not support this detection, as the redundancy manager has to perform this task.

<span id="page-14"></span>

**Figure 4: Ring/Redundant Line Topology**

##### Recommended design rules

- Pay special attention to active network components when designing an Ethernet network.

- For line topology, a small delay is added with each additional switch in the line. See <u>Table 2</u> for more information.

- Do not connect more than 32 drives in a series. Exceeding this limit can result in unstable or faulty communication.

![](_img/p0014-07.png){width=682px}

**Figure 5: Recommended Design Rules**

## 3.6 Mounting the Fieldbus Option

<span id="page-15"></span>

![](_img/p0015-01.png){width=682px}

**Figure 6: Exploded View of Drive and Fieldbus Option**

![](_img/p0015-03.png){width=696px}

![](_img/p0015-04.png){width=682px}

**Figure 7: Ethernet Connectors**

**Table 3: Connector Signals**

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

<span id="page-16"></span>

![](_img/p0016-01.png){width=638px}

**Figure 8: Option Mounted with the Ethernet Port Facing Upwards (A1–A3 Enclosures)**

![](_img/p0016-03.png){width=638px}

**Figure 9: Option Mounted with the Ethernet Port Facing Downwards (A4, A5, B, C, D, and E Enclosures)**

5. Remove the knockout plate from the new LCP cradle.

<span id="page-17"></span>

6. Mount the new LCP cradle.

## 3.7 Electrical Installation

### 3.7.1 Cabling Requirements

- Select cables suitable for Ethernet data transmission. Normally, CAT5e and CAT6e cables are recommended for industrial applications.

- Both types are available as unshielded twisted pair and shielded twisted pair. Shielded cables are recommended for use in industrial environments and with drives.

- A maximum cable length of 100 m (328 ft) is allowed between the switches.

- Use optical fibers for gapping longer distances and for providing galvanic isolation.

### 3.7.2 Wiring - Enclosure Sizes A1–A3

1. Mount the preconfigured cable wires with the connectors on the fieldbus option.

For A1 and A2 enclosures, mount the supplied strain relief on top of the drive with 2 screws, as shown in Figure 10. For cable specifications, refer to 3.7.1 <u>Cabling Requirements.</u>

![](_img/p0017-11.png){width=638px}

**Figure 10: Wiring of Enclosures A1–A3**

   - 1 Strain relief mounted with screws

2. Position the cable shield between the spring-loaded metal clamps to ensure mechanical fixation.

For grounding procedure, refer to 3.3.1 <u>Grounding.</u>

<span id="page-18"></span>

### 3.7.3 Wiring - Enclosure Sizes A4, A5, B1–B4, and C1–C4

1. Put the cable through the cable glands.

2. Mount the preconfigured cable wires with the connectors on the fieldbus option. For cable specifications, refer to 3.7.1 <u>Cabling Requirements.</u>

3. Fix the cable shield to the metal base plate using the springs.

![](_img/p0018-05.png){width=131px}

![](_img/p0018-06.png){width=161px}

**Figure 11: Wiring of Enclosure Sizes A4, A5, B1–B4, and C1–C4**

   - 1 Cable wires with connectors 2 Springs

   - 3 Cable glands

4. Tighten the cable glands securely.

### 3.7.4 Wiring - Enclosure Sizes D and E

IMPORTANT: Do not strip the Ethernet cable. Do not ground it via the strain relief plate. Ground the shielded Ethernet cables through the RJ45 connector on the Ethernet interface.

1. Mount the preconfigured cable wires with the connectors on the fieldbus option. For cable specifications, refer to <u>3.7.1 Cabling Requirements.</u>

2. Fix the cable to the metal base plate using the springs.

<span id="page-19"></span>

**Figure 12: Wiring of Enclosure Sizes D and E**

3. Tie down the cable and route it with other control wires inside the unit as shown in <u>Figure 12.</u>

## 3.8 Reassembling the Cover

1. Mount the new front cover and the LCP.

2. Attach the sticker with the correct product name to the front cover.

## 3.9 Applying Power

Follow the instructions in the drive-specific operating guide to commission the drive. The drive automatically detects the BACnet/IP interface. Parameter group 8-7* BACnet appears.

## 3.10 Important Parameter Settings

IMPORTANT: After installing the VLT® BACnet/IP MCA 125, be aware of the following parameter settings:

- Parameter 8-01 Control Site: [2] Control word only or [0] Digital and control word.

- Parameter 8-02 Control Word Source: [3] Option A.

- Parameter 8-03 Control Timeout Time.

- Parameter 8-70 BACnet Device Instance.

- Parameter 12-72 BACnet Datalink.

If MCA 125 is used, set the following parameters correctly:

- Parameter 12-00 IP Address Assignment.

- Parameter 12-01 IP Address(if parameter 12-00 IP Address Assignmentis set to [0] Manual).

<span id="page-20"></span>

l Parameter 12-02 Subnet mask(if parameter 12-00 IP Address Assignmentis set to [0] Manual).

<span id="page-21"></span>
