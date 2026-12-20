# 8.6 Cooling and Power Loss

## 8.6.1 Power Losses

### 8.6.1.1 Overview

The frequency converter dissipates heat due to power loss when powered on and running. The main heat dissipating sources are:

- Cooling of power components (IGBTs, SCRs, or rectifiers).

- DC-link inductor (in 6-pulse drives), or LCL filter (in ultra low-harmonic drives)

- DC-link capacitors

- Busbars

The frequency converters can be mounted side by side, and a speed-controlled fan is used for forced cooling.

The power losses of the frequency converter are listed in 8.6.1.2 <u>Power Loss, 6-pulse Frequency Converters</u> and 8.6.1.3 <u>Power Loss, Ultra Low-Harmonic Frequency Converters.  Power loss data at other operating points according to IEC 61800-9-2 is available in MyDrive®</u> [Energy (https://energy.mydrive.danfoss.com/).](https://energy.mydrive.danfoss.com/)

### 8.6.1.2 Power Loss, 6-pulse Frequency Converters

**Table 49: Power Loss by Unit, 6-pulse Frequency Converters**

|**Product code**<sup>(1)</sup>|**Frame**|**Low overload**||**High overload**||
|---|---|---|---|---|---|
|||**Ptyp**<br>(2)(2)**[W]**|**Pmax**<br>(3)(3)**[W]**|**Ptyp**<br>(2)**[W]**|**Pmax**<br>(3)**[W]**|
|3N04-03A0|FA02|38|54|36|48|
||FK03/FB03|44|60|42|53|
|3N04-04A0|FA02|37|61|32|48|
||FK03/FB03|49|73|44|60|
|3N04-05A6|FA02|43|72|36|54|
||FK03/FB03|57|86|49|68|
|3N04-07A2|FA02|52|92|44|72|
||FK03/FB03|66|107|57|86|
|3N04-09A2|FA02|65|127|53|94|
|3N04-09A4|FK03/FB03|76|142|64|108|
|3N04-12A5|FA02|66|152|59|103|
||FK03/FB03|84|179|76|126|
|3N04-16A0|FA02|93|229|75|169|
||FK03/FB03|105|229|91|176|
|3N04-24A0|FA04|123|295|87|182|
||FK03/FB03|142|342|103|213|
|3N04-31A0|FA04|160|384|128|283|
||FK05/FB05|187|432|152|319|
|3N04-38A0|FA04|201|514|165|396|
||FK05/FB05|215|529|179|408|

<span id="page-73"></span>

**Table 49: Power Loss by Unit, 6-pulse Frequency Converters -** (continued)

|**Product code**<sup>(1)</sup>|**Frame**|**Low overload**||**High overload**||
|---|---|---|---|---|---|
|||**Ptyp**<br>(2)(2)**[W]**|**Pmax**<br>(3)(3)**[W]**|**Ptyp**<br>(2)**[W]**|**Pmax**<br>(3)**[W]**|
|3N04-43A0|FA05|219|544|191|452|
|3N04-44A0|FK05/FB05|247|615|214|506|
|3N04-61A0|Fx06|264|608|203|433|
|3N04-73A0|Fx06|314|761|261|602|
|3N04-90A0|Fx07|365|886|307|681|
|3N04-106A|Fx07|429|1062|366|863|
|3N04-147A|Fx08|571|1508|414|991|
|3N04-170A|Fx08|701|1810|608|1514|
|3N04-206A|Fx09|976|2316|827|1867|
|3N04-245A|Fx09|1114|2651|955|2172|
|3N04-302A|Fx09|1369|3438|1118|2658|
|3N04-385A|Fx09|1648|4053|1357|3041|
|3N04-395A|Fx10|1764|4061|1445|3029|
|3N04-480A|Fx10|2117|5123|1732|3969|
|3N04-588A|Fx10|2570|6348|2111|4975|
|3N04-658A|Fx11|3235|7576|2940|6698|
|3N04-736A|Fx11|3578|8553|3242|7539|
|3N04-799A|Fx11|3854|9339|3400|7962|
|3N04-893A|Fx12|4438|10547|4045|9321|
|3N04-1000|Fx12|4869|11823|4357|10207|
|3N04-1120|Fx12|5152|13354|4622|11638|
|3N04-1260|Fx12|5772|15402|5042|12981|

_1) The product code consists of the product type, mains voltage, and current rating code of the model code. For more information, see 12.2.1 Overview._

_2) Absolute power loss at 50% rated output frequency, and 50% of rated current._

_3) Absolute power loss at 100% rated output frequency, and 100% of rated current._

### 8.6.1.3 Power Loss, Ultra Low-Harmonic Frequency Converters

**Table 50: Power Loss by Unit, Ultra Low-Harmonic Frequency Converters**

|**Product code**<sup>(1)</sup>|**Low overload**||**High overload**||
|---|---|---|---|---|
||**Ptyp**<br>(2)(2)**[W]**|**Pmax**<br>(3)(3)**[W]**|**Ptyp**<br>(2)**[W]**|**Pmax**<br>(3)**[W]**|
|3H04-43A0|272|603|241|471|
|3H04-61A0|348|889|272|603|
|3H04-73A0|409|1174|348|889|
|3H04-90A0|471|1387|409|1174|
|3H04-106A|579|1857|471|1387|
|3H04-147A|490|1728|449|1067|

![](../_img/p0073-09.png){width=720px}

<span id="page-74"></span>

**Table 50: Power Loss by Unit, Ultra Low-Harmonic Frequency Converters -** (continued)

|**Product code**<sup>(1)</sup>|**Low overload**||**High overload**||
|---|---|---|---|---|
||**Ptyp**<br>(2)(2)**[W]**|**Pmax**<br>(3)(3)**[W]**|**Ptyp**<br>(2)**[W]**|**Pmax**<br>(3)**[W]**|
|3H04-170A|637|2135|490|1728|
|3H04-206A|770|2967|637|2135|
|3H04-245A|992|3793|770|2967|
|3H04-302A|1230|4863|992|3793|

_1) The product code consists of the product type, mains voltage, and current rating code of the model code. For more information, see 12.2.1 Overview._

_2) Absolute power loss at 50% rated output frequency, and 50% of rated current._

_3) Absolute power loss at 100% rated output frequency, and 100% of rated current._

## 8.6.2 Airflow and Noise Levels

To ensure proper cooling of the drive, proper flow of air is needed. The values state the maximum flow at full fan speed for the respective frames.

During operation, the drive emits noise. The sound pressure level depends on the size of the drive, the actual load, and surrounding conditions. The main source of the noise is the cooling fan of the drive. For Fx09-Fx12 frames airflow data is stated both for the heat sink fan and top or door fan. The heat sink fan is the main fan providing airflow over the heat sink, and the top or door fan provide additional airflow in the control electronics.

Follow local regulations on the working environment and the protection of personnel regarding acoustic noise levels.

**Table 51: Airflow and Noise Levels for IP20/UL Open Type Frames (FA02–FA12)**

|**Frame**|**Airflow (m**<sup>**3**</sup>**/h [cfm**|**])**|**Noise level dB(A)**|||
|---|---|---|---|---|---|
||**Heat sink fan**|**Top/door fan**|**40% fan speed**|**80% fan speed**|**100% fan speed**|
|FA02|50 (29)|–|41|49|52|
|FA04|165 (97)|–|40|55|59|
|FA05|280 (165)|–|46|61|65|
|FA06|280 (165)|–|46|57|62|
|FA07|280 (165)|–|50|64|71|
|FA08|370 (218)|–|54|65|71|
|FA09|638 (375)|150 (88)|63|75|78|
|FA10|638 (375)|150 (88)|57|72|79|
|FA11|994 (585)|660 (390)|61|71|76|
|FA12|1206 (710)|660 (390)|62|74|78|

**Table 52: Airflow and Noise Levels for IP21/UL Type 1 Frames (FK03–FK12)**

|**Frame**|**Airflow (m**<sup>**3**</sup>**/h [cfm**|**])**|**Noise level dB(A)**|||
|---|---|---|---|---|---|
||**Heat sink fan**|**Top/door fan**|**40% fan speed**|**80% fan speed**|**100% fan speed**|
|FK03|68|–|35|49|53|
|FK05|83|–|45|55|59|
|FK06|280 (165)|–|46|57|62|
|FK07|280 (165)|–|50|64|71|

![](../_img/p0074-14.png){width=701px}

<span id="page-75"></span>

**Table 52: Airflow and Noise Levels for IP21/UL Type 1 Frames (FK03–FK12) -** (continued)

|**Frame**|**Airflow (m**<sup>**3**</sup>**/h [cfm**|**])**|**Noise level dB(A)**|||
|---|---|---|---|---|---|
||**Heat sink fan**|**Top/door fan**|**40% fan speed**|**80% fan speed**|**100% fan speed**|
|FK08|370 (218)|–|54|65|71|
|FK09|638 (375)|144 (85)|57|73|77|
|FK10|638 (375)|204 (120)|57|72|79|
|FK11|994 (585)|595 (350)|63|73|79|
|FK12|1206 (710)|1020 (600)|71|75|79|

**Table 53: Airflow and Noise Levels for IP54/UL Type 12 Frames (FB03–FB12)**

|**Frame**|**Airflow (m**<sup>**3**</sup>**/h [cfm**|**])**|**Noise level dB(A)**|||
|---|---|---|---|---|---|
||**Heat sink fan**|**Top/door fan**|**40% fan speed**|**80% fan speed**|**100% fan speed**|
|FB03|68|–|35|49|53|
|FB05|83|–|45|55|59|
|FB06|280 (165)|–|46|57|67|
|FB07|280 (165)|–|50|64|71|
|FB08|370 (218)|–|54|65|71|
|FB09|638 (375)|144 (85)|57|73|77|
|FB10|638 (375)|204 (120)|57|72|79|
|FB11|994 (585)|595 (350)|63|73|79|
|FB12|1206 (710)|1020 (600)|71|75|79|
