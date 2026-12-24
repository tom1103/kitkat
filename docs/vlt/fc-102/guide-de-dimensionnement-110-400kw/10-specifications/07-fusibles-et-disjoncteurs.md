# 10.7 Fusibles et disjoncteurs

## 10.7.1 Sélection de fusibles

L’installation de fusibles du côté de l’alimentation permet de s’assurer que les dommages potentiels se situent à l’intérieur du boîtier du variateur si la panne d’un composant (première panne) survient à l’intérieur du variateur. Utiliser les fusibles recommandés pour garantir la conformité à la norme EN 50178. Se reporter au Tableau 10.7, au Tableau 10.8 et au Tableau 10.9.

**AVIS!**

**L’utilisation de fusibles du côté alimentation est obligatoire pour les installations conformes aux normes CEI 60364 (CE) et NEC 2009 (UL).**

## Fusibles recommandés pour D1h–D8h

|**Modèle**|**Référence Bussmann**|
|---|---|
|N55K|170M2620|
|N75K|170M2621|
|N90K|170M4015|
|N110|170M4015|
|N150|170M4016|
|N160|170M4018|

**Tableau 10.7 Options de fusible semi-conducteur/de ligne pour D1h-D8h, 200-240 V**

|**Modèle**|**Référence Bussmann**|
|---|---|
|N90K|170M2619|
|N110|170M2620|
|N132|170M2621|
|N160|170M4015|
|N200|170M4016|
|N250|170M4018|

**Tableau 10.8 Options de fusible semi-conducteur/de ligne pour D1h-D8h, 380-480 V**

<span id="page-118"></span>

|**Modèle**|**Référence Bussmann**|
|---|---|
|N55K|170M2616|
|N75K|170M2619|
|N90K|170M2619|
|N110|170M2619|
|N132|170M2619|
|N160|170M4015|
|N200|170M4015|
|N250|170M4015|
|N315|170M4015|

**Tableau 10.9 Options de fusible semi-conducteur/de ligne pour D1h-D8h, 525-690 V**

<span id="page-119"></span>

Il est recommandé d’utiliser des fusibles de type aR pour les boîtiers D3h-D4h. Voir le Tableau 10.10.

|**Modèle**|**200-240 V**|**380-480 V**|**525-690 V**|
|---|---|---|---|
|N45K|ar-350|–|–|
|N55K|ar-400|–|ar-160|
|N75K|ar-500|–|ar-315|
|N90K|ar-500|ar-315|ar-315|
|N110|ar-630|ar-350|ar-315|
|N132|–|ar-400|ar-315|
|N150|ar-800|–|–|
|N160|–|ar-500|ar-550|
|N200|–|ar-630|ar-550|
|N250|–|ar-800|ar-550|
|N315|–|–|ar-550|

**Tableau 10.10 Tailles de fusible semi-conducteur/de ligne pour D3h-D4h**

|**Bussmann**|**Calibre**|
|---|---|
|LPJ-21/2SP|2,5 A, 600 V|

**Tableau 10.11 Recommandation de fusible d’appareil de chauffage pour D1h–D8h**

Pour assurer la conformité UL, utiliser les fusibles de la série Bussmann 170M pour les unités fournies sans option sectionneur, contacteur ou disjoncteur. Si une option sectionneur, contacteur ou disjoncteur est fournie avec le variateur, voir du Tableau 10.12 au Tableau 10.15 pour connaître les courants nominaux de court-circuit et les critères des fusibles UL.

## 10.7.2 Courant nominal de court-circuit (SCCR)

Le courant nominal de court-circuit (SCCR) représente le seuil maximal de courant de court-circuit que le variateur peut supporter en toute sécurité. Si le variateur n’est pas fourni avec un sectionneur, contacteur ou disjoncteur secteur, le SCCR du variateur est de 100 000 A à toutes les tensions (200-690 V).

Si le variateur comporte uniquement un sectionneur secteur, le SCCR est de 100 000 A à toutes les tensions (200-600 V). Voir le Tableau 10.12. Si le variateur comporte uniquement un contacteur, se reporter au Tableau 10.13 pour connaître le SCCR. Si le variateur comporte à la fois un contacteur et un sectionneur, voir le Tableau 10.14.

Si le variateur comporte uniquement un disjoncteur, le SCCR dépend de la tension. Se reporter au Tableau 10.15.

|**Taille de boîtier**|**≤ 600 V CEI/UL**|
|---|---|
|D5h|100 000 A<sup>1)</sup>|
|D7h|100 000 A<sup>2)</sup>|

**Tableau 10.12 Variateurs D5h et D7h fournis uniquement avec un sectionneur**

1) Avec un fusible de classe J de protection de la dérivation en amont d’un calibre maximal de 600 A.

2) Avec un fusible de classe J de protection de la dérivation en amont d’un calibre maximal de 800 A.

|**Taille de boîtier**|**415 V**|**480 V**|**600 V**|**690 V**|
|---|---|---|---|---|
||**CEI**<sup>**1)**</sup>|**UL**<sup>**2)**</sup>|**UL**<sup>**2)**</sup>|**CEI**<sup>**1)**</sup>|
|D6h|100 000 A|100 000 A|100 000 A|100 000 A|
|D8h (sauf modèle N315 380-480 V)|100 000 A|100 000 A|100 000 A|100 000 A|
|D8h (modèle N315 380-480 V uniquement)|100 000 A|Contacter Danfoss|Non applicable|Non applicable|

**Tableau 10.13 Variateurs D6h et D8h fournis uniquement avec un contacteur**

1) Avec fusibles gL/gG – Taille de fusible maximale pour les D6h : 425 A ; taille de fusible maximale pour les D8h : 630 A.

2) Avec fusibles de classe J externes en amont – Taille de fusible maximale pour les D6h : 450 A ; taille de fusible maximale pour les D8h : 600 A.

<span id="page-120"></span>

|**Taille de boîtier**|**415 V**|**480 V**|**600 V**|
|---|---|---|---|
||**CEI**<sup>**1)**</sup>|**UL**<sup>**2)**</sup>|**UL**<sup>**2)**</sup>|
|D6h|100 000 A|100 000 A|100 000 A|
|D8h (sauf modèle N315 380-480 V)|100 000 A|100 000 A|100 000 A|
|D8h (modèle N315 380-480 V uniquement)|100 000 A|Contacter Danfoss|Non applicable|

**Tableau 10.14 Variateurs D6h et D8h fournis avec un sectionneur et un contacteur**

1) Avec fusibles gL/gG – Taille de fusible maximale pour les D6h : 425 A ; taille de fusible maximale pour les D8h : 630 A.

2) Avec fusibles de classe J externes en amont – Taille de fusible maximale pour les D6h : 450 A ; taille de fusible maximale pour les D8h : 600 A.

|**Boîtier**|**415 V**|**480 V**|**600 V**|**690 V**|
|---|---|---|---|---|
|D6h|120 000 A|100 000 A|65 000 A|70 000 A|
|D8h|100 000 A|100 000 A|42 000 A|30 000 A|

**Tableau 10.15 D6h et D8h fournis avec disjoncteur**
