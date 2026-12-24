# 9.10 Technical Data

## 9.10.1 Mains Connections

**Table 68: Mains Connections**

|**Item**|**Technical data**|
|---|---|
|Nominal AC voltage|Voltage class 5: 3 x 380...500 V AC ±10%, -15% at reduced power<br>Voltage class 7: 3 x 525...690 V AC ±10%, -15% at reduced power|
|Protective class|Class I|
|Mains network|TN-S, TN-C, IT, TT, and delta-coupled and corner-grounded. (Supply voltage limited to<br>500 V AC for corner-grounded networks.)<br>In North America: solidly grounded wye, ungrounded delta/wye, resistance-grounded or<br>reactance-grounded system, corner-grounded delta|
|Mains frequency|45...66 Hz|
|Voltage imbalance|3% of rated voltage|
|Short-circuit current rating, with the speci-<br>fied fuses|The maximum short-circuit current Iccis ≤ 65 kA.<br>Options +GSEP, +GCES:<br>l<br>The maximum short-circuit current Iccis ≤ 50 kA.<br>l<br>The maximum peak short-circuit current Ipis 110 kA.|
|True power factor (λ)|≥ 0.9 nominal at rated load|
|Displacement power factor (DPF)|AFE: 1<br>6-pulse: 0.97|
|Switching on input supply from a dis-<br>charged drive|FE09–FE10: Maximum 1 time/2 minutes|
|Overvoltage category|Category III|

## 9.10.2 Motor Connections

**Table 69: Motor Connections**

|**Item**|**Technical data**|
|---|---|
|Output voltage|0–100% of supply voltage|
|Output frequency|0...599 Hz<sup>(1)(1)</sup>|
|Switching frequency|1.5…8 kHz, default 3 kHz|
|Field weakening point|1...600 Hz|
|Motor control principles|U/f control<br>VVC+ (Vector Voltage Control)<br>FVC+ (Flux Vector Control)|
|Motor and generator types supported|Induction/asynchronous motor<br>Non-Salient Permanent Magnet Motor|
|Torque control, torque step rise time|Open loop: <5 ms with nominal torque and <1 ms with nominal torque with AFE supply<br>Closed loop: <5 ms with nominal torque and <1 ms with nominal torque with AFE supply|

<span id="page-181"></span>

**Table 69: Motor Connections -** (continued)

|**Item**|**Technical data**|
|---|---|
|Torque control, static accuracy|Open loop: <2% of motor nominal torque up to nominal speed and <4% of motor nomi-<br>nal torque in the field weakening area<br>Closed loop: <2% of motor nominal torque up to nominal speed and <4% of motor nomi-<br>nal torque in the field weakening area|
|Speed control, static accuracy|Open loop: 5% of motor nominal slip up to motor nominal motor frequency and 10% of<br>motor nominal slip in the field weakening area<br>Closed loop: 0.01% static error of nominal speed with encoder PPR of 1024 or better|
|Speed control, dynamic accuracy (re-<br>sponse)|Open loop: 0.2...0.4% s with nominal torque step<br>Closed loop: 0.1...0.2% s with nominal torque step|
|Motor control resolution|Reference setpoint resolution 31 bit + sign|
|Cable length|up to 150 m (492 ft) shielded motor cable<br>up to 300 m (984 ft) unshielded motor cable|

_1) Dependent on voltage, current, and control mode_

## 9.10.3 Ambient Conditions

**Table 70: Ambient Conditions**

|**Item**|**Technical data**|
|---|---|
|Protection rating|IP21<br>IP54|
|Ambient operating temperature|-15 °C...0 °C (5 °F...32 °F) (no frost). The highest current rating of AE11 and IE11 must be<br>derated 20% in freezing conditions.<br>0 °C...+40 °C (32 °F...104 °F) (at IN) with derating up to +50 °C (122 °F).|
|Installation temperature|–10 °C...+70 °C (14 °F...158 °F)|
|Storage/transportation temperature|–40 °C...+70 °C (-40 °F...158 °F)|
|Relative humidity|5...95% RH, no condensation, no dripping water|
|Environmental conditions storage|(IEC 60721-3-1)<br>Climatic conditions: Class 1K21<br>Chemically active substances: Class 1C2<br>Biological conditions: Class 1B1<br>Mechanical conditions: Class 1M11<br>Mechanically active substances: Class 1S12|
|Environmental conditions transportation|(IEC 60721-3-2)<br>Climatic conditions: Class 2K11<br>Chemically active substances: Class 2C2<br>Biological conditions: Class 2B1<br>Mechanical conditions: Class 2M5<br>Mechanically active substances: Class 2S5|

<span id="page-182"></span>

**Table 70: Ambient Conditions -** (continued)

|**Item**|**Technical data**|
|---|---|
|Environmental conditions operation|(IEC 60721-3-3)<br>Climatic conditions: Class 3K22<br>Chemically active substances: Class C4 (ISO 9223:2012)<br>(1)(1)<br>Biological conditions: Class 3B1<br>Mechanical conditions: Class 3M11<br>Mechanically active substances: Class 3S6<br>Special climatic conditions (heat radiation): Class 3Z1|
|Pollution degree|PD2|
|Altitude|0...2000 m (0...6600 ft) above sea level: TT, IT, Delta-coupled and corner-grounded net-<br>work (max 500 V).<br>0...3000 m (0...9800 ft) above sea level: in case network is not corner-grounded (voltage<br>class 5)<br>0...2000 m (0...6600 ft) above sea level (voltage class 07)<br>2000 m (6600 ft): Star-coupled network<br>Above 1000 m (3300 ft): derating of the output current by 1% per each 100 m (330 ft) is<br>required.|
|Vibration (IEC60068-2-6)|Displacement amplitude ±0.5 mm (peak), 5–22 Hz)<sup>(2)</sup><br>Constant peak acceleration 10 m/s<sup>2</sup>(1 gn), 22–150 Hz|
|Shock (IEC60068-2-27)|max 4 G, 11 ms (in package)|
|Sound pressure level|Acoustic noise level is >70 dB(A).|

_1) On board level on coated boards._

_2) FE9 and FE10: 0.25 mm_

## 9.10.4 EMC (IEC 61800-3)

### Table 71: EMC Data

|**Item**|**Technical data**|
|---|---|
|Immunity|Fulfills EN 61800-3, 1st and 2nd environment|
|Emissions|EN 61800-3, category C3, if the drive is installed according to instructions.|
||All: The drive can be changed to C4 for IT type mains.|

<span id="page-183"></span>

## 9.10.5 Protections

**Table 72: Protections**

|**Item**|**Technical data**|
|---|---|
|Overvoltage trip limit|Voltage class 05: 911 V DC<br>Voltage class 07: 1250 V DC|
|Undervoltage trip limit|Depends on mains voltage (0.8775 x mains voltage)<br>Voltage class 05:<br>l<br>Mains voltage 380–440 V AC: 334 V DC<br>l<br>Mains voltage 440–480 V AC: 334 V DC<br>l<br>Mains voltage 480–500 V AC: 447 V DC<br>Voltage class 07:<br>l<br>Mains voltage 525–550 V AC: 334 V DC<br>l<br>Mains voltage 550–600 V AC: 447 V DC<br>l<br>Mains voltage 600–690 V AC: 696 V DC|
|Ground fault protection|Yes|
|Mains supervision|Yes|
|Motor phase supervision|Yes|
|Overcurrent protection|Yes|
|Unit overtemperature protection|Yes|
|Motor overload protection|Yes<sup>(1)(1)</sup>|
|Motor stall protection|Yes|
|Motor underload protection|Yes|

_1) The motor overload protection activates at 110% of the full load current._

## 9.10.6 Product Compliance

**Table 73: Product Compliance**

|**Item**|**Technical data**|
|---|---|
|Conformity|CE, RCM, KC, EAC, UA, UKCA. See the product label of the drive for more approvals.|
|Safety standards|IEC/EN 61800-5-1<br>IEC/EN 62477-1|
|Functional safety|There are separate functional safety operating guides for enclosed drive solutions based<br>on frequency converters and system modules:<br>l<br>For FE9 and FE10 frequency converter based solutions, see the_iC7-Automation_<br>_Functional Safety Operating Guide, Frequency Converters_.<br>l<br>For system-module-based solutions, see the_iC7 Series Functional Safety Operating_<br>_Guide, Air-cooled and Liquid-cooled System Modules_.|
|Marine type approvals|–|

<span id="page-184"></span>

## 9.10.7 Efficiency

**Table 74: Efficiency**

|**Item**|**Technical data**|
|---|---|
|Efficiency|Inverter module >99%, AFE module + LCL filter 97.5%, FE module 97.1% at 500 V AC,|
||1.5 kHz|

<span id="page-185"></span>

<span id="page-186"></span>

![](../_img/p0186-00.png){width=131px}

**Danfoss Drives Oy** Runsorintie 7 FIN-65380 Vaasa drives.danfoss.com

Any information, including, but not limited to information on selection of product, its application or use, product design, weight, dimensions, capacity or any other technical data in product manuals, catalog descriptions, advertisements, etc. and whether made available in writing, orally, electronically, online or via download, shall be considered informative, and is only binding if and to the extent, explicit reference is made in a quotation or order confirmation. Danfoss cannot accept any responsibility for possible errors in catalogs, brochures, videos and other material. Danfoss reserves the right to alter its products without notice. This also applies to products ordered but not delivered provided that such alterations can be made without changes to form, fit or function of the product. All trademarks in this material are property of Danfoss A/S or Danfoss group companies. Danfoss and the Danfoss logo are trademarks of Danfoss A/S. All rights reserved.
