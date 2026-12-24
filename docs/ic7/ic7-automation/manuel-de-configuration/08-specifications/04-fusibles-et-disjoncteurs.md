# 8.4 Fusibles et disjoncteurs

## 8.4.1 Vue d’ensemble

Pour une protection adéquate du câble d’installation et du variateur, il faut employer des fusibles et/ou des disjoncteurs. Les dispositifs de protection contre les surcourants doivent être installés aussi près que possible du variateur. En cas de court-circuit, les fusibles et les disjoncteurs protègent le câble de puissance et limitent les dommages sur le variateur de fréquence et les composants connectés à celuici.

**REMARQUE**

#### CHALEUR EXCESSIVE ET DÉGÂTS MATÉRIELS

Une surintensité peut produire une chaleur excessive dans le variateur. Si une protection contre les surintensités n’est pas prévue, cela peut entraîner un risque d’incendie et des dégâts matériels.

- Des dispositifs de protection supplémentaires, tels qu’une protection thermique du moteur ou une protection contre les courts-circuits entre le variateur de fréquence et le moteur, sont requis pour les applications multi-moteurs.

- Des fusibles d’entrée sont nécessaires pour assurer une protection contre les courts-circuits et les surcourants. S’ils ne sont pas installés en usine, les fusibles doivent être fournis par l’installateur. Se reporter à la documentation spécifique au produit pour les spécifications des fusibles.

Les recommandations relatives aux fusibles et aux disjoncteurs doivent être suivies afin de respecter les réglementations en vigueur. Si les recommandations ne sont pas suivies et que des problèmes surviennent, cela peut avoir une incidence sur la garantie.

<span id="page-65"></span>

Voir <u>8.4.2 Fusibles conformes CEI pour plus de détails sur le courant nominal de court-circuit pour chaque type de variateur.</u>

Pour plus de détails, contacter Danfoss, ou se reporter aux guides d’installation.

## 8.4.2 Fusibles conformes CEI

Pour se conformer aux exigences CEI, il est recommandé d’utiliser des fusibles gG et aR, en fonction de la valeur nominale du variateur. Le calibre des fusibles ne doit pas être supérieur au calibre de vérification.

Voir le <u>Tableau 33 et le Tableau 34 pour les fusibles gG et aR destinés à la protection contre les courts-circuits dans le câble de puissance</u> d’entrée ou le variateur. Si le type de fusible fonctionne suffisamment rapidement, l’un ou l’autre type de fusible peut être utilisé pour les châssis Fx02-Fx08. La durée de fonctionnement dépend de l’impédance du réseau d’alimentation, ainsi que de la section et de la longueur du câble d’alimentation. Pour les châssis Fx09-Fx12, seuls des fusibles ultra-rapides (aR) peuvent être utilisés.

**Tableau 33: Fusibles conformes CEI recommandés pour les châssis IP20/UL type ouvert FA02-FA08 (plage de tension 380-500 V)**

|**Code produit**<sup>(1)(1)</sup>|**Châssis**|**Puissance**<br>**[kW]**|**Recommandé [A]**|**Testé avec [A]**|**Type de**<br>**fusible**|**Courant de**<br>**court-circuit**<br>**minimal [kA]**|**Courant de**<br>**court-circuit**<br>**maximal [kA]**|
|---|---|---|---|---|---|---|---|
|05-01A3|FA02|0,37|10|16|gG|1,0|100|
|05-01A8|FA02|0,55|10|16|gG|1,0|100|
|05-02A4|FA02|0,75|10|16|gG|1,0|100|
|05-03A0|FA02|1.1|10|16|gG|1,0|100|
|05-04A0|FA02|1,5|10|16|gG|1,0|100|
|05-05A6|FA02|2,2|10|16|gG|1,0|100|
|05-07A2|FA02|3|10|16|gG|1,0|100|
|05-09A2|FA02|4|16|20|gG|1,0|100|
|05-12A5|FA02|5,5|20|20|gG|1,0|100|
|05-16A0|FA03|7,5|25|25|gG|1,0|100|
|05-24A0|FA04|11|40|50|gG|3,0|100|
|05-31A0|FA04|15|50|50|gG|3,0|100|
|05-38A0|FA05|18,5|50|63|gG|3,0|100|
|05-43A0|FA05|22|63|63|gG|3,0|100|
|05-61A0|FA06|30|80|100|gG|5,0|100|
|05-73A0|FA06|37|100|100|gG|5,0|100|
|05-90A0|FA07|45|125|160|gG|10,0|100|
|05-106A|FA07|55|160|160|gG|10,0|100|
|05-147A|FA08|75|200|224|gG|10,0|100|
|05-170A|FA08|90|224|224|gG|10,0|100|

<span id="page-66"></span>

**Tableau 34: Fusibles conformes CEI recommandés pour les châssis IP21/UL type 1 FK06-FK08 (plage de tension 380-500 V)**

|**Code produit**<sup>(1)(1)</sup>|**Châssis**|**Puissance**<br>**[kW]**|**Recommandé [A]**|**Testé avec [A]**|**Type de**<br>**fusible**|**Courant de**<br>**court-circuit**<br>**minimal [kA]**|**Courant de**<br>**court-circuit**<br>**maximal [kA]**|
|---|---|---|---|---|---|---|---|
|05-61A0|FK06|30|80|100|gG|5,0|100|
|05-73A0|FK06|37|100|100|gG|5,0|100|
|05-90A0|FK07|45|125|160|gG|10,0|100|
|05-106A|FK07|55|160|160|gG|10,0|100|
|05-147A|FK08|75|200|224|gG|10,0|100|
|05-170A|FK08|90|224|224|gG|10,0|100|

_1) Le code produit se compose du code de tension réseau et du code de courant nominal du code du modèle. Pour plus d’informations, voir 12.2.1 Vue d’ensemble._

**Tableau 35: Fusibles conformes CEI recommandés pour les châssis Fx09-Fx12 (plage de tension 380-500 V)**

|**Code produit**<sup>(1)(1)</sup>|**Châssis**|**Puissance [kW]**<br>**(LO/HO)**|**Calibre de fusible**<br>**recommandé [A]**|**Testé avec [A]**|**Type de fusible**|**Courant de**<br>**court-circuit**<br>**maximal [kA]**|
|---|---|---|---|---|---|---|
|05-206A|Fx09|110/90|315|400|aR|100|
|05-245A|Fx09|132/110|350||aR|100|
|05-302A|Fx09|160/132|400||aR|100|
|05-385A|Fx09|200/160|475|475|aR|100|
|05-395A|Fx10|200/160|630|800|aR|100|
|05-480A|Fx10|250/200|630||aR|100|
|05-588A|Fx10|315/250|800||aR|100|
|05-658A|Fx11|355/315|1000|1250|aR|100|
|05-736A|Fx11|400/355|||aR|100|
|05-799A|Fx11|450/400|1250|1250|aR|100|
|05-893A|Fx12|500/450|||aR|100|
|05-1 000|Fx12|560/500|||aR|100|
|05-1 120|Fx12|630/560|1800|1800|aR|100|
|05-1 260|Fx12|710/630|||aR|100|

_1) Le code produit se compose du code de tension réseau et du code de courant nominal du code du modèle. Pour plus d’informations, voir 12.2.1 Vue d’ensemble._

## 8.4.3 Fusibles conformes UL

Les produits Danfoss ont été conçus conformément à NEC 2023, et il est impératif d’utiliser des fusibles ou des disjoncteurs avec les variateurs. Danfoss recommande d’utiliser une sélection des fusibles répertoriés dans le Tableau 36 et le Tableau 37. Les fusibles répertoriés dans les tableaux conviennent sur un circuit capable de délivrer 100 kArms (symétriques), 240 V, 480 V, 500 V ou 600 V en fonction de la tension nominale du variateur. Avec des fusibles adaptés, le courant nominal de court-circuit (SCCR) du variateur est de 100 kArms.

Pour les types de fusibles semi-conducteurs, le contrôleur de variateur et le dispositif de protection contre les surcourants doivent être intégrés dans le même assemblage global.

Les variateurs Fx09-Fx12 nécessitent les fusibles semi-conducteurs répertoriés dans le <u>Tableau 38</u> pour être conformes aux exigences UL.

<span id="page-67"></span>

Les spécifications des fusibles s’appliquent uniquement aux fusibles externes.

Les châssis FK06-FK08 peuvent être livrés avec des fusibles internes et un sectionneur. Le sectionneur réduit le courant nominal de courtcircuit potentiel maximal à 65 kA. Si les fusibles internes doivent être remplacés, contacter un partenaire de service agréé.

**REMARQUE**

#### EXIGENCES DE SCCR POUR INTERRUPTEUR-SECTIONNEUR

Toutes les unités commandées et livrées avec un interrupteur-sectionneur installé en usine ( **+AJDX** ) nécessitent un fusible de classe pour la protection du circuit de dérivation afin de se conformer au SCCR de 65 kA du variateur.

**Tableau 36: Fusibles maximum recommandés pour les châssis IP20/UL type ouvert FA02-FA08 installés dans des armoires (plage de tension 3 x 380-500 V)**

|**Code**<br>**produit**<sup>(1)(1)</sup>|**Châssis**|**Puissance**<br>**[kW]**|**Recom-**<br>**mandé [A]**|**Testé avec**<br>**[A]**|**Type de**<br>**fusible**|**Volume**<br>**externe**<br>**minimal de**<br>**l’armoire [l**<br>**(pi3)]**|**Courant de**<br>**court-circuit**<br>**minimal [kA]**|**Courant de**<br>**court-cir-**<br>**cuit maxi-**<br>**mal [kA]**|
|---|---|---|---|---|---|---|---|---|
|05-01A3|FA02|0,37|4|15|RK5|52 (1,8)|5,0|100|
|05-01A8|FA02|0,55|6|15|RK5|52 (1,8)|5,0|100|
|05-02A4|FA02|0,75|8|15|RK5|52 (1,8)|5,0|100|
|05-03A0|FA02|1.1|10|15|RK5|52 (1,8)|5,0|100|
|05-04A0|FA02|1,5|10|15|RK5|52 (1,8)|5,0|100|
|05-05A6|FA02|2,2|10|15|RK5|52 (1,8)|5,0|100|
|05-07A2|FA02|3|10|15|RK5|52 (1,8)|5,0|100|
|05-09A2|FA02|4|15|20|RK5|52 (1,8)|5,0|100|
|05-12A5|FA02|5,5|20|20|RK5|52 (1,8)|5,0|100|
|05-16A0|FA03|7,5|25|25|RK5|52 (1,8)|5,0|100|
|05-24A0|FA04|11|35|50|RK5|96 (3,4)|5,0|100|
|05-31A0|FA04|15|50|50|RK5|96 (3,4)|5,0|100|
|05-38A0|FA05|18,5|50|60|RK5|96 (3,4)|5,0|100|
|05-43A0|FA05|22|60|60|RK5|96 (3,4)|5,0|100|
|05-61A0|FA06|30|80|125|T/J|192 (6,8)|5,0|100|
|05-73A0|FA06|37|100|125|T/J|192 (6,8)|5,0|100|
|05-90A0|FA07|45|125|200|T/J|240 (8,5)|10,0|100|
|05-106A|FA07|55|150|200|T/J|240 (8,5)|10,0|100|
|05-147A|FA08|75|200|225|T/J|288 (10,2)|10,0|100|
|05-170A|FA08|90|225|225|T/J|288 (10,2)|10,0|100|

<span id="page-68"></span>

**Tableau 37: Fusibles maximum recommandés pour les châssis IP21/UL type 1 FK06-FK08 (plage de tension 3 x 380-500 V)**

|**Code**<br>**produit**<sup>(1)</sup>|**Châssis**|**Puissance**<br>**[kW]**|**Recommandé**<br>**[A]**|**Testé avec [A]**|**Type de**<br>**fusible**|**Courant de**<br>**court-circuit**<br>**minimal [kA]**|**Courant de**<br>**court-circuit**<br>**maximal [kA]**|
|---|---|---|---|---|---|---|---|
|05-61A0|FK06|30|80|125|T/J|5,0|100|
|05-73A0|FK06|37|100|125|T/J|5,0|100|
|05-90A0|FK07|45|125|200|T/J|10,0|100|
|05-106A|FK07|55|150|200|T/J|10,0|100|
|05-147A|FK08|75|200|225|T/J|10,0|100|
|05-170A|FK08|90|225|225|T/J|10,0|100|

**Tableau 38: Fusibles conformes UL recommandés pour les châssis Fx09-Fx12**

|**Code**<br>**produit**<sup>(1)</sup>|**Châssis**|**Puissance**<br>**[kW] (LO/HO)**|**Calibre de**<br>**fusible recom-**<br>**mandé [A]**|**Testé avec [A]**|**Type de**<br>**fusible**|**Bussmann PN**|**Courant de**<br>**court-circuit**<br>**maximal [kA]**|
|---|---|---|---|---|---|---|---|
|05-206A|Fx09|110/90|315|400|aR|170M2619|100|
|05-245A|Fx09|132/110|350||aR|170M2620|100|
|05-302A|Fx09|160/132|400||aR|170M2621|100|
|05-385A|Fx09|200/160|475|475|aR|170M9007|100|
|05-395A|Fx10|200/160|630|800|aR|170M4016|100|
|05-480A|Fx10|250/200|630||aR|170M4016|100|
|05-588A|Fx10|315/250|800||aR|170M4017|100|
|05-658A|Fx11|355/315|1000|1250|aR|170M6014|100|
|05-736A|Fx11|400/355|||aR||100|
|05-799A|Fx11|450/400|1250|1250|aR|170M7309|100|
|05-893A|Fx12|500/450|||aR||100|
|05-1 000|Fx12|560/500|||aR||100|
|05-1 120|Fx12|630/560|1800|1800|aR|170M7340|100|
|05-1 260|Fx12|710/630|||aR||100|

L’utilisation des fusibles répertoriés au <u>Tableau 38 convient sur un circuit capable de fournir 100 kArms (symétriques), en fonction de la</u> tension nominale du variateur. Avec des fusibles adaptés, le courant nominal de court-circuit (SCCR) du variateur est de 100 kArms. Les châssis FK09-FK12 et FB09-FB12 sont livrés avec des fusibles de variateur internes afin de se conformer au SCCR de 100 kA. Les châssis FA09-FA12 doivent être munis de fusibles de type aR afin de se conformer au SCCR de 100 kA.

**REMARQUE**

#### EXIGENCES DE SCCR POUR INTERRUPTEUR-SECTIONNEUR

Toutes les unités commandées et livrées avec un interrupteur-sectionneur installé en usine (+AJFD) nécessitent un fusible de classe pour la protection du circuit de dérivation afin de se conformer au SCCR de 100 kA du variateur.

Si un disjoncteur est utilisé, le SCCR nominal est inférieur à 100 kA.

l Le code produit du variateur détermine le fusible de classe spécifique. Le code produit est indiqué sur l’étiquette du produit.

l Pour plus de détails sur les fusibles et les disjoncteurs, voir <u>Tableau 39.</u>

<span id="page-69"></span>

**Tableau 39: Exigences de SCCR pour interrupteur-sectionneur pour les châssis Fx09-Fx12 (tension d’alimentation 380-500 V)**

|**Code produit**<sup>(1)</sup>|**Courant nominal de court-circuit (kA)**|**Protection requise**|
|---|---|---|
|05-206A|30|Disjoncteur|
||100|Fusible de classe J, 600 A|
|05-245A|30|Disjoncteur|
||100|Fusible de classe J, 600 A|
|05-302A|30|Disjoncteur|
||100|Fusible de classe J, 600 A|
|05-395A|30|Disjoncteur|
||100|Fusible de classe J, T, L, 800 A|
|05-480A|30|Disjoncteur|
||100|Fusible de classe J, T, L, 800 A|
|05-588A|30|Disjoncteur|
||100|Fusible de classe J, T, L, 800 A|
|05-658A|42|Disjoncteur|
||100|Fusible de classe L, 800 A|
|05-736A|42|Disjoncteur|
||100|Fusible de classe L, 800 A|
|05-799A|42|Disjoncteur|
||100|Fusible de classe L, 800 A|
|05-893A|42|Disjoncteur|
||100|Fusible de classe L, 1 200 A|
|05-1 000|42|Disjoncteur|
||100|Fusible de classe L, 1 200 A|

## 8.4.4 Disjoncteurs conformes CEI

Les disjoncteurs recommandés sont répertoriés au Tableau 40. Si le disjoncteur limite l’énergie dans le variateur à un niveau inférieur

ou égal aux types recommandés, d’autres types de disjoncteurs peuvent être utilisés. Utiliser un fusible en série avec le disjoncteur ou installer le variateur de fréquence dans une armoire.

<span id="page-70"></span>

**Tableau 40: Disjoncteurs recommandés pour une installation conforme CEI dans des châssis IP20/UL type ouvert**

|**Code produit**<sup>(1)(1)</sup>|**Châssis**|**Fabricant et modèle**|**SCCR [kA]**<sup>(2)(2)</sup>|
|---|---|---|---|
|05-01A3|FA02|ABB S203P-C16|25|
|05-01A8||ABB S203P-C16|25|
|05-02A4||ABB S203P-C16|25|
|05-03A0||ABB S203P-C16|25|
|05-04A0||ABB S203P-C16|25|
|05-05A6||ABB S203P-C16|25|
|05-07A2||ABB S203P-C16|25|
|05-09A2||ABB S203P-C20|25|
|05-12A5||ABB S203P-C20|25|
|05-16A0|FA03|ABB S203P-C25|25|
|05-24A0|FA04|ABB S203P-C50|15|
|05-31A0||ABB S203P-C50|15|
|05-38A0|FA05|ABB S203P-C63|15|
|05-43A0||ABB S203P-C63|15|

_1) Le code produit se compose du code de tension réseau et du code de courant nominal du code du modèle. Pour plus d’informations, voir 12.2.1 Vue d’ensemble._

_2) Courant nominal de court-circuit maximal autorisé pour l’alimentation (CEI 61800-5-1)_

## 8.4.5 Disjoncteurs conformes UL et contrôleurs de moteur combinés

Dans les installations conformes UL, le disjoncteur doit être utilisé avec un fusible en série et un contrôleur de moteur combiné (CMC) peut être utilisé seul comme protection du circuit de dérivation. Le courant nominal de court-circuit (SCCR) doit être conforme aux valeurs nominales indiquées dans le Tableau 41.

**Tableau 41: Disjoncteurs recommandés pour une installation conforme UL dans des châssis IP20/UL type ouvert**

|**Code**<br>**produit**<sup>(1)(1)</sup>|**Châssis**|**Fabricant et modèle**|**Seuil de**<br>**déclenche-**<br>**ment max.**<br>**[A]**|**Valeurs nominales**|**Volume**<br>**externe**<br>**minimal de**<br>**l’armoire [l**<br>**(pi3)]**|
|---|---|---|---|---|---|
|05-01A3|FA02|ABB MS165-16|16|CMC type E (480Y/277 V CA) 65 kA|52 (1,8)|
|05-01A8||ABB MS165-16|16|CMC type E (480Y/277 V CA) 65 kA|52 (1,8)|
|05-02A4||ABB MS165-16|16|CMC type E (480Y/277 V CA) 65 kA|52 (1,8)|
|05-03A0||ABB MS165-16|16|CMC type E (480Y/277 V CA) 65 kA|52 (1,8)|
|05-04A0||ABB MS165-16|16|CMC type E (480Y/277 V CA) 65 kA|52 (1,8)|
|05-05A6||ABB MS165-16|16|CMC type E (480Y/277 V CA) 65 kA|52 (1,8)|
|05-07A2||ABB MS165-16|16|CMC type E (480Y/277 V CA) 65 kA|52 (1,8)|
|05-09A2||ABB MS165-20|20|CMC type E (480Y/277 V CA) 65 kA|52 (1,8)|
|05-12A5||ABB MS165-20|20|CMC type E (480Y/277 V CA) 65 kA|52 (1,8)|
|05-16A0|FA03|ABB MS165-25|25|CMC type E (480Y/277 V CA) 65 kA|52 (1,8)|

<span id="page-71"></span>

**Tableau 41: Disjoncteurs recommandés pour une installation conforme UL dans des châssis IP20/UL type ouvert - (suite)**

|**Code**<br>**produit**<sup>(1)(1)</sup>|**Châssis**|**Fabricant et modèle**|**Seuil de**<br>**déclenche-**<br>**ment max.**<br>**[A]**|**Valeurs nominales**|**Volume**<br>**externe**<br>**minimal de**<br>**l’armoire [l**<br>**(pi3)]**|
|---|---|---|---|---|---|
|05-24A0|FA04|ABB MS165-42|42|CMC type E (480Y/277 V CA) 65 kA|96 (3,4)|
|05-31A0||ABB MS165-42|42|CMC type E (480Y/277 V CA) 65 kA|96 (3,4)|
|05-38A0|FA05|ABB MS165-54|54|CMC type E (480Y/277 V CA) 65 kA|96 (3,4)|
|05-43A0||ABB MS165-54|54|CMC type E (480Y/277 V CA) 65 kA|96 (3,4)|

_1) Le code produit se compose du code de tension réseau et du code de courant nominal du code du modèle. Pour plus d’informations, voir 12.2.1 Vue d’ensemble._

## 8.4.6 Protection de l’interface CC

L’interface CC du variateur de fréquence n’est utilisée que dans certaines configurations, par exemple :

- Répartition de la charge

- Alimentation provenant d’un autre variateur de fréquence

- Alimentation CC

Pour plus d’informations sur la répartition de la charge, voir _Utilisation des connexions CC dans le Guide d’application des variateurs de fréquence iC7-Automation_ .

Les mesures de protection varient en fonction de la configuration. Pour plus d’informations et de conseils d’utilisation, contacter Danfoss.
