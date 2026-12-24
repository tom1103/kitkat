# 10.9 Technical Data

**Table 112: Mains Connection, NFE/AFE/GC Modules**

|**Technical item or function**|**Technical data**|
|---|---|
|Input voltage Uin|Voltage class 05: 3 x 380–500 V AC (-15%…+10%)|
||Voltage class 07: 3 x 525–690 V AC (-15%...+10%)<sup>(1)</sup>|
|Protective class|Class I|
|Mains frequency|45–66 Hz|

![](../_img/p0210-06.png){width=701px}

<span id="page-211"></span>

**Table 112: Mains Connection, NFE/AFE/GC Modules -** (continued)

|**Technical item or function**|**Technical data**|
|---|---|
|Switching frequency|Voltage class 05 (AFE, GC): default 4 kHz<br>Voltage class 07 (AFE, GC): default 3 kHz|
|Mains network|TN-S, TN-C, IT and TT.<br>Supply voltage limited to 500 V AC for corner-grounded networks.|
|Displacement power factor (DPF)|NFE: >0.96<br>AFE: cos φ = 1: (fundamental)<br>GC: cos φ = 0 ind. to 0 cap: (fundamental)|
|Total harmonics distortion THDi (Nominal situation and undis-<br>torted network. The total load balance of the system affects this<br>value.)|NFE: <40%<br>AFE: <5%|
|Short-circuit current rating, with the specified fuses or circuit<br>breakers|The maximum short-circuit current Icc≤ 100 kA|
|Overvoltage category according to IEC 61800-5-1|Category III|
|Voltage imbalance|± 3%|

_1) Voltage class 07 is not applicable for the grid converter._

### Table 113: Motor Connection, Inverter Modules

|**Technical item or function**|**Technical data**|
|---|---|
|Output voltage|Voltage class 05: 0–400/460/500 V<br>Voltage class 07: 0–525/575/690 V|
|Output frequency|0–590 Hz|
|Switching frequency|**Voltage class 05:**<br>Inverter: 1.5–10 kHz DPWM, default 3 kHz DPWM<br>**Voltage class 07:**<br>Inverter: 2–6 kHz DPWM, default 2 kHz DPWM|
|Field weakening point|1–590 Hz|
|Motor control principles|U/f control<br>VVC+ (Vector Voltage Control)<br>FVC+ (Flux Vector Control)|
|Motor and generator types supported|Induction/asynchronous motor<br>Non-salient permanent magnet motor|
|Torque control, torque step rise time|Open loop: <5 ms with nominal torque and <1 ms with nominal<br>torque with AFE supply<br>Closed loop: <5 ms with nominal torque and <1 ms with nominal<br>torque with AFE supply|
|Torque control, static accuracy|Open loop: <2% of motor nominal torque up to nominal speed<br>and <4% of motor nominal torque in the field weakening area<br>Closed loop: <2% of motor nominal torque up to nominal speed<br>and <4% of motor nominal torque in the field weakening area|

<span id="page-212"></span>

**Table 113: Motor Connection, Inverter Modules -** (continued)

|**Technical item or function**|**Technical data**|
|---|---|
|Speed control, static accuracy|Open loop: 5% of motor nominal slip up to motor nominal motor<br>frequency and 10% of motor nominal slip in the field weakening<br>area<br>Closed loop: 0.01% static error of nominal speed with encoder PPR<br>of 1024 or better|
|Speed control, dynamic accuracy (response)|Open loop: 0.2–0.4% s with nominal torque step<br>Closed loop: 0.1–0.2% s with nominal torque step|
|Motor control resolution|Reference setpoint resolution 31 bit + sign|
|Cable length|Up to 150 m (492 ft) symmetrical and shielded motor cable.<br>See the cable restrictions for filters in 7.1<br>dU/dt Filter<br> and7.2<br>Common-mode Filter<br>.|

### Table 114: Control Electronic Connection

|**Technical item or function**|**Technical data**|
|---|---|
|Input voltage Uin|24 V DC +15/-10%, DVC As (not for use in wet locations), power<br>consumption is 15–60 W depending on configuration.<br>Ground = negative polarity floating (potentially balanced (1 MΩ)<br>against chassis)|

**Table 115: DC-bus Connection**

|**Technical item or function**|**Technical data**|
|---|---|
|Nominal DC-bus voltage|NFE: 1.35 x Uin<br>Voltage class 05: 594 V DC (400 V AC), 740 V DC (500 V AC)<br>Voltage class 07: 1025 V DC|
|DC-bus voltage range|05: 465–740 V DC<br>07: 640–1100 V DC|
|Power unit capacitance|**Voltage class 05:**<br>IM10, IR10, AM10, AR10: 13.2 mF<br>IM11, IR11, AM11, AR11: 20.8 mF<br>**Voltage class 07:**<br>IM10, IR10, AM10, AR10: 5.87 mF<br>IM11, IR11, AM11, AR11: 8.67 mF|
|DC short-circuit current rating|Icc100 kA<br>The time constant L/R of the fault loop impedance needs to be <3<br>ms with specified fuses.|
|Overvoltage category|Category II|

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

|**Technical item or function**|**Technical data**|
|---|---|
|Protection rating|IP00/NEMA/UL Open Type|
|Ambient operating temperature|-15 °C...0 °C (5 °F...32 °F) (no frost). The highest current rating of<br>AM11 and IM11 must be derated 20% in freezing conditions.<br>0 °C...+40 °C (32 °F...104 °F) (at IN) with derating up to +55 °C<br>(131 °F).|
|Installation temperature|-10 °C...+70 °C (14 °F...158 °F)|
|Storage/transportation temperature|-40 °C…+70 °C (-40 °F...158 °F)|
|Relative humidity|5–95% RH, no condensation, no dripping water|
|Environmental conditions storage|(IEC 60721-3-1)<br>Climatic conditions: Class 1K21<br>Chemically active substances: Class 1C2<br>Biological conditions: Class 1B1<br>Mechanical conditions: Class 1M11<br>Mechanically active substances: Class 1S12|
|Environmental conditions transportation|(IEC 60721-3-2)<br>Climatic conditions: Class 2K11<br>Chemically active substances: Class 2C2<br>Biological conditions: Class 2B1<br>Mechanical conditions: Class 2M5<br>Mechanically active substances: Class 2S5|
|Environmental conditions operation|(IEC 60721-3-3)<br>Climatic conditions: Class 3K22<br>Chemically active substances: Class C4 (ISO 9223:2012)<sup>(1)(1)</sup><br>Biological conditions: Class 3B1<br>Mechanically active substances: Class 3S6<br>Special climatic conditions (heat radiation): Class 3Z1|
|Pollution degree|PD2|

<span id="page-214"></span>

**Table 117: Ambient Conditions -** (continued)

|**Technical item or function**|**Technical data**|
|---|---|
|Altitude|Voltage class 05: 0–4000 m (0–13100 ft) above sea level: in case<br>the network is not corner-grounded.<br>Voltage class 07: 0–2000 m (0–6600 ft) above sea level.<br>Above 1000 m (3300 ft): derating of the output current by 1% per<br>each 100 m (330 ft) is required.|
|Vibration (IEC60068-2-6)|Testing was performed according to IEC/EN 61800-5-1 + A1 and<br>IEC/EN 62477-1 + A1, with these specifications:<sup>(2)</sup><br>l<br>Frequency range 5–150 Hz<br>l<br>Displacement amplitude ±0.5 mm, 5–22.29 Hz<br>l<br>Constant peak acceleration 10 m/s<sup>2</sup>(1 gn), 22.29–150 Hz|
|Shock (IEC60068-2-27)|Maximum 5 G, 30 ms|
|Sound pressure level|l<br>1 system module in cabinet: max. 80 dB(A) at worst case<br>operation point|
|**CAUTION**|l<br>2 modules in parallel: +3 dB(A)|
|l When acoustic noise level is >70 dB(A), use hearing<br>protection.|l<br>3 modules in parallel: +4.8 dB(A)<br>l<br>4 modules in parallel: +6 dB(A)<br>l<br>5 modules in parallel: +7 dB(A)<br>l<br>6 modules in parallel: +7.8 dB(A)|

_1) On board level on coated boards._

_2) For NFE modules, specifications from IEC/EN 61800-5-1 were used._

**Table 118: EMC**

|**Technical item or function**|**Technical data**|
|---|---|
|Immunity|Fulfills IEC/EN 61800-3, 2nd environment|
||Fulfills IEC/EN 61000-6-2|
|Emissions|Motor drives (AFE, INU): IEC/EN 61800-3, category C3, if the drive|
||is installed according to manufacturer instructions. The EMC cate-|
||gory can be changed to C4 for IT type mains.|
||Power Converters (GC): CISPR11 / EN 55011 (Class A, Group 1)|

<span id="page-215"></span>

### Table 119: Protections

|**Technical item or function**|**Technical data**|
|---|---|
|Overvoltage trip limit|Voltage class 05: 911 V DC<br>Voltage class 07: 1250 V DC|
|Undervoltage trip limit|Set by parameterUnit Voltage Class.<br>Voltage class 05:<br>l<br>Class 1, mains voltage 380–440 V AC: 334 V DC<br>l<br>Class 2, mains voltage 440–480 V AC: 334 V DC<br>l<br>Class 3, mains voltage 480–500 V AC: 447 V DC<br>Voltage class 07:<br>l<br>Class 1, mains voltage 525–550 V AC: 334 V DC<br>l<br>Class 2, mains voltage 550–600 V AC: 447 V DC<br>l<br>Class 3, mains voltage 600–690 V AC: 696 V DC<br>For detailed voltage class descriptions, refer to the relevant appli-<br>cation guide.|
|Ground fault protection|In TN and TT networks. Fulfills the requirements of IEC 60364-4-41<br>+ AMD1, 411.|
|Missing phase supervision|Yes|
|Overcurrent protection|Yes|
|Unit overtemperature protection|Yes|
|Motor overload protection|Yes|
|Motor stall protection|Yes|
|Motor underload protection|Yes|

### Table 120: Product Compliance

|**Technical item or function**|**Technical data**|
|---|---|
|Conformity|CE, cULus, RCM, KC|
||See the product label for more approvals.|
|Safety Standards|IEC/EN 61800-5-1|
||IEC/EN 62477-1|
||UL 61800-5-1|
||CSA C22.2 No.274|
|Functional safety|STO/SS1-t with option +BEF2|
||SeeiC7 Series Functional Safety Operating Guide, Air-cooled and|
||Liquid-cooled System Modules<br>.|
|Marine type approvals|–|

### Table 121: Efficiency

|**Technical item or function**|**Technical data**|
|---|---|
|Efficiency|Inverter >98.5%, AFE+LCL >97.5% at 380–690 V AC|

<span id="page-216"></span>

<span id="page-217"></span>

<span id="page-218"></span>

![](../_img/p0218-00.png){width=131px}

**Danfoss Drives Oy** Runsorintie 7 FIN-65380 Vaasa drives.danfoss.com

Any information, including, but not limited to information on selection of product, its application or use, product design, weight, dimensions, capacity or any other technical data in product manuals, catalog descriptions, advertisements, etc. and whether made available in writing, orally, electronically, online or via download, shall be considered informative, and is only binding if and to the extent, explicit reference is made in a quotation or order confirmation. Danfoss cannot accept any responsibility for possible errors in catalogs, brochures, videos and other material. Danfoss reserves the right to alter its products without notice. This also applies to products ordered but not delivered provided that such alterations can be made without changes to form, fit or function of the product. All trademarks in this material are property of Danfoss A/S or Danfoss group companies. Danfoss and the Danfoss logo are trademarks of Danfoss A/S. All rights reserved.
