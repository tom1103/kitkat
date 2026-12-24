# 3 Fieldbus Cable Connections

## 3.1 Prerequisites for Installation

Communication interfaces are integrated in the control board in iC7 drives and power converters.

The position of the connections differs based on the control board concept and frame, for example. For more information on the location of the connections, cabling, and shielding, refer to the product-specific design guide.

## 3.2 Installation in Frequency Converters

### 3.2.1 Communication Interface X1/X2 in Frames FA02–FA12

The communication interface is on the top of the frequency converter as shown in Figure 6. Industrial-grade RJ45 connectors are recommended for optimal connection. A combined shield/fixing plate, the fieldbus EMC plate, is available as an accessory to strengthen the mechanical fixation of the cables. For information on ordering the EMC plate, refer to the product-specific design guide.

![](_img/p0029-08.png){width=682px}

**Figure 6: Location of the Communication Interface, X1/X2 in FA02-FA12 Frames (with the Optional EMC Plate)**

### 3.2.2 Communication Interface X1/X2 in Frames FB09–FB12/FK06–FK12

The communication interface ports are located inside the frequency converter. The position of the ports and the recommended wiring path are shown in <u>Figure 7</u> and Figure 8.

<span id="page-30"></span>

![](_img/p0030-01.png){width=682px}

**Figure 7: Communication Port X0, X1, and X2 Locations in FK06–FK08 Frames**

![](_img/p0030-03.png){width=682px}

**Figure 8: Communication Port X0, X1, and X2 Locations in FB09–FB12/FK09–FK12 Frames**

## 3.3 EMC-compliant Installation

### 3.3.1 Overview

To obtain an EMC-compliant installation, follow the instructions provided in the product-specific design guide and the installation guide included in the shipment.

<span id="page-31"></span>

### 3.3.2 Grounding

- Ensure that all stations connected to the fieldbus network are connected to the same ground potential. When distances between the stations in a fieldbus network are long, connect the individual station to the same ground potential. Install equalizing cables between the system components.

- Establish a grounding connection with low HF impedance, for example, by mounting the unit on a conductive backplate.

- Keep the ground wire connections as short as possible.

### 3.3.3 Cable Routing

For more information on cabling, refer to the product-specific design guide and installation guide included in the shipment.

**NOTICE**

##### EMC INTERFERENCE

Failure to isolate fieldbus communication, motor, and brake resistor cables can result in unintended behavior or reduced performance.

- Use shielded cables for motor and control wiring, and separate cables for fieldbus communication, motor wiring, and brake resistor.

- A minimum of 200 mm (7.9 in) clearance between power, motor, and control cables is required. For power sizes above 315 kW (450 hp), increase the minimum distance to 500 mm (20 in).

**NOTICE**

##### CABLE ROUTING

- When the fieldbus cable intersects with a motor cable or a brake resistor cable, ensure that the cables intersect at an angle of 90°.

<span id="page-32"></span>

![](_img/p0032-01.png){width=682px}

**Figure 9: Cable Routing**

![](_img/p0032-03.png){width=696px}

<span id="page-33"></span>
