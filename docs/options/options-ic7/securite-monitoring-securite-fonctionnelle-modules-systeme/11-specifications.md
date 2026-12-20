# 11 Specifications

## 11.1 Functional Safety Standards and Performance

All safety functions in the iC7 system modules meet the requirements of the standards listed in this chapter.

**Table 26: Functional Safety Standards and Performance**

|**Directive or Standard**||**Version**|
|---|---|---|
|**European Union directives**|Machinery Directive (2006/42/EC)|EN ISO 13849-1:2023|
|||EN IEC 61800-5-2:2007|
||EMC Directive (2014/30/EU)|EN IEC 61800-3:2018 – second environment|
|||EN IEC 61326-3-1:2017|
||Low Voltage Directive (2014/35/EU)|EN IEC 61800-5-1:2017|
|**Safety standards**|Safety of Machinery|EN ISO 13849-1:2023, IEC 60204-1:2018|
||Functional Safety|IEC 61508-1:2010, IEC 61508-2:2010,<br>EN IEC 61800-5-2:2017|
|||UL 61800-5-2:2022|
|**Safety function**||EN IEC 61800-5-2:2017 Safe Torque<br>Off (STO)|
|||UL 61800-5-2:2022 Safe Torque Off (STO)|
|||IEC 60204-1:2018 Stop Category 0|
|**Safety performance**|**IEC 61508:2010**||
||Safety Integrity Level|SIL 3|
||Hardware Fault Tolerance (HFT)|1|
||Subsystem Classification|Type B|
||Average probability of dangerous failures<br>on demand (PFDavg)<sup>(1)(1)</sup>|See11.2.2<br>PFH and PFD Data for Air-cooled<br>System Modules and Enclosed Drives<br> and<br>11.2.3<br>PFH and PFD Data for Liquid-cooled<br>System Modules<br>.|
||Average frequency of dangerous failures<br>per hour (1/h) (PFH)<sup>(1)</sup>|See11.2.2<br>PFH and PFD Data for Air-cooled<br>System Modules and Enclosed Drives<br> and<br>11.2.3<br>PFH and PFD Data for Liquid-cooled<br>System Modules<br>.|
||Proof Test Interval (T1)|20 years|
||Mission Time (TM)|20 years|
||**ISO 13849-1:2023**||
||Category|Cat 3|
||Performance Level (PL)|PL e|
|**Reaction time**|Fault Reaction Time (FRT)|< 200 ms|
|**Response time**|Response time (from input to safe state)|< 100 ms|
|**Diagnostics**|Diagnostic Test Interval (DTI)|60 s|
|**Mode of operation**||High demand, Low demand|

_1) Proof tests can only be performed at Danfoss facilities when the drive is refurbished._

<span id="page-49"></span>

## 11.2 Technical Data

### 11.2.1 Digital Inputs, Outputs, and Auxiliary Voltages

**Table 27: 24 V Digital Input for Safe Input for System Modules (+BEF2)**

|**Function**|**Data**|
|---|---|
|Input type|Single-ended/floating|
|Logic|l<br>**Active Low**: STO function is activated due to:<br><br>An external request<br><br>A violation of another safety function<br><br>A fault detected by the internal diagnostics<br>l<br>**Active High**: STO function is inactive.|
|Voltage level|0–24 V DC|
|Voltage level, logic 0 PNP|<5 V|
|Voltage level, logic 1 PNP|>11 V|
|Maximum voltage on input @ functional|30 V|
|Maximum voltage on input @ safe state|60 V|
|Input current|8 mA > Ic> 2 mA @ 24 V|
|Equivalent input resistance|3 kΩ< Ri < 12 kΩ@ 24 V|
|Isolation|Functional|
|Reverse polarity protection|Yes|
|Maximum input current off-state|< 2 mA|

**Table 28: 24 V Digital Outputs for STO Feedback**

|**Function**|**Data**|
|---|---|
|Output type|Sink/source|
|Voltage rating|24 V DC open collector/60 V maximum|
|Current rating|50 mA|
|Isolation|Yes|
|Overload protection|Yes|
|Reverse polarity protection|Yes|
|ON state voltage|>17.4 V|
|Off state leakage current|0.1 mA|

**Table 29: Auxiliary Voltages**

|**Function**||**Data**|
|---|---|---|
|24 V output, functional safety (X33)|Output voltage|24 V ±15%|
||Maximum load|100 mA|

<span id="page-50"></span>

### 11.2.2 PFH and PFD Data for Air-cooled System Modules and Enclosed Drives

PFH and PFD values vary based on drive type, the number of parallel power units, installation altitude, and software update interval. The calculations assume that the drive is power-cycled at least once per year. If the provided values are not suitable for the application, contact Danfoss for support on calculations specific to the installation altitude and required software update interval.

**Table 30: PHF and PFD Values for Air-cooled System Modules and Enclosed Drives**

|**Data**|**Altitude**|**Software**|**Drive**|**Power uni**|**ts**|||||||
|---|---|---|---|---|---|---|---|---|---|---|---|
|||**update**<br>**inter-**<br>**val/ROM**<br>**reset**<br>**(years)**|**reboot**<br>**inter-**<br>**val/RAM**<br>**reset**<br>**(months)**|**1**|**2**|**3**|**4**|**5**|**6**|**7**|**8**|
|PFD|Sea level|20<sup>(1)(1)</sup>|12|5.52E-05|8.92E-05|1.23E-04|1.57E-04|1.91E-04|2.25E-04|2.59E-04|2.93E-04|
||1000 m<br>(3280 ft)|20<sup>(1)</sup>|12|6.09E-05|9.80E-05|1.35E-04|1.72E-04|2.09E-04|2.46E-04|2.83E-04|3.21E-04|
||2000 m<br>(6560 ft)|20<sup>(1)</sup>|12|7.51E-05|1.20E-04|1.64E-04|2.09E-04|2.53E-04|2.98E-04|3.42E-04|3.87E-04|
||3000 m<br>(9840 ft)|15|12|7.91E-05|1.26E-04|1.72E-04|2.19E-04|2.66E-04|3.12E-04|3.59E-04|4.06E-04|
||4000 m<br>(13120<br>ft)|10|12|7.41E-05|1.18E-04|1.62E-04|2.06E-04|2.50E-04|2.94E-04|3.38E-04|3.82E-04|
|PFH|Sea level|20<sup>(1)</sup>|12|1.49E-09|2.16E-09|2.83E-09|3.50E-09|4.17E-09|4.84E-09|5.51E-09|6.18E-09|
||1000 m<br>(3280 ft)|20<sup>(1)</sup>|12|1.61E-09|2.34E-09|3.08E-09|3.81E-09|4.55E-09|5.28E-09|6.01E-09|6.75E-09|
||2000 m<br>(6560 ft)|20<sup>(1)</sup>|12|1.91E-09|2.80E-09|3.69E-09|4.58E-09|5.47E-09|6.36E-09|7.26E-09|8.15E-09|
||3000 m<br>(9840 ft)|20<sup>(1)</sup>|12|2.38E-09|3.52E-09|4.66E-09|5.79E-09|6.93E-09|8.07E-09|9.20E-09|1.03E-08|
||4000 m<br>(13120<br>ft)|20<sup>(1)</sup>|12|3.02E-09|4.49E-09|5.97E-09|7.44E-09|8.91E-09|1.04E-08|1.19E-08|1.33E-08|

_1) No update is needed during the mission time of the drive._

### 11.2.3 PFH and PFD Data for Liquid-cooled System Modules

PFH and PFD values vary based on drive type, the number of parallel power units, installation altitude, and software update interval. The calculations assume that the drive is power-cycled at least once per year. If the provided values are not suitable for the application, contact Danfoss for support on calculations specific to the installation altitude and required software update interval.

<span id="page-51"></span>

**Table 31: PHF and PFD Values for Liquid-cooled System Modules**

|**Data**|**Altitude**|**Software**|**Drive**|**Power uni**|**ts**|||||||
|---|---|---|---|---|---|---|---|---|---|---|---|
|||**update**<br>**inter-**<br>**val/ROM**<br>**reset**<br>**(years)**|**reboot**<br>**inter-**<br>**val/RAM**<br>**reset**<br>**(months)**|**1**|**2**|**3**|**4**|**5**|**6**|**7**|**8**|
|PFD|Sea level|20<sup>(1)(1)</sup>|12|5.71E-05|1.00E-04|1.43E-04|1.86E-04|2.29E-04|2.72E-04|3.15E-04|3.58E-04|
||1000 m<br>(3280 ft)|20<sup>(1)</sup>|12|6.28E-05|1.09E-04|1.55E-04|2.01E-04|2.47E-04|2.93E-04|3.39E-04|3.85E-04|
||2000 m<br>(6560 ft)|20<sup>(1)</sup>|12|7.69E-05|1.30E-04|1.84E-04|2.38E-04|2.91E-04|3.45E-04|3.98E-04|4.52E-04|
||3000 m<br>(9840 ft)|15|12|8.10E-05|1.37E-04|1.92E-04|2.48E-04|3.03E-04|3.59E-04|4.15E-04|4.70E-04|
||4000 m<br>(13120<br>ft)|10|12|7.60E-05|1.29E-04|1.82E-04|2.35E-04|2.88E-04|3.41E-04|3.94E-04|4.47E-04|
|PFH|Sea level|20<sup>(1)</sup>|12|1.57E-09|2.59E-09|3.61E-09|4.63E-09|5.65E-09|6.67E-09|7.69E-09|8.71E-09|
||1000 m<br>(3280 ft)|20<sup>(1)</sup>|12|1.69E-09|2.77E-09|3.86E-09|4.94E-09|6.03E-09|7.11E-09|8.20E-09|9.28E-09|
||2000 m<br>(6560 ft)|20<sup>(1)</sup>|12|1.99E-09|3.23E-09|4.47E-09|5.71E-09|6.96E-09|8.20E-09|9.44E-09|1.07E-08|
||3000 m<br>(9840 ft)|20<sup>(1)</sup>|12|2.46E-09|3.95E-09|5.44E-09|6.92E-09|8.41E-09|9.90E-09|1.14E-08|1.29E-08|
||4000 m<br>(13120<br>ft)|20<sup>(1)</sup>|12|3.10E-09|4.92E-09|6.75E-09|8.57E-09|1.04E-08|1.22E-08|1.40E-08|1.59E-08|

_1) No update is needed during the mission time of the drive._

## 11.3 Operating Conditions

**Table 32: Operating Conditions for Functional Safety**

|**Function**|**Data**|
|---|---|
|Operating temperature|According to the drive specifications.|
|Storage temperature|According to the drive specifications.|
|Air humidity|According to the drive specifications (non-condensing).|
|Operating altitude|According to the drive specifications.|
|Environmental conditions|The product must be installed in an environment corresponding to EN IEC<br>61800-5-1:2017, PD2 non-condensing.<br>If the installation environment may expose the product to condensation, Pollution De-<br>gree 3, increased vibration, or other adverse environmental conditions, appropriate mit-<br>igation measures must be applied (for example, IP54/NEMA 12 cabinet, cabinet heaters,<br>dehumidification, vibration dampers, or mechanical isolation) to ensure that the func-<br>tional safety circuitry always operates under PD2 non-condensing conditions and that<br>the environmental requirements of the drive specifications are met.|

<span id="page-52"></span>

## 11.4 Cable Specifications

**Table 33: Cable Sizing for Connectors X31, X32**

|**Wire type**|**Cross-section [mm**<sup>**2**</sup>**(AWG)]**|**Stripping length [mm (in)]**|
|---|---|---|
|Solid|0.5–1.5 (24–16)|10 (0.4)|
|Flexible|0.5–1.5 (24–16)|10 (0.4)|
|Flexible with ferrule w/o plastic sleeve|0.5–1.5 (24–16)|10 (0.4)|
|Flexible with ferrule w plastic sleeve|0.5 (24)|10 (0.4)|

<span id="page-53"></span>

<span id="page-54"></span>

![](_img/p0054-00.png){width=131px}

**Danfoss Drives Oy** Runsorintie 7 FIN-65380 Vaasa drives.danfoss.com

Any information, including, but not limited to information on selection of product, its application or use, product design, weight, dimensions, capacity or any other technical data in product manuals, catalog descriptions, advertisements, etc. and whether made available in writing, orally, electronically, online or via download, shall be considered informative, and is only binding if and to the extent, explicit reference is made in a quotation or order confirmation. Danfoss cannot accept any responsibility for possible errors in catalogs, brochures, videos and other material. Danfoss reserves the right to alter its products without notice. This also applies to products ordered but not delivered provided that such alterations can be made without changes to form, fit or function of the product. All trademarks in this material are property of Danfoss A/S or Danfoss group companies. Danfoss and the Danfoss logo are trademarks of Danfoss A/S. All rights reserved.
