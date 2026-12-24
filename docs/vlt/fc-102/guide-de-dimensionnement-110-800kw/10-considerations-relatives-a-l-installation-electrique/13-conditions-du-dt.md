# 10.13 Conditions dU/dt

**AVIS!**

**Pour éviter le vieillissement prématuré des moteurs non prévus pour l’exploitation d’un variateur, par exemple les moteurs sans papier d’isolation de phase ou autre renforcement d’isolation, Danfoss recommande vivement de placer un filtre dU/dt ou un filtre sinus à la sortie du variateur. Pour plus d’informations sur les filtres dU/dt et sinus, se reporter au manuel de configuration des filtres de sortie.**

Quand un transistor est activé dans le pont de l’onduleur, la tension appliquée au moteur augmente selon un rapport dU/dt dépendant du câble du moteur (type, section, longueur blindée ou non) et de l’inductance.

L’auto-induction provoque un pic de tension du moteur UPIC avant de se stabiliser à un niveau déterminé par la tension présente dans le circuit intermédiaire. Le temps de montée et le pic de tension UPIC influencent tous deux la durée de vie du moteur. Un pic de tension trop élevé affecte particulièrement les moteurs dépourvus d’isolation de bobines entre phases. La longueur des câbles de moteur affecte le temps de montée et le pic de tension. Sur les câbles de moteur de faible longueur (quelques mètres), le temps de montée et le pic de tension sont plus faibles. Sur les câbles de moteur de grande longueur (100 m (328 pi)), le temps de montée et le pic de tension sont plus élevés.

Le pic de tension sur les bornes du moteur est causé par l’activation des hacheurs de freinage (IGBT). Le variateur est conforme aux exigences de la norme CEI 60034-25:2007 édition 2.0 concernant les moteurs conçus pour être contrôlés par des variateurs. Le variateur est également conforme à la norme CEI 60034-17:2006 édition 4 concernant les moteurs standard contrôlés par des variateurs.

### Gamme de forte puissance

Les puissances indiquées du Tableau 10.25 au Tableau 10.36 aux tensions secteur appropriées sont conformes aux exigences de la norme CEI 60034-17:2006 édition 4 en matière de moteurs standard contrôlés par des variateurs, de la norme CEI 60034-25:2007 édition 2.0 en matière de moteurs conçus pour être contrôlés par des variateurs, et de NEMA MG 1-1998 Partie 31.4.4.2 pour les moteurs alimentés par onduleur. Les puissances indiquées du Tableau 10.25 au Tableau 10.36 ne satisfont pas aux exigences NEMA MG 1-1998 Partie 30.2.2.8 pour les moteurs à usage général.

<span id="page-177"></span>

## 10.13.1 Résultats des essais dU/dt pour les boîtiers D1h–D8h

### Résultats des essais pour 380–480 V

|**Puissance [kW (HP)]**|**Câble [m (pi)]**|**Tension secteur**<br>**[V]**|**Temps de montée**<br>**[**µ**s]**|**Pic de tension [V]**|**dU/dt [V/**µ**s]**|
|---|---|---|---|---|---|
|110–160 (150–250)|30 (98)|500|0,26|1180|2109|
||150 (492)|500|0,21|1423|3087|
||300 (984)|500|0,56|1557|1032|
|200–315 (300–450)|30 (98)|500|0,63|1116|843|
||150 (492)|500|0,80|1028|653|
||300 (984)|500|0,71|835|651|

**Tableau 10.25 Résultats des essais dU/dt NEMA pour D1h–D8h avec câbles non blindés et sans filtre de sortie, 380–480 V**

|**Puissance [kW (HP)]**|**Câble [m (pi)]**|**Tension secteur**<br>**[V]**|**Temps de montée**<br>**[**µ**s]**|**Pic de tension [V]**|**dU/dt [V/**µ**s]**|
|---|---|---|---|---|---|
|110–160 (150–250)|30 (98)|500|0,71|1180|1339|
||150 (492)|500|0,76|1423|1497|
||300 (984)|500|0,91|1557|1370|
|200–315 (300–450)|30 (98)|500|1,10|1116|815|
||150 (492)|500|2,53|1028|321|
||300 (984)|500|1,29|835|517|

**Tableau 10.26 Résultats des essais dU/dt CEI pour D1h–D8h avec câbles non blindés et sans filtre de sortie, 380–480 V**

|**Puissance [kW (HP)]**|**Câble [m (pi)]**|**Tension secteur**<br>**[V]**|**Temps de montée**<br>**[**µ**s]**|**Pic de tension [V]**|**dU/dt [V/**µ**s]**|
|---|---|---|---|---|---|
|110–160 (150–250)|30 (98)|500|–|–|–|
||150 (492)|500|0,28|1418|2105|
||300 (984)|500|0,21|1530|2450|
|200–315 (300–450)|30 (98)|500|–|–|–|
||150 (492)|500|0,23|1261|2465|
||300 (984)|500|0,96|1278|597|

**Tableau 10.27 Résultats des essais dU/dt NEMA pour D1h–D8h avec câbles blindés et sans filtre de sortie, 380–480 V**

|**Puissance [kW (HP)]**|**Câble [m (pi)]**|**Tension secteur**<br>**[V]**|**Temps de montée**<br>**[**µ**s]**|**Pic de tension [V]**|**dU/dt [V/**µ**s]**|
|---|---|---|---|---|---|
|110–160 (150–250)|30 (98)|500|–|–|–|
||150 (492)|500|0,66|1418|1725|
||300 (984)|500|0,96|1530|1277|
|200–315 (300–450)|30 (98)|500|–|–|–|
||150 (492)|500|0,56|1261|1820|
||300 (984)|500|0,78|1278|1295|

**Tableau 10.28 Résultats des essais dU/dt CEI pour D1h–D8h avec câbles blindés et sans filtre de sortie, 380–480 V**

<span id="page-178"></span>

### Résultats des essais pour 525–690 V

NEMA ne fournit pas les résultats dU/dt pour 690 V.

|**Puissance [kW (HP)]**|**Câble [m (pi)]**|**Tension secteur**<br>**[V]**|**Temps de montée**<br>**[**µ**s]**|**Pic de tension [V]**|**dU/dt [V/**µ**s]**|
|---|---|---|---|---|---|
|75–160 (75–200)|30 (98)|690|–|–|–|
||150 (492)|690|1,11|2135|1535|
||300 (984)|690|1,28|2304|1433|
|200–400 (250–400)|30 (98)|690|–|–|–|
||150 (492)|690|0,42|996|1885|
||300 (984)|690|1,38|2163|1253|

**Tableau 10.29 Résultats des essais dU/dt CEI pour D1h–D8h avec câbles non blindés et sans filtre de sortie, 525–690 V**

|**Puissance [kW (HP)]**|**Câble [m (pi)]**|**Tension secteur**<br>**[V]**|**Temps de montée**<br>**[**µ**s]**|**Pic de tension [V]**|**dU/dt [V/**µ**s]**|
|---|---|---|---|---|---|
|75–160 (75–200)|30 (98)|690|–|–|–|
||150 (492)|690|1,03|2045|1590|
||300 (984)|690|1,41|2132|1217|
|200–400 (250–400)|30 (98)|690|–|–|–|
||150 (492)|690|1,00|2022|1617|
||300 (984)|690|1,15|2097|1459|

**Tableau 10.30 Résultats des essais dU/dt CEI pour D1h–D8h avec câbles blindés et sans filtre de sortie, 525–690 V**

## 10.13.2 Résultats des essais dU/dt pour les boîtiers E1h–E4h

### Résultats des essais pour 380–480 V

|**Puissance [kW (HP)]**|**Câble [m (pi)]**|**Tension secteur**<br>**[V]**|**Temps de montée**<br>**[**µ**s]**|**Pic de tension [V]**|**dU/dt [V/**µ**s]**|
|---|---|---|---|---|---|
|355–450 (500–600)|5 (16)|460|0,23|1038|2372|
||30 (98)|460|0,72|1061|644|
||150 (492)|460|0,46|1142|1160|
||300 (984)|460|1,84|1244|283|
|500–560 (650–750)|5 (16)|460|0,42|1042|1295|
||30 (98)|460|0,57|1200|820|
||150 (492)|460|0,63|1110|844|
||300 (984)|460|2,21|1175|239|

**Tableau 10.31 Résultats des essais dU/dt NEMA pour E1h–E4h avec câbles non blindés et sans filtre de sortie, 380–480 V**

|**Puissance [kW (HP)]**|**Câble [m (pi)]**|**Tension secteur**<br>**[V]**|**Temps de montée**<br>**[**µ**s]**|**Pic de tension [V]**|**dU/dt [V/**µ**s]**|
|---|---|---|---|---|---|
|355–450 (500–600)|5 (16)|460|0,33|1038|2556|
||30 (98)|460|1,27|1061|668|
||150 (492)|460|0,84|1142|1094|
||300 (984)|460|2,25|1244|443|
|500–560 (650–750)|5 (16)|460|0,53|1042|1569|
||30 (98)|460|1,22|1200|1436|
||150 (492)|460|0,90|1110|993|
||300 (984)|460|2,29|1175|411|

**Tableau 10.32 Résultats des essais dU/dt CEI pour E1h–E4h avec câbles non blindés et sans filtre de sortie, 380–480 V**

<span id="page-179"></span>

|**Puissance [kW (HP)]**|**Câble [m (pi)]**|**Tension secteur**<br>**[V]**|**Temps de montée**<br>**[**µ**s]**|**Pic de tension [V]**|**dU/dt [V/**µ**s]**|
|---|---|---|---|---|---|
|355–450 (500–600)|5 (16)|460|0,17|1017|3176|
||30 (98)|460|–|–|–|
||150 (492)|460|0,41|1268|1311|
|500–560 (650–750)|5 (16)|460|0,17|1042|3126|
||30 (98)|460|–|–|–|
||150 (492)|460|0,22|1233|2356|

**Tableau 10.33 Résultats des essais dU/dt NEMA pour E1h–E4h avec câbles blindés et sans filtre de sortie, 380–480 V**

|**Puissance [kW (HP)]**|**Câble [m (pi)]**|**Tension secteur**<br>**[V]**|**Temps de montée**<br>**[**µ**s]**|**Pic de tension [V]**|**dU/dt [V/**µ**s]**|
|---|---|---|---|---|---|
|355–450 (500–600)|5 (16)|460|0,26|1017|3128|
||30 (98)|460|–|–|–|
||150 (492)|460|0,70|1268|1448|
|500–560 (650–750)|5 (16)|460|0,27|1042|3132|
||30 (98)|460|–|–|–|
||150 (492)|460|0,52|1233|1897|

**Tableau 10.34 Résultats des essais dU/dt CEI pour E1h–E4h avec câbles blindés et sans filtre de sortie, 380–480 V**

Illustration 10.17–Illustration 10.20 montrent le régime de hausse de la tension et les pics de tension typiques au niveau des bornes du moteur, pour des câbles blindés ou non dans diverses configurations.

Ces valeurs reflètent un fonctionnement en état stable et à la plage de tension d’entrée efficace de la Vline du variateur. Lorsque le variateur fonctionne en mode de freinage, la tension du circuit intermédiaire augmente de 20 %. Cet effet est similaire à une augmentation de la tension secteur de 20 %. Prendre en compte cette hausse de tension lors de l’analyse de l’isolation du moteur pour les applications de freinage.

![](../_img/p0179-09.png){width=302px}

![](../_img/p0179-10.png){width=308px}

|1|Câble non blindé sans filtre|1<br>Câble non blindé avec filtre dU/dt|
|---|---|---|
|2|Câble blindé sans filtre|2<br>Câble blindé avec filtre dU/dt|
|3|Câble non blindé avec filtre dU/dt|3<br>Câble blindé sans filtre|
|4|Câble blindé avec filtre dU/dt|4<br>Câble non blindé sans filtre|

**Illustration 10.17 dU/dt au niveau des bornes du moteur pour les boîtiers E1h/E3h, 380–480 V**

**Illustration 10.18 Pics de tension au niveau des bornes du moteur pour les boîtiers E1h/E3h, 380–480 V**

<span id="page-180"></span>

![](../_img/p0180-03.png){width=639px}

![](../_img/p0180-04.png){width=649px}

**Illustration 10.19 Pics de tension au niveau des bornes du moteur pour les boîtiers E2h/E4h, 380–480 V**

**Illustration 10.20 Pics de tension au niveau des bornes du moteur pour les boîtiers E2h/E4h, 380–480 V**

### Résultats des essais pour 525–690 V

NEMA ne fournit pas les résultats dU/dt pour 690 V.

|**Puissance [kW (HP)]**|**Câble [m (pi)]**|**Tension secteur**<br>**[V]**|**Temps de montée**<br>**[**µ**s]**|**Pic de tension [V]**|**dU/dt [V/**µ**s]**|
|---|---|---|---|---|---|
|450–630 (450–650)|30 (98)|690|0,37|1625|3494|
||50 (164)|690|0,86|2030|1895|
|710–800 (750–950)|5 (16)|690|0,25|1212|3850|
||20 (65)|690|0,33|1525|3712|
||50 (164)|690|0,82|2040|1996|

**Tableau 10.35 Résultats des essais dU/dt CEI pour E1h–E4h avec câbles non blindés et sans filtre de sortie, 525–690 V**

|**Puissance [kW (HP)]**|**Câble [m (pi)]**|**Tension secteur**<br>**[V]**|**Temps de montée**<br>**[**µ**s]**|**Pic de tension [V]**|**dU/dt [V/**µ**s]**|
|---|---|---|---|---|---|
|450–630 (450–650)|5 (16)|690|0,23|1450|5217|
||48 (157)|690|0,38|1637|3400|
||150 (492)|690|0,94|1762|1502|
|710–800 (750–950)|5 (16)|690|0,26|1262|3894|
||48 (157)|690|0,46|1625|2826|
||150 (492)|690|0,94|1710|1455|

**Tableau 10.36 Résultats des essais dU/dt CEI pour E1h–E4h avec câbles blindés et sans filtre de sortie, 525–690 V**

Illustration 10.21–Illustration 10.24 montrent le régime de hausse de la tension et les pics de tension typiques au niveau des bornes du moteur, pour des câbles blindés ou non dans diverses configurations.

<span id="page-181"></span>

Ces valeurs reflètent un fonctionnement en état stable et à la plage de tension d’entrée efficace de la Vline du variateur. Lorsque le variateur fonctionne en mode de freinage, la tension du circuit intermédiaire augmente de 20 %. Cet effet est similaire à une augmentation de la tension secteur de 20 %. Prendre en compte cette hausse de tension lors de l’analyse de l’isolation du moteur pour les applications de freinage.

![](../_img/p0181-04.png){width=313px}

![](../_img/p0181-05.png){width=303px}

Motor cable length, m (ft)

|1|Câble blindé sans filtre|
|---|---|
|2|Câble non blindé sans filtre|
|3|Câble non blindé avec filtre dU/dt|
|4|Câble blindé avec filtre dU/dt|

**Illustration 10.21 dU/dt au niveau des bornes du moteur pour les boîtiers E2h/E4h, 525–690 V**

**Illustration 10.23 Pics de tension au niveau des bornes du moteur pour les boîtiers E2h/E4h, 525–690 V**

![](../_img/p0181-10.png){width=302px}

![](../_img/p0181-11.png){width=313px}

**Illustration 10.22 Pics de tension au niveau des bornes du moteur pour les boîtiers E2h/E4h, 525–690 V**

![](../_img/p0181-13.png){width=287px}

|1|Câble non blindé avec filtre dU/dt|
|---|---|
|2|Câble blindé avec filtre dU/dt|
|3|Câble blindé sans filtre|
|4|Câble non blindé sans filtre|

**Illustration 10.24 Pics de tension au niveau des bornes du moteur pour les boîtiers E2h/E4h, 525–690 V**

<span id="page-182"></span>
