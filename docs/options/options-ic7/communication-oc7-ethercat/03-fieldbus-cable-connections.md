# 3 Fieldbus Cable Connections

## 3.1 Prerequisites for Installation

Communication interfaces are integrated in the control board in iC7 drives and power converters.

The position of the connections differs based on the control board concept and frame, for example. For more information on the location of the connections, cabling, and shielding, refer to the product-specific design guide.

## 3.2 Communication Interface X1/X2 in Frequency Converters

### 3.2.1 Communication Interface X1/X2 in Frames FA02–FA12

The communication interface is on the top of the frequency converter as shown in Figure 2. Industrial-grade RJ45 connectors are recommended for optimal connection. A combined shield/fixing plate, the Fieldbus EMC plate, is available as an accessory to strengthen the mechanical fixation of the cables. For information on ordering the EMC plate, refer to the product-specific design guide.

IMPORTANT: Ethernet port X1 in the frequency converter corresponds to EtherCAT Port 0 (IN), and Ethernet port X2 in the frequency converter corresponds to EtherCAT Port 1 (OUT).

![](_img/p0024-09.png){width=682px}

**Figure 2: Location of the Communication Interface, X1/X2 in FA02-FA12 Frames (with the Optional EMC Plate)**

### 3.2.2 Communication Interface X1/X2 in Frames FB09–FB12/FK06–FK12

The communication interface ports are located inside the frequency converter. The position of the ports and the recommended wiring path are shown in <u>Figure 3</u> and Figure 4.

<span id="page-25"></span>

IMPORTANT: Ethernet port X1 in the frequency converter corresponds to EtherCAT Port 0 (IN), and Ethernet port X2 in the frequency converter corresponds to EtherCAT Port 1 (OUT).

![](_img/p0025-02.png){width=682px}

**Figure 3: Communication Port X0, X1, and X2 Locations in FK06–FK08 Frames**

![](_img/p0025-04.png){width=682px}

**Figure 4: Communication Port X0, X1, and X2 Locations in FB09–FB12/FK09–FK12 Frames**

<span id="page-26"></span>

## 3.3 Installation in System Modules

### 3.3.1 Communication Interface X1/X2 in System Modules

For systems that use system modules, the communication interface ports are located at the bottom facing side of the modular control unit as shown in Figure 5.

![](_img/p0026-04.png){width=682px}

**Figure 5: Communication Port X0, X1, and X2 Locations in the Modular Control Unit**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>1</td><td>Ethernet port (X0)</td><td>2</td><td>Ethernet port (X1)</td></tr>
<tr><td>3</td><td>Ethernet port (X2)</td><td></td><td></td></tr>
</table>
</div>

## 3.4 EtherCAT Port Assignment

The EtherCAT port assignment for the iC7 products is shown in <u>Figure 6.</u>

![](_img/p0026-09.png){width=682px}

**Figure 6: EtherCAT Port Assignment**

<span id="page-27"></span>

## 3.5 EMC-compliant Installation

### 3.5.1 Overview

To obtain an EMC-compliant installation, follow the instructions provided in the product-specific design guide and the installation guide included in the shipment.

### 3.5.2 Grounding

- Ensure that all stations connected to the fieldbus network are connected to the same ground potential. When distances between the stations in a fieldbus network are long, connect the individual station to the same ground potential. Install equalizing cables between the system components.

- Establish a grounding connection with low HF impedance, for example, by mounting the unit on a conductive backplate.

- Keep the ground wire connections as short as possible.

### 3.5.3 Cable Routing

For more information on cabling, refer to the product-specific design guide and installation guide included in the shipment.

**NOTICE**

#### EMC INTERFERENCE

Failure to isolate fieldbus communication, motor, and brake resistor cables can result in unintended behavior or reduced performance.

- Use shielded cables for motor and control wiring, and separate cables for fieldbus communication, motor wiring, and brake resistor.

- A minimum of 200 mm (7.9 in) clearance between power, motor, and control cables is required. For power sizes above 315 kW (450 hp), increase the minimum distance to 500 mm (20 in).

**NOTICE**

#### CABLE ROUTING

- When the fieldbus cable intersects with a motor cable or a brake resistor cable, ensure that the cables intersect at an angle of 90°.

<span id="page-28"></span>

![](_img/p0028-01.png){width=682px}

**Figure 7: Cable Routing**

![](_img/p0028-03.png){width=696px}

<span id="page-29"></span>
