# 10 Mechanical Installation Considerations

## 10.1 Product Labels

### 10.1.1 Product Label

The product label on the iC7-HVACR Bypass contains information to identify the product, and legal and regulatory information. The product label is on the outside of the enclosure, as shown in the illustration, and inside on the left wall.

![](_img/p0043-05.png){width=600px}

![](_img/p0043-06.png){width=10px}

**Figure 9: Product Label for an iC7-HVACR Bypass**

- 1 Product name

- 2 M/C, P/N, S/N, MFG

   - M/C is the model code specifying the bypass model and all configured options. The complete model code can also be read out from the _Device Info_ of the drive in MyDrive® Insight or from the 2D code.

   - P/N is the code number of the actual product.

   - S/N is the serial number.

   - MFG specifies the manufacturing year and week followed by assembly site ID.

<span id="page-44"></span>

- 3 Product data

   - The rating is given on 3 lines:

      - The 1st line lists the typical motor power rating at the referenced voltages.

      - The 2nd line lists input ratings (voltage range, frequency, and input current at given input voltages).

      - The 3rd line lists output ratings (voltage range, frequency, and rated output currents at the given input voltages).

If the bypass is rated with different currents in LO and HO mode, both ratings are stated.

   - Enclosure: States the protection rating of the bypass.

   - Ambient temperature: States the ambient temperature range without derating needed. For complete data, see Derating <u>for Operating Conditions.</u>

   - Efficiency class: Efficiency class according to the ErP directive. The value given for 90% frequency/100% current working point. For more details, see MyDrive® Select.

   - Frame designation and control board: Indicates the frame designation and the control board variant of the bypass.

   - SCCR: The SCCR describes the maximum allowed short-circuit rating. For more information on short-circuit ratings with a specific fuse, see 8.3.2 <u>UL Compliant Fuses and Circuit Breakers.</u>

- 4 UL compliance and certifications

Compliance and certification codes are stated together with detailed information on approval limitations (if any).

- 5 MAC address

MAC address of Ethernet communication ports of the drive.

- 6 2D code – accessible by using a Datamatrix ECC 200 compatible barcode reader – containing the model code, code number, serial number, and manufacture year and week.

- 7 Company name and address

- 8 2D code that links to product documentation, certifications, accessories, and spare parts. This code is located inside the enclosure on the lower left side.

### 10.1.2 Product Labels on Functional Extensions

Each functional extension has a product label that includes essential information about the option.

![](_img/p0044-21.png){width=682px}

**Figure 10: Example of a Product Label on a Functional Extension**

- 1 Product name of the functional extension

- 3 Serial number

- 5 Identification of I/O connections on the option

   - 2 Code number identifying the option

   - 4 2D code containing code number, serial number, production year and week, and product name

   - 6 Code number identifying the option kit that was ordered

- 7 Compliance and approval markings (if not covered by drive approvals)

<span id="page-45"></span>

For further details, refer to option documentation.

### 10.1.3 Product Labels on Bypass Control Panel

The product label is on the back of the control panel.

![](_img/p0045-05.png){width=310px}

**Figure 11: Example of an iC7-HVACR Bypass Control Panel**

The label contains the following information:

- Product name, code number, and serial number.

- Company name and address.

- 2D code – accessible by using a Datamatrix ECC 200 compatible barcode reader – containing the code number, serial number, and manufacturing year and week.

- Compliance and approval markings.

- Radio communication and MAC address information.

IMPORTANT: The radio communication and MAC address information only apply to control panel options with wireless communication capabilities.

## 10.2 Storage

### 10.2.1 Reforming Capacitors

For bypass units that are in storage and do not have voltage applied, maintenance of the capacitors in the bypass may be required.

Reforming is required if the bypass has been stored without applying voltage for more than 3 years. Reforming is possible only with bypass units with DC terminals. See <u>Table 27 for DC-link capacitor maintenance and reforming.</u>

When reforming the capacitors:

- The reforming voltage must be 1.35–1.45 times the rated mains voltage. If the DC-link voltage stays at a low level and does not reach approximately 1.41 x Umains, contact the local service agent.

- The supply current draw must not exceed 500 mA.

When the bypass is operational, DC-link capacitors that have not been reformed can be damaged.

**Table 27: Bypass Storage Duration and Reforming Recommendations**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Storage duration</strong></th><th><strong>Reforming guideline</strong></th></tr>
<tr><td>Under 2 years</td><td>No reforming required. Connect to mains voltage.</td></tr>
<tr><td>2–3 years</td><td>Connect to mains voltage and wait a minimum of 30 minutes before loading the bypass.</td></tr>
<tr><td>Over 3 years</td><td>Using a DC supply connected directly to the DC-link terminals of the bypass, ramp up the voltage 0– 100% of DC-bus voltage in increments of 25%, 50%, 75%, and 100% rated voltage under no load for 30 minutes at each increment. See Figure 12.</td></tr>
</table>
</div>

<span id="page-46"></span>

![](_img/p0046-01.png){width=682px}

**Figure 12: Reforming Procedure for DC Capacitors**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>A</td><td>Reforming voltage (percentage of rated voltage)</td><td>B</td><td>Hours</td></tr>
</table>
</div>

**Table 28: DC Bus Voltage Ramp-up Value**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>AC input voltage</strong></th><th><strong>Voltage across the DC link</strong></th></tr>
<tr><td>380–480 V AC</td><td>680 V DC</td></tr>
</table>
</div>

### 10.2.2 Safe Transportation and Storage

Follow all information on transportation, storage, and proper handling given in the product-specific documentation. That includes:

- If the bypass is stored before installing it, make sure that the ambient conditions agree to the specifications given in 8.2.7.3 <u>Ambient Conditions during Storage.</u>

- l

   - If the package is kept in storage for more than 4 months, keep it in controlled conditions:

   - ¢ Make sure that the temperature variation is small.

   - ¢ Make sure that the humidity is less than 50%.

- l

   - Only use lifting and handling equipment rated and suitable for the purpose.

- Check the weight of the bypass and lift the unit with a lifting device, if needed. In this case, use the lifting eyes/bars designed for this purpose.

- l

- l

- Check the center of gravity on the packaging or on the bypass before lifting it. Avoid tilting to prevent the bypass from overturning.

- Keep the bypass in its package until installation. After unpacking, protect the unit from dust, debris, and moisture.

## 10.3 Operating Environment Considerations

### 10.3.1 Overview

To secure the best conditions and operation of the bypass in its application, it is recommended to check the following points before selecting the bypass:

- Check the operating environment against ambient conditions. See 8.2.7.4 <u>Ambient Conditions during Operation.</u>

- Consider the placement of the bypass and handling during installation, including the need for lifting devices. See 8.8 <u>Weights and Dimensions for the weights and mechanical dimensions of the packaging, and chapter</u> _Exterior and Terminal Dimensions_ for the dimensions of the iC7-HVACR Bypass.

<span id="page-47"></span>

iC7-HVACR Bypass > Design Guide > Mechanical Installation Considerations

- Consider the needs for access to the bypass during operation. See 10.6.1 <u>Mounting Considerations.</u>

- Consider the needs for maintenance access. See 10.6.6 <u>Recommended Space for Service Access.</u>

### 10.3.2 Operating Environment

Make sure that the bypass is installed within the specified installation conditions to ensure proper operation and expected lifetime of the product.

**Table 29: Operating Environment Specifications**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Environment</strong></th><th><strong>Specifications</strong></th></tr>
<tr><td>Temperature</td><td>The iC7-HVACR Bypass must be installed in a location where the operational temperature range is compliant to the specifications of the unit. Consider both temperature at operation and temperature at storage (unpowered bypass). If the nominal temperature rating is exceeded, derating must be ap-plied.<br>For more information about derating, see Derating for Operating Conditions and 10.4.1.1 Derating for Ambient Temperature.</td></tr>
<tr><td>Altitude</td><td>Ensure that the iC7-HVACR Bypass is installed at the allowed altitude for proper cooling and compli-ance with isolation spacing. At altitudes above 1000 m (3300 ft), derating of bypass performance ap-plies. Derating is to be applied to the maximum output current or maximum operational tempera-ture. Ensure that the bypass is rated for the actual application. Maximum altitude depends on power grid configuration and grid voltage.<br>Limitations are stated in 8.2.7.4 Ambient Conditions during Operation. For more information, see Ambient Conditions and 10.4.2 Derating for Altitude.</td></tr>
<tr><td>Vibration and shock</td><td>Ensure that the drive is installed in a location where it is not exposed to vibration and shock levels exceeding its specifications. If exposed to higher levels of vibration and shock, using dampers for in-stallation is recommended. Special requirements are fulfilled when the drive is ordered with marine approval.<br>For more information, see Ambient Conditions.</td></tr>
<tr><td>Humidity</td><td>The drive must be installed in a location where the humidity level is compliant to the specifications of the drive. If the installation area does not fulfill the required conditions, alternative measures can be taken by selecting other protective cabinets for installation, built-in heating elements, or a dehu-midifier.<br>For more information, see Ambient Conditions.</td></tr>
</table>
</div>

<span id="page-48"></span>

**Table 29: Operating Environment Specifications -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Environment</strong></th><th><strong>Specifications</strong></th></tr>
<tr><td>Dust, fiber, and airborne parti-cles</td><td>Depending on the protection rating class, the allowed exposure to dust, fibers, and other airborne particles varies:<br>• IP20, IP21, UL Open Type, and UL Type 1 enclosures are not protected against dust, fibers, and other airborne particles, and should be installed in locations where these are not present, or in a dedicated enclosure.<br>• IP54/55 and UL Type 12 are protected against dust, fibers, and other airborne particles.<br>Make sure that airborne particles are not clogging the heat sink and fan, because clogging limits the cooling of the drive. The drive detects clogging and reduces performance, or stops operation. Do not install the drive in a location where it is exposed to conductive particles.<br>For more information, see Ambient Conditions.<br>For more information on heat sink and fan maintenance, see 10.5.4 Heat Sink and Fan Maintenance and Service.</td></tr>
<tr><td>Gases</td><td>When installing the drive, exposure to gases must be observed. The drive is not intended to be in-stalled in a location where it is exposed to explosive gases. If exposed to corrosive gases, relevant precautions must be taken. These precautions include selecting a drive with a higher protection rat-ing, adding protective coating as an optional selection to the drive, or by installing the drive in a pro-tective cabinet.<br>For more information, see Ambient Conditions.</td></tr>
</table>
</div>

## 10.4 Derating

### 10.4.1 Derating for Operating Conditions

If the iC7-HVACR Bypass is used outside the nominal specifications, consider derating.

Apply derating when:

- Operating at temperatures above 40 °C (104 °F).

- Operating at altitudes above 1000 m (3300 ft).

- Operating at a low output frequency (< 5 Hz).

- Operating with increased switching frequency.

Derating typically means operation at a reduced output current and limited maximum temperature.

<u>[MyDrive® Select supports making a more precise selection when selecting the iC7-HVACR Bypass for operating conditions other than the](https://select.mydrive.danfoss.com/)</u> nominal specifications.

#### 10.4.1.1 Derating for Ambient Temperature

If the iC7-HVACR Bypass is operated above 40 °C (104 °F), derating is required.

For more information on derating for higher temperatures and altitude, including the derating curves, see 10.4.2 <u>Derating for Altitude.</u> The maximum allowed temperature with derating is 55 °C (131 °F).

In emergency situations, it is possible to override protections, and operate the bypass at temperatures up to 70 °C (158 °F). Operation at this temperature is controlled with a dedicated setting in the software, and affects warranty.

### 10.4.2 Derating for Altitude

Cooling efficiency is reduced at higher altitudes. As a result, derating is required above 1000 m (3300 ft).

<span id="page-49"></span>

The maximum allowed altitude is 4400 m (14400 ft) at a system voltage (phase-ground voltage of grid) up to 300 V according to IEC 61800-5-1 on electrical safety. At system voltages above 300 V, the altitude is restricted to 2000 m (6500 ft). All 200–240 V grid types and 3-phase star-connected grids (TN, TT, IT) up to 500 V exhibit a system voltage of less than 300 V. All 3-phase delta grids above 380 V exhibit a system voltage above 300 V.

When selecting the iC7-HVACR Bypass, follow the guidelines for derating based on ambient temperature and altitude. If needed, select an oversized bypass.

##### Derating at low overload

![](_img/p0049-04.png){width=682px}

**Figure 13: Derating of Output Current Versus Altitude and Ambient Temperature, PK11–PK12 with Low Overload (LO)**

##### Derating at high overload

![](_img/p0049-07.png){width=682px}

**Figure 14: Derating of Output Current Versus Altitude and Ambient Temperature, PK11–PK12 with High Overload (HO)**

### 10.4.3 Derating for Output Frequency

At low-speed operation (output frequencies below 5 Hz) and high output current, the iC7-HVACR Bypass is thermally loaded in an unusual way. To avoid limiting the lifetime of the bypass, derating of the output current is required.

Depending on duration and the temperature of the heat sink, the bypass may automatically derate the transient current capacity when ramping up or down the motor (below 5 Hz).

For more specific guidance, use MyDrive® Select.

<span id="page-50"></span>

### 10.4.4 Derating for Switching Frequency

Derating of the output current is required when the iC7-HVACR Bypass is operated above the nominal switching frequency.

##### Derating at low overload

![](_img/p0050-07.png){width=606px}

**Figure 15: Derating of Output Current Versus Switching Frequency, PK11 with Low Overload (LO)**

![](_img/p0050-09.png){width=602px}

**Figure 16: Derating of Output Current Versus Switching Frequency, PK12 with Low Overload (LO)**

##### Derating at high overload

![](_img/p0050-12.png){width=605px}

**Figure 17: Derating of Output Current Versus Switching Frequency, PK11 with High Overload (HO)**

<span id="page-51"></span>

![](_img/p0051-02.png){width=602px}

**Figure 18: Derating of Output Current Versus Switching Frequency, PK12 with High Overload (HO)**

## 10.5 Inspection and Maintenance Considerations

### 10.5.1 Overview

Regular inspections are recommended for all technical equipment, including the Danfoss iC7-HVACR Bypass, to initiate preventive maintenance actions to ensure trouble-free operation and long life of the unit. It is also recommended as a good service practice to record a maintenance log with counter values, date, and time describing the maintenance and service actions.

Danfoss offers DrivePro® services which are tailored to the specific application and operating conditions. This includes the DrivePro® Preventive Maintenance Service which helps to extend the lifetime of the bypass and increase the performance of the application with scheduled maintenance including customized part replacements. For more information, see <u>[DrivePro® Services](https://www.danfoss.com/en/products/dds/drivepro-services/overview/drivepro-services/)</u> [(https://](https://www.danfoss.com) <u>[www.danfoss.com) and DrivePro® Preventive Maintenance](https://www.danfoss.com)</u> [(https://www.danfoss.com).](https://www.danfoss.com)

### 10.5.2 Regular Maintenance

In general, Danfoss recommends the following inspections and maintenance actions for the iC7-HVACR Bypass:

- Visual inspection, for example, for signs of overheating, aging, corrosion, dusty and damaged components, and for blockages or constrictions in the air passages of the cooling channel as well as conditions of sealings.

- Cleaning of filters and heat sink (cooling channel) if needed.

- Checking wiring conditions, including the tightness of power connections, grounding, and control cables.

- Checking actual parameter settings compared to the commissioning set-up, especially if there is a risk of unauthorized access to the bypass parameters, for example, if access to the control panel is not protected.

- Checking the event log since the last inspection to identify any potential issues, for examples, repeated warnings or faults.

- If applicable, checking the stocking conditions of spare parts and exchange units. Consider reforming the capacitors if exceeding the recommended maximum storage period. For details, see <u>10.2.1 Reforming Capacitors.</u>

- Checking the condition and operational status of all cooling fans. With the power off, the fan axis should feel tight, and when spinning the fan with a finger, the rotation should be almost silent and not have abnormal rotation resistance. When in RUN mode, fan vibration, excessive or strange noise is a sign of the bearings wearing, and the fan must be replaced.

<span id="page-52"></span>

Example: DrivePro® Preventive Maintenance schedule for >22 kW in normal operating conditions

**Table 30: Example of Normal Operating Conditions for the iC7-HVACR Bypass**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Operating condition</strong></th><th><strong>Data</strong></th></tr>
<tr><td>Temperature</td><td>&lt;30°C</td></tr>
<tr><td>Ambient</td><td>Standard<sup>(1)</sup></td></tr>
<tr><td>Current load profile</td><td>&lt;50%</td></tr>
<tr><td>Daily hours usage</td><td>&lt;10 h</td></tr>
<tr><td>Relative humidity</td><td>&lt;80%</td></tr>
</table>
</div>

_1) Standard ambient condition indicates that the bypass and fan have no signs of dust or on surrounding equipment within the same location._

The typical activities for bypass units in normal operating conditions include:

- Performing an annual inspection according to Danfoss recommendations and defined DrivePro® Preventive Maintenance checklist. This also includes the identification of worn or damaged components and replacement with original DrivePro® spare parts from Danfoss.

- Based on the operating conditions in this example, the replacement of the cooling fans every 10 years and a replacement of the DClink capacitors every 12 years is part of the DrivePro® Preventive Maintenance program to ensure full performance and minimize the risk of downtime over the operational lifetime of the bypass.

**NOTICE**

The service schedule for part replacements can vary depending on operating conditions. Under specific conditions, the combination of stressful operation and environmental conditions work together to reduce the lifetime of the components significantly. These conditions can include, for example, extreme temperature, dust, high humidity, hours of use, corrosive environment, and loading. If the drive is operated in environments near the limit or beyond design boundaries, it is highly recommended to pay special attention on regular inspections and initiate necessary maintenance actions.

l Replace worn or damaged parts with original spare parts. For service and support, contact the local supplier.

Example: DrivePro® Preventive Maintenance schedule for >22 kW in extreme operating conditions

**Table 31: Example of Extreme Operating Conditions fortheiC7-HVACR Bypass**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Operating condition</strong></th><th><strong>Data</strong></th></tr>
<tr><td>Temperature</td><td>&gt;45 °C</td></tr>
<tr><td>Ambient</td><td>Extreme<sup>(1)</sup></td></tr>
<tr><td>Current load profile</td><td>90–100%</td></tr>
<tr><td>Daily hours usage</td><td>20–24 h</td></tr>
<tr><td>Relative humidity</td><td>&gt;90%</td></tr>
</table>
</div>

_1) Extreme ambient condition indicated by heavier dirt, particles, vapors caused by force air drafts or corrosive contaminates._

The typical activities for bypass units in extreme operating conditions include:

- Performing an annual inspection according to Danfoss recommendations and defined DrivePro® Preventive Maintenance checklist. This also includes the identification of worn or damaged components and replacement with original DrivePro® spare parts from Danfoss.

- Based on the operating conditions in this example, the replacement of the cooling fans every 5 years and a replacement of the DClink capacitors every 6 years is part of the DrivePro® Preventive Maintenance program to ensure full performance and minimize the risk of downtime over the operational lifetime of the bypass.

<span id="page-53"></span>

### 10.5.3 Service Access

When planning the installation, proper access for service and maintenance needs must be considered. In general, it is recommended to ensure:

- Access to power cabling and connectors.

- Access to control wiring.

- Access to clean the cooling system (cooling channel and fan filters).

- Access to the port to connect the bypass to a PC.

### 10.5.4 Heat Sink and Fan Maintenance and Service

The heat sink fins pick up dust from the cooling air. If the heat sink is not clean, the bypass runs into overtemperature warnings and faults. When necessary, clean the heat sink.

The lifespan of the cooling fan of the iC7-HVACR Bypass depends on the running time of the fan, ambient temperature, and dust concentration. Fans can be removed from the bypass for cleaning. Replacement fans are available from Danfoss.

### 10.5.5 Backup Battery Exchange

If the battery of the interface board needs to be replaced, use the type and brand of battery defined in <u>8.2.6 Real-time Clock.</u>

Using a different battery may cause a risk of fire or explosion. Only qualified personnel are allowed to exchange the battery.

**CAUTION**

##### RISK OF FIRE AND EXPLOSION

- Replace the battery with a Panasonic BR1632A or CR2032 coin-cell battery only, depending on the control board type. Using another battery may present a risk of fire or explosion. Only qualified personnel can exchange the battery.

- Replace the battery with either a Panasonic BR1632A (3 V, 125 °C), Jauch Quartz CR1632 (246335) (3 V, 85 °C), or Renata Batteries CR1632 (3 V, 85 °C) coin-cell battery only. Using another battery may present a risk of fire or explosion. Only qualified personnel can exchange the battery.

- For detailed safety information, refer to the documentation provided with the battery.

**CAUTION**

##### RISK OF FIRE OR EXPLOSION

l Do not recharge or disassemble the battery, or dispose of it in fire.

## 10.6 Mounting the iC7-HVACR Bypass

### 10.6.1 Mounting Considerations

The iC7-HVACR Bypass is mounted primarily on a wall or on structures (for example, metal frames or beams).

When selecting and planning the installation site, observe the following:

- The mounting surface supports the weight of the iC7-HVACR Bypass.

- The mounting surface must be non-flammable.

- The iC7-HVACR Bypass is installed vertically.

- Ensure proper space for lifting the iC7-HVACR Bypass, especially when lifting equipment is needed.

- Follow local regulations when lifting the iC7-HVACR Bypass. For details, refer to the product-specific installation and safety guides.

- Proper inlet and outlet spacing secures free airflow over the heat sink to enable proper cooling.

<span id="page-54"></span>

- The iC7-HVACR Bypass can be mounted side by side to save space in cabinets, or when mounted on walls in control rooms.

- There must be enough space in front of the bypass for operating the control panel.

- Ensure proper space for the installation and placement of cables used for connecting the iC7-HVACR Bypass.

- To remove covers or open doors for service access, enough space must be left in front of the iC7-HVACR Bypass.

**WARNING**

##### SHOCK HAZARD

Touching an uncovered motor, mains, or DC connection plug or terminal can result in death or serious injury.

l All plugs and terminal protection covers for the motor, mains, and DC connections must be installed within the IP20 enclosure to provide an IP20 protection rating. If plug and terminal covers are not installed, the protection rating is considered IP00.

### 10.6.2 Mounting Locations

The bypass is designed for installation in weather-protected environments. For more information, see <u>8.2.7.1 Ambient Conditions Overview. When mounting the bypass on the wall, the installation must be vertical and the mounting surface must be solid, flat, and</u> non-flammable. The iC7-HVACR Bypass can also be mounted on structures (for example, metal frames or beams). Do not expose the drive to bending forces from the structure. The installation must be vertical (as defined in <u>10.6.3 Mounting Orientation), and the</u> structure must be non-flammable.

**Figure 19: Mounting on the Wall (left) and Mounting on Structures (right)**

![](_img/p0054-12.png){width=142px}

![](_img/p0054-13.png){width=336px}

<span id="page-55"></span>

### 10.6.3 Mounting Orientation

The iC7-HVACR Bypass is designed to be mounted only vertically. See Figure 20 ).

![](_img/p0055-03.png){width=682px}

**Figure 20: Mounting Orientation**

### 10.6.4 Mounting Fasteners

The iC7-HVACR Bypass requires 4 fasteners: 2 at the top and 2 at the base of the enclosure. For secure installation, use M6 (1/4") fasteners. The fastener length is determined by the weight of the enclosure (see <u>Table 26) and the supporting base material, such as concrete or</u> steel.

### 10.6.5 Cooling

The iC7-HVACR Bypass is air-cooled by forced airflow. For proper cooling, ensure that there is sufficient clearance above, below, and to the side of the enclosure.

<span id="page-56"></span>

![](_img/p0056-01.png){width=218px}

**Figure 21: Clearance for Cooling**

For all installations, the temperature of the installation site must be kept within the specified operating temperature range by ventilation or cooling. The quality of the cooling air must comply with the environmental conditions as defined in the technical specifications (dust, airborne particles, chemical substances).

For more information on power loss and required cooling airflow, see <u>8.6 Cooling and Power Losses.</u>

### 10.6.6 Recommended Space for Service Access

To ensure access to the iC7-HVACR Bypass for service and maintenance, it is recommended to reserve sufficient space around the unit.

The general recommendations include:

- Enough space in the front of the iC7-HVACR Bypass for removing covers, and access to the control board and installed options from the front.

- Enough space above the iC7-HVACR Bypass to access and remove fans for cleaning or service.

- Enough space below the iC7-HVACR Bypass to access the cooling channel entry to clean and remove pluggable connectors.

<span id="page-57"></span>

![](_img/p0057-01.png){width=140px}

![](_img/p0057-02.png){width=8px}

**Figure 22: Recommended Clearance for Service Access**

**Table 32: Clearances for Service Access**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Frame</strong></th><th colspan="3"><strong>Recommended space for access</strong></th></tr>
<tr><td><strong>A</strong></td><td><strong>B</strong></td><td><strong>C</strong></td></tr>
<tr><td>PK11</td><td>400 mm (15.7 in)</td><td>200 mm (7.9 in)</td><td>200 mm (7.9 in)</td></tr>
<tr><td>PK12</td><td>400 mm (15.7 in)</td><td>200 mm (7.9 in)</td><td>200 mm (7.9 in)</td></tr>
</table>
</div>

## 10.7 Disposal

### 10.7.1 Recommended Disposal

When the product reaches the end of its service life, its primary components can be recycled.

Before the materials can be removed, the product must be disassembled. Product parts and materials can be dismantled and separated. Generally, all metals, such as steel, aluminum, copper and its alloys, and precious metals can be recycled as material. Plastics, rubber, and cardboard can be used in energy recovery. Printed circuit boards and large electrolytic capacitors with a diameter of over 2.5 cm (1 in) need further treatment according to IEC 62635 guidelines. To ease recycling, plastic parts are marked with an appropriate identification code.

Contact the local Danfoss office for further information on environmental aspects and recycling instructions for professional recyclers. End-of-life treatment must follow international and local regulations.

All products are designed and manufactured in accordance with Danfoss company guidelines on prohibited and restricted substances. A list of these substances is available at <u>www.danfoss.com.</u>

This symbol on the product indicates that it must not be disposed of as household waste. Do not dispose of equipment containing electrical components together with domestic waste.

It must be handed over to the applicable take-back scheme for the recycling of electrical and electronic equipment.

- Dispose of the product through channels provided for this purpose.

- Comply with all local and currently applicable laws and regulations.

<span id="page-58"></span>

### 10.7.2 Real-time Clock Battery Disposal

Dispose of the old battery according to local disposal rules or applicable laws.

#### CAUTION RISK OF FIRE OR EXPLOSION

l Do not recharge or disassemble the battery, or dispose of it in fire.

<span id="page-59"></span>
