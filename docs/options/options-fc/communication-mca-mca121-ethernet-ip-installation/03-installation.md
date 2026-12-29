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

##### CABLE ROUTING

- When the fieldbus cable intersects with a motor cable or a brake resistor cable, ensure that the cables intersect at an angle of 90°.

![](_img/p0011-09.png){width=682px}

**Figure 1: Cable Routing**

![](_img/p0011-11.png){width=696px}

<span id="page-12"></span>

## 3.5 Topology

### 3.5.1 Overview of Topology

The VLT® EtherNet/IP MCA 121 module features a built-in Ethernet switch with 2 Ethernet RJ45 connectors. The fieldbus module enables the connection of several EtherNet/IP options in a line topology as an alternative to a traditional star topology.

The 2 ports are equal. If only 1 connector is used, either port can be used.

### 3.5.2 Star Topology

![](_img/p0012-06.png){width=682px}

**Figure 2: Star Topology**

### 3.5.3 Line Topology

In many applications, line topology enables simpler cabling and the use of smaller or fewer Ethernet switches. The EtherNet/IP interface supports line topology with its 2 ports and a built-in Ethernet switch.

When using line topology, take precautions to avoid timeout in the PLC when more than 8 drives are installed in series. Each drive in the network adds a small delay to the communication due to the built-in Ethernet switch. When the update time is too short, the delay can lead to a timeout in the PLC. Set the update time as shown in <u>Table 3. The numbers given are typical values and can vary from installation</u> to installation.

**Table 3: Minimum Update Time**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Number of drives connected in series</strong></th><th><strong>Minimum update time [ms]</strong></th></tr>
<tr><td>&lt;8</td><td>2</td></tr>
<tr><td>8–16</td><td>4</td></tr>
<tr><td>16–32</td><td>8</td></tr>
<tr><td>33–50</td><td>16</td></tr>
<tr><td>&gt;50</td><td>Not recommended</td></tr>
</table>
</div>

<span id="page-13"></span>

![](_img/p0013-02.png){width=145px}

**Figure 3: Line Topology**

In a line topology, all drives must be powered, either by mains or by their 24 V DC option cards for the built-in switch to work.

Mounting of different power sizes in a line topology may result in unwanted power-off behavior when using control word timeout (parameter 8-02 Control Word Source). Smaller drives discharge faster than bigger drives. This can result in loss of link in the line topology, which may lead to control word timeout. To avoid this timeout, mount the drive with the longest discharge time first in the topology.

### 3.5.4 DLR

#### 3.5.4.1 DLR Function

DLR is an ODVA-defined method of managing communication on an Ethernet ring topology.

The DLR architecture defines the following:

- The method to avoid that messages circulate forever.

- Supervisor and ring nodes.

- How to detect a break in the network and how to reconfigure into a linear network.

- How to detect that the network is repaired.

- How to establish the network into ring mode.

Advantages:

- Simple installation

- Resilience to a single point of failure on the network.

- Fast recovery time when a single fault occurs on the network.

#### 3.5.4.2 DLR Architecture

The DLR network is made up of supervisor nodes and ring nodes.

<span id="page-14"></span>

A supervisor node is labeled to 1 of the devices in the ring topology. It is also possible to have a backup supervisor node (optional). All other devices in the ring topology are referred to as ring nodes.

- Active ring supervisor:

   - ¢ When multiple nodes are enabled as supervisor, the node with the numerically highest precedence becomes the active ring supervisor.

- Backup supervisor node:

   - ¢ Danfoss recommends configuring at least 1 other supervisor-capable node to act as a backup supervisor.

![](_img/p0014-06.png){width=682px}

**Figure 4: DLR Architecture**

#### 3.5.4.3 Working Principle

One of the nodes is defined as the supervisor and manages the network traffic.

The supervisor sends out a message from both ports, called a beacon frame. This message monitors the integrity of the ring.

Data packets are sent out through the primary port only. The secondary port is blocked from sending data.

A ring node receives the message. If it is the intended recipient, it consumes the message. Otherwise, the node forwards the message.

A ring node can also send messages. These messages are only received on the primary port as the secondary port is blocked. The following beacon-related parameters can be configured:

- Beacon interval:

   - ¢ The frequency that the active ring supervisor uses when sending a beacon frame through both of its ring ports.

- Beacon timeout:

   - ¢ The amount of time that the supervisor or ring nodes wait before timing out the reception of beacon frames and taking appropriate action

DLR is designed for up to 50 nodes in a DLR ring. If the application requires more than 50 nodes, use 2 or more DLR rings. Adding more than 50 nodes lead to malfunction and loss of communication.

<span id="page-15"></span>

Smaller networks give the following advantages:

- Better management of network traffic.

- Networks are easier to maintain.

- Lower risk of multiple fans.

Configure the application to monitor the condition of the ring.

#### 3.5.4.4 Recovery

When the ring breaks, the beacon frame does not reach the secondary port of the supervisor. Hence, the ring node sends a link status message to the supervisor. Now, packets are sent through both ports of the supervisor. The ring acts as a linear topology.

Once the ring is repaired, the primary port of the supervisor continues to send a beacon frame. The supervisor then returns to sending the packets through the primary port only.

![](_img/p0015-09.png){width=682px}

**Figure 5: Ring Acting as Linear Topology**

#### 3.5.4.5 Set Up and Configure

To configure a DLR network, connect all devices to the network. Temporarily, avoid physically connecting 2 ring nodes, as DLR devices default to linear/star mode or operate as ring nodes within existing DLR networks.

<span id="page-16"></span>

![](_img/p0016-02.png){width=364px}

**Figure 6: Configuration with 1 Physical Connection Left Out**

Recommended tools for configuration:

- Logix Designer application, version 21.000.000 or later.

- RS Logix 5000 software, version 17.00.01 to 20.xx.

- RSLinx® Classic Software, version 2.56.00 or later.

#### 3.5.4.6 Configuration Tools

##### 3.5.4.6.1 Setting Up with Logix Designer Application

1. Check that the controller is in program mode.

2. Right-click _1756 Backplane_ .

3. Select _New Module_ .

<span id="page-17"></span>

![](_img/p0017-01.png){width=638px}

4. Select the module and click _Create_ .

![](_img/p0017-03.jpg){width=638px}

5. Configure the module and the rest of the project.

<span id="page-18"></span>

![](_img/p0018-01.png){width=638px}

6. Download the project to the Logix controller.

7. Go online with the controller and leave it in program mode.

##### 3.5.4.6.2 Setting Up with RX Logix 5000 Application

##### Prerequisites:

Ensure that the project is online on the controller.

1. Double-click a supervisor-capable device in the I/O configuration tree.

![](_img/p0018-08.png){width=638px}

2. On the _Network_ tab, check the _Enable Supervisor Mode_ checkbox.

   - Communication takes effect immediately without clicking _Apply_ or _OK_ .

3. Click the _Advanced_ button.

4. Configure supervisor-related parameters.

5. Click _Set_ .

<span id="page-19"></span>

![](_img/p0019-01.png){width=638px}

**Table 4: Default Value of Functions**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Function</strong></th><th><strong>Description</strong></th><th><strong>Default value</strong></th></tr>
<tr><td>Supervisor precedence</td><td>It is possible to configure a supervisor precedence number for each device configured as a ring supervisor. The highest possible precedence value is 255. When multiple nodes are enabled as su-pervisor, the node with the highest precedence value is assigned as the active ring supervisor. The other nodes automatically be-come backup supervisor.<br>• Configure at least 1 backup supervisor.<br>• Set the wanted active ring supervisor with a relatively high supervisor-precedence value compared to the backup nodes.<br>• Track the supervisor-precedence value of the network.<br>If multiple supervisors are configured with the same precedence value, the node with the highest MAC address becomes the active supervisor. The factory setting value for all supervisor-capable de-vices is 0.</td><td>0</td></tr>
<tr><td>Beacon interval</td><td>The frequency of the active ring supervisor sending a beacon frame through both of its Ethernet ports. The parameter is user-configurable for any time from 200–100000 µs.</td><td>400 µs</td></tr>
<tr><td>Beacon timeout</td><td>The beacon timeout is the time that nodes wait before timing out the reception of beacon frames and taking appropriate action. Su-pervisors support a range of 400–500000 µs.</td><td>1960 µs</td></tr>
<tr><td>Ring protocol VLAN</td><td>Reserved for future use.</td><td>0</td></tr>
</table>
</div>

##### 3.5.4.6.3 Setting Up with RSLinx Classic Application

1. Launch the RSLinx Classic software.

2. Browse to the DLR network.

<span id="page-20"></span>

3. Right-click the properties of the supervisor-capable node.

4. Select _Module Configuration_ .

![](_img/p0020-03.jpg){width=638px}

5. On the _Network_ tab, checkmark _Enable Supervisor Mode_ .

6. Click _Advanced_ .

7. Configure the supervisor-related parameters as needed.

<span id="page-21"></span>

![](_img/p0021-01.png){width=638px}

8. Click _Set_ .

9. After configuring and enabling the ring supervisor nodes, establish a complete and fully functioning DLR network.

![](_img/p0021-04.png){width=638px}

##### 3.5.4.6.4 Verifying the DLR Connection

Verify the configuration and overall DLR network status in either Logix Designer application or RSLinx Classic software.

**Table 5: Network Status**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Network topology</strong></th><th><strong>Status</strong></th></tr>
<tr><td>Linear/star</td><td>There is 1 supervisor configured for the network,</td></tr>
<tr><td>Ring</td><td>There is at least 1 node configured as supervisor.</td></tr>
<tr><td>Normal</td><td>There are no faults on the network.</td></tr>
</table>
</div>

1. Access the properties of the supervisor node.

2. Click the _Network_ tab.

<span id="page-22"></span>

3. Check the _Network Topology_ and _Network Status_ fields.

![](_img/p0022-02.png){width=638px}

#### 3.5.4.7 Monitoring Tools

##### 3.5.4.7.1 Monitoring Network via Logix Designer

Versions 21.00.00 and later provide status pages to monitor the network. Monitoring the diagnostic information of the network is possible in online mode only.

1. Right-click the active supervisor node.

2. Select _Properties_ .

![](_img/p0022-08.png){width=638px}

3. Select the _Network_ tab to monitor diagnostics.

<span id="page-23"></span>

![](_img/p0023-01.png){width=638px}

##### 3.5.4.7.2 Monitoring via RSLinx Classic Software

Versions 2.55.00 or later support the monitoring feature.

1. Browse the network.

![](_img/p0023-05.png){width=638px}

2. Browse to the active supervisor node.

3. Right-click the node.

4. Select _Module Configuration_ .

<span id="page-24"></span>

![](_img/p0024-01.png){width=540px}

-  The module configuration dialog box appears with multiple tabs. Each tab shows configuration information. Refer to <u>3.5.4.7.3 Monitoring via Device Web Pages</u> to see an example of a ring fault between nodes at IP addresses 192.168.1.3 and 192.168.1.2.

##### 3.5.4.7.3 Monitoring via Device Web Pages

Another way of monitoring the network diagnostic information with supervisor-capable nodes is to use the diagnostic web pages of the module.

1. Open the web browser.

2. Enter the IP address of the module.

![](_img/p0024-08.png){width=638px}

<span id="page-25"></span>

The links on the left-most navigation bar show each available web page.

##### 3.5.4.7.4 Programming via an Msg Instruction

The Logix Designer application allows programming via msg instructions. By creating a small program, it is possible to read out network diagnostic information.

Programming examples:

- Request all ring diagnostic information.

- Request a ring participant list.

- Request the active supervisor information.

- Clear rapid ring faults.

- Verify a fault location.

- Enable and configure a ring supervisor.

- Initiate the Restart_Sign_On service.

The information can be shown on an HMI device or manipulated in the project core.

#### 3.5.4.8 DLR Object

See <u>Table 6 for an explanation of the configuration and status information interface for the DLR protocol. Implement the DLR object in all</u> multi-port EtherNet/IP devices that support the DLR protocol. Devices are allowed to implement only 1 instance of the DLR object.

**Table 6: CIP Class 0x47 DLR Object**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Attribute</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>1</td><td>Network topology</td><td>The network topology readout attribute is used for diagnosis of a faulty or misconfigured ring.</td></tr>
<tr><td>2</td><td>Network status</td><td>The network status readout attribute is used for diagnosis of a faulty or misconfigured ring.</td></tr>
<tr><td>10</td><td>Active supervisor address</td><td>This attribute is used for identifying the active ring supervisor. A value of 0 means that no supervisor has been identified since the last power-up.</td></tr>
<tr><td>12</td><td>Capability flags</td><td>Capability flags are used by the ring supervisor and monitoring devices to configure and use the DLR capable node correctly.</td></tr>
</table>
</div>

### 3.5.5 Ring/Redundant Line Topology

Ring topology can increase the availability of an Ethernet network.

For ring topology:

- Install a special switch (redundancy manager) between the PLC and the drives.

- Configure the redundancy manager switch to define clearly the ports that connect to the ring.

When the ring operates, the main redundancy manager sends test frames into the ring to detect possible faults, for example, broken cables or unpowered devices. If the switch detects a fault in the ring, it reconfigures the ring into 2 lines instead. The transition time from 1 ring into 2 lines is up to 500 ms depending on the components installed in the ring. Set the timing of the PLC controller to ensure that the transition time does not lead to a timeout fault.

<span id="page-26"></span>

IMPORTANT: For ring/redundant topology, ensure that the redundancy manager switch supports the detection of loss of line topology. The switch inside the interface does not support this detection, as the redundancy manager has to perform this task.

![](_img/p0026-02.png){width=682px}

**Figure 7: Ring/Redundant Line Topology**

## 3.6 Mounting the Fieldbus Option

![](_img/p0026-05.png){width=682px}

**Figure 8: Exploded View of Drive and Fieldbus Option**

![](_img/p0026-07.png){width=696px}

<span id="page-27"></span>

![](_img/p0027-01.png){width=682px}

**Figure 9: Ethernet Connectors**

**Table 7: Connector Signals**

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

![](_img/p0027-09.png){width=638px}

**Figure 10: Option Mounted with the Ethernet Port Facing Upwards (A1–A3 Enclosures)**

<span id="page-28"></span>

**Figure 11: Option Mounted with the Ethernet Port Facing Downwards (A4, A5, B, C, D, and E Enclosures)**

5. Remove the knockout plate from the new LCP cradle.

6. Mount the new LCP cradle.

## 3.7 Electrical Installation

### 3.7.1 Cabling Requirements

- Select cables suitable for Ethernet data transmission. Normally, CAT5e and CAT6e cables are recommended for industrial applications.

- Both types are available as unshielded twisted pair and shielded twisted pair. Shielded cables are recommended for use in industrial environments and with drives.

- A maximum cable length of 100 m (328 ft) is allowed between the switches.

- Use optical fibers for gapping longer distances and for providing galvanic isolation.

### 3.7.2 Wiring - Enclosure Sizes A1–A3

1. Mount the preconfigured cable wires with the connectors on the fieldbus option.

For A1 and A2 enclosures, mount the supplied strain relief on top of the drive with 2 screws, as shown in Figure 12. For cable specifications, refer to 3.7.1 <u>Cabling Requirements.</u>

<span id="page-29"></span>

![](_img/p0029-01.png){width=638px}

**Figure 12: Wiring of Enclosures A1–A3**

   - 1 Strain relief mounted with screws

2. Position the cable shield between the spring-loaded metal clamps to ensure mechanical fixation.

For grounding procedure, refer to 3.3.1 <u>Grounding.</u>

- 3.7.3 Wiring - Enclosure Sizes A4, A5, B1–B4, and C1–C4

   1. Put the cable through the cable glands.

   2. Mount the preconfigured cable wires with the connectors on the fieldbus option. For cable specifications, refer to 3.7.1 <u>Cabling Requirements.</u>

   3. Fix the cable shield to the metal base plate using the springs.

<span id="page-30"></span>

![](_img/p0030-01.png){width=131px}

**Figure 13: Wiring of Enclosure Sizes A4, A5, B1–B4, and C1–C4**

      - 1 Cable wires with connectors 2 Springs

      - 3 Cable glands

   4. Tighten the cable glands securely.

- 3.7.4 Wiring - Enclosure Sizes D and E

IMPORTANT: Do not strip the Ethernet cable. Do not ground it via the strain relief plate. Ground the shielded Ethernet cables through the RJ45 connector on the Ethernet interface.

1. Mount the preconfigured cable wires with the connectors on the fieldbus option. For cable specifications, refer to <u>3.7.1 Cabling Requirements.</u>

2. Fix the cable to the metal base plate using the springs.

<span id="page-31"></span>

![](_img/p0031-01.png){width=638px}

**Figure 14: Wiring of Enclosure Sizes D and E**

3. Tie down the cable and route it with other control wires inside the unit as shown in <u>Figure 14.</u>

## 3.8 Reassembling the Cover

1. Mount the new front cover and the LCP.

2. Attach the sticker with the correct product name to the front cover.

## 3.9 Applying Power

Follow the instructions in the drive-specific operating guide to commission the drive. The drive automatically detects the EtherNet/IP interface. Parameter group 12-** Ethernet appears.

## 3.10 Checking Network Cabling

IMPORTANT: After installing the VLT® EtherNet/IP MCA 121, be aware of the following parameter settings:

- Parameter 8-01 Control Site: [2] Control word only or [0] Digital and control word.

- Parameter 8-02 Control Word Source: [3] Option A.

<span id="page-32"></span>
