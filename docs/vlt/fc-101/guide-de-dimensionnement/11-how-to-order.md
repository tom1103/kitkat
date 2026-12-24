# 11 How to Order

## 11.1 Type Code

A type code defines a specific configuration of the drive. Use the Figure 119 to create a type code string for the desired configuration.

1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 F C - 1 0 1 P T H X X X X S X X X X A X B X C X X X X D X

**Figure 119: Type Code**

**Table 80: Type Code Description**

|**Description**|**Position**|**Possible option**|
|---|---|---|
|Product group & FC series|1–6|FC 101|
|Power rating|7–10|0.25–90 kW (0.34–120 hp) (PK25-P90K)|
|Number of phases|11|3-phases (T)|
|Mains voltage|11–12|T2: 3x200–240 V AC<br>T2: 3x200Y/115–240Y/139 V AC<sup>(1)</sup><br>T4: 3x380–480 V AC<br>T4: 3x380Y/220–480Y/277 V AC<sup>(1)</sup><br>T6: 3x525–600 V AC<sup>(2)</sup>|
|Enclosure|13–15|E20: IP20/chassis<br>E20: IP20/Open type<sup>(1)</sup><br>P20: IP20/chassis with back plate<br>P20: IP20/Open type with back plate<sup>(1)</sup><br>E5A: IP54<br>P5A: IP54 with back plate|
|RFI filter|16–17|H1: RFI filter class A1/B<br>H2: RFI filter class A2<br>H3: RFI filter class A1/B (reduced cable length)<br>H4: RFI filter class A1<br>HX: no RFI filter<sup>(3)</sup>|
|Brake|18|X: No brake chopper included|
|Display|19|A: Alphanumeric local control panel<br>X: No local control panel|
|Coating PCB|20|X: No coated PCB<br>C: Coated PCB|
|Mains option|21|X: No mains option|
|Adaptation|22|X: No adaptation|
|Adaptation|23|X: No adaptation<br>6: UL 61800-5-1 type<sup>(4), (5), (6)</sup>|
|Software release|24–27|SXXX: Latest release - standard software<br>S600: UL61800-5-1 type|
|Software language|28|X: Standard|
|A option|29–30|AX: No A option|

<span id="page-135"></span>

**Table 80: Type Code Description - (continued)**

|**Description**|**Position**|**Possible option**|
|---|---|---|
|B option|31–32|BX: No B option|
|C0 options MCO|33–34|CX: No C option|
|C1 option|35|X: No C1 option|
|C option software|36–37|XX: No option|
|D option|38–39|DX: No D0 option|

_1) Applies if position 23 in the type code = 6: UL 61800-5-1._

- _2) UL 61800-5-1 is not available for 3x525–600 V AC._

- _3) HX is only available for enclosure sizes H1–H5._

- _4) UL 61800-5-1 is only available for T2 and T4 of enclosure sizes H1–H8._

_5) Factory installed load share terminal cover for enclosure sizes H1–H5 must not be removed._

_6) UL 61800-5-1 is not valid for IT and delta grounded grids._

## 11.2 Ordering Options and Accessories

### 11.2.1 Ordering Local Control Panel (LCP)

**Table 81: Code number of LCP**

|**Description**|**Code number**|
|---|---|
|VLT® Control Panel LCP 31<sup>(1)</sup>|132B0200|
|VLT® Control Panel LCP 32<sup>(2)</sup>|132B9221|
|LCP mounting kit IP55 including 3 m (9.8 ft) cable|132B0201|
|LCP RJ45 Plug Converter|132B0203|
|LCP mounting kit IP55 without 3 m (9.8 ft) cable|132B0206|

_1) Supports 8 languages._

- _2) Supports 9 languages including Chinese._

###### NOTE:

- For IP20/Open type units, LCP is ordered separately.

- For IP54 units, LCP is included in the standard configuration and mounted on the drive.

**Table 82: Technical Data of LCP**

|Enclosure|IP55 Front-mounted|
|---|---|
|Maximum cable length to unit|3 m (10 ft)|
|Communication standard|RS485|

### 11.2.2 Mounting of LCP in Front Panel

**1.** Fit gasket on LCP.

<span id="page-136"></span>

![](_img/p0136-01.png){width=639px}

**Figure 120: Fit Gasket**

**2.** Place LCP on panel, see dimensions of hole in Figure 121.

![](_img/p0136-04.png){width=639px}

**Figure 121: Place LCP on Panel (Front-mounted)**

   - **1** Panel cut out. Panel thickness 1–3 mm (0.04–0.12 in) **2** Panel **3** Gasket **4** LCP

**3.** Place the bracket on the back of the LCP, then slide down. Tighten screws and connect cable female side to LCP.

<span id="page-137"></span>

![](_img/p0137-01.png){width=638px}

**Figure 122: Place Bracket on LCP**

**4.** Connect the cable to the drive.

![](_img/p0137-04.png){width=638px}

**Figure 123: Connect Cable**

**NOTICE**

Use the provided thread-cutting screws to fasten the connector to the drive. The tightening torque is 1.3 Nm (11.5 in-lb).

### 11.2.3 Ordering IP21/NEMA Type 1 Enclosure Kit

IP21/NEMA Type 1 is an optional enclosure element available for IP20/Open type units. If the enclosure kit is used, an IP20/Open type unit is upgraded to comply with enclosure IP21/NEMA Type 1.

<span id="page-138"></span>

![](_img/p0138-01.png){width=684px}

**Figure 124: H1–H5**

![](_img/p0138-03.png){width=684px}

**Figure 125: Dimensions**

<span id="page-139"></span>

**Table 83: Code Number of IP21/NEMA Type 1 Enclosure Kit**

|**Enclosure**|**Protection**|**Power [kW (**|**hp)]**||**Height**|**Width [mm**|**Depth**|**IP21**|**NEMA**|
|---|---|---|---|---|---|---|---|---|---|
|**size**|**rating**|**3x200-240**<br>**V [kW (hp)]**|**3x380-480**<br>**V [kW (hp)]**|**3x525-600**<br>**V [kW (hp)]**|**[mm (in)] A**|**(in)] B**|**[mm (in)] C**|**conversion**<br>**kit code**<br>**number**|**Type 1**<br>**kit code**<br>**number**|
|H1|IP20/Open<br>type|0.25–1.5<br>(0.34–2.0)|0.37–1.5<br>(0.5–2.0)|–|293 (11.5)|81 (3.2)|173 (6.8)|132B0212|132B0222|
|H2|IP20/Open<br>type|2.2 (3.0)|2.2–4.0<br>(3.0–5.5)|–|322 (12.7)|96 (3.8)|195 (7.7)|132B0213|132B0223|
|H3|IP20/Open<br>type|3.7 (5.0)|5.5–7.5<br>(7.5–10)|–|346 (13.6)|106 (4.2)|210 (8.3)|132B0214|132B0224|
|H4|IP20/Open<br>type|5.5–7.5<br>(7.5–10)|11–15 (15–<br>20)|–|374 (14.7)|141 (5.6)|245 (9.6)|132B0215|132B0225|
|H5|IP20/Open<br>type|11 (15)|18.5–22<br>(25–30)|–|418 (16.5)|161 (6.3)|260 (10.2)|132B0216|132B0226|
|H6|IP20/Open<br>type|15–18.5<br>(20–25)|30–45 (40–<br>60)|18.5–30<br>(25–40)|663 (26.1)|260 (10.2)|242 (9.5)|132B0217|132B0217|
|H7|IP20/Open<br>type|22–30 (30–<br>40)|55–75 (74–<br>100)|37–55 (50–<br>74)|807 (31.8)|329 (13.0)|335 (13.2)|132B0218|132B0218|
|H8|IP20/Open<br>type|37–45 (50–<br>60)|90 (120)|75–90<br>(100–120)|943 (37.1)|390 (15.3)|335 (13.2)|132B0219|132B0219|
|H9|IP20/Open<br>type|–|–|2.2–7.5<br>(3.0–10)|372 (14.6)|130 (5.1)|205 (8.1)|132B0220|132B0220|
|H10|IP20/Open<br>type|–|–|11–15 (15–<br>20)|475 (18.7)|165 (6.5)|249 (9.8)|132B0221|132B0221|

### 11.2.4 Ordering Decoupling Plate

Use the decoupling plate for EMC-correct installation.

<span id="page-140"></span>

![](_img/p0140-01.png){width=684px}

**Figure 126: Decoupling Plate on H3 Enclosure Size**

**Table 84: Code Numbers of Decoupling Plate**

|**Enclosure size**|**Protection rating**|**Power [kW(hp)]**|||**Decoupling plate**|
|---|---|---|---|---|---|
|||**3x200–240 V**|**3x380–480 V**|**3x525–600 V**|**code numbers**|
|H1|IP20/Open type|0.25–1.5 (0.33–2.0)|0.37–1.5 (0.5–2.0)|–|132B0202|
|H2|IP20/Open type|2.2 (3.0)|2.2–4.0 (3.0–5.5)|–|132B0202|
|H3|IP20/Open type|3.7 (5.0)|5.5–7.5 (7.5–10)|–|132B0204|
|H4|IP20/Open type|5.5–7.5 (7.5–10)|11–15 (15–20)|–|132B0205|
|H5|IP20/Open type|11 (15)|18.5–22 (25–30)|–|132B0205|
|H6|IP20/Open type|15–18.5 (20–25)|30 (40)|18.5–30 (25–40)|132B0207|
|H6|IP20/Open type|–|37–45 (50–60)|–|132B0242|
|H7|IP20/Open type|22–30 (30–40)|55 (75)|37–55 (50–75)|132B0208|
|H7|IP20/Open type|–|75 (100)|–|132B0243|
|H8|IP20/Open type|37–45 (50–60)|90 (125)|75–90 (100–125)|132B0209|
|||**NOTICE**||||

For enclosure sizes H9 and H10, the decoupling plates are included in the accessory bag.

<span id="page-141"></span>

### 11.2.5 Ordering Harmonic Filters

**Table 85: AHF Filters (10% Current Distortion), 3x380–480 V 50 Hz**

|**Power [kW (hp)]**|**Drive input current**<br>**continuous [A]**|**Default switching**<br>**frequency [kHz]**|**THDi level [%]**|**Code number filter**<br>**IP00**|**Code number filter**<br>**IP20/Open type**|
|---|---|---|---|---|---|
|22 (30)|41.5|4|6|130B1274|130B1111|
|30 (40)|57|4|6|130B1275|130B1176|
|37 (50)|70|4|9|130B1291|130B1201|
|45 (60)|84|3|9|130B1291|130B1201|
|55 (74)|103|3|9|130B1292|130B1204|
|75 (100)|140|3|8|130B1294|130B1213|
|90 (120)|176|3|8|130B1294|130B1213|

**Table 86: AHF Filters (10% Current Distortion), 3x440–480 V 60 Hz**

|**Power [kW (hp)]**|**Drive input current**<br>**continuous [A]**|**Default switching**<br>**frequency [kHz]**|**THDi level [%]**|**Code number filter**<br>**IP00**|**Code number filter**<br>**IP20/Open type**|
|---|---|---|---|---|---|
|22 (30)|34.6|4|6|130B1775|130B1487|
|30 (40)|49|4|8|130B1776|130B1488|
|37 (50)|61|4|7|130B1777|130B1491|
|45 (60)|73|3|9|130B1778|130B1492|
|55 (74)|89|3|8|130B1779|130B1493|
|75 (100)|121|3|9|130B1780|130B1494|
|90 (120)|143|3|10|130B1781|130B1495|

### 11.2.6 Ordering External RFI Filter

With external filters listed in <u>Table 87, the maximum shielded cable length of 50 m (164 ft) according to EN/IEC 61800-3 C2 (EN 55011 A1),</u> or 20 m (65.6 ft) according to EN/IEC 61800-3 C1(EN 55011 B) can be achieved.

**Table 87: Code Numbers of RFI Filters**

|**Power [kW (hp)]**<br>**380–480 V**|0.37–2.2 (0.5–3.0)|3.0–7.5 (4.0–10)|11–15 (15–20)|18.5–22 (25–30)|
|---|---|---|---|---|
|**Type**|FN3258-7-45|FN3258-16-45|FN3258-30-47|FN3258-42-47|
|**A [mm (in)]**|190 (7.5)|250 (9.8)|270 (10.6)|310 (12.2)|
|**B [mm (in)]**|40 (1.57)|45 (1.77)|50 (1.97)|50 (1.97)|
|**C [mm (in)]**|70 (2.76)|70 (2.76)|85 (3.35)|85 (3.35)|
|**D [mm (in)]**|160 (6.3)|220 (8.7)|240 (9.5)|280 (11)|
|**E [mm (in)]**|180 (7.1)|235 (9.3)|255 (10)|295 (11.6)|
|**F [mm (in)]**|20 (0.79)|25 (0.98)|30 (1.18)|30 (1.18)|
|**G [mm (in)]**|4.5 (0.18)|4.5 (0.18)|5.4 (0.21)|5.4 (0.21)|
|**H [mm (in)]**|1 (0.04)|1 (0.04)|1 (0.04)|1 (0.04)|
|**I [mm (in)]**|10.6 (0.42)|10.6 (0.42)|10.6 (0.42)|10.6 (0.42)|
|**J**|M5|M5|M5|M5|

<span id="page-142"></span>

**Table 87: Code Numbers of RFI Filters - (continued)**

|**K [mm (in)]**|20 (0.79)||22.5 (0.89)<br>25 (0.98)|25 (0.|98)|
|---|---|---|---|---|---|
|**L1 [mm (in)]**|31 (1.22)||31 (1.22)<br>40 (1.57)|40 (1.|57)|
|**Torque [Nm (in-lb)]**|0.7–0.8 (6.2–7.1)||0.7–0.8 (6.2–7.1)<br>1.9–2.2 (16.8–19|.5)<br>1.9–2|.2 (16.8–19.5)|
|**Weight [kg (lb)]**|0.5 (1.1)||0.8 (1.8)<br>1.2 (2.6)|1.4 (3|.1)|
|**Code number**|132B0244||132B0245<br>132B0246|132B|0247|
|||D|l<sup>1</sup>||47.10|
|J|||||C<br>L<sup>1</sup><br>e30bc2|
|||A|H|B<br>K||
|G||E|F|||

**Figure 127: RFI Filter Dimensions**

<span id="page-143"></span>
