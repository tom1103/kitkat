# 4 Fieldbus Cable Connections

## 4.1 Prerequisites for Installation

Communication interfaces are integrated in the control board in iC7 drives and power converters.

The position of the connections differs based on the control board concept and frame, for example. For more information on the location of the connections, cabling, and shielding, refer to the product-specific design guide.

## 4.2 Installation in Frequency Converters

### 4.2.1 Communication Interface X1/X2 in Frames FA02–FA12

The communication interface is on the top of the frequency converter as shown in Figure 5. Industrial-grade RJ45 connectors are recommended for optimal connection. A combined shield/fixing plate, the Fieldbus EMC plate, is available as an accessory to strengthen the mechanical fixation of the cables. For information on ordering the EMC plate, refer to the product-specific design guide.

![](_img/p0028-08.png){width=682px}

**Figure 5: Location of the Communication Interface, X1/X2 in FA02-FA12 Frames (with the Optional EMC Plate)**

### 4.2.2 Communication Interface X1/X2 in Frames FB09–FB12/FK06–FK12

The communication interface ports are located inside the frequency converter. The position of the ports and the recommended wiring path are shown in <u>Figure 6</u> and Figure 7.

<span id="page-29"></span>

![](_img/p0029-01.png){width=682px}

**Figure 6: Communication Port X0, X1, and X2 Locations in FK06–FK08 Frames**

![](_img/p0029-03.png){width=682px}

**Figure 7: Communication Port X0, X1, and X2 Locations in FB09–FB12/FK09–FK12 Frames**

## 4.3 Installation in System Modules

### 4.3.1 Communication Interface X1/X2 in System Modules

For systems that use system modules, the communication interface ports are located at the bottom facing side of the modular control unit as shown in Figure 8.

<span id="page-30"></span>

![](_img/p0030-01.png){width=682px}

**Figure 8: Communication Port X0, X1, and X2 Locations in the Modular Control Unit**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>1</td><td>Ethernet port (X0)</td><td>2</td><td>Ethernet port (X1)</td></tr>
<tr><td>3</td><td>Ethernet port (X2)</td><td></td><td></td></tr>
</table>
</div>

## 4.4 EMC-compliant Installation

### 4.4.1 Overview

To obtain an EMC-compliant installation, follow the instructions provided in the product-specific design guide and the installation guide included in the shipment.

### 4.4.2 Grounding

- Ensure that all stations connected to the fieldbus network are connected to the same ground potential. When distances between the stations in a fieldbus network are long, connect the individual station to the same ground potential. Install equalizing cables between the system components.

- Establish a grounding connection with low HF impedance, for example, by mounting the unit on a conductive backplate.

- Keep the ground wire connections as short as possible.

<span id="page-31"></span>

### 4.4.3 Cable Routing

For more information on cabling, refer to the product-specific design guide and installation guide included in the shipment.

**NOTICE**

##### EMC INTERFERENCE

Failure to isolate fieldbus communication, motor, and brake resistor cables can result in unintended behavior or reduced performance.

- Use shielded cables for motor and control wiring, and separate cables for fieldbus communication, motor wiring, and brake resistor.

- A minimum of 200 mm (7.9 in) clearance between power, motor, and control cables is required. For power sizes above 315 kW (450 hp), increase the minimum distance to 500 mm (20 in).

**NOTICE**

##### CABLE ROUTING

l When the fieldbus cable intersects with a motor cable or a brake resistor cable, ensure that the cables intersect at an angle of 90°.

![](_img/p0031-11.png){width=682px}

**Figure 9: Cable Routing**

- 1 Fieldbus cable 2 90° intersection 3 ≥200 mm (7.9 in) (≥ 500 mm (20 in) for power sizes >315 kW (450 hp))

![](_img/p0031-14.png){width=720px}

<span id="page-32"></span>
