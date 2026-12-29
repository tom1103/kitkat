# 6 Mechanical Installation Considerations

## 6.1 Maintenance Considerations

### 6.1.1 DrivePro® Preventive Maintenance

Generally, all technical equipment, including Danfoss AC drives, need a minimum level of preventive maintenance. To ensure troublefree operation and long life of the drive, regular maintenance is recommended. Under specific conditions, the combination of stressful operation and environmental conditions work together to reduce the lifetime of the components significantly. These conditions can include, for example, extreme temperature, dust, high humidity, hours of use, corrosive environment, and loading.

For operation in stressful conditions, Danfoss offers the DrivePro® Preventive Maintenance service. DrivePro® services extend the lifetime and increase the performance of the product with scheduled maintenance including customized part replacements. DrivePro® services [are tailored to the specific application and operating conditions. For more information, see DrivePro Services (danfoss.com)](https://www.danfoss.com/en/products/dds/drivepro-services/#tab-overview)

To maintain optimal performance and longevity of a Danfoss drive, refer to the _Maintenance_ chapter in the operating guide for a comprehensive maintenance/inspection schedule.

### 6.1.2 Service Access

When planning the installation, proper access for service and maintenance needs must be considered. In general, it is recommended to ensure:

- Access to power cabling and connectors.

- Access to control wiring.

- Access to clean the cooling channel and fan filters (if applicable).

- Access to the port to connect the drive to a PC.

## 6.2 Side-by-side Installation

The drive can be mounted side by side but requires the clearance above and below for cooling.

**Table 19: Clearance Required for Cooling**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Enclosure size</strong></th><th rowspan="2"><strong>Protection rating</strong></th><th colspan="3"><strong>Power [kW (hp)]</strong></th><th rowspan="2"><strong>Clearance above/below [mm (in)]</strong><sup>(1)</sup></th></tr>
<tr><td><strong>3x200–240 V</strong></td><td><strong>3x380–480 V</strong></td><td><strong>3x525–600 V</strong></td></tr>
<tr><td>H1</td><td>IP20/Open type</td><td>0.25–1.5 (0.33–2.0)</td><td>0.37–1.5 (0.5–2.0)</td><td>–</td><td>100 (4)</td></tr>
<tr><td>H2</td><td>IP20/Open type</td><td>2.2 (3.0)</td><td>2.2–4.0 (3.0–5.0)</td><td>–</td><td>100 (4)</td></tr>
<tr><td>H3</td><td>IP20/Open type</td><td>3.7 (5.0)</td><td>5.5–7.5 (7.5–10)</td><td>–</td><td>100 (4)</td></tr>
<tr><td>H4</td><td>IP20/Open type</td><td>5.5–7.5 (7.5–10)</td><td>11–15 (15–20)</td><td>–</td><td>100 (4)</td></tr>
<tr><td>H5</td><td>IP20/Open type</td><td>11 (15)</td><td>18.5–22 (25–30)</td><td>–</td><td>100 (4)</td></tr>
<tr><td>H6</td><td>IP20/Open type</td><td>15–18.5 (20–25)</td><td>30–45 (40–60)</td><td>18.5–30 (25–40)</td><td>200 (7.9)</td></tr>
<tr><td>H7</td><td>IP20/Open type</td><td>22–30 (30–40)</td><td>55–75 (70–100)</td><td>37–55 (50–70)</td><td>200 (7.9)</td></tr>
<tr><td>H8</td><td>IP20/Open type</td><td>37–45 (50–60)</td><td>90 (125)</td><td>75–90 (100–125)</td><td>225 (8.9)</td></tr>
<tr><td>H9</td><td>IP20/Open type</td><td>–</td><td>–</td><td>2.2–7.5 (3.0–10)</td><td>100 (4)</td></tr>
<tr><td>H10</td><td>IP20/Open type</td><td>–</td><td>–</td><td>11–15 (15–20)</td><td>200 (7.9)</td></tr>
<tr><td>I2</td><td>IP54</td><td>–</td><td>0.75–4.0 (1.0–5.0)</td><td>–</td><td>100 (4)</td></tr>
<tr><td>I3</td><td>IP54</td><td>–</td><td>5.5–7.5 (7.5–10)</td><td>–</td><td>100 (4)</td></tr>
<tr><td>I4</td><td>IP54</td><td>–</td><td>11–18.5 (15–25)</td><td>–</td><td>100 (4)</td></tr>
</table>
</div>

![](_img/p0040-17.png){width=705px}

<span id="page-41"></span>

**Table 19: Clearance Required for Cooling - (continued)**

|**Enclosure size**|**Protection rating**|**Power [kW (hp)]**|||**Clearance above/below**|
|---|---|---|---|---|---|
|||**3x200–240 V**|**3x380–480 V**|**3x525–600 V**|**[mm (in)]**<sup>(1)</sup>|
|I6|IP54|–|22–37 (30–50)|–|200 (7.9)|
|I7|IP54|–|45–55 (60–70)|–|200 (7.9)|
|I8|IP54|–|75–90 (100–125)|–|225 (8.9)|
|_1) See chapter Fuses a_|_nd Circuit Breakers for det_|_ailed test cabinet size requirem_|_ents for drives complying with UL61_|_800-5-1._||

**NOTICE**

With IP21/NEMA Type1 option kit mounted, a distance of 50 mm (2.0 in) between the units is required.

## 6.3 Ambient Running Conditions

### 6.3.1 Derating for Ambient Temperature and Switching Frequency

The drive has been designed to meet the IEC/EN 60068-2-3 standard, EN 50178 9.4.2.2 at 50 °C (122 °F).

The ambient temperature measured over 24 hours should be at least 5 °C (9 °F) lower than the maximum ambient temperature. If the drive is operated at high ambient temperature, decrease the continuous output current.

![](_img/p0041-09.png){width=684px}

<span id="page-42"></span>

![](_img/p0042-01.png){width=684px}

![](_img/p0042-03.png){width=684px}

<span id="page-43"></span>

![](_img/p0043-01.png){width=684px}

![](_img/p0043-03.png){width=684px}

<span id="page-44"></span>

![](_img/p0044-01.png){width=684px}

![](_img/p0044-03.png){width=684px}

<span id="page-45"></span>

![](_img/p0045-01.png){width=684px}

![](_img/p0045-03.png){width=684px}

<span id="page-46"></span>

![](_img/p0046-01.png){width=684px}

**Figure 36: 90 kW (120 hp), 400 V, Enclosure Size H8, IP20/Open type**

![](_img/p0046-03.png){width=684px}

<span id="page-47"></span>

![](_img/p0047-01.png){width=684px}

**Figure 43: 11–18.5 kW (15–25 hp), 400 V, Enclosure Size I4, IP54**

<span id="page-48"></span>

![](_img/p0048-01.png){width=684px}

**Figure 44: 22–30 kW (30–40 hp), 400 V, Enclosure Size I6, IP54**

![](_img/p0048-03.png){width=684px}

**Figure 45: 37 kW (50 hp), 400 V, Enclosure Size I6, IP54**

![](_img/p0048-05.png){width=684px}

**Figure 46: 45–55 kW (60–75 hp), 400 V, Enclosure Size I7, IP54**

![](_img/p0048-07.png){width=684px}

**Figure 47: 75–90 kW (100–120 hp), 400 V, Enclosure Size I8, IP54**

<span id="page-49"></span>

### 6.3.2 Aggressive Environments

A drive contains many mechanical and electronic components. All are to some extent vulnerable to environmental effects.

**CAUTION**

##### INSTALLATION ENVIRONMENTS

Failure to take necessary protective measures increases the risk of stoppages, potentially causing equipment damage and personnel injury.

l Do not install the drive in environments with airborne liquids, particles, or gases that may affect or damage the electronic components.

Liquids can be carried through the air and condense in the drive and may cause corrosion of components and metal parts. Steam, oil, and salt water may cause corrosion of components and metal parts. In such environments, use equipment with enclosure rating IP54. As an extra protection, coated printed circuit boards can be ordered as an option (standard on some power sizes).

Airborne particles such as dust may cause mechanical, electrical, or thermal failure in the drive. A typical indicator of excessive levels of airborne particles is dust particles around the drive fan. In dusty environments, use equipment with enclosure rating IP54 or a cabinet for IP20/TYPE 1 equipment.

In environments with high temperatures and humidity, corrosive gases such as sulphur, nitrogen, and chlorine compounds cause chemical processes on the drive components.

Such chemical reactions rapidly affect and damage the electronic components. In such environments, mount the equipment in a cabinet with fresh air ventilation, keeping aggressive gases away from the drive. An extra protection in such areas is a coating of the printed circuit boards, which can be ordered as an option.

Before installing the drive, check the ambient air for liquids, particles, and gases. This is done by observing existing installations in this environment. Typical indicators of harmful airborne liquids are water or oil on metal parts, or corrosion of metal parts.

Excessive dust particle levels are often found on installation cabinets and existing electrical installations. One indicator of aggressive airborne gases is blackening of copper rails and cable ends on existing installations.

## 6.4 Field Mounting

If the environment, air quality, or surroundings require extra protection of the drive, an IP21/NEMA Type 1 kit can be ordered additionally and mounted on the drive, or the drive can be ordered and delivered in an IP54 version.

**NOTICE**

The IP20, IP21, and IP54 versions are not suitable for outdoor mounting.

<span id="page-50"></span>
