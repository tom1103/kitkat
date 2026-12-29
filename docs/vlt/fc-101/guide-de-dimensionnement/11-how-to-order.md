# 11 How to Order

## 11.1 Type Code

A type code defines a specific configuration of the drive. Use the Figure 119 to create a type code string for the desired configuration.

1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 F C - 1 0 1 P T H X X X X S X X X X A X B X C X X X X D X

**Figure 119: Type Code**

**Table 80: Type Code Description**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Description</strong></th><th><strong>Position</strong></th><th><strong>Possible option</strong></th></tr>
<tr><td>Product group &amp; FC series</td><td>1–6</td><td>FC 101</td></tr>
<tr><td>Power rating</td><td>7–10</td><td>0.25–90 kW (0.34–120 hp) (PK25-P90K)</td></tr>
<tr><td>Number of phases</td><td>11</td><td>3-phases (T)</td></tr>
<tr><td>Mains voltage</td><td>11–12</td><td>T2: 3x200–240 V AC<br>T2: 3x200Y/115–240Y/139 V AC<sup>(1)</sup><br>T4: 3x380–480 V AC<br>T4: 3x380Y/220–480Y/277 V AC<sup>(1)</sup><br>T6: 3x525–600 V AC<sup>(2)</sup></td></tr>
<tr><td>Enclosure</td><td>13–15</td><td>E20: IP20/chassis<br>E20: IP20/Open type<sup>(1)</sup><br>P20: IP20/chassis with back plate<br>P20: IP20/Open type with back plate<sup>(1)</sup><br>E5A: IP54<br>P5A: IP54 with back plate</td></tr>
<tr><td>RFI filter</td><td>16–17</td><td>H1: RFI filter class A1/B<br>H2: RFI filter class A2<br>H3: RFI filter class A1/B (reduced cable length)<br>H4: RFI filter class A1<br>HX: no RFI filter<sup>(3)</sup></td></tr>
<tr><td>Brake</td><td>18</td><td>X: No brake chopper included</td></tr>
<tr><td>Display</td><td>19</td><td>A: Alphanumeric local control panel<br>X: No local control panel</td></tr>
<tr><td>Coating PCB</td><td>20</td><td>X: No coated PCB<br>C: Coated PCB</td></tr>
<tr><td>Mains option</td><td>21</td><td>X: No mains option</td></tr>
<tr><td>Adaptation</td><td>22</td><td>X: No adaptation</td></tr>
<tr><td>Adaptation</td><td>23</td><td>X: No adaptation<br>6: UL 61800-5-1 type<sup>(4), (5), (6)</sup></td></tr>
<tr><td>Software release</td><td>24–27</td><td>SXXX: Latest release - standard software<br>S600: UL61800-5-1 type</td></tr>
<tr><td>Software language</td><td>28</td><td>X: Standard</td></tr>
<tr><td>A option</td><td>29–30</td><td>AX: No A option</td></tr>
</table>
</div>

<span id="page-135"></span>

**Table 80: Type Code Description - (continued)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Description</strong></th><th><strong>Position</strong></th><th><strong>Possible option</strong></th></tr>
<tr><td>B option</td><td>31–32</td><td>BX: No B option</td></tr>
<tr><td>C0 options MCO</td><td>33–34</td><td>CX: No C option</td></tr>
<tr><td>C1 option</td><td>35</td><td>X: No C1 option</td></tr>
<tr><td>C option software</td><td>36–37</td><td>XX: No option</td></tr>
<tr><td>D option</td><td>38–39</td><td>DX: No D0 option</td></tr>
</table>
</div>

_1) Applies if position 23 in the type code = 6: UL 61800-5-1._

- _2) UL 61800-5-1 is not available for 3x525–600 V AC._

- _3) HX is only available for enclosure sizes H1–H5._

- _4) UL 61800-5-1 is only available for T2 and T4 of enclosure sizes H1–H8._

_5) Factory installed load share terminal cover for enclosure sizes H1–H5 must not be removed._

_6) UL 61800-5-1 is not valid for IT and delta grounded grids._

## 11.2 Ordering Options and Accessories

### 11.2.1 Ordering Local Control Panel (LCP)

**Table 81: Code number of LCP**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Description</strong></th><th><strong>Code number</strong></th></tr>
<tr><td>VLT® Control Panel LCP 31<sup>(1)</sup></td><td>132B0200</td></tr>
<tr><td>VLT® Control Panel LCP 32<sup>(2)</sup></td><td>132B9221</td></tr>
<tr><td>LCP mounting kit IP55 including 3 m (9.8 ft) cable</td><td>132B0201</td></tr>
<tr><td>LCP RJ45 Plug Converter</td><td>132B0203</td></tr>
<tr><td>LCP mounting kit IP55 without 3 m (9.8 ft) cable</td><td>132B0206</td></tr>
</table>
</div>

_1) Supports 8 languages._

- _2) Supports 9 languages including Chinese._

###### NOTE:

- For IP20/Open type units, LCP is ordered separately.

- For IP54 units, LCP is included in the standard configuration and mounted on the drive.

**Table 82: Technical Data of LCP**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Enclosure</td><td>IP55 Front-mounted</td></tr>
<tr><td>Maximum cable length to unit</td><td>3 m (10 ft)</td></tr>
<tr><td>Communication standard</td><td>RS485</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Enclosure size</strong></th><th rowspan="2"><strong>Protection rating</strong></th><th colspan="3"><strong>Power [kW (hp)]</strong></th><th rowspan="2"><strong>Height [mm (in)] A</strong></th><th rowspan="2"><strong>Width [mm (in)] B</strong></th><th rowspan="2"><strong>Depth [mm (in)] C</strong></th><th rowspan="2"><strong>IP21 conversion kit code number</strong></th><th rowspan="2"><strong>NEMA Type 1</strong><br><strong>kit code number</strong></th></tr>
<tr><td><strong>3x200-240 V [kW (hp)]</strong></td><td><strong>3x380-480 V [kW (hp)]</strong></td><td><strong>3x525-600 V [kW (hp)]</strong></td></tr>
<tr><td>H1</td><td>IP20/Open type</td><td>0.25–1.5 (0.34–2.0)</td><td>0.37–1.5 (0.5–2.0)</td><td>–</td><td>293 (11.5)</td><td>81 (3.2)</td><td>173 (6.8)</td><td>132B0212</td><td>132B0222</td></tr>
<tr><td>H2</td><td>IP20/Open type</td><td>2.2 (3.0)</td><td>2.2–4.0 (3.0–5.5)</td><td>–</td><td>322 (12.7)</td><td>96 (3.8)</td><td>195 (7.7)</td><td>132B0213</td><td>132B0223</td></tr>
<tr><td>H3</td><td>IP20/Open type</td><td>3.7 (5.0)</td><td>5.5–7.5 (7.5–10)</td><td>–</td><td>346 (13.6)</td><td>106 (4.2)</td><td>210 (8.3)</td><td>132B0214</td><td>132B0224</td></tr>
<tr><td>H4</td><td>IP20/Open type</td><td>5.5–7.5 (7.5–10)</td><td>11–15 (15– 20)</td><td>–</td><td>374 (14.7)</td><td>141 (5.6)</td><td>245 (9.6)</td><td>132B0215</td><td>132B0225</td></tr>
<tr><td>H5</td><td>IP20/Open type</td><td>11 (15)</td><td>18.5–22 (25–30)</td><td>–</td><td>418 (16.5)</td><td>161 (6.3)</td><td>260 (10.2)</td><td>132B0216</td><td>132B0226</td></tr>
<tr><td>H6</td><td>IP20/Open type</td><td>15–18.5 (20–25)</td><td>30–45 (40– 60)</td><td>18.5–30 (25–40)</td><td>663 (26.1)</td><td>260 (10.2)</td><td>242 (9.5)</td><td>132B0217</td><td>132B0217</td></tr>
<tr><td>H7</td><td>IP20/Open type</td><td>22–30 (30– 40)</td><td>55–75 (74– 100)</td><td>37–55 (50– 74)</td><td>807 (31.8)</td><td>329 (13.0)</td><td>335 (13.2)</td><td>132B0218</td><td>132B0218</td></tr>
<tr><td>H8</td><td>IP20/Open type</td><td>37–45 (50– 60)</td><td>90 (120)</td><td>75–90 (100–120)</td><td>943 (37.1)</td><td>390 (15.3)</td><td>335 (13.2)</td><td>132B0219</td><td>132B0219</td></tr>
<tr><td>H9</td><td>IP20/Open type</td><td>–</td><td>–</td><td>2.2–7.5 (3.0–10)</td><td>372 (14.6)</td><td>130 (5.1)</td><td>205 (8.1)</td><td>132B0220</td><td>132B0220</td></tr>
<tr><td>H10</td><td>IP20/Open type</td><td>–</td><td>–</td><td>11–15 (15– 20)</td><td>475 (18.7)</td><td>165 (6.5)</td><td>249 (9.8)</td><td>132B0221</td><td>132B0221</td></tr>
</table>
</div>

### 11.2.4 Ordering Decoupling Plate

Use the decoupling plate for EMC-correct installation.

<span id="page-140"></span>

![](_img/p0140-01.png){width=684px}

**Figure 126: Decoupling Plate on H3 Enclosure Size**

**Table 84: Code Numbers of Decoupling Plate**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Enclosure size</strong></th><th rowspan="2"><strong>Protection rating</strong></th><th colspan="3"><strong>Power [kW(hp)]</strong></th><th rowspan="2"><strong>Decoupling plate code numbers</strong></th></tr>
<tr><td><strong>3x200–240 V</strong></td><td><strong>3x380–480 V</strong></td><td><strong>3x525–600 V</strong></td></tr>
<tr><td>H1</td><td>IP20/Open type</td><td>0.25–1.5 (0.33–2.0)</td><td>0.37–1.5 (0.5–2.0)</td><td>–</td><td>132B0202</td></tr>
<tr><td>H2</td><td>IP20/Open type</td><td>2.2 (3.0)</td><td>2.2–4.0 (3.0–5.5)</td><td>–</td><td>132B0202</td></tr>
<tr><td>H3</td><td>IP20/Open type</td><td>3.7 (5.0)</td><td>5.5–7.5 (7.5–10)</td><td>–</td><td>132B0204</td></tr>
<tr><td>H4</td><td>IP20/Open type</td><td>5.5–7.5 (7.5–10)</td><td>11–15 (15–20)</td><td>–</td><td>132B0205</td></tr>
<tr><td>H5</td><td>IP20/Open type</td><td>11 (15)</td><td>18.5–22 (25–30)</td><td>–</td><td>132B0205</td></tr>
<tr><td>H6</td><td>IP20/Open type</td><td>15–18.5 (20–25)</td><td>30 (40)</td><td>18.5–30 (25–40)</td><td>132B0207</td></tr>
<tr><td>H6</td><td>IP20/Open type</td><td>–</td><td>37–45 (50–60)</td><td>–</td><td>132B0242</td></tr>
<tr><td>H7</td><td>IP20/Open type</td><td>22–30 (30–40)</td><td>55 (75)</td><td>37–55 (50–75)</td><td>132B0208</td></tr>
<tr><td>H7</td><td>IP20/Open type</td><td>–</td><td>75 (100)</td><td>–</td><td>132B0243</td></tr>
<tr><td>H8</td><td>IP20/Open type</td><td>37–45 (50–60)</td><td>90 (125)</td><td>75–90 (100–125)</td><td>132B0209</td></tr>
</table>
</div>

For enclosure sizes H9 and H10, the decoupling plates are included in the accessory bag.

<span id="page-141"></span>

### 11.2.5 Ordering Harmonic Filters

**Table 85: AHF Filters (10% Current Distortion), 3x380–480 V 50 Hz**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Power [kW (hp)]</strong></th><th><strong>Drive input current continuous [A]</strong></th><th><strong>Default switching frequency [kHz]</strong></th><th><strong>THDi level [%]</strong></th><th><strong>Code number filter IP00</strong></th><th><strong>Code number filter IP20/Open type</strong></th></tr>
<tr><td>22 (30)</td><td>41.5</td><td>4</td><td>6</td><td>130B1274</td><td>130B1111</td></tr>
<tr><td>30 (40)</td><td>57</td><td>4</td><td>6</td><td>130B1275</td><td>130B1176</td></tr>
<tr><td>37 (50)</td><td>70</td><td>4</td><td>9</td><td>130B1291</td><td>130B1201</td></tr>
<tr><td>45 (60)</td><td>84</td><td>3</td><td>9</td><td>130B1291</td><td>130B1201</td></tr>
<tr><td>55 (74)</td><td>103</td><td>3</td><td>9</td><td>130B1292</td><td>130B1204</td></tr>
<tr><td>75 (100)</td><td>140</td><td>3</td><td>8</td><td>130B1294</td><td>130B1213</td></tr>
<tr><td>90 (120)</td><td>176</td><td>3</td><td>8</td><td>130B1294</td><td>130B1213</td></tr>
</table>
</div>

**Table 86: AHF Filters (10% Current Distortion), 3x440–480 V 60 Hz**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Power [kW (hp)]</strong></th><th><strong>Drive input current continuous [A]</strong></th><th><strong>Default switching frequency [kHz]</strong></th><th><strong>THDi level [%]</strong></th><th><strong>Code number filter IP00</strong></th><th><strong>Code number filter IP20/Open type</strong></th></tr>
<tr><td>22 (30)</td><td>34.6</td><td>4</td><td>6</td><td>130B1775</td><td>130B1487</td></tr>
<tr><td>30 (40)</td><td>49</td><td>4</td><td>8</td><td>130B1776</td><td>130B1488</td></tr>
<tr><td>37 (50)</td><td>61</td><td>4</td><td>7</td><td>130B1777</td><td>130B1491</td></tr>
<tr><td>45 (60)</td><td>73</td><td>3</td><td>9</td><td>130B1778</td><td>130B1492</td></tr>
<tr><td>55 (74)</td><td>89</td><td>3</td><td>8</td><td>130B1779</td><td>130B1493</td></tr>
<tr><td>75 (100)</td><td>121</td><td>3</td><td>9</td><td>130B1780</td><td>130B1494</td></tr>
<tr><td>90 (120)</td><td>143</td><td>3</td><td>10</td><td>130B1781</td><td>130B1495</td></tr>
</table>
</div>

### 11.2.6 Ordering External RFI Filter

With external filters listed in <u>Table 87, the maximum shielded cable length of 50 m (164 ft) according to EN/IEC 61800-3 C2 (EN 55011 A1),</u> or 20 m (65.6 ft) according to EN/IEC 61800-3 C1(EN 55011 B) can be achieved.

**Table 87: Code Numbers of RFI Filters**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Power [kW (hp)] 380–480 V</strong></td><td>0.37–2.2 (0.5–3.0)</td><td>3.0–7.5 (4.0–10)</td><td>11–15 (15–20)</td><td>18.5–22 (25–30)</td></tr>
<tr><td><strong>Type</strong></td><td>FN3258-7-45</td><td>FN3258-16-45</td><td>FN3258-30-47</td><td>FN3258-42-47</td></tr>
<tr><td><strong>A [mm (in)]</strong></td><td>190 (7.5)</td><td>250 (9.8)</td><td>270 (10.6)</td><td>310 (12.2)</td></tr>
<tr><td><strong>B [mm (in)]</strong></td><td>40 (1.57)</td><td>45 (1.77)</td><td>50 (1.97)</td><td>50 (1.97)</td></tr>
<tr><td><strong>C [mm (in)]</strong></td><td>70 (2.76)</td><td>70 (2.76)</td><td>85 (3.35)</td><td>85 (3.35)</td></tr>
<tr><td><strong>D [mm (in)]</strong></td><td>160 (6.3)</td><td>220 (8.7)</td><td>240 (9.5)</td><td>280 (11)</td></tr>
<tr><td><strong>E [mm (in)]</strong></td><td>180 (7.1)</td><td>235 (9.3)</td><td>255 (10)</td><td>295 (11.6)</td></tr>
<tr><td><strong>F [mm (in)]</strong></td><td>20 (0.79)</td><td>25 (0.98)</td><td>30 (1.18)</td><td>30 (1.18)</td></tr>
<tr><td><strong>G [mm (in)]</strong></td><td>4.5 (0.18)</td><td>4.5 (0.18)</td><td>5.4 (0.21)</td><td>5.4 (0.21)</td></tr>
<tr><td><strong>H [mm (in)]</strong></td><td>1 (0.04)</td><td>1 (0.04)</td><td>1 (0.04)</td><td>1 (0.04)</td></tr>
<tr><td><strong>I [mm (in)]</strong></td><td>10.6 (0.42)</td><td>10.6 (0.42)</td><td>10.6 (0.42)</td><td>10.6 (0.42)</td></tr>
<tr><td><strong>J</strong></td><td>M5</td><td>M5</td><td>M5</td><td>M5</td></tr>
</table>
</div>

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
