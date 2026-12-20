# 8.2 Valeurs nominales

## 8.2.1 Vue d’ensemble

Les tableaux de valeurs nominales fournissent les valeurs nominales maximales des variateurs de fréquence à trois surcharges nominales. Faire attention à la plage de tension d’alimentation lors de la sélection du variateur de fréquence approprié. Les surcharges nominales sont :

- Surcharge faible (LO) : Capacité de surcharge de 110 % pendant 1 minute toutes les 10 minutes. Généralement utilisée lorsqu’un courant de surcharge limité ou nul est nécessaire.

- Surcharge élevée (HO1) : Capacité de surcharge allant jusqu’à 160 % pendant 1 minute toutes les 10 minutes. Ce mode prend en charge l’augmentation du courant pendant une durée plus courte, par exemple lors de l’accélération de charges plus lourdes et des opérations cycliques avec de longs temps de cycle.

- Surcharge élevée avec usage intensif (HO2) : Capacité de surcharge allant jusqu’à 160 % pendant 1 minute toutes les 5 minutes. Ce mode prend en charge les opérations avec des opérations cycliques accrues.

Pour plus d’informations sur les modes de surcharge, voir 5.6.1 <u>Vue d’ensemble du profil de charge.</u>

Les dimensionnements puissance du moteur types sont indiqués en kW et HP à des niveaux de tension définis pour les moteurs à induction à 4 pôles conformes à CEI2.

En cas de fonctionnement en dehors des conditions nominales, un déclassement est nécessaire. Pour plus d’informations sur le déclassement, voir 10.6.1 <u>Vue d’ensemble du déclassement en fonction des conditions de fonctionnement.</u>

Les tableaux de valeurs nominales font référence aux variateurs de fréquence par un code produit composé du code de tension réseau et du code de courant nominal tels que définis dans les positions de code du modèle 11-17, par exemple « 05-12A5 ». Pour plus d’informations sur le code du modèle, voir 12.2.1 <u>Vue d’ensemble.</u>

Les courants d’entrée nominaux (IL-in, IHO1-in et IHO2-in ) sont des valeurs RMS. Le courant d’entrée nominal fondamental est généralement inférieur de 10 %.

**Tableau 9: Abréviations utilisées dans les tableaux des valeurs nominales**

|**Abréviation**|**Forme longue**|**Description**|
|---|---|---|
|I[X]-in<br>(1)(1)|Courant d’entrée|Courant d’entrée continu nominal à la capacité de surcharge sélec-<br>tionnée|
|I[X]<br>(1)|Courant nominal de sortie|Courant de sortie continu nominal de la capacité de surcharge sé-<br>lectionnée|
|I[X]-OL<br>(1)|Courant de surcharge|Courant de surcharge (1 min) disponible pour la capacité de sur-<br>charge sélectionnée|
|Ptyp|Puissance type|Puissance du moteur type|

_1) Dans les tableaux des valeurs nominales, [X] est remplacé par l’abréviation du type de surcharge correspondant :_

• . _L : Surcharge faible_

• . _HO1 : Surcharge élevée_

• . _HO2 : Surcharge élevée – usage intensif_

<span id="page-50"></span>

## 8.2.2 Valeurs nominales pour les variateurs de fréquence avec une tension d’alimentation de 380-500 V

Les valeurs nominales des variateurs de fréquence pour une alimentation 380-500 V CA sont données à trois tensions nominales différentes :

- kW à 400 V

- HP à 460 V

- kW à 500 V

|**REMARQUE**|
|---|

- Lors de la sélection du variateur de fréquence, faire attention à la tension d’alimentation et à la surcharge nominale.

- La plage de tension est sélectionnée au paramètre 2.2.1.1 Classe de tension de l’unité et doit être sélectionnée en fonction de la tension d’alimentation.

**Tableau 10: Plage de tensions de fonctionnement**

|**Tension d’alimentation**|**Tension réseau dans le code du**|**Réglage de la classe de tension**|**Plage de tension**|
|---|---|---|---|
||**modèle**|**de l’unité**||
|380-500 V|05|Basse|380-440 V|
|||Moyenne|441-480 V|
|||Haute|481-500 V|

## 8.2.3 Courant nominal et dimensionnement puissance 380-440 V CA

**Tableau 11: Courant nominal et dimensionnement puissance 380-440 V CA – Classe de tension : Basse (Ptyp en kW à 400 V)**

|**Code**<br>**produit**<sup>(1)(1)</sup>|**Surchar**|**ge faible**|||**Surchar**|**ge élevée**|||**Surchar**|**ge élevée**|**, usage in**|**tensif**|**Châssis**|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
||**IL-in [A]**|**IL [A]**|**IL-OL [A]**|**Ptyp**<br>**[kW]**|**IHO1-in**<br>**[A]**|**IHO1 [A]**|**IHO1-OL**<br>**[A]**|**Ptyp**<br>**[kW]**|**IHO2-in**<br>**[A]**|**IHO2 [A]**|**IHO2-OL**<br>**[A]**|**Ptyp**<br>**[kW]**||
|05-01A3|1,1|1,3|1,4|0,37|1,1|1,3|2,1|0,37|0,8|0,9|1,4|0,25|Fx02|
|05-01A8|1,5|1,8|2,0|0,55|1,5|1,8|2,9|0,55|1,0|1,3|2,1|0,37|Fx02|
|05-02A4|2,0|2,4|2,6|0,75|2,0|2,4|3,8|0,75|1,5|1,8|2,9|0,55|Fx02|
|05-03A0|2,6|3,0|3,3|1,1|2,6|3,0|4,8|1,1|2,0|2,4|3,8|0,75|Fx02|
|05-04A0|3,5|4,0|4,4|1,5|3,5|4,0|6,4|1,5|2,6|3,4|5,4|1,1|Fx02|
|05-05A6|5,0|5,6|6,2|2,2|5,0|5,6|9,0|2,2|3,5|4,3|6,9|1,5|Fx02|
|05-07A2|6,5|7,2|7,9|3,0|6,5|7,2|11,5|3,0|5,0|5,6|9,0|2,2|Fx02|
|05-09A2|8,5|9,2|10,1|4,0|8,5|9,2|14,7|4,0|6,5|8,0|12,8|3,0|Fx02|
|05-12A5|11,2|12,5|13,8|5,5|11,2|12,5|20,0|5,5|8,5|10,0|16,0|4,0|Fx02|
|05-16A0|15,3|16,0|17,6|7,5|15,3|16,0|25,6|7,5|11,2|13,0|20,8|5,5|Fx03|
|05-24A0|22|24|26|11|22|24|38|11|15,0|17,0|27|7,5|Fx04|
|05-31A0|30|31|34|15|30|31|50|15|22|25|40|11|Fx04|
|05-38A0|36|38|42|18,5|36|38|57|18,5|30|32|51,2|15|Fx05|
|05-43A0|43|43|47|22|43|43|65|22|36|38|60,8|18,5|Fx05|

![](../_img/p0050-14.png){width=703px}

<span id="page-51"></span>

**Tableau 11: Courant nominal et dimensionnement puissance 380-440 V CA – Classe de tension : Basse (Ptyp en kW à 400 V) - (suite)**

|**Code**<br>**produit**<sup>(1)(1)</sup>|**Surchar**|**ge faible**|||**Surchar**|**ge élevée**|||**Surchar**|**ge élevée**|**, usage in**|**tensif**|**Châssis**|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
||**IL-in [A]**|**IL [A]**|**IL-OL [A]**|**Ptyp**<br>**[kW]**|**IHO1-in**<br>**[A]**|**IHO1 [A]**|**IHO1-OL**<br>**[A]**|**Ptyp**<br>**[kW]**|**IHO2-in**<br>**[A]**|**IHO2 [A]**|**IHO2-OL**<br>**[A]**|**Ptyp**<br>**[kW]**||
|05-61A0|57|61|67|30|57|61|92|30|43|46|69|22|Fx06|
|05-73A0|70|73|80|37|70|73|110|37|57|61|92|30|Fx06|
|05-90A0|85|90|99|45|85|90|135|45|70|73|110|37|Fx07|
|05-106A|103|106|117|55|103|106|159|55|85|90|135|45|Fx07|
|05-147A|139|147|162|75|139|147|221|75|103|106|159|55|Fx08|
|05-170A|167|170|187|90|167|170|255|90|139|147|221|75|Fx08|
|05-206A|198|206|227|110|164|170|255|90|142|147|221|75|Fx09|
|05-245A|236|245|270|132|198|206|309|110|164|170|255|90|Fx09|
|05-302A|291|302|332|160|236|245|368|132|198|206|309|110|Fx09|
|05-385A|371|385|424|200|291|302|453|160|236|245|368|132|Fx09|
|05-395A|380|395|435|200|291|302|453|160|236|245|368|132|Fx10|
|05-480A|462|480|528|250|371|385|578|200|291|302|453|160|Fx10|
|05-588A|566|588|647|315|462|480|720|250|371|385|578|200|Fx10|
|05-658A|633|658|724|355|566|588|882|315|462|480|720|250|Fx11|
|05-736A|709|736|810|400|633|658|987|355|566|588|882|315|Fx11|
|05-799A|769|799|879|450|669|695|1043|400|633|658|987|355|Fx11|
|05-893A|860|893|982|500|769|799|1199|450|709|736|1104|400|Fx12|
|05-1 000|963|1000|1100|560|847|880|1320|500|769|799|1199|450|Fx12|
|05-1 120|1078|1120|1232|630|963|1000|1500|560|860|893|1340|500|Fx12|
|05-1 260|1200|1260|1386|710|1059|1100|1650|630|963|1000|1500|560|Fx12|

_1) Le code produit se compose du code de tension réseau et du code de courant nominal du code du modèle. Pour plus d’informations, voir 12.2.1 Vue d’ensemble._

## 8.2.4 Courant nominal et dimensionnement puissance 441-480 V CA

**Tableau 12: Courant nominal et dimensionnement puissance 441-480 V CA – Classe de tension : Moyenne (Ptyp en HP à 460 V)**

|**Code**|**Surchar**|**ge faible**|||**Surchar**|**ge élevée**|||**Surchar**|**ge élevée**|**, usage in**|**tensif**|**Châssis**|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|**produit**<sup>(1)(1)</sup>|**IL-in [A]**|**IL [A]**|**IL-OL [A]**|**Ptyp**|**IHO1-in**|**IHO1 [A]**|**IHO1-OL**|**Ptyp**|**IHO2-in**|**IHO2 [A]**|**IHO2-OL**|**Ptyp**||
|||||**[HP]**|**[A]**||**[A]**|**[HP]**|**[A]**||**[A]**|**[HP]**||
|05-01A3|0,9|1,2|1,3|0,5|0,9|1,2|1,9|0,5|0,7|0,8|1,3|0,33|Fx02|
|05-01A8|1,3|1,6|1,8|0,75|1,3|1,6|2,6|0,75|0,9|1,1|1,8|0,5|Fx02|
|05-02A4|1,8|2,1|2,3|1|1,8|2,1|3,4|1|1,3|1,6|2,6|0,75|Fx02|
|05-03A0|2,3|2,7|3,0|1,5|2,3|2,7|4,3|1,5|1,8|2,1|3,4|1|Fx02|
|05-04A0|3,1|3,4|3,7|2|3,1|3,4|5,4|2|2,3|3,0|4,8|1,5|Fx02|
|05-05A6|4,3|4,8|5,3|3|4,3|4,8|7,7|3|3,1|3,4|5,4|2|Fx02|
|05-07A2|5,7|6,3|6,9|4|5,7|6,3|10,1|4|4,3|4,8|7,7|3|Fx02|

![](../_img/p0051-07.png){width=702px}

<span id="page-52"></span>

**Tableau 12: Courant nominal et dimensionnement puissance 441-480 V CA – Classe de tension : Moyenne (Ptyp en HP à 460 V) - (suite)**

|**Code**<br>|**Surchar**|**ge faible**|||**Surcha**|**rge élevée**|||**Surcha**|**rge élevée**|**, usage i**|**ntensif**|**Châssis**|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|**produit**<sup>(1)(1)</sup>|**IL-in [A]**|**IL [A]**|**IL-OL [A]**|**Ptyp**<br>**[HP]**|**IHO1-in**<br>**[A]**|**IHO1 [A]**|**IHO1-OL**<br>**[A]**|**Ptyp**<br>**[HP]**|**IHO2-in**<br>**[A]**|**IHO2 [A]**|**IHO2-OL**<br>**[A]**|**Ptyp**<br>**[HP]**||
|05-09A2|7,4|8,2|9,0|5|7,4|8,2|13,1|5|5,7|6,3|10,1|4|Fx02|
|05-12A5|9,8|11,0|12,1|7,5|9,8|11,0|17,6|7,5|7,4|7,6|12,2|5|Fx02|
|05-16A0|13,4|14,5|16,0|10|13,4|14,5|23,2|10|9,8|11,0|17,6|7,5|Fx03|
|05-24A0|20|21|23|15|20|21|34|15|13,0|14,5|23|10|Fx04|
|05-31A0|26|27|30|20|26|27|43|20|20|21|34|15|Fx04|
|05-38A0|31|34|37|25|31|34|51|25|26|27|41|20|Fx05|
|05-43A0|37|40|44|30|37|40|60|30|31|34|51|25|Fx05|
|05-61A0|50|55|61|40|50|55|83|40|37|40|60|30|Fx06|
|05-73A0|61|66|73|50|61|66|99|50|50|55|83|40|Fx06|
|05-90A0|74|81|89|60|74|81|122|60|61|66|99|50|Fx07|
|05-106A|90|96|106|75|90|96|144|75|74|81|122|60|Fx07|
|05-147A|122|133|146|100|122|133|200|100|90|96|144|75|Fx08|
|05-170A|145|156|172|125|145|156|234|125|122|133|200|100|Fx08|
|05-206A|189|196|216|150|160|166|249|125|150|156|234|125|Fx09|
|05-245A|231|240|264|200|189|196|294|150|160|166|249|125|Fx09|
|05-302A|291|302|332|250|231|240|360|200|189|196|294|150|Fx09|
|05-385A|350|364|400|300|291|302|453|250|231|240|360|200|Fx09|
|05-395A|350|364|400|300|291|302|453|250|231|240|360|200|Fx10|
|05-480A|439|456|502|350|350|364|546|300|291|302|453|250|Fx10|
|05-588A|501|520|572|450|439|456|684|350|350|364|546|300|Fx10|
|05-658A|568|590|649|500|501|520|780|450|439|456|684|350|Fx11|
|05-736A|633|658|724|550|568|590|885|500|501|520|780|450|Fx11|
|05-799A|703|730|803|600|629|653|980|550|568|590|885|500|Fx11|
|05-893A|755|784|862|650|674|700|1050|550|629|653|980|550|Fx12|
|05-1 000|863|896|986|750|755|784|1176|650|674|700|1050|550|Fx12|
|05-1 120|990|1028|1131|850|863|896|1344|750|755|784|1176|650|Fx12|
|05-1 260|1107|1150|1265|950|990|1028|1542|850|863|896|1344|750|Fx12|

<span id="page-53"></span>

## 8.2.5 Courant nominal et dimensionnement puissance 481-500 V CA

**Tableau 13: Courant nominal et dimensionnement puissance 481-500 V CA – Classe de tension : Élevée (Ptyp en kW à 500 V)**

|**Code**<br>|**Surchar**|**ge faible**|||**Surcha**|**rge élevée**|||**Surcha**|**rge élevée**|**, usage i**|**ntensif**|**Châssis**|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|**produit**<sup>(1)(1)</sup>|**IL-in [A]**|**IL [A]**|**IL-OL [A]**|**Ptyp**<br>**[kW]**|**IHO1-in**<br>**[A]**|**IHO1 [A]**|**IHO1-OL**<br>**[A]**|**Ptyp**<br>**[kW]**|**IHO2-in**<br>**[A]**|**IHO2 [A]**|**IHO2-OL**<br>**[A]**|**Ptyp**<br>**[kW]**||
|05-01A3|0,9|1,2|1,3|0,37|0,9|1,2|1,9|0,37|0,5|0,8|1,3|0,25|Fx02|
|05-01A8|1,2|1,6|1,8|0,55|1,2|1,6|2,6|0,55|0,8|1,1|1,8|0,37|Fx02|
|05-02A4|1,6|2,1|2,3|0,75|1,6|2,1|3,4|0,75|1,2|1,6|2,6|0,55|Fx02|
|05-03A0|2,1|2,7|3,0|1,1|2,1|2,7|4,3|1,1|1,4|2,1|3,4|0,75|Fx02|
|05-04A0|2,8|3,4|3,7|1,5|2,8|3,4|5,4|1,5|2,1|3,0|4,8|1,1|Fx02|
|05-05A6|4,0|4,8|5,3|2,2|4,0|4,8|7,7|2,2|2,8|3,4|5,4|1,5|Fx02|
|05-07A2|5,2|6,3|6,9|3,0|5,2|6,3|10,1|3,0|4,0|4,8|7,7|2,2|Fx02|
|05-09A2|6,8|8,2|9,0|4,0|6,8|8,2|13,1|4,0|5,2|6,3|10,1|3,0|Fx02|
|05-12A5|9,0|11,0|12,1|5,5|9,0|11,0|17,6|5,5|6,8|7,6|12,2|4,0|Fx02|
|05-16A0|12,3|14,5|16,0|7,5|12,3|14,5|23,2|7,5|9,0|11,0|17,6|5,5|Fx03|
|05-24A0|18,0|21|23|11|18,0|21|34|11|12,0|14,5|23|7,5|Fx04|
|05-31A0|24|27|30|15|24|27|43|15|18,0|21|34|11|Fx04|
|05-38A0|29|34|37|18,5|29|34|51|18,5|24|27|41|15|Fx05|
|05-43A0|34|40|44|22|34|40|60|22|29|34|51|18,5|Fx05|
|05-61A0|46|55|61|30|46|55|83|30|34|40|60|22|Fx06|
|05-73A0|56|66|73|37|46|66|99|37|46|55|83|30|Fx06|
|05-90A0|68|81|89|45|68|81|122|45|56|66|99|37|Fx07|
|05-106A|82|96|106|55|82|96|144|55|68|81|122|45|Fx07|
|05-147A|111|133|146|75|111|133|200|75|90|96|144|55|Fx08|
|05-170A|133|156|172|90|133|156|234|90|82|133|200|75|Fx08|
|05-206A|189|196|216|132|160|166|249|110|150|156|234|90|Fx09|
|05-245A|231|240|264|160|189|196|294|132|160|166|249|110|Fx09|
|05-302A|291|302|332|200|231|240|360|160|189|196|294|132|Fx09|
|05-385A|350|364|400|250|291|302|453|200|231|240|360|160|Fx09|
|05-395A|350|364|400|250|291|302|453|200|231|240|360|160|Fx10|
|05-480A|439|456|502|315|350|364|546|250|291|302|453|200|Fx10|
|05-588A|501|520|572|355|439|456|684|315|350|364|546|250|Fx10|
|05-658A|568|590|649|400|501|520|780|355|439|456|684|315|Fx11|
|05-736A|633|658|724|450|568|590|885|400|501|520|780|355|Fx11|
|05-799A|703|730|803|500|629|653|980|450|568|590|885|400|Fx11|
|05-893A|755|784|862|560|674|700|1050|500|629|653|980|450|Fx12|
|05-1 000|863|896|986|630|755|784|1176|560|674|700|1050|500|Fx12|

<span id="page-54"></span>

**Tableau 13: Courant nominal et dimensionnement puissance 481-500 V CA – Classe de tension : Élevée (Ptyp en kW à 500 V) - (suite)**

|**Code**|**Surchar**|**ge faible**|||**Surchar**|**ge élevée**|||**Surchar**|**ge élevée**|**, usage in**|**tensif**|**Châssis**|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|**produit**<sup>(1)(1)</sup>|**IL-in [A]**|**IL [A]**|**IL-OL [A]**|**Ptyp**|**IHO1-in**|**IHO1 [A]**|**IHO1-OL**|**Ptyp**|**IHO2-in**|**IHO2 [A]**|**IHO2-OL**|**Ptyp**||
|||||**[kW]**|**[A]**||**[A]**|**[kW]**|**[A]**||**[A]**|**[kW]**||
|05-1 120|990|1028|1131|710|863|896|1344|630|755|784|1176|560|Fx12|
|05-1 260|1107|1150|1265|800|990|1028|1542|710|863|896|1344|630|Fx12|

_1) Le code produit se compose du code de tension réseau et du code de courant nominal du code du modèle. Pour plus d’informations, voir 12.2.1 Vue d’ensemble._

## 8.2.6 Valeurs nominales du frein 380-500 V CA

Les valeurs nominales du frein spécifiées au Tableau 14 se rapportent aux capacités de freinage du variateur.

**Tableau 14: Valeurs nominales du frein à 380-500 V CA**

|**Code**<br>|**Surcharge**|**faible**<sup>(2)(2)</sup>||**Surcharge**|**élevée**||**Surcharge**|**élevée, usa**|**ge intensif**|**Châssis**|
|---|---|---|---|---|---|---|---|---|---|---|
|**produit**<sup>(1)(1)</sup>|**Ptyp [kW]**|**Freinage**<br>**continu**|**Freinage**<br>**cyclique**|**Ptyp [kW]**|**Freinage**<br>**continu**|**Freinage**<br>**cyclique**|**Ptyp [kW]**|**Freinage**<br>**continu**|**Freinage**<br>**cyclique**||
|05-01A3|0,37|100 %|110 %|0,37|100 %|160 %|0,25|100 %|160 %|Fx02|
|05-01A8|0,55|100 %|110 %|0,55|100 %|160 %|0,37|100 %|160 %|Fx02|
|05-02A4|0,75|100 %|110 %|0,75|100 %|160 %|0,55|100 %|160 %|Fx02|
|05-03A0|1,1|100 %|110 %|1,1|100 %|160 %|0,75|100 %|160 %|Fx02|
|05-04A0|1,5|100 %|110 %|1,5|100 %|160 %|1,1|100 %|160 %|Fx02|
|05-05A6|2,2|100 %|110 %|2,2|100 %|160 %|1,5|100 %|160 %|Fx02|
|05-07A2|3|100 %|110 %|3|100 %|160 %|2,2|100 %|160 %|Fx02|
|05-09A2|4|100 %|110 %|4|100 %|160 %|3|100 %|160 %|Fx02|
|05-12A5|5,5|100 %|110 %|5,5|100 %|160 %|4|100 %|160 %|Fx02|
|05-16A0|7,5|100 %|110 %|7,5|100 %|160 %|5,5|100 %|160 %|Fx03|
|05-24A0|11|100 %|110 %|11|100 %|160 %|7,5|100 %|160 %|Fx04|
|05-31A0|15|100 %|110 %|15|100 %|160 %|11|100 %|160 %|Fx04|
|05-38A0|18,5|100 %|110 %|18,5|100 %|150 %|15|100 %|150 %|Fx05|
|05-43A0|22|100 %|110 %|22|100 %|150 %|18,5|100 %|150 %|Fx05|
|05-61A0|30|100 %|110 %|30|100 %|150 %|22|100 %|150 %|Fx06|
|05-73A0|37|100 %|110 %|37|100 %|150 %|30|100 %|150 %|Fx06|
|05-90A0|45|100 %|110 %|45|100 %|150 %|37|100 %|150 %|Fx07|
|05-106A|55|100 %|110 %|55|100 %|150 %|45|100 %|150 %|Fx07|
|05-147A|75|100 %|110 %|75|100 %|150 %|55|100 %|150 %|Fx08|
|05-170A|90|100 %|110 %|90|100 %|150 %|75|100 %|150 %|Fx08|
|05-206A|110|100 %|110 %|90|91 %|145 %|75|91 %|145 %|Fx09<sup>(3)(3)</sup>|
|05-245A|132|100 %|110 %|110|91 %|145 %|90|91 %|145 %|Fx09<sup>(3)</sup>|
|05-302A|160|96 %|110 %|132|100 %|150 %|110|100 %|150 %|Fx09<sup>(3)</sup>|
|05-385A|–|–|–|–|–|–|–|–|–|Fx09<sup>(3)</sup>|
|05-395A|200|100 %|110 %|160|100 %|150 %|132|100 %|150 %|Fx10<sup>(3)</sup>|

<span id="page-55"></span>

**Tableau 14: Valeurs nominales du frein à 380-500 V CA - (suite)**

|**Code**<br>**produit**<sup>(1)(1)</sup>|**Surcharge**<br>**Ptyp [kW]**|**faible**<sup>(2)(2)</sup><br>**Freinage**<br>**continu**|**Freinage**<br>**cyclique**|**Surcharge**<br>**Ptyp [kW]**|**élevée**<br>**Freinage**<br>**continu**|**Freinage**<br>**cyclique**|**Surcharge**<br>**Ptyp [kW]**|**élevée, usa**<br>**Freinage**<br>**continu**|**ge intensif**<br>**Freinage**<br>**cyclique**|**Châssis**|
|---|---|---|---|---|---|---|---|---|---|---|
|05-480A|250|100 %|110 %|200|100 %|150 %|160|100 %|150 %|Fx10<sup>(3)</sup>|
|05-588A|315|79 %|95 %|250|96 %|126 %|200|96 %|126 %|Fx10<sup>(3)</sup>|
|05-658A|355|94 %|110 %|315|100 %|137 %|250|100 %|137 %|Fx11<sup>(3)</sup>|
|05-736A|400|94 %|110 %|355|100 %|113 %|315|100 %|113 %|Fx11<sup>(3)</sup>|
|05-799A|450|72 %|83 %|400|76 %|94 %|355|76 %|94 %|Fx11<sup>(3)</sup>|
|05-893A|500|48 %|48 %|450|56 %|56 %|400|56 %|56 %|Fx12<sup>(3)</sup>|
|05-1 000|560|85 %|85 %|500|93 %|93 %|450|93 %|93 %|Fx12<sup>(3)</sup>|
|05-1 120|630|61 %|61 %|560|66 %|66 %|500|66 %|66 %|Fx12<sup>(3)</sup>|
|05-1 260|710|61 %|61 %|630|66 %|66 %|560|66 %|66 %|Fx12<sup>(3)</sup>|

_1) Le code produit se compose du code de tension réseau et du code de courant nominal du code du modèle. Pour plus d’informations, voir 12.2.1 Vue d’ensemble._

_2) Pour les châssis Fx09-Fx12, voir 8.3.8.4 Conditions ambiantes pendant le fonctionnement pour connaître la température ambiante en mode surcharge faible._

_3) Pour le freinage cyclique, le temps de freinage est de 30 s pour Fx09, Fx11 et Fx12, et de 20 s pour Fx10._
