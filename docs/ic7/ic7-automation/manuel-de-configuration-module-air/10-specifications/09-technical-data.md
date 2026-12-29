# 10.9 Technical Data

**Table 112: Mains Connection, NFE/AFE/GC Modules**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Technical item or function</strong></th><th><strong>Technical data</strong></th></tr>
<tr><td>Input voltage Uin</td><td>Voltage class 05: 3 x 380–500 V AC (-15%…+10%)<br>Voltage class 07: 3 x 525–690 V AC (-15%...+10%)<sup>(1)</sup></td></tr>
<tr><td>Protective class</td><td>Class I</td></tr>
<tr><td>Mains frequency</td><td>45–66 Hz</td></tr>
</table>
</div>

![](../_img/p0210-06.png){width=701px}

<span id="page-211"></span>

**Table 112: Mains Connection, NFE/AFE/GC Modules -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Technical item or function</strong></th><th><strong>Technical data</strong></th></tr>
<tr><td>Switching frequency</td><td>Voltage class 05 (AFE, GC): default 4 kHz<br>Voltage class 07 (AFE, GC): default 3 kHz</td></tr>
<tr><td>Mains network</td><td>TN-S, TN-C, IT and TT.<br>Supply voltage limited to 500 V AC for corner-grounded networks.</td></tr>
<tr><td>Displacement power factor (DPF)</td><td>NFE: &gt;0.96<br>AFE: cos φ = 1: (fundamental)<br>GC: cos φ = 0 ind. to 0 cap: (fundamental)</td></tr>
<tr><td>Total harmonics distortion THDi (Nominal situation and undis-torted network. The total load balance of the system affects this value.)</td><td>NFE: &lt;40%<br>AFE: &lt;5%</td></tr>
<tr><td>Short-circuit current rating, with the specified fuses or circuit breakers</td><td>The maximum short-circuit current Icc ≤ 100 kA</td></tr>
<tr><td>Overvoltage category according to IEC 61800-5-1</td><td>Category III</td></tr>
<tr><td>Voltage imbalance</td><td>± 3%</td></tr>
</table>
</div>

_1) Voltage class 07 is not applicable for the grid converter._

### Table 113: Motor Connection, Inverter Modules

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Technical item or function</strong></th><th><strong>Technical data</strong></th></tr>
<tr><td>Output voltage</td><td>Voltage class 05: 0–400/460/500 V<br>Voltage class 07: 0–525/575/690 V</td></tr>
<tr><td>Output frequency</td><td>0–590 Hz</td></tr>
<tr><td>Switching frequency</td><td><strong>Voltage class 05:</strong><br>Inverter: 1.5–10 kHz DPWM, default 3 kHz DPWM<br><strong>Voltage class 07:</strong><br>Inverter: 2–6 kHz DPWM, default 2 kHz DPWM</td></tr>
<tr><td>Field weakening point</td><td>1–590 Hz</td></tr>
<tr><td>Motor control principles</td><td>U/f control<br>VVC+ (Vector Voltage Control)<br>FVC+ (Flux Vector Control)</td></tr>
<tr><td>Motor and generator types supported</td><td>Induction/asynchronous motor<br>Non-salient permanent magnet motor</td></tr>
<tr><td>Torque control, torque step rise time</td><td>Open loop: &lt;5 ms with nominal torque and &lt;1 ms with nominal torque with AFE supply<br>Closed loop: &lt;5 ms with nominal torque and &lt;1 ms with nominal torque with AFE supply</td></tr>
<tr><td>Torque control, static accuracy</td><td>Open loop: &lt;2% of motor nominal torque up to nominal speed and &lt;4% of motor nominal torque in the field weakening area Closed loop: &lt;2% of motor nominal torque up to nominal speed and &lt;4% of motor nominal torque in the field weakening area</td></tr>
</table>
</div>

<span id="page-212"></span>

**Table 113: Motor Connection, Inverter Modules -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Technical item or function</strong></th><th><strong>Technical data</strong></th></tr>
<tr><td>Speed control, static accuracy</td><td>Open loop: 5% of motor nominal slip up to motor nominal motor frequency and 10% of motor nominal slip in the field weakening area<br>Closed loop: 0.01% static error of nominal speed with encoder PPR of 1024 or better</td></tr>
<tr><td>Speed control, dynamic accuracy (response)</td><td>Open loop: 0.2–0.4% s with nominal torque step<br>Closed loop: 0.1–0.2% s with nominal torque step</td></tr>
<tr><td>Motor control resolution</td><td>Reference setpoint resolution 31 bit + sign</td></tr>
<tr><td>Cable length</td><td>Up to 150 m (492 ft) symmetrical and shielded motor cable.<br>See the cable restrictions for filters in 7.1 dU/dt Filter and 7.2 Common-mode Filter.</td></tr>
</table>
</div>

### Table 114: Control Electronic Connection

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Technical item or function</strong></th><th><strong>Technical data</strong></th></tr>
<tr><td>Input voltage Uin</td><td>24 V DC +15/-10%, DVC As (not for use in wet locations), power consumption is 15–60 W depending on configuration.<br>Ground = negative polarity floating (potentially balanced (1 MΩ) against chassis)</td></tr>
</table>
</div>

**Table 115: DC-bus Connection**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Technical item or function</strong></th><th><strong>Technical data</strong></th></tr>
<tr><td>Nominal DC-bus voltage</td><td>NFE: 1.35 x Uin<br>Voltage class 05: 594 V DC (400 V AC), 740 V DC (500 V AC) Voltage class 07: 1025 V DC</td></tr>
<tr><td>DC-bus voltage range</td><td>05: 465–740 V DC<br>07: 640–1100 V DC</td></tr>
<tr><td>Power unit capacitance</td><td><strong>Voltage class 05:</strong><br>IM10, IR10, AM10, AR10: 13.2 mF<br>IM11, IR11, AM11, AR11: 20.8 mF<br><strong>Voltage class 07:</strong><br>IM10, IR10, AM10, AR10: 5.87 mF<br>IM11, IR11, AM11, AR11: 8.67 mF</td></tr>
<tr><td>DC short-circuit current rating</td><td>Icc 100 kA<br>The time constant L/R of the fault loop impedance needs to be &lt;3 ms with specified fuses.</td></tr>
<tr><td>Overvoltage category</td><td>Category II</td></tr>
</table>
</div>

<span id="page-213"></span>

**Table 116: Inductances, NFE Modules**

|**Technical item or function**|**Technical data**|
|---|---|
|Inductance|Voltage class 05:|
||l<br>730 A: 45 μH|
||l<br>869 A: 27 μH|
||l<br>1094 A: 22 μH|
||Voltage class 07:|
||l<br>504 A: 65 μH|
||l<br>605 A: 65 μH|
||l<br>806 A: 45 μH|
||l<br>1007 A: 22 μH|

### Table 117: Ambient Conditions

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Technical item or function</strong></th><th><strong>Technical data</strong></th></tr>
<tr><td>Protection rating</td><td>IP00/NEMA/UL Open Type</td></tr>
<tr><td>Ambient operating temperature</td><td>-15 °C...0 °C (5 °F...32 °F) (no frost). The highest current rating of AM11 and IM11 must be derated 20% in freezing conditions.<br>0 °C...+40 °C (32 °F...104 °F) (at IN) with derating up to +55 °C<br>(131 °F).</td></tr>
<tr><td>Installation temperature</td><td>-10 °C...+70 °C (14 °F...158 °F)</td></tr>
<tr><td>Storage/transportation temperature</td><td>-40 °C…+70 °C (-40 °F...158 °F)</td></tr>
<tr><td>Relative humidity</td><td>5–95% RH, no condensation, no dripping water</td></tr>
<tr><td>Environmental conditions storage</td><td>(IEC 60721-3-1)<br>Climatic conditions: Class 1K21<br>Chemically active substances: Class 1C2<br>Biological conditions: Class 1B1<br>Mechanical conditions: Class 1M11<br>Mechanically active substances: Class 1S12</td></tr>
<tr><td>Environmental conditions transportation</td><td>(IEC 60721-3-2)<br>Climatic conditions: Class 2K11<br>Chemically active substances: Class 2C2<br>Biological conditions: Class 2B1<br>Mechanical conditions: Class 2M5<br>Mechanically active substances: Class 2S5</td></tr>
<tr><td>Environmental conditions operation</td><td>(IEC 60721-3-3)<br>Climatic conditions: Class 3K22<br>Chemically active substances: Class C4 (ISO 9223:2012)<sup>(1)(1)</sup> Biological conditions: Class 3B1<br>Mechanically active substances: Class 3S6<br>Special climatic conditions (heat radiation): Class 3Z1</td></tr>
<tr><td>Pollution degree</td><td>PD2</td></tr>
</table>
</div>

<span id="page-214"></span>

**Table 117: Ambient Conditions -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Technical item or function</strong></th><th><strong>Technical data</strong></th></tr>
<tr><td>Altitude</td><td>Voltage class 05: 0–4000 m (0–13100 ft) above sea level: in case the network is not corner-grounded.<br>Voltage class 07: 0–2000 m (0–6600 ft) above sea level.<br>Above 1000 m (3300 ft): derating of the output current by 1% per each 100 m (330 ft) is required.</td></tr>
<tr><td>Vibration (IEC60068-2-6)</td><td>Testing was performed according to IEC/EN 61800-5-1 + A1 and IEC/EN 62477-1 + A1, with these specifications:<sup>(2)</sup><br>• Frequency range 5–150 Hz<br>• Displacement amplitude ±0.5 mm, 5–22.29 Hz<br>• Constant peak acceleration 10 m/s<sup>2</sup> (1 gn), 22.29–150 Hz</td></tr>
<tr><td>Shock (IEC60068-2-27)</td><td>Maximum 5 G, 30 ms</td></tr>
<tr><td>Sound pressure level<br><strong>CAUTION</strong><br>• When acoustic noise level is &gt;70 dB(A), use hearing protection.</td><td>• 1 system module in cabinet: max. 80 dB(A) at worst case operation point<br>• 2 modules in parallel: +3 dB(A)<br>• 3 modules in parallel: +4.8 dB(A)<br>• 4 modules in parallel: +6 dB(A)<br>• 5 modules in parallel: +7 dB(A)<br>• 6 modules in parallel: +7.8 dB(A)</td></tr>
</table>
</div>

_1) On board level on coated boards._

_2) For NFE modules, specifications from IEC/EN 61800-5-1 were used._

**Table 118: EMC**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Technical item or function</strong></th><th><strong>Technical data</strong></th></tr>
<tr><td>Immunity</td><td>Fulfills IEC/EN 61800-3, 2nd environment<br>Fulfills IEC/EN 61000-6-2</td></tr>
<tr><td>Emissions</td><td>Motor drives (AFE, INU): IEC/EN 61800-3, category C3, if the drive is installed according to manufacturer instructions. The EMC cate-gory can be changed to C4 for IT type mains.<br>Power Converters (GC): CISPR11 / EN 55011 (Class A, Group 1)</td></tr>
</table>
</div>

<span id="page-215"></span>

### Table 119: Protections

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Technical item or function</strong></th><th><strong>Technical data</strong></th></tr>
<tr><td>Overvoltage trip limit</td><td>Voltage class 05: 911 V DC<br>Voltage class 07: 1250 V DC</td></tr>
<tr><td>Undervoltage trip limit</td><td>Set by parameter Unit Voltage Class.<br>Voltage class 05:<br>• Class 1, mains voltage 380–440 V AC: 334 V DC<br>• Class 2, mains voltage 440–480 V AC: 334 V DC<br>• Class 3, mains voltage 480–500 V AC: 447 V DC<br>Voltage class 07:<br>• Class 1, mains voltage 525–550 V AC: 334 V DC<br>• Class 2, mains voltage 550–600 V AC: 447 V DC<br>• Class 3, mains voltage 600–690 V AC: 696 V DC<br>For detailed voltage class descriptions, refer to the relevant appli-cation guide.</td></tr>
<tr><td>Ground fault protection</td><td>In TN and TT networks. Fulfills the requirements of IEC 60364-4-41 + AMD1, 411.</td></tr>
<tr><td>Missing phase supervision</td><td>Yes</td></tr>
<tr><td>Overcurrent protection</td><td>Yes</td></tr>
<tr><td>Unit overtemperature protection</td><td>Yes</td></tr>
<tr><td>Motor overload protection</td><td>Yes</td></tr>
<tr><td>Motor stall protection</td><td>Yes</td></tr>
<tr><td>Motor underload protection</td><td>Yes</td></tr>
</table>
</div>

### Table 120: Product Compliance

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Technical item or function</strong></th><th><strong>Technical data</strong></th></tr>
<tr><td>Conformity</td><td>CE, cULus, RCM, KC<br>See the product label for more approvals.</td></tr>
<tr><td>Safety Standards</td><td>IEC/EN 61800-5-1<br>IEC/EN 62477-1<br>UL 61800-5-1<br>CSA C22.2 No.274</td></tr>
<tr><td>Functional safety</td><td>STO/SS1-t with option +BEF2<br>See iC7 Series Functional Safety Operating Guide, Air-cooled and Liquid-cooled System Modules.</td></tr>
<tr><td>Marine type approvals</td><td>–</td></tr>
</table>
</div>

### Table 121: Efficiency

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Technical item or function</strong></th><th><strong>Technical data</strong></th></tr>
<tr><td>Efficiency</td><td>Inverter &gt;98.5%, AFE+LCL &gt;97.5% at 380–690 V AC</td></tr>
</table>
</div>

<span id="page-216"></span>

<span id="page-217"></span>

<span id="page-218"></span>

![](../_img/p0218-00.png){width=131px}

**Danfoss Drives Oy** Runsorintie 7 FIN-65380 Vaasa drives.danfoss.com

Any information, including, but not limited to information on selection of product, its application or use, product design, weight, dimensions, capacity or any other technical data in product manuals, catalog descriptions, advertisements, etc. and whether made available in writing, orally, electronically, online or via download, shall be considered informative, and is only binding if and to the extent, explicit reference is made in a quotation or order confirmation. Danfoss cannot accept any responsibility for possible errors in catalogs, brochures, videos and other material. Danfoss reserves the right to alter its products without notice. This also applies to products ordered but not delivered provided that such alterations can be made without changes to form, fit or function of the product. All trademarks in this material are property of Danfoss A/S or Danfoss group companies. Danfoss and the Danfoss logo are trademarks of Danfoss A/S. All rights reserved.
