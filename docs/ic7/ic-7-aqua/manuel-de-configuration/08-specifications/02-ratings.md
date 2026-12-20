# 8.2 Ratings

## 8.2.1 Overview

The rating tables provide maximum ratings of the frequency converters at 2 overload ratings. Pay attention to the supply voltage range when selecting the correct frequency converter. The overload ratings are:

- Low Overload (LO): Overload capability of 110% for 1 minute every 10 minutes. Typically used where a limited or no overload current is needed, and the maximum ambient temperature for 6-pulse drives is up to 40 °C (104 °F) without derating, or up to 60 °C (40 °F) with derating. For ultra low-harmonic drives, the maximum ambient temperature is up to 40 °C (104 °F) without derating, and up to 50 °C (122 °C) with derating.

- High Overload (HO1): Overload capability of up to 150% for 1 minute every 10 minutes. This mode supports increased current for a shorter time, for example, acceleration of heavier loads and cyclic operations with long cycle times. The maximum ambient temperature for 6-pulse drives is up to 50 °C (122 °F) without derating and up to 60 °C (140 °F) with derating. For ultra low-harmonic drives, the maximum ambient temperature is up to 45 °C (113 °F) without derating, and up to 50 °C (122 °C) with derating.

For more information on the overload modes, see 5.8.1 <u>Load Profile Overview.</u>

Typical motor power ratings are given in kW and HP at defined voltage levels for 4-pole IEC2-rated induction motors.

If operated outside nominal conditions, derating is required. For detailed information on derating, see Derating for Operating Conditions.

The rating tables refer to frequency converters by a product code that consists of the product type, mains voltage code, and current rating code as defined in the model code positions 9–17, for example, ”3N04-12A5”. For more information about the model code, see <u>Model Code.</u>

The input current ratings (ILO-in and IHO1-in) are RMS values. The fundamental input current rating is typically 10% lower.

**Table 7: Abbreviations Used in the Rating Tables**

|**Abbreviation**|**Long form**|**Description**|
|---|---|---|
|I[X]-in<br>(1)(1)|Input current|Rated continuous input current at the selected overload capability|
|I[X]<br>(1)|Rated output current|Rated continuous output current of the selected overload capabil-<br>ity|
|I[X]-OL<br>(1)|Overload current|Overload current (1 minute) available for the selected overload ca-<br>pability|
|Ptyp|Typical power|Typical motor power|

_1) In the ratings tables, [X] is replaced with the relevant overload type abbreviation:_

• . _LO: Low Overload_

• . _HO1: High Overload_

## 8.2.2 Ratings for Frequency Converters with 380–480 V Supply Voltage

The ratings for the frequency converters rated for 380–480 V AC supply are given at 3 different voltage ratings:

- kW at 400 V

- kW at 415 V

- HP at 460 V

<span id="page-43"></span>

##### IMPORTANT:

When selecting the frequency converter, pay attention to both the supply voltage and the overload rating.

**Table 8: Operational Voltage Ranges**

|**Supply voltage**|**Mains voltage in model code**|**Unit voltage class setting**|**Voltage range**<sup>(1)</sup>|
|---|---|---|---|
|380–480 V|04|Low|380–414 V|
|||Medium|415–440 V|
|||High|441–480 V|

_1) Voltage range is selected in parameter_ 2.2.1.1 Unit Voltage Class _, and should be selected according to supply voltage._

## 8.2.3 6-pulse Frequency Converters

### 8.2.3.1 Current and Power Ratings 380–414 V AC

**Table 9: Current and Power Rating 380–414 V AC – Voltage Class: Low (Ptyp in kW at 400 V)**

|**Product**<br>|**Low overl**|**oad**|||**High overl**|**oad**|||**Frame**|
|---|---|---|---|---|---|---|---|---|---|
|**code**<sup>(1)</sup>|**ILO-in [A]**|**IL [A]**|**IL-OL [A]**|**Ptyp [kW]**|**IHO1-in [A]**|**IHO1 [A]**|**IHO1-OL [A]**|**Ptyp [kW]**||
|3N04-01A3|1.3|1.3|1.4|0.37|1.0|0.9|1.4|0.25|FA02, FK03, FB03|
|3N04-01A8|1.7|1.8|2|0.55|1.3|1.3|2.0|0.37|FA02, FK03, FB03|
|3N04-02A4|2.1|2.4|2.6|0.75|1.7|1.8|2.7|0.55|FA02, FK03, FB03|
|3N04-03A0|2.6|3|3.3|1.1|2.0|2.4|3.6|0.75|FA02, FK03, FB03|
|3N04-04A0|3.4|4|4.4|1.5|2.6|3|4.5|1.1|FA02, FK03, FB03|
|3N04-05A6|4.8|5.6|6.2|2.2|3.4|4|6|1.5|FA02, FK03, FB03|
|3N04-07A2|6.4|7.2|7.9|3|4.8|5.6|8.4|2.2|FA02, FK03, FB03|
|3N04-09A2|8.3|9.2|10.1|4|6.4|7.2|10.8|3|FA02, FK03, FB03|
|3N04-09A4|8.3|9.4|10.3|4|6.4|7.2|10.8|3|FA02, FK03, FB03|
|3N04-12A5|11.2|12.5|13.8|5.5|8.3|9.2|13.8|4|FA02, FK03, FB03|
|3N04-16A0|15.1|16|17.6|7.5|11.2|12.5|18.8|5.5|FA02, FK03, FB03|
|3N04-24A0|21.7|24|26.4|11|15|16|24|7.5|FA04, FK03, FB03|
|3N04-31A0|29.2|31|34.1|15|21.7|24|36|11|FA04, FK05, FB05|
|3N04-38A0|35.7|38|41.8|18.5|29.1|31|46.5|15|FA04, FK05, FB05|
|3N04-43A0|42.2|43|47.3|22|35.7|38|57|18.5|FA05, FK05, FB05|
|3N04-44A0|42.2|44|48.4|22|35.7|38|57|18.5|FA05, FK05, FB05|
|3N04-61A0|55.8|61|67|30|41.3|43|69|22|Fx06|
|3N04-73A0|69.7|73|80|37|56.9|61|92|30|Fx06|
|3N04-90A0|82|90|99|45|67.8|73|110|37|Fx07|
|3N04-106A|102|106|117|55|83.6|90|135|45|Fx07|
|3N04-147A|138|147|162|75|102|106|159|55|Fx08|
|3N04-170A|166|170|187|90|139|147|221|75|Fx08|
|3N04-206A|198|206|227|110|164|170|255|90|Fx09|

![](../_img/p0043-10.png){width=720px}

<span id="page-44"></span>

**Table 9: Current and Power Rating 380–414 V AC – Voltage Class: Low (Ptyp in kW at 400 V) -** (continued)

|**Product**<br>|**Low overl**|**oad**|||**High overl**|**oad**|||**Frame**|
|---|---|---|---|---|---|---|---|---|---|
|**code**<sup>(1)</sup>||||||||||
||**ILO-in [A]**|**IL [A]**|**IL-OL [A]**|**Ptyp [kW]**|**IHO1-in [A]**|**IHO1 [A]**|**IHO1-OL [A]**|**Ptyp [kW]**||
|3N04-245A|236|245|270|132|198|206|309|110|Fx09|
|3N04-302A|291|302|332|160|236|245|368|132|Fx09|
|3N04-385A|371|385|424|200|291|302|453|160|Fx09|
|3N04-395A|380|395|435|200|291|302|453|160|Fx10|
|3N04-480A|462|480|528|250|371|385|578|200|Fx10|
|3N04-588A|566|588|647|315|462|480|720|250|Fx10|
|3N04-658A|633|658|724|355|566|588|882|315|Fx11|
|3N04-736A|709|736|810|400|633|658|987|355|Fx11|
|3N04-799A|769|799|879|450|669|695|1043|400|Fx11|
|3N04-893A|860|893|982|500|769|799|1199|450|Fx12|
|3N04-1000|963|1000|1100|560|847|880|1320|500|Fx12|
|3N04-1120|1078|1120|1232|630|963|1000|1500|560|Fx12|
|3N04-1260|1200|1260|1386|710|1059|1100|1650|630|Fx12|

_1) The product code consists of the product type, mains voltage, and current rating codes of the model code. For more information. see 12.2.1 Overview._

### 8.2.3.2 Current and Power Ratings 415–440 V AC

**Table 10: Current and Power Rating 415–440 V AC – Voltage Class: Medium (Ptyp in kW at 415 V)**

|**Product**|**Low overl**|**oad**|||**High overl**|**oad**|||**Frame**|
|---|---|---|---|---|---|---|---|---|---|
|**code**<sup>(1)</sup>|**ILO-in [A]**|**IL [A]**|**IL-OL [A]**|**Ptyp [kW]**|**IHO1-in [A]**|**IHO1 [A]**|**IHO1-OL [A]**|**Ptyp [kW]**||
|3N04-01A3|1.2|1.2|1.3|0.37|1.0|0.8|1.2|0.25|FA02, FK03, FB03|
|3N04-01A8|1.6|1.6|1.8|0.55|1.2|1.2|1.8|0.37|FA02, FK03, FB03|
|3N04-02A4|2|2.1|2.3|0.75|1.6|1.6|2.4|0.55|FA02, FK03, FB03|
|3N04-03A0|2.4|2.7|3|1.1|2.0|2.1|3.2|0.75|FA02, FK03, FB03|
|3N04-04A0|3.1|3.4|3.7|1.5|2.4|2.7|4.1|1.1|FA02, FK03, FB03|
|3N04-05A6|4.4|4.8|5.3|2.2|3.1|3.4|5.1|1.5|FA02, FK03, FB03|
|3N04-07A2|5.8|6.3|6.9|3|4.4|4.8|7.2|2.2|FA02, FK03, FB03|
|3N04-09A2<br>3N04-09A4|7.6|8.2|9|4|5.8|6.3|9.5|3|FA02, FK03, FB03|
|3N04-12A5|10.3|11|12.1|5.5|7.6|8.2|12.3|4|FA02, FK03, FB03|
|3N04-16A0|13.8|14.5|16|7.5|10.3|11|16.5|5.5|FA02, FK03, FB03|
|3N04-24A0|19.8|21|23.1|11|13.7|14.5|21.8|7.5|FA04, FK03, FB03|
|3N04-31A0|26.6|27|29.7|15|19.8|21|31.5|11|FA04, FK05, FB05|
|3N04-38A0|32.6|34|37.4|18.5|26.6|27|40.5|15|FA04, FK05, FB05|
|3N04-43A0<br>3N04-44A0|38.5|40|44|22|32.6|34|51|18.5|FA05, FK05, FB05|
|3N04-61A0|51.4|55|61|30|38.1|40|60|22|Fx06|

![](../_img/p0044-07.png){width=701px}

<span id="page-45"></span>

**Table 10: Current and Power Rating 415–440 V AC – Voltage Class: Medium (Ptyp in kW at 415 V) -** (continued)

|**Product**<br>|**Low overl**|**oad**|||**High overl**|**oad**|||**Frame**|
|---|---|---|---|---|---|---|---|---|---|
|**code**<sup>(1)</sup>|**ILO-in [A]**|**IL [A]**|**IL-OL [A]**|**Ptyp [kW]**|**IHO1-in [A]**|**IHO1 [A]**|**IHO1-OL [A]**|**Ptyp [kW]**||
|3N04-73A0|63.7|66|73|37|52|55|83|30|Fx06|
|3N04-90A0|75.5|81|89|45|62.5|66|99|37|Fx07|
|3N04-106A|93.7|96|106|55|77|81|122|45|Fx07|
|3N04-147A|127|133|146|75|93.7|96|144|55|Fx08|
|3N04-170A|152|156|172|90|127|133|200|75|Fx08|
|3N04-206A|189|196|216|110|160|166|249|90|Fx09|
|3N04-245A|231|240|264|132|189|196|294|110|Fx09|
|3N04-302A|291|302|332|160|231|240|360|132|Fx09|
|3N04-385A|350|364|400|200|291|302|453|160|Fx09|
|3N04-395A|350|364|400|200|291|302|453|160|Fx10|
|3N04-480A|439|456|502|250|350|364|546|200|Fx10|
|3N04-588A|501|520|572|315|439|456|684|250|Fx10|
|3N04-658A|568|590|649|355|501|520|780|315|Fx11|
|3N04-736A|633|658|724|400|568|590|885|355|Fx11|
|3N04-799A|703|730|803|450|629|653|980|400|Fx11|
|3N04-893A|755|784|862|500|674|700|1050|450|Fx12|
|3N04-1000|863|896|986|560|755|784|1176|500|Fx12|
|3N04-1120|990|1028|1131|630|850|896|1344|560|Fx12|
|3N04-1260|1107|1150|1265|710|990|1028|1542|630|Fx12|

_1) The product code consists of the product type, mains voltage, and current rating codes of the model code. For more information, see 12.2.1 Overview._

### 8.2.3.3 Current and Power Ratings 441–480 V AC

**Table 11: Current and Power Rating 441–480 V AC – Voltage Class: High (Ptyp in HP at 460 V)**

|**Product**<br>|**Low overl**|**oad**|||**High overl**|**oad**|||**Frame**|
|---|---|---|---|---|---|---|---|---|---|
|**code**<sup>(1)</sup>||||||||||
||**ILO-in [A]**|**IL [A]**|**IL-OL [A]**|**Ptyp [HP]**|**IHO1-in [A]**|**IHO1 [A]**|**IHO1-OL [A]**|**Ptyp [HP]**||
|3N04-01A3|1.2|1.2|1.3|0.5|0.9|0.8|1.2|0.33|FA02, FK03, FB03|
|3N04-01A8|1.5|1.6|1.8|0.75|1.1|1.2|1.8|0.5|FA02, FK03, FB03|
|3N04-02A4|1.9|2.1|2.3|1|1.5|1.6|2.4|0.75|FA02, FK03, FB03|
|3N04-03A0|2.2|2.7|3.0|1.5|1.9|2.1|3.2|1|FA02, FK03, FB03|
|3N04-04A0|2.9|3.4|3.7|2|2.2|2.7|4.1|1.5|FA02, FK03, FB03|
|3N04-05A6|4.1|4.8|5.3|3|2.9|3.4|5.1|2|FA02, FK03, FB03|
|3N04-07A2|5.5|6.3|6.9|4|4.1|4.8|7.2|3|FA02, FK03, FB03|
|3N04-09A2<br>3N04-09A4|7.2|8.2|9.0|5|5.5|6.3|9.5|4|FA02, FK03, FB03|
|3N04-12A5|9.7|11.0|12.1|7.5|7.2|8.2|12.3|5|FA02, FK03, FB03|
|3N04-16A0|13.0|14.5|16.0|10|9.7|11.0|16.5|7.5|FA02, FK03, FB03|

<span id="page-46"></span>

**Table 11: Current and Power Rating 441–480 V AC – Voltage Class: High (Ptyp in HP at 460 V) -** (continued)

|**Product**<br>|**Low overl**|**oad**|||**High overl**|**oad**|||**Frame**|
|---|---|---|---|---|---|---|---|---|---|
|**code**<sup>(1)</sup>|**ILO-in [A]**|**IL [A]**|**IL-OL [A]**|**Ptyp [HP]**|**IHO1-in [A]**|**IHO1 [A]**|**IHO1-OL [A]**|**Ptyp [HP]**||
|3N04-24A0|18.6|21|23.1|15|12.9|14.5|21.8|10|FA04, FK03, FB03|
|3N04-31A0|25.1|27|29.7|20|18.6|21|31.5|15|FA04, FK05, FB05|
|3N04-38A0|30.7|34|37.4|25|25.1|27|40.5|20|FA04, FK05, FB05|
|3N04-43A0<br>3N04-44A0|36.3|40|44|30|30.7|34|51|25|FA05, FK05, FB05|
|3N04-61A0|49.4|55|61|40|36.5|40|60|30|Fx06|
|3N04-73A0|61.2|66|73|50|49.9|55|83|40|Fx06|
|3N04-90A0|71.9|81|89|60|59.4|66|99|50|Fx07|
|3N04-106A|90.0|96|106|75|73.9|81|122|60|Fx07|
|3N04-147A|123|133|146|100|90.8|96|144|75|Fx08|
|3N04-170A|147|156|172|125|123|133|200|100|Fx08|
|3N04-206A|189|196|216|150|160|166|249|125|Fx09|
|3N04-245A|231|240|264|200|189|196|294|150|Fx09|
|3N04-302A|291|302|332|250|231|240|360|200|Fx09|
|3N04-385A|350|364|400|300|291|302|453|250|Fx09|
|3N04-395A|350|364|400|300|291|302|453|250|Fx10|
|3N04-480A|439|456|502|350|350|364|546|300|Fx10|
|3N04-588A|501|520|572|450|439|456|684|350|Fx10|
|3N04-658A|568|590|649|500|501|520|780|450|Fx11|
|3N04-736A|633|658|724|550|568|590|885|500|Fx11|
|3N04-799A|703|730|803|600|629|653|980|550|Fx11|
|3N04-893A|755|784|862|650|674|700|1050|550|Fx12|
|3N04-1000|863|896|986|750|755|784|1176|650|Fx12|
|3N04-1120|990|1028|1131|850|863|896|1344|750|Fx12|
|3N04-1260|1107|1150|1265|950|990|1028|1542|850|Fx12|

_1) The product code consists of the product type, mains voltage, and current rating codes of the model code. For more information, see 12.2.1 Overview._

## 8.2.4 Ultra Low-Harmonic Frequency Converters

### 8.2.4.1 Current and Power Ratings 380–414 V AC

**Table 12: Current and Power Rating 380–414 V AC – Voltage Class: Low (Ptyp in kW at 400 V)**

|**Product**<br>**code**<sup>(1)</sup>|**Low overl**<br>**ILO-in [A]**|**oad**<br>**IL [A]**|**IL-OL [A]**|**Ptyp [kW]**|**High overl**<br>**IHO1-in [A]**|**oad**<br>**IHO1 [A]**|**IHO1-OL [A]**|**Ptyp [kW]**|**Frame**|
|---|---|---|---|---|---|---|---|---|---|
|3H04-43A0|37|43|47|22|31|38|57|18.5|Fx07|
|3H04-61A0|50|61|67|30|37|43|65|22|Fx07|
|3H04-73A0|62|73|80|37|50|61|92|30|Fx07|

![](../_img/p0046-08.png){width=701px}

<span id="page-47"></span>

**Table 12: Current and Power Rating 380–414 V AC – Voltage Class: Low (Ptyp in kW at 400 V) -** (continued)

|**Product**<br>|**Low overl**|**oad**|||**High overl**|**oad**|||**Frame**|
|---|---|---|---|---|---|---|---|---|---|
|**code**<sup>(1)</sup>|**ILO-in [A]**|**IL [A]**|**IL-OL [A]**|**Ptyp [kW]**|**IHO1-in [A]**|**IHO1 [A]**|**IHO1-OL [A]**|**Ptyp [kW]**||
|3H04-90A0|76|90|99|45|62|73|110|37|Fx07|
|3H04-106A|92|106|117|55|76|90|135|45|Fx07|
|3H04-147A|121|147|162|75|88|106|159|55|Fx10b|
|3H04-170A|145|170|187|90|121|147|221|75|Fx10b|
|3H04-206A|177|206|227|110|145|170|255|90|Fx10b|
|3H04-245A|212|245|270|132|177|206|309|110|Fx10b|
|3H04-302A|257|302|332|160|212|245|368|132|Fx10b|

_1) The product code consists of the product type, mains voltage, and current rating codes of the model code. For more information, see 12.2.1 Overview._

### 8.2.4.2 Current and Power Ratings 415–440 V AC

**Table 13: Current and Power Rating 415–440 V AC – Voltage Class: Medium (Ptyp in kW at 415 V)**

|**Product code**|**Low overl**|**oad**|||**High overl**|**oad**|||**Frame**|
|---|---|---|---|---|---|---|---|---|---|
||**ILO-in [A]**|**IL [A]**|**IL-OL [A]**|**Ptyp [kW]**|**IHO1-in [A]**|**IHO1 [A]**|**IHO1-OL [A]**|**Ptyp [kW]**||
|3H04-43A0|35|40|44|22|28|34|51|18.5|Fx07|
|3H04-61A0|48|55|61|30|35|40|60|22|Fx07|
|3H04-73A0|59|66|73|37|48|55|83|30|Fx07|
|3H04-90A0|72|81|89|45|56|66|99|37|Fx07|
|3H04-106A|88|96|106|55|72|81|122|45|Fx07|
|3H04-147A|121|132|145|75|84|96|144|55|Fx10b|
|3H04-170A|145|166|183|90|121|132|198|75|Fx10b|
|3H04-206A|177|196|216|110|145|166|249|90|Fx10b|
|3H04-245A|212|240|264|132|177|206|309|110|Fx10b|
|3H04-302A|257|295|325|160|212|245|368|132|Fx10b|

_1) The product code consists of the product type, mains voltage, and current rating codes of the model code. For more information, see 12.2.1 Overview._

### 8.2.4.3 Current and Power Ratings 441–480 V AC

**Table 14: Current and Power Rating 441–480 V AC – Voltage Class: High (Ptyp in HP at 460 V)**

|**Product code**|**Low overl**|**oad**|||**High overl**|**oad**|||**Frame**|
|---|---|---|---|---|---|---|---|---|---|
||**ILO-in [A]**|**IL [A]**|**IL-OL [A]**|**Ptyp [HP]**|**IHO1-in [A]**|**IHO1 [A]**|**IHO1-OL [A]**|**Ptyp [HP]**||
|3H04-43A0|30|40|44|30|25|34|51|25|Fx07|
|3H04-61A0|41|55|61|40|30|40|60|30|Fx07|
|3H04-73A0|50|66|73|50|41|55|83|40|Fx07|
|3H04-90A0|61|81|89|60|50|66|99|50|Fx07|
|3H04-106A|75|96|106|75|61|81|106|60|Fx07|
|3H04-147A|101|132|145|100|75|96|144|75|Fx10b|
|3H04-170A|125|166|183|125|101|132|198|100|Fx10b|

![](../_img/p0047-11.png){width=720px}

<span id="page-48"></span>

**Table 14: Current and Power Rating 441–480 V AC – Voltage Class: High (Ptyp in HP at 460 V) -** (continued)

|**Product code**|**Low overl**|**oad**|||**High overl**|**oad**|||**Frame**|
|---|---|---|---|---|---|---|---|---|---|
||**ILO-in [A]**|**IL [A]**|**IL-OL [A]**|**Ptyp [HP]**|**IHO1-in [A]**|**IHO1 [A]**|**IHO1-OL [A]**|**Ptyp [HP]**||
|3H04-206A|150|196|216|150|125|166|249|125|Fx10b|
|3H04-245A|200|240|264|200|150|206|309|150|Fx10b|
|3H04-302A|251|295|325|250|200|245|368|200|Fx10b|

_1) The product code consists of the product type, mains voltage, and current rating codes of the model code. For more information, see 12.2.1 Overview._
