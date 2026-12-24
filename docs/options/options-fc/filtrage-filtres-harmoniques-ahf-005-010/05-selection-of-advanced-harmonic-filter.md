# 5 Selection of Advanced Harmonic Filter

## 5.1 Overview of Selection of Advanced Harmonic Filter

This chapter helps to select the right filter size and contains calculation examples, electrical data, and order number for the filters.

## 5.2 Selecting the Correct AHF

### 5.2.1 Overview of Selecting the Correct AHF

For optimal performance, size the VLT® Advanced Harmonic Filter AHF 005/AHF 010 for the mains input current to the frequency converter. This current is the input current drawn based on the expected load of the frequency converter and not on the size of the frequency converter itself.

### 5.2.2 Calculation of Correct Filter Size

Calculate the mains input current of the drive (IFC, L). Use the nominal motor current (IM, N) and the displacement factor (Cos φ) of the motor for the calculation. Both values are normally printed on the nameplate of the motor. If the nominal motor voltage (UM, N) is unequal to the actual mains voltage (UL), correct the calculated current with the ratio between these voltages, see the following formula:

The selected VLT® Advanced Harmonic Filter AHF 005/AHF 010 must have a nominal current (IAHF, N) ≥ the calculated drive mains input current (IFC, L).

**NOTICE**

Do not oversize the AHF. The best harmonic performance is obtained at nominal filter load. Using an oversized filter most likely results in reduced THDi performance.

If connecting several drives to the same filter, size the AHF according to the sum of the calculated mains input currents.

**NOTICE**

If the AHF is sized for a specific load, and the motor is changed, recalculate the current to avoid overloading the AHF.

### 5.2.3 Calculation Example

**Table 6: Data for Calculation of Filter Size**

|**Data**|**Value**|
|---|---|
|System mains voltage (UL)|380 V|
|Motor nameplate power (PM)|55 kW (75 hp)|
|Motor efficiency (ηM)|0.96|
|Drive efficiency (ηFC)|0.97|
|AHF efficiency (ηAHF) (worst-case estimate)|0.98|

Maximum line current (RMS):

<span id="page-36"></span>

### 5.2.4 Voltage Boost

**NOTICE**

##### VOLTAGE BOOST

The voltage boost causes the voltage at the frequency converter terminals to be up to 5% higher than the voltage at the input of the filter when the capacitors are not disconnected. Consider this situation when designing the installation. Take special care in 690 V applications where the voltage tolerance of the frequency converter is reduced to +5%, unless a capacitor disconnect is used.

l For more information, see <u>4.2.1.2 Terminals for Capacitor Disconnect and Figure 25.</u>

## 5.3 Selection Tables

### 5.3.1 Selection Tables terminology

<u>Table 7</u> explains in detail the terminology used in <u>Table 8 to Table 12.</u>

**Table 7: Terminology Used in the Selection Tables**

|**Terms**|**Description**|
|---|---|
|Power rating|The power rating of the drive.<br>The power rating is not necessarily the type code power rating, but the actual<br>operating power rating. Changing operation conditions between HO and NO,<br>changes the drive operating conditions.<br>The selection of the VLT® Advanced Harmonic Filter AHF 005/AHF 010 must re-<br>flect the actual operating conditions of the drive.|
|Input current|The maximum input current ratings of the drive in the specific mains supply<br>voltage range.|
|Current rating|Filter current rating at nominal load. Current ratings are combined values when<br>paralleling filters.|
|AHF 005|AHF version with a performance of 5% THDi or better at a system level with<br>nominal load.|
|AHF 010|AHF version with a performance level of 10% THDi or better at a system level<br>with nominal load.|
|Code number|AHF code number. The selected AHF must match the actual mains type.|
|Enclosure size, enclosure protection ratings, and fan<br>concept:|Confirming the fan concepts and reference to mechanical drawings as:<br>l<br>[Enclosure size] IP20 AHF version 3 with internal fan with variable speed.|
|l<br>[Enclosure size] IP20-V3 if.<br>l<br>[Enclosure size] IP20-V3 ef.|l<br>[Enclosure size] IP20 AHF version 3 with external fan with variable speed.|
|IP20|Enclosure protection degree IP20. IP21/NEMA 1 upgrade kits are available for all<br>IP20 filters as separate options.|

<span id="page-37"></span>

**Table 8: Frequency Converters with Voltage Classes T4 and T5, Operating at 380–415 V, 50 Hz**

|**Drive values**||**AHF values**|||||
|---|---|---|---|---|---|---|
|**Power rating**<br><sup>(1)</sup>|**Input current**<br>|**Current rating**<br>|**Code numbers**<sup>(2)(2)</sup>||**Enclosure type**||
|**[kW]**<sup>(1)</sup>|**380–440 V [A]**|**[A]**|**AHF 005 IP20**|**AHF 010 IP20**|**AHF 005 IP20**|**AHF 010 IP20**|
|0.37<br>0.55|1.2<br>1.6||130B1229|130B1027|X1-V3 IP20 if|X1-V3 IP20 if|
|0.75|2.2||130B1229|130B1027|X1-V3 IP20 if|X1-V3 IP20 if|
|1.1|2.7|10|||||
|1.5|3.7||||||
|2.2<br>3.0|5.0<br>6.5||130B1229|130B1027|X1-V3 IP20 if|X1-V3 IP20 if|
|4.0|9.0||||||
|5.5<br>7.5|11.7<br>14.4|14|130B1231|130B1058|X1-V3 IP20 ef|X1-V3 IP20 ef|
|11|22|22|130B1232|130B1059|X2-V3 IP20 ef|X2-V3 IP20 if|
|15|29|29|130B1233|130B1089|X2-V3 IP20 ef|X2-V3 IP20 if|
|18.5|34|34|130B1238|130B1094|X3-V3 IP20 if|X3-V3 IP20 if|
|22|40|40|130B1239|130B1111|X3-V3 IP20 if|X3-V3 IP20 if|
|30|55|55|130B1240|130B1176|X3-V3 IP20 if|X3-V3 IP20 if|
|37|66|66|130B1241|130B1180|X4-V3 IP20 if|X4-V3 IP20 if|
|45|82|82|130B1247|130B1201|X4-V3 IP20 ef|X4-V3 IP20 ef|
|55|96|96|130B1248|130B1204|X5-V3 IP20 ef|X5-V3 IP20 ef|
|75|133|133|130B1249|130B1207|X5-V3 IP20 ef|X5-V3 IP20 ef|
|90|171|171|130B1250|130B1213|X6-V3 IP20 ef|X6-V3 IP20 if|
|110|204|204|130B1251|130B1214|X6-V3 IP20 ef|X6-V3 IP20 if|
|132|251|251|130B1258|130B1215|X7-V3 IP20 if|X7-V3 IP20 if|
|160|304|304|130B1259|130B1216|X7-V3 IP20 if|X7-V3 IP20 if|
|–|–|325|130B3152<sup>(3)(3)</sup>|130B3136<sup>(3)</sup>|X8-V3 IP20 if|X7-V3 IP20 if|
|200|381|381|130B1260|130B1217|X8-V3 IP20 ef|X7-V3 IP20 if|
|250|463|480|130B1261|130B1228|X8-V3 IP20 ef|X8-V3 IP20 ef|
|315|590|608|2 x 130B1259|2 x 130B1216|||
|355|647|650|2 x 130B3152|2 x 130B3136|||
|400|684|685|130B1259 +<br>130B1260|130B1216 +<br>130B1217|||
|450|779|762|2 x 130B1260|2 x 130B1217|See individual filters||
|500|857|861|130B1260 +<br>130B1261|130B1217 +<br>130B1228|||
|560|964|960|2 x 130B1261|2 x 130B1228|||
|630|1090|1140|3 x 130B1260|3 x 130B1217|||

<span id="page-38"></span>

|**Drive values**||**AHF values**|||||
|---|---|---|---|---|---|---|
|**Power rating**|**Input current**|**Current rating**|**Code numbers**<sup>(2)(2)</sup>||**Enclosure type**||
|**[kW]**<sup>(1)(1)</sup>|**380–440 V [A]**|**[A]**|**AHF 005 IP20**|**AHF 010 IP20**|**AHF 005 IP20**|**AHF 010 IP20**|
|710|1227|1240|2 x 130B1260 +|2 x 130B1217 +|||
||||130B1261|130B1228|||
|800|1422|1440|3 x 130B1261|3 x 130B1228|||
|1000|1675|1720|2 x 130B1260 + 2|2 x 130B1217 + 2|||
||||x 130B1261|x 130B1228|||

_1) The power rating in the selection table is the actual operating power and not necessarily the type code power rating. Changing operating conditions between HO and NO changes the actual operating conditions and the filter selection must reflect actual operating conditions._

_2) The fan control system allows extended input voltage range as 200–415 V. The AHFs for 380–415 V/50 Hz mains operation can be operated with 200–240 V mains supply._

_3) Filters are used as paralleling for 355 kW drive._

**Table 9: Frequency Converters with Voltage Classes T4 and T5, Operating at 380–415 V, 60 Hz**

|**Drive values**||**AHF values**|||||
|---|---|---|---|---|---|---|
|**Power rating**<br>|**Input current**|**Current rating**|**Code numbers**<sup>(2)(2)</sup>||**Enclosure type**||
|**[kW]**<sup>(1)(1)</sup>|**380-440V [A]**|**[A]**|**AHF 005 IP20**|**AHF 010 IP20**|**AHF 005 IP20**|**AHF 010 IP20**|
|0.37|1.2||||||
|0.55|1.6||||||
|0.75|2.2||||||
|1.1|2.7|10|130B2857|130B2262|X1-V3 IP20 if|X1-V3 IP20 if|
|1.5|3.7||||||
|2.2|5.0||||||
|3.0|6.5||||||
|4.0|9.0||||||
|5.5<br>7.5|11.7<br>14.4|14|130B2858|130B2265|X1-V3 IP20 ef|X1-V3 IP20 ef|
|11|22|22|130B2859|130B2268|X2-V3 IP20 ef|X2-V3 IP20 if|
|15|29|29|130B2860|130B2294|X2-V3 IP20 ef|X2-V3 IP20 if|
|18.5|34|34|130B2861|130B2297|X3-V3 IP20 if|X3-V3 IP20 if|
|22|40|40|130B2862|130B2303|X3-V3 IP20 if|X3-V3 IP20 if|
|30|55|55|130B2863|130B2445|X3-V3 IP20 if|X3-V3 IP20 if|
|37|66|66|130B2864|130B2459|X4-V3 IP20 if|X4-V3 IP20 if|
|45|82|82|130B2865|130B2488|X4-V3 IP20 ef|X4-V3 IP20 ef|
|55|96|96|130B2866|130B2489|X5-V3 IP20 ef|X5-V3 IP20 ef|
|75|133|133|130B2867|130B2498|X5-V3 IP20 ef|X5-V3 IP20 ef|
|90|171|171|130B2868|130B2499|X6-V3 IP20 ef|X6-V3 IP20 if|
|110|204|204|130B2869|130B2500|X6-V3 IP20 ef|X6-V3 IP20 if|
|132|251|251|130B2870|130B2700|X7-V3 IP20 if|X7-V3 IP20 if|

![](_img/p0038-08.png){width=701px}

<span id="page-39"></span>

|**Drive values**||**AHF values**|||||
|---|---|---|---|---|---|---|
|**Power rating**<br>|**Input current**|**Current rating**|**Code numbers**<sup>(2)(2)</sup>||**Enclosure type**||
|**[kW]**<sup>(1)(1)</sup>|**380-440V [A]**|**[A]**|**AHF 005 IP20**|**AHF 010 IP20**|**AHF 005 IP20**|**AHF 010 IP20**|
|160|304|304|130B2871|130B2819|X8-V3 IP20 if|X7-V3 IP20 if|
|–|–|325|130B3156<sup>(3)(3)</sup>|130B3154<sup>(3)</sup>|X8-V3 IP20 ef|X7-V3 IP20 ef|
|200|381|381|130B2872|130B2855|X8-V3 IP20 ef|X7-V3 IP20 ef|
|250|463|480|130B2873|130B2856|X8-V3 IP20 ef|X8-V3 IP20 ef|
|315|590|608|2 x 130B2871|2 x 130B2819|||
|355|647|650|2 x 130B3156|2 x 130B3154|||
|400|684|685|130B2871 +<br>130B2872|130B2819 +<br>130B2855|||
|450|779|762|2 x 130B2872|2 x 130B2855|||
|500|857|861|130B2872 +<br>130B2873|130B2855 +<br>130B2856|See individual filt|rs|
|560|964|960|2 x 130B2873|2 x 130B2856|||
|630|1090|1140|3 x 130B2872|3 x 130B2855|||
|710|1227|1240|2 x 130B2872 +<br>130B2873|2 x 130B2855 +<br>130B2856|||
|800|1422|1440|3 x 130B2873|3 x 130B2856|||
|1000|1675|1720|2 x 130B2872 + 2<br>x 130B2873|2 x 130B2855 + 2<br>x 130B2856|||

_1) The power ratings in selection table are the actual operating power and not necessarily the type code power rating. Changing operating conditions between HO and NO changes the actual operating conditions and the filter selection must reflect actual operating conditions._

_2) The fan control system allows extended input voltage range as 200–415 V. The AHFs for 380–415 V/60 Hz mains operation can be operated with 200–240 V mains supply._

_3) Filters are used as paralleling for 355 kW drive._

**Table 10: Frequency Converters with Voltage Classes T4 and T5, Operating at 440–480 V, 60 Hz**

|**Drive values**|||**AHF values**||||||
|---|---|---|---|---|---|---|---|---|
|**Power rating**||**Input**<br>**current**<br>**441-500V**|**Current rating [A]**||**Code numbers**||**Enclosure type**||
|**[kW]**<sup>(1)(1)</sup>|**[HP]**<sup>(2)(2)</sup>|**[A]**|**AHF 005**|**AHF 010**|**AHF 005**<br>**IP20**|**AHF 010**<br>**IP20**|**AHF 005**<br>**IP20**|**AHF 010**<br>**IP20**|
|0.37|0.50|1.0|||||||
|0.55|0.75|1.4|||||||
|0.75|1.0|1.9|||||||
|1.1<br>1.5|1.5<br>2.0|2.7<br>3.1|10|10|130B1752|130B1482|X1-V3 IP20 if|X1-V3 IP20 if|
|2.2|3.0|4.3|||||||
|3.0|4.0|5.7|||||||
|4.0|5.5|7.4|||||||

<span id="page-40"></span>

|**Drive values**|||**AHF values**||||||
|---|---|---|---|---|---|---|---|---|
|**Power rating**||**Input**<br>**current**<br>**441-500V**|**Current rating [A]**||**Code numbers**||**Enclosure type**||
|**[kW]**<sup>(1)(1)</sup>|**[HP]**<sup>(2)(2)</sup>|**[A]**|**AHF 005**|**AHF 010**|**AHF 005**<br>**IP20**|**AHF 010**<br>**IP20**|**AHF 005**<br>**IP20**|**AHF 010**<br>**IP20**|
|5.5|7.5|9.9|14|14|130B1753|130B1483|X1-V3 IP20 ef|X1-V3 IP20 ef|
|7.5|10|13|||||||
|11|15|19|19|19|130B1754|130B1484|X2-V3 IP20 ef|X2-V3 IP20 if|
|15|20|25|25|25|130B1755|130B1485|X2-V3 IP20 ef|X2-V3 IP20 if|
|18.5|25|31|31|31|130B1756|130B1486|X3-V3 IP20 if|X3-V3 IP20 if|
|22|30|36|36|36|130B1757|130B1487|X3-V3 IP20 if|X3-V3 IP20 if|
|30|40|47|48|48|130B1758|130B1488|X3-V3 IP20 if|X3-V3 IP20 if|
|37|50|59|60|60|130B1759|130B1491|X4-V3 IP20 if|X4-V3 IP20 if|
|45|60|73|73|73|130B1760|130B1492|X4-V3 IP20 ef|X4-V3 IP20 ef|
|55|75|95|95|95|130B1761|130B1493|X5-V3 IP20 ef|X5-V3 IP20 ef|
|75|100|118|118|118|130B1762|130B1494|X5-V3 IP20 ef|X5-V3 IP20 ef|
|90|125|154|154|154|130B1763|130B1495|X6-V3 IP20 ef|X6-V3 IP20 if|
|110|150|183|183|183|130B1764|130B1496|X6-V3 IP20 ef|X6-V3 IP20 if|
|132|200|231|231|231|130B1765|130B1497|X7-V3 IP20 if|X7-V3 IP20 if|
|160|250|291|291|291|130B1766|130B1498|X8-V3 IP20 if|X7-V3 IP20 if|
|200|300|348|355|355|130B1768|130B1499|X8-V3 IP20 ef|X7-V3 IP20 ef|
|–|–|–|380|380|130B3167<sup>(3)(3)</sup>|130B3165<sup>(3)</sup>|X8-V3 IP20 ef|X7-V3 IP20 ef|
|250|350|427|436|436|130B1769|130B1751|X8-V3 IP20 ef|X8-V3 IP20 ef|

<span id="page-41"></span>

|**Drive values**|||**AHF values**||||||
|---|---|---|---|---|---|---|---|---|
|**Power rating**||**Input**<br>**current**<br>**441-500V**|**Current rating [A]**||**Code numbers**||**Enclosure type**||
|**[kW]**<sup>(1)(1)</sup>|**[HP]**<sup>(2)(2)</sup>|**[A]**|**AHF 005**|**AHF 010**|**AHF 005**<br>**IP20**|**AHF 010**<br>**IP20**|**AHF 005**<br>**IP20**|**AHF 010**<br>**IP20**|
|315|450|531|522|522|130B1765 +<br>130B1766|130B1497 +<br>130B1498|||
|355|500|580|582|582|2 x<br>130B1766|2 x<br>130B1498|||
|400|550|667|671|671|130B1766 +<br>130B3167|130B1498 +<br>130B3165|||
|450|600|771|710|710|2 x<br>130B1768|2 x<br>130B1499|||
|500|650|759|760|760|2 x<br>130B3167|2 x<br>130B3165|||
|560|750|867|872|872|2 x<br>130B1769|2 x<br>130B1751|See individual filters||
|630|900|1022|1065|1065|3 x<br>130B1768|3 x<br>130B1499|||
|710|1000|1129|1140|1140|3 x<br>130B3167|3 x<br>130B3165|||
|800|1200|1344|1308|1308|3 x<br>130B1769|3 x<br>130B1751|||
|1000|1350|1490|1582|1582|2 x<br>130B1768<br>+ 2 x<br>130B1769|2 x<br>130B1499<br>+ 2 x<br>130B1751|||

_1) The power ratings in selection table are the actual operating power and not necessarily the type code power rating. Changing operating conditions between HO and NO changes the actual operating conditions and the filter selection must reflect actual operating conditions._

_2) Typical HP shaft output at 460 V._

_3) Filters are used as paralleling for 500 kW and 710 kW._

**Table 11: Frequency Converters with Voltage Classes T6 and T7, Operating at 600 V, 60 Hz**

|**Drive values**|||||**AHF values**||||||
|---|---|---|---|---|---|---|---|---|---|---|
|**Power rating**|||**Input current [A]**||**Current ra**<br>**600 V**|**ting at**|**Code numbers**||**Enclosure**|**type**|
|**[kW]**<sup>(1)(1)</sup>|**T6 [HP]**<sup>(2)(2)</sup>|**T7 [HP]**<sup>(2)</sup>|**T6 551–**<br>**600 V**|**T7 551–**<br>**600 V**|**AHF 005**<br>**[A]**|**AHF 010**<br>**[A]**|**AHF 005**<br>**IP20**|**AHF 010**<br>**IP20**|**AHF 005**<br>**IP20**|**AHF 010**<br>**IP20**|
|11|15|10|16|15|15|15|130B5246|130B5212|X3-V3|X3-V3|
||||||||||IP20 if|IP20 if|
|15|20|15|20|19,5|20|20|130B5247|130B5213|X3-V3<br>IP20 if|X3-V3<br>IP20 if|

<span id="page-42"></span>

**Table 11: Frequency Converters with Voltage Classes T6 and T7, Operating at 600 V, 60 Hz -** (continued)

|**Drive values**|||||**AHF values**||||||
|---|---|---|---|---|---|---|---|---|---|---|
|**Power rating**|||**Input current [A]**||**Current ra**<br>**600 V**|**ting at**|**Code numbers**||**Enclosure**|**type**|
|**[kW]**<sup>(1)(1)</sup>|**T6 [HP]**<sup>(2)(2)</sup>|**T7 [HP]**<sup>(2)</sup>|**T6 551–**<br>**600 V**|**T7 551–**<br>**600 V**|**AHF 005**<br>**[A]**|**AHF 010**<br>**[A]**|**AHF 005**<br>**IP20**|**AHF 010**<br>**IP20**|**AHF 005**<br>**IP20**|**AHF 010**<br>**IP20**|
|18,5|25|20|24|24|24|24|130B5248|130B5214|X3-V3<br>IP20 ef|X3-V3<br>IP20 ef|
|22|30|25|31|29|29|29|130B5249|130B5215|X4-V3<br>IP20 ef|X4-V3<br>IP20 ef|
|30|40|30|37|36|36|36|130B5250|130B5216|X4-V3<br>IP20 ef|X4-V3<br>IP20 ef|
|37|50|40|47|49|50|50|130B5251|130B5217|X5-V3<br>IP20 ef|X5-V3<br>IP20 ef|
|45|60|50|56|59|58|58|130B5252|130B5218|X5-V3<br>IP20 ef|X5-V3<br>IP20 ef|
|55|75|60|75|74|77|77|130B5253|130B5219|X6-V3<br>IP20 ef|X6-V3<br>IP20 ef|
|75|100|75|91|85|87|87|130B5254|130B5220|X6-V3<br>IP20 ef|X6-V3<br>IP20 ef|
|90|125|100|119|106|109|109|130B5255|130B5221|X6-V3<br>IP20 ef|X6-V3<br>IP20 ef|
|110|–|125|–|124|128|128|130B5256|130B5222|X6-V3<br>IP20 ef|X6-V3<br>IP20 ef|
|132|–|150|–|151|155|155|130B5257|130B5223|X7-V3<br>IP20 ef|X7-V3<br>IP20 ef|
|160|–|200|–|189|197|197|130B5258|130B5224|X7-V3<br>IP20 ef|X7-V3<br>IP20 ef|
|200|–|250|–|234|240|240|130B5259|130B5225|X8-V3<br>IP20 ef|X7-V3<br>IP20 ef|
|250|–|300|–|286|296|296|130B5260|130B5226|X8-V3<br>IP20 ef|X8-V3<br>IP20 ef|
|315|–|350|–|339|394|366|2 x<br>130B5258|130B5227||X8-V3<br>IP20 ef|
|355|–|400|–|366|394|366|2 x<br>130B5258|130B5227||X8-V3<br>IP20 ef|
|400|–|400|–|395|394|395|2 x<br>130B5258|130B5228||X8-V3<br>IP20 ef|

<span id="page-43"></span>

**Table 11: Frequency Converters with Voltage Classes T6 and T7, Operating at 600 V, 60 Hz -** (continued)

|**Drive values**|||||**AHF values**||||||
|---|---|---|---|---|---|---|---|---|---|---|
|**Power rating**|||**Input current [A]**||**Current ra**<br>**600 V**|**ting at**|**Code numbers**||**Enclosure**|**type**|
|**[kW]**<sup>(1)(1)</sup>|**T6 [HP]**<sup>(2)(2)</sup>|**T7 [HP]**<sup>(2)</sup>|**T6 551–**<br>**600 V**|**T7 551–**<br>**600 V**|**AHF 005**<br>**[A]**|**AHF 010**<br>**[A]**|**AHF 005**<br>**IP20**|**AHF 010**<br>**IP20**|**AHF 005**<br>**IP20**|**AHF 010**<br>**IP20**|
|500|–|500|–|482|480|480|2 x<br>130B5259|2 x<br>130B5225|||
|560|–|550|–|549|592|592|2 x<br>130B5260|2 x<br>130B5226|||
|630|–|650|–|613|720|732|3 x<br>130B5259|2 x<br>130B5227|||
|710|–|750|–|711|720|732|3 x<br>130B5259|2 x<br>130B5227|See individual filters||
|800|–|950|–|828|888|888|3 x<br>130B5260|3 x<br>139B5226|||
|900|–|1050|–|920|960|960|4 x<br>130B5259|3 x<br>130B5227|||
|1000|–|1150|–|1032|1184|1098|4 x<br>130B5260|3 x<br>130B5227|||

_1) The power ratings in selection table are the actual operating power and not necessarily the type code power rating. Changing operating conditions between HO and NO changes the actual operating conditions and the filter selection must reflect actual operating conditions._

_2) Typical HP shaft output at 575 V._

NOTE: In 690 V applications, only filters of identical size shall be configured in parallel.

**Table 12: Frequency Converters with Voltage Classes T6 and T7, Operating at 500–690 V, 50 Hz**

|**Drive values**||||**AHF values**||||||
|---|---|---|---|---|---|---|---|---|---|
|**Power rating**|**Input current [A]**|||**Current rating at 690 V**||**Code numbers**||**Enclosure type**||
|**[kW]**<sup>(1)(1)</sup>|**T6 525–**<br>**550 V**|**T7 525–**<br>**550 V**|**T7 690 V**|**AHF 005**<br>**[A]**|**AHF 010**<br>**[A]**|**AHF 005**<br>**IP20**|**AHF 010**<br>**IP20**|**AHF 005**<br>**IP20**|**AHF 010**<br>**IP20**|
|11|17.2|15.0|14.5|15|15|130B5088|130B5280|X3-V3 IP20<br>if|X3-V3 IP20<br>if|
|15|20.9|19.5|19.5|20|20|130B5089|130B5281|X3-V3 IP20<br>if|X3-V3 IP20<br>if|
|18.5|25.4|24|24|24|24|130B5090|130B5282|X3-V3 IP20<br>ef|X3-V3 IP20<br>ef|
|22|32.7|29|29|29|29|130B5092|130B5283|X4-V3 IP20<br>ef|X4-V3 IP20<br>ef|
|30|39|36|36|36|36|130B5125|130B5284|X4-V3 IP20<br>ef|X4-V3 IP20<br>ef|
|37|49|49|48|50|50|130B5144|130B5285|X5-V3 IP20<br>ef|X5-V3 IP20<br>ef|

![](_img/p0043-08.png){width=720px}

<span id="page-44"></span>

|**Drive values**||||**AHF values**||||||
|---|---|---|---|---|---|---|---|---|---|
|**Power rating**<br><sup>(1)</sup>|**Input current [A]**|||**Current rating at 690 V**||**Code numbers**||**Enclosure type**||
|**[kW]**<sup>(1)</sup>|**T6 525–**<br>**550 V**|**T7 525–**<br>**550 V**|**T7 690 V**|**AHF 005**<br>**[A]**|**AHF 010**<br>**[A]**|**AHF 005**<br>**IP20**|**AHF 010**<br>**IP20**|**AHF 005**<br>**IP20**|**AHF 010**<br>**IP20**|
|45|59|59|58|58|58|130B5168|130B5286|X5-V3 IP20<br>ef|X5-V3 IP20<br>ef|
|55|78.9|77|77|77|77|130B5169|130B5287|X6-V3 IP20<br>ef|X6-V3 IP20<br>ef|
|75|95.3|89|87|87|87|130B5170|130B5288|X6-V3 IP20<br>ef|X6-V3 IP20<br>ef|
|90|124.3|110|109|109|109|130B5172|130B5289|X6-V3 IP20<br>ef|X6-V3 IP20<br>ef|
|110|–|130|128|128|128|130B5195|130B5290|X6-V3 IP20<br>ef|X6-V3 IP20<br>ef|
|132|–|158|155|155|155|130B5196|130B5291|X7-V3 IP20<br>ef|X7-V3 IP20<br>ef|
|160|–|198|197|197|197|130B5197|130B5292|X7-V3 IP20<br>ef|X7-V3 IP20<br>ef|
|200|–|245|240|240|240|130B5198|130B5293|X8-V3 IP20<br>ef|X7-V3 IP20<br>ef|
|250|–|299|296|296|296|130B5199|130B5294|X8-V3 IP20<br>ef|X8-V3 IP20<br>ef|
|315|–|355|352|394|366|2 x<br>130B5197|130B5295||X8-V3 IP20<br>ef|
|355|–|381|366|394|395|2 x<br>130B5197|130B5296||X8-V3 IP20<br>ef|
|400|–|413|400|480|480|2 x<br>130B5098|2x<br>130B5293|||
|500|–|504|482|592|592|2 x<br>130B5199|2 x<br>130B5294|||
|560|–|574|549|592|592|2 x<br>130B5199|2 x<br>130B5294|||
|630|–|642|613|720|732|3 x<br>130B5198|2 x<br>130B5295|See individual filters||
|710|–|743|711|788|732|4 x<br>130B5197|2 x<br>130B5295|||
|800|–|866|828|888|888|3 x<br>130B5199|3 x<br>130B5294|||
|900|–|962|920|960|1098|4 x<br>130B5198|3 x<br>130B5295|||

_1) The power ratings in selection table are the actual operating power and not necessarily the type code power rating. Changing operating conditions between HO and NO changes the actual operating conditions and the filter selection must reflect actual operating conditions._

<span id="page-45"></span>

### 5.3.2 Non-Danfoss Contactors

Non-Danfoss contactors are compatible with the VLT® Advanced Harmonic Filter AHF 005/AHF 010. If using non-Danfoss contactors for capacitor disconnect, always select AC3-types. The current rating of the contactor must be equal to or higher than 50% of the nominal current rating of the AHF.

If the contactor is controlled by external equipment and not by a specific parameter in a Danfoss frequency converter, use contactors for capacitive switching soft-charging capacitors.

Soft charge contactors must also be used in 690V applications to ensure protection of the Drive.

## 5.4 Accessories

### 5.4.1 IP21/NEMA 1 Upgrade Kit

#### 5.4.1.1 Overview of IP21/NEMA 1 Upgrade Kit

An upgrade kit is available for upgrading the VLT® Advanced Harmonic Filter AHF 005/AHF 010 from IP21 to IP21/NEMA 1.

The kit consists of 2 parts:

- A top plate that prevents dirt and vertically falling drops of water from entering the filter.

- A terminal box enclosing the terminals and connections, thus ensuring touch-safe terminals.

<u>Figure 26 shows the upgrade kit mounted on a filter with external fan. However, the kit is used for filters with both internal and external</u> fan, and does not vary according to fan type.

![](_img/p0045-13.png){width=296px}

**Figure 26: IP21/NEMA 1 Kit, Internal Fan and External Fan**

Furthermore, the kit is available in 2 versions:

- Without built-in capacitor disconnect circuitry.

- With built-in capacitor disconnect circuitry.

For further information on capacitor disconnect circuitry, refer to <u>4.2.1.2 Terminals for Capacitor Disconnect.</u>

<span id="page-46"></span>

#### 5.4.1.2 IP21/NEMA 1 Upgrade Kit without Built-in Capacitor Disconnect Circuitry

The upgrade kits are supporting the VLT® Advanced Harmonic Filters family types AHF 005/AHF 010, IP20 revision 03.

**NOTICE**

The IP21/NEMA 1 upgrade kits can only be used in combination with AHF revision 3. Contact Danfoss for IP21/NEMA 1 upgrade kits for AHF revision 1 or 2. Refer to _chapter 8 Spare Parts_ for more information on identification of revision number.

**Table 13: Selection Table, Upgrade Kit without Built-in Capacitor Disconnect Circuitry**

|**Valid**<br>**380–4**<br>**50 Hz**|**only fo**<br>**15 V**<br>|**r AHF re**<br>**380–4**<br>**60 Hz**|**vision**<br>**15 V**|**03**<br>**AHF**<br>**440–4**<br>**60 Hz**|**type**<br>**80 V**|**600 V**|**60 Hz**|**50**<br>**690 V**|**0–**<br>**50 Hz**|**AHF enclosure type**|**IP21/NEMA 1 Kit wit**<br>**disconnect circuitry**|**hout capacitor**|
|---|---|---|---|---|---|---|---|---|---|---|---|---|
|**AHF**|**AHF**|**AHF**|**AHF**|**AHF**|**AHF**|**AHF**|**AHF**|**AHF**|**AHF**||**Description**|**Code number**|
|**005**|**010**|**005**|**010**|**005**|**010**|**005**|**010**|**005**|**010**||||
|**[A]**|**[A]**|**[A]**|**[A]**|**[A]**|**[A]**|**[A]**|**[A]**|**[A]**|**[A]**||||
|10|10|10|10|10|10|–|–|–|–|X1-V3 IP20 if|IP21/NEMA 1 Kit for|175U3274|
|14|14|14|14|14|14|||||X1-V3 IP20 ef|AHF3 X1||
|22|22|22|22|19|19|–|–|–|–|X2-V3 IP20 if|IP21/NEMA1 Kit for|175U3275|
|29|29|29|29|25|25|||||X2-V3 IP20 ef|AHF3 X2||
|34|34|34|34|31|31|15|15|15|15|X3-V3 IP20 if|IP21/NEMA1 Kit for|175U3276|
|40|40|40|40|36|36|20|20|20|20|X3-V3 IP20 ef|AHF3 X3||
|55|55|55|55|48|48|24|24|24|24||||
|66|66|66|66|60|60|29|29|29|29|X4-V3 IP20 if|IP21/NEMA1 Kit for|175U3277|
|82|82|82|82|73|73|36|36|36|36|X4-V3 IP20 ef|AHF3 X4||
|96|96|96|96|95|95|50|50|50|50|X5-V3 IP20 if|IP 21/NEMA1 Kit for|175U3278|
|133|133|133|133|118|118|58|58|58|58|X5-V3 IP20 ef|AHF3 X5||
|171|171|171|171|154|154|77|77|77|77|X6-V3 IP20 if|IP21/NEMA1 Kit for|175U3279|
|204|204|204|204|183|183|87<br>109|87<br>109|87<br>109|87<br>109|X6-V3 IP20 ef|AHF3 X6||
|||||||128|128|128|128||||
|251|251|251|251|231|231|155|155|155|155|X7-V3 IP20 if|IP21/NEMA1 Kit for|175U3281|
|304|304||304||291|197|197|197|197|X7-V3 IP20 ef|AHF3 X7||
||325||325||355||240||240||||
||381||381||380||||||||
|325|480|304|480|291|436|240|296|240|296|X8-V3 IP20 if|IP21/NEMA1 Kit for|175U3282|
|381||325||355||296|366|296|366|X8-V3 IP20 ef|AHF3 X8||
|480||381<br>480||380<br>436|||395||395||||

#### 5.4.1.3 IP21/NEMA 1 Upgrade Kit with Built-in Capacitor Disconnect Circuitry

**NOTICE**

The IP21/NEMA 1 upgrade kits can only be used in combination with AHF revision 3. Contact Danfoss for IP21/NEMA 1 upgrade kits for AHF revision 1 or 2. Refer to _chapter 8 Spare Parts_ for more information on identification of revision number.

<span id="page-47"></span>

**Table 14: Selection Table, Upgrade Kit with Built-in Capacitor Disconnect Circuitry**

|**Valid**|**only for AHF revision**|||**03**<br>**AHF**|**type**|||||**AHF enclosure type**|**IP21/NEMA 1 Kit wit**<br>|**h capacitor dis-**|
|---|---|---|---|---|---|---|---|---|---|---|---|---|
|**380–4**<br>**50 Hz**|**15 V**|**380–4**<br>**60 Hz**|**15 V**|**440–4**<br>**60 Hz**|**80 V**|**600 V**|**60 Hz**|**50**<br>**690 V**|**0–**<br>**50 Hz**||**connect circuitry**||
|**AHF**|**AHF**|**AHF**|**AHF**|**AHF**|**AHF**|**AHF**|**AHF**|**AHF**|**AHF**||**Description**|**Code number**|
|**005**|**010**|**005**|**010**|**005**|**010**|**005**|**010**|**005**|**010**||||
|**[A]**|**[A]**|**[A]**|**[A]**|**[A]**|**[A]**|**[A]**|**[A]**|**[A]**|**[A]**||||
|10|10|10|10|10|10|–|–|–|–|X1-V3 IP20 if|IP21/NEMA 1 Kit for|175U5903|
|14|14|14|14|14|14|||||X1-V3 IP20 ef|AHF3 X1 and con-<br>tactor||
|22|22|22|22|19|19|–|–|–|–|X2-V3 IP20 if|IP21/NEMA1 Kit for|175U5904|
|29|29|29|29|25|25|||||X2-V3 IP20 ef|AHF3 X2 and con-<br>tactor||
|34|34|34|34|31|31|15|15|15|15|X3-V3 IP20 if|IP21/NEMA1 Kit for|175U5905|
|40|40|40|40|36|36|20|20|20|20|X3-V3 IP20 ef|AHF3 X3 and con-||
|55|55|55|55|48|48|24|24|24|24||tactor||
|66|66|66|66|60|60|29|29|29|29|X4-V3 IP20 if|IP21/NEMA1 Kit for|175U5906|
|82|82|82|82|73|73|36|36|36|36|X4-V3 IP20 ef|AHF3 X4 and con-<br>tactor||
|96|96|96|96|95|95|50|50|50|50|X5-V3 IP20 if|IP 21/NEMA1 Kit for|175U5907|
|133|133|133|133|118|118|58|58|58|58|X5-V3 IP20 ef|AHF3 X5 and con-<br>tactor||
|171|171|171|171|154|154|77|77|77|77|X6-V3 IP20 if|IP21/NEMA1 Kit for|175U5908|
|204|204|204|204|183|183|87<br>109<br>128|87<br>109<br>128|87<br>109<br>128|87<br>109<br>128|X6-V3 IP20 ef|AHF3 X6 and con-<br>tactor||
|251|251|251|251|231|231|155|155|155|155|X7-V3 IP20 if|IP21/NEMA1 Kit for|175U5909|
|304|304||304||291|197|197|197|197|X7-V3 IP20 ef|AHF3 X7 and con-||
||325||325||355||240||240||tactor||
||381||381||380||||||||
|325|–|304|–|291|–|240|296|240|240|X8-V3 IP20 if|IP21/NEMA1 Kit for|175U6100|
|381||325<br>381||355<br>380||296|366|296|296|X8-V3 IP20 ef|AHF3 X8 and con-<br>tactor||
|480|480|480|480|436|436|–|395|–|395|X8-V3 IP20 if<br>X8-V3 IP20 ef|IP21/NEMA1 Kit for<br>AHF3 X8 and con-<br>tactor|175U6100|

<span id="page-48"></span>

![](_img/p0048-01.png){width=682px}

**Figure 27: Control Voltage Setting**

![](_img/p0048-03.png){width=696px}

For more details on wiring of capacitor disconnect, refer to 4.2.1.2 <u>Terminals for Capacitor Disconnect.</u>

**Table 15: Control Voltage Setting, IP21/NEMA1 Kit with Contactor**

|**AHF filter type**|**Terminals**|
|---|---|
|**Mains voltage AHF [V]**|**Wire connections to transformer**|
|230|X6–X12|
|380–415|X6–X13|
|440–480|X6–X14|
|500|X6–X14|

<span id="page-49"></span>

VLT® Advanced Harmonic Filter AHF 005/AHF 010 > Design Guide > Selection of Advanced Harmonic Filter

**Table 15: Control Voltage Setting, IP21/NEMA1 Kit with Contactor -** (continued)

|**AHF filter type**|**Terminals**|
|---|---|
|**Mains voltage AHF [V]**|**Wire connections to transformer**|
|525–575|X6–X15|
|600|X6–X16|
|690|X6–X17|

### 5.4.2 Backplate for IP20 and IP21

To avoid false airflow when mounting the filter on rails, order a backplate. For more information, see 7.4.5 <u>Backplate Dimensions.</u> The backplates are valid for filters revisions 1, 2, and 3.

**Table 16: Selection Table, Backplate**

|**Order number**|**Backplate**|
|---|---|
|130B3283|X1|
|130B3284|X2|
|130B3285|X3|
|130B3286|X4|
|130B3287|X5 and X6|
|130B3288|X7 and X8|

<span id="page-50"></span>
