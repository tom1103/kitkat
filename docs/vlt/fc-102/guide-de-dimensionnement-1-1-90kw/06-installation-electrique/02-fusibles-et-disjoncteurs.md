# 6.2 Fusibles et disjoncteurs

## 6.2.1 Fusibles

Il est recommandé d'utiliser des fusibles et/ou des disjoncteurs du côté de l'alimentation comme protection en cas de panne d'un composant interne au variateur de fréquence (première panne).

**AVIS!**

**L'utilisation de fusibles et/ou de disjoncteurs du côté alimentation est obligatoire afin d'assurer la conformité les normes CEI 60364 pour CE et NEC 2009 pour UL.**

**AVERTISSEMENT**

**Protéger le personnel et les biens contre les conséquences éventuelles d'une panne de composant interne au variateur de fréquence.**

## Protection du circuit de dérivation

Pour protéger l'installation contre les risques électriques et d'incendie, tous les circuits de dérivation d'une installation, d'un appareillage de connexion, de machines, etc. doivent être protégés contre les courts-circuits et les surcourants, conformément aux règlements nationaux et internationaux.

**AVIS!**

**Pour UL, les recommandations données ne traitent pas la protection du circuit de dérivation.**

## Protection contre les courts-circuits

Danfoss recommande d'utiliser les fusibles/disjoncteurs mentionnés ci-dessous pour protéger le personnel d'entretien et l'équipement en cas de panne d'un composant interne au variateur de fréquence.

**Illustration 6.38 Bornes de raccordement relais (Protections de types A5, B1 et B2).**

<span id="page-108"></span>

## 6.2.2 Recommandations

**AVERTISSEMENT**

**Le non-respect des recommandations peut entraîner des risques pour le personnel et endommager le variateur de fréquence et d'autres équipements en cas de dysfonctionnement.**

Les tableaux du chapitre chapitre 6.2.4 Tableaux de fusibles donnent la liste des courants nominaux recommandés. Les fusibles de type gG sont recommandés pour des puissances faibles à moyennes. Pour des puissances plus élevées, les fusibles aR sont recommandés. Les disjoncteurs de type Moeller sont recommandés. Il est possible d'utiliser d'autres types de disjoncteur à condition que leur énergie dans le variateur de fréquence se limite à un seuil inférieur ou équivalent à celui des disjoncteurs de type Moeller.

Si des fusibles/disjoncteurs conformes aux recommandations sont utilisés, les dommages éventuels du variateur de fréquence se limitent principalement à des dommages internes à l'unité.

Voir la note applicative Fusibles et disjoncteurs pour plus d'informations.

## 6.2.3 Conformité CE

Les fusibles et les disjoncteurs doivent obligatoirement être conformes à la norme CEI 60364. Danfoss recommande l'utilisation de la sélection suivante :

L'utilisation des fusibles ci-dessous convient sur un circuit capable de fournir 100 000 Arms (symétriques), 240 V, 480 V, 600 V ou 690 V en fonction de la tension nominale du variateur de fréquence. Avec des fusibles adaptés, le courant nominal de court-circuit du variateur de fréquence (SCCR) s'élève à 100 000 Arms.

Les fusibles homologués UL suivants conviennent :

- Fusibles UL248-4 classe CC

- Fusibles UL248-8 classe J

- Fusibles UL248-12 classe R (RK1)

- Fusibles UL248-15 classe T

Les tailles max. et les types de fusible suivants ont été testés :

<span id="page-109"></span>

## 6.2.4 Tableaux de fusibles

|**Type de**<br>**protection**|**Puissance [kW]**|**Taille de fusible**<br>**recommandée**|**Taille de fusible**<br>**max. recommandée**|**Disjoncteur**<br>**recommandé**<br>**Moeller**|**Seuil de déclen-**<br>**chement max. [A]**|
|---|---|---|---|---|---|
|A2|1.1-2.2|gG-10 (1,1-1,5)<br>gG-16 (2,2)|gG-25|PKZM0-25|25|
|A3|3.0-3.7|gG-16 (3)<br>gG-20 (3,7)|gG-32|PKZM0-25|25|
|B3|5,5-11|gG-25 (5,5-7,5)<br>gG-32 (11)|gG-63|PKZM4-50|50|
|B4|15-18|gG-50 (15)<br>gG-63 (18)|gG-125|NZMB1-A100|100|
|C3|22-30|gG-80 (22)<br>aR-125 (30)|gG-150 (22)<br>aR-160 (30)|NZMB2-A200|150|
|C4|37-45|aR-160 (37)<br>aR-200 (45)|aR-200 (37)<br>aR-250 (45)|NZMB2-A250|250|
|A4|1.1-2.2|gG-10 (1,1-1,5)<br>gG-16 (2,2)|gG-32|PKZM0-25|25|
|A5|0.25-3.7|gG-10 (0,25-1,5)<br>gG-16 (2,2-3)<br>gG-20 (3,7)|gG-32|PKZM0-25|25|
|B1|5,5-11|gG-25 (5,5)<br>gG-32 (7,5-11)|gG-80|PKZM4-63|63|
|B2|15|gG-50|gG-100|NZMB1-A100|100|
|C1|18-30|gG-63 (18,5)<br>gG-80 (22)<br>gG-100 (30)|gG-160 (18,5-22)<br>aR-160 (30)|NZMB2-A200|160|
|C2|37-45|aR-160 (37)<br>aR-200 (45)|aR-200 (37)<br>aR-250 (45)|NZMB2-A250|250|

<span id="page-110"></span>

|**Type de**<br>**protection**|**Puissance [kW]**|**Taille de fusible**<br>**recommandée**|**Taille de fusible**<br>**max. recommandée**|**Disjoncteur**<br>**recommandé Moeller**|**Seuil de déclen-**<br>**chement max. [A]**|
|---|---|---|---|---|---|
|A2|1.1-4.0|gG-10 (1,1-3)<br>gG-16 (4)|gG-25|PKZM0-25|25|
|A3|5.5-7.5|gG-16|gG-32|PKZM0-25|25|
|B3|11-18|gG-40|gG-63|PKZM4-50|50|
|B4|22-37|gG-50 (22)<br>gG-63 (30)<br>gG-80 (37)|gG-125|NZMB1-A100|100|
|C3|45-55|gG-100 (45)<br>gG-160 (55)|gG-150 (45)<br>gG-160 (55)|NZMB2-A200|150|
|C4|75-90|aR-200 (75)<br>aR-250 (90)|aR-250|NZMB2-A250|250|
|A4|1,1-4|gG-10 (1,1-3)<br>gG-16 (4)|gG-32|PKZM0-25|25|
|A5|1.1-7.5|gG-10 (1,1-3)<br>gG-16 (4-7,5)|gG-32|PKZM0-25|25|
|B1|11-18,5|gG-40|gG-80|PKZM4-63|63|
|B2|22-30|gG-50 (22)<br>gG-63 (30)|gG-100|NZMB1-A100|100|
|C1|37-55|gG-80 (37)<br>gG-100 (45)<br>gG-160 (55)|gG-160|NZMB2-A200|160|
|C2|75-90|aR-200 (75)<br>aR-250 (90)|aR-250|NZMB2-A250|250|

<span id="page-111"></span>

|**Type de**<br>**protection**|**Puissance [kW]**|**Taille de fusible**<br>**recommandée**|**Taille de fusible**<br>**max. recommandée**|**Disjoncteur**<br>**recommandé**<br>**Moeller**|**Seuil de déclen-**<br>**chement max. [A]**|
|---|---|---|---|---|---|
|A3|5.5-7.5|gG-10 (5,5)<br>gG-16 (7,5)|gG-32|PKZM0-25|25|
|B3|11-18|gG-25 (11)<br>gG-32 (15-18)|gG-63|PKZM4-50|50|
|B4|22-37|gG-40 (22)<br>gG-50 (30)<br>gG-63 (37)|gG-125|NZMB1-A100|100|
|C3|45-55|gG-63 (45)<br>gG-100 (55)|gG-150|NZMB2-A200|150|
|C4|75-90|aR-160 (75)<br>aR-200 (90)|aR-250|NZMB2-A250|250|
|A5|1.1-7.5|gG-10 (1,1-5,5)<br>gG-16 (7,5)|gG-32|PKZM0-25|25|
|B1|11-18|gG-25 (11)<br>gG-32 (15)<br>gG-40 (18,5)|gG-80|PKZM4-63|63|
|B2|22-30|gG-50 (22)<br>gG-63 (30)|gG-100|NZMB1-A100|100|
|C1|37-55|gG-63 (37)<br>gG-100 (45)<br>aR-160 (55)|gG-160 (37-45)<br>aR-250 (55)|NZMB2-A200|160|
|C2|75-90|aR-200 (75-90)|aR-250|NZMB2-A250|250|

**Tableau 6.21 525-600 V, protections de types A, B et C**

|**Type de**<br>**protection**|**Puissance [kW]**|**Taille de fusible**<br>**recommandée**|**Taille de fusible**<br>**max. recommandée**|**Disjoncteur**<br>**recommandé**<br>**Moeller**|**Seuil de déclen-**<br>**chement max. [A]**|
|---|---|---|---|---|---|
|A3|1,1|gG-6|gG-25|-|-|
||1,5|gG-6|gG-25|||
||2,2|gG-6|gG-25|||
||3|gG-10|gG-25|||
||4|gG-10|gG-25|||
||5,5|gG-16|gG-25|||
||7,5|gG-16|gG-25|||
|B2|11|gG-25 (11)|gG-63|-|-|
||15<br>18|gG-32 (15)<br>gG-32 (18)|gG-80 (30)|||
||22|gG-40 (22)||||
||30|gG-63 (30)||||
|C2|37|gG-63 (37)|gG-100 (37)|-|-|
||45<br>55<br>75|gG-80 (45)<br>gG-100 (55)<br>gG-125 (75)|gG-125 (45)<br>gG-160 (55-75)|||
|C3|45|gG-80|gG-100|-|-|
||55|gG-100|gG-125|||

<span id="page-112"></span>

## Conformité UL

Les fusibles et les disjoncteurs doivent obligatoirement être conformes au NEC 2009. Danfoss recommande l'utilisation de composants appartenant à la liste ci-dessous.

L'utilisation des fusibles ci-dessous convient sur un circuit capable de fournir 100 000 Arms (symétriques), 240 V, 480 V, 500 V ou 600 V en fonction de la tension nominale du variateur de fréquence. Avec des fusibles adaptés, le courant nominal de court-circuit du variateur de fréquence (SCCR) s'élève à 100 000 Arms.

|||**Taille**|**de fusible max. reco**|**mmandée**|||
|---|---|---|---|---|---|---|
|**Puissance**<br>**[kW]**|**Bussmann**<br>**Type RK1**<sup>**1)**</sup>|**Bussmann**<br>**Type J**|**Bussmann**<br>**Type T**|**Bussmann**<br>**Type CC**|**Bussmann**<br>**Type CC**|**Bussmann**<br>**Type CC**|
|1,1|KTN-R-10|JKS-10|JJN-10|FNQ-R-10|KTK-R-10|LP-CC-10|
|1,5|KTN-R-15|JKS-15|JJN-15|FNQ-R-15|KTK-R-15|LP-CC-15|
|2,2|KTN-R-20|JKS-20|JJN-20|FNQ-R-20|KTK-R-20|LP-CC-20|
|3,0|KTN-R-25|JKS-25|JJN-25|FNQ-R-25|KTK-R-25|LP-CC-25|
|3,7|KTN-R-30|JKS-30|JJN-30|FNQ-R-30|KTK-R-30|LP-CC-30|
|5,5-7,5|KTN-R-50|KS-50|JJN-50|-|-|-|
|11|KTN-R-60|JKS-60|JJN-60|-|-|-|
|15-18,5|KTN-R-80|JKS-80|JJN-80|-|-|-|
|22|KTN-R-125|JKS-125|JJN-125|-|-|-|
|30|KTN-R-150|JKS-150|JJN-150|-|-|-|
|37|KTN-R-200|JKS-200|JJN-200|-|-|-|
|45|KTN-R-250|JKS-250|JJN-250|-|-|-|

**Tableau 6.23 200-240 V, protections de types A, B et C**

|||**Taille de fusible m**|**ax. recommandée**||
|---|---|---|---|---|
|**Puissance**<br>**[kW]**|**SIBA**<br>**Type RK1**|**Littelfuse**<br>**Type RK1**|**Ferraz-**<br>**Shawmut**<br>**Type CC**|**Ferraz-**<br>**Shawmut**<br>**Type RK1**<sup>**3)**</sup>|
|1,1|5017906-010|KLN-R-10|ATM-R-10|A2K-10-R|
|1,5|5017906-016|KLN-R-15|ATM-R-15|A2K-15-R|
|2,2|5017906-020|KLN-R-20|ATM-R-20|A2K-20-R|
|3,0|5017906-025|KLN-R-25|ATM-R-25|A2K-25-R|
|3,7|5012406-032|KLN-R-30|ATM-R-30|A2K-30-R|
|5,5-7,5|5014006-050|KLN-R-50|-|A2K-50-R|
|11|5014006-063|KLN-R-60|-|A2K-60-R|
|15-18,5|5014006-080|KLN-R-80|-|A2K-80-R|
|22|2028220-125|KLN-R-125|-|A2K-125-R|
|30|2028220-150|KLN-R-150|-|A2K-150-R|
|37|2028220-200|KLN-R-200|-|A2K-200-R|
|45|2028220-250|KLN-R-250|-|A2K-250-R|

<span id="page-113"></span>

## Installation électrique

## Manuel de configuration

||**T**|**aille de fusible max. recomma**|**ndée**||
|---|---|---|---|---|
|**Puissance**<br>**[kW]**|**Bussmann**<br>**Type JFHR2**<sup>**2)**</sup>|**Littelfuse**<br>**JFHR2**|**Ferraz-**<br>**Shawmut**<br>**JFHR2**<sup>**4)**</sup>|**Ferraz-**<br>**Shawmut J**|
|1,1|FWX-10|-|-|HSJ-10|
|1,5|FWX-15|-|-|HSJ-15|
|2,2|FWX-20|-|-|HSJ-20|
|3,0|FWX-25|-|-|HSJ-25|
|3,7|FWX-30|-|-|HSJ-30|
|5,5-7,5|FWX-50|-|-|HSJ-50|
|11|FWX-60|-|-|HSJ-60|
|15-18,5|FWX-80|-|-|HSJ-80|
|22|FWX-125|-|-|HSJ-125|
|30|FWX-150|L25S-150|A25X-150|HSJ-150|
|37|FWX-200|L25S-200|A25X-200|HSJ-200|
|45|FWX-250|L25S-250|A25X-250|HSJ-250|

**Tableau 6.25 200-240 V, protections de types A, B et C**

- 1) Les fusibles KTS de Bussmann peuvent remplacer les fusibles KTN pour les variateurs de fréquence de 240 V.

- 2) Les fusibles FWH de Bussmann peuvent remplacer les fusibles FWX pour les variateurs de fréquence de 240 V.

- 3) Les fusibles A6KR de FERRAZ SHAWMUT peuvent remplacer les fusibles A2KR pour les variateurs de fréquence de 240 V.

- 4) Les fusibles A50X de FERRAZ SHAWMUT peuvent remplacer les fusibles A25X pour les variateurs de fréquence de 240 V.

<span id="page-114"></span>

|||**Taille**|**de fusible max. recom**|**mandée**|||
|---|---|---|---|---|---|---|
|**Puissance**<br>**[kW]**|**Bussmann**<br>**Type RK1**|**Bussmann**<br>**Type J**|**Bussmann**<br>**Type T**|**Bussmann**<br>**Type CC**|**Bussmann**<br>**Type CC**|**Bussmann**<br>**Type CC**|
|1,1|KTS-R-6|JKS-6|JJS-6|FNQ-R-6|KTK-R-6|LP-CC-6|
|1.5-2.2|KTS-R-10|JKS-10|JJS-10|FNQ-R-10|KTK-R-10|LP-CC-10|
|3|KTS-R-15|JKS-15|JJS-15|FNQ-R-15|KTK-R-15|LP-CC-15|
|4|KTS-R-20|JKS-20|JJS-20|FNQ-R-20|KTK-R-20|LP-CC-20|
|5,5|KTS-R-25|JKS-25|JJS-25|FNQ-R-25|KTK-R-25|LP-CC-25|
|7,5|KTS-R-30|JKS-30|JJS-30|FNQ-R-30|KTK-R-30|LP-CC-30|
|11-15|KTS-R-40|JKS-40|JJS-40|-|-|-|
|18|KTS-R-50|JKS-50|JJS-50|-|-|-|
|22|KTS-R-60|JKS-60|JJS-60|-|-|-|
|30|KTS-R-80|JKS-80|JJS-80|-|-|-|
|37|KTS-R-100|JKS-100|JJS-100|-|-|-|
|45|KTS-R-125|JKS-125|JJS-125|-|-|-|
|55|KTS-R-150|JKS-150|JJS-150|-|-|-|
|75|KTS-R-200|JKS-200|JJS-200|-|-|-|
|90|KTS-R-250|JKS-250|JJS-250|-|-|-|

**Tableau 6.26 380-480 V, protections de types A, B et C**

|||**Taille de fusible m**|**ax. recommandée**||
|---|---|---|---|---|
|**Puissance**<br>**[kW]**|**SIBA**<br>**Type RK1**|**Littelfuse**<br>**Type RK1**|**Ferraz-**<br>**Shawmut**<br>**Type CC**|**Ferraz-**<br>**Shawmut**<br>**Type RK1**|
|1.1-2.2|5017906-010|KLS-R-10|ATM-R-10|A6K-10-R|
|3|5017906-016|KLS-R-15|ATM-R-15|A6K-15-R|
|4|5017906-020|KLS-R-20|ATM-R-20|A6K-20-R|
|5,5|5017906-025|KLS-R-25|ATM-R-25|A6K-25-R|
|7,5|5012406-032|KLS-R-30|ATM-R-30|A6K-30-R|
|11-15|5014006-040|KLS-R-40|-|A6K-40-R|
|18|5014006-050|KLS-R-50|-|A6K-50-R|
|22|5014006-063|KLS-R-60|-|A6K-60-R|
|30|2028220-100|KLS-R-80|-|A6K-80-R|
|37|2028220-125|KLS-R-100|-|A6K-100-R|
|45|2028220-125|KLS-R-125|-|A6K-125-R|
|55|2028220-160|KLS-R-150|-|A6K-150-R|
|75|2028220-200|KLS-R-200|-|A6K-200-R|
|90|2028220-250|KLS-R-250|-|A6K-250-R|

<span id="page-115"></span>

|||**Taille de fusible**|**max. recommandée**||
|---|---|---|---|---|
|**Puissance**<br>**[kW]**|**Bussmann**<br>**JFHR2**|**Ferraz- Shawmut**<br>**J**|**Ferraz- Shawmut**<br>**JFHR2**<sup>**1)**</sup>|**Littelfuse**<br>**JFHR2**|
|1.1-2.2|FWH-10|HSJ-10|-|-|
|3|FWH-15|HSJ-15|-|-|
|4|FWH-20|HSJ-20|-|-|
|5,5|FWH-25|HSJ-25|-|-|
|7,5|FWH-30|HSJ-30|-|-|
|11-15|FWH-40|HSJ-40|-|-|
|18|FWH-50|HSJ-50|-|-|
|22|FWH-60|HSJ-60|-|-|
|30|FWH-80|HSJ-80|-|-|
|37|FWH-100|HSJ-100|-|-|
|45|FWH-125|HSJ-125|-|-|
|55|FWH-150|HSJ-150|-|-|
|75|FWH-200|HSJ-200|A50-P-225|L50-S-225|
|90|FWH-250|HSJ-250|A50-P-250|L50-S-250|

**Tableau 6.28 380-480 V, protections de types A, B et C**

1) Les fusibles A50QS de Ferraz-Shawmut peuvent remplacer les fusibles A50P.

|||**Taille**|**de fusible max. reco**|**mmandée**|||
|---|---|---|---|---|---|---|
|**Puissance**<br>**[kW]**|**Bussmann**<br>**Type RK1**|**Bussmann**<br>**Type J**|**Bussmann**<br>**Type T**|**Bussmann**<br>**Type CC**|**Bussmann**<br>**Type CC**|**Bussmann**<br>**Type CC**|
|1,1|KTS-R-5|JKS-5|JJS-6|FNQ-R-5|KTK-R-5|LP-CC-5|
|1.5-2.2|KTS-R-10|JKS-10|JJS-10|FNQ-R-10|KTK-R-10|LP-CC-10|
|3|KTS-R15|JKS-15|JJS-15|FNQ-R-15|KTK-R-15|LP-CC-15|
|4|KTS-R20|JKS-20|JJS-20|FNQ-R-20|KTK-R-20|LP-CC-20|
|5,5|KTS-R-25|JKS-25|JJS-25|FNQ-R-25|KTK-R-25|LP-CC-25|
|7,5|KTS-R-30|JKS-30|JJS-30|FNQ-R-30|KTK-R-30|LP-CC-30|
|11-15|KTS-R-35|JKS-35|JJS-35|-|-|-|
|18|KTS-R-45|JKS-45|JJS-45|-|-|-|
|22|KTS-R-50|JKS-50|JJS-50|-|-|-|
|30|KTS-R-60|JKS-60|JJS-60|-|-|-|
|37|KTS-R-80|JKS-80|JJS-80|-|-|-|
|45|KTS-R-100|JKS-100|JJS-100|-|-|-|
|55|KTS-R-125|JKS-125|JJS-125|-|-|-|
|75|KTS-R-150|JKS-150|JJS-150|-|-|-|
|90|KTS-R-175|JKS-175|JJS-175|-|-|-|

<span id="page-116"></span>

## Installation électrique

||**Taill**|**e de fusible max. recommand**|**ée**||
|---|---|---|---|---|
|**Puissance**<br>**[kW]**|**SIBA**<br>**Type RK1**|**Littelfuse**<br>**Type RK1**|**Ferraz-**<br>**Shawmut**<br>**Type RK1**|**Ferraz-**<br>**Shawmut J**|
|1,1|5017906-005|KLS-R-005|A6K-5-R|HSJ-6|
|1.5-2.2|5017906-010|KLS-R-010|A6K-10-R|HSJ-10|
|3|5017906-016|KLS-R-015|A6K-15-R|HSJ-15|
|4|5017906-020|KLS-R-020|A6K-20-R|HSJ-20|
|5,5|5017906-025|KLS-R-025|A6K-25-R|HSJ-25|
|7,5|5017906-030|KLS-R-030|A6K-30-R|HSJ-30|
|11-15|5014006-040|KLS-R-035|A6K-35-R|HSJ-35|
|18|5014006-050|KLS-R-045|A6K-45-R|HSJ-45|
|22|5014006-050|KLS-R-050|A6K-50-R|HSJ-50|
|30|5014006-063|KLS-R-060|A6K-60-R|HSJ-60|
|37|5014006-080|KLS-R-075|A6K-80-R|HSJ-80|
|45|5014006-100|KLS-R-100|A6K-100-R|HSJ-100|
|55|2028220-125|KLS-R-125|A6K-125-R|HSJ-125|
|75|2028220-150|KLS-R-150|A6K-150-R|HSJ-150|
|90|2028220-200|KLS-R-175|A6K-175-R|HSJ-175|

**Tableau 6.30 525-600 V, protections de types A, B et C**

1) Les fusibles 170M de Bussmann présentés utilisent l'indicateur visuel -/80 : les fusibles avec indicateur –TN/80 Type T, -/110 ou TN/110 Type T de même taille et même intensité peuvent être substitués.

|||**Taille**|**de fusible max. reco**|**mmandée**|||
|---|---|---|---|---|---|---|
|**Puissance**<br>**[kW]**|**Bussmann**<br>**Type RK1**|**Bussmann**<br>**Type J**|**Bussmann**<br>**Type T**|**Bussmann**<br>**Type CC**|**Bussmann**<br>**Type CC**|**Bussmann**<br>**Type CC**|
|1,1|KTS-R-5|JKS-5|JJS-6|FNQ-R-5|KTK-R-5|LP-CC-5|
|1.5-2.2|KTS-R-10|JKS-10|JJS-10|FNQ-R-10|KTK-R-10|LP-CC-10|
|3|KTS-R15|JKS-15|JJS-15|FNQ-R-15|KTK-R-15|LP-CC-15|
|4|KTS-R20|JKS-20|JJS-20|FNQ-R-20|KTK-R-20|LP-CC-20|
|5,5|KTS-R-25|JKS-25|JJS-25|FNQ-R-25|KTK-R-25|LP-CC-25|
|7,5|KTS-R-30|JKS-30|JJS-30|FNQ-R-30|KTK-R-30|LP-CC-30|
|11-15|KTS-R-35|JKS-35|JJS-35|-|-|-|
|18|KTS-R-45|JKS-45|JJS-45|-|-|-|
|22|KTS-R-50|JKS-50|JJS-50|-|-|-|
|30|KTS-R-60|JKS-60|JJS-60|-|-|-|
|37|KTS-R-80|JKS-80|JJS-80|-|-|-|
|45|KTS-R-100|JKS-100|JJS-100|-|-|-|
|55|KTS-R-125|JKS-125|JJS-125|-|-|-|
|75|KTS-R-150|JKS-150|JJS-150|-|-|-|
|90|KTS-R-175|JKS-175|JJS-175|-|-|-|

<span id="page-117"></span>

## Installation électrique

## Manuel de configuration

|||||**Taille de**|**fusible max. recom**|**mandée**|||
|---|---|---|---|---|---|---|---|---|
|**Puissance**<br>**[kW]**|**Fusible**<br>**d'entrée**<br>**max.**|**Bussmann**<br>**E52273**<br>**RK1/JDDZ**|**Bussmann**<br>**E4273**<br>**J/JDDZ**|**Bussmann**<br>**E4273**<br>**T/JDDZ**|**SIBA**<br>**E180276**<br>**RK1/JDDZ**|**LittelFuse**<br>**E81895**<br>**RK1/JDDZ**|**Ferraz-**<br>**Shawmut**<br>**E163267/E2137**<br>**RK1/JDDZ**|**Ferraz-**<br>**Shawmut**<br>**E2137**<br>**J/HSJ**|
|11-15|30 A|KTS-R-30|JKS-30|JKJS-30|5017906-030|KLS-R-030|A6K-30-R|HST-30|
|18,5|45 A|KTS-R-45|JKS-45|JJS-45|5014006-050|KLS-R-045|A6K-45-R|HST-45|
|30|60 A|KTS-R-60|JKS-60|JJS-60|5014006-063|KLS-R-060|A6K-60-R|HST-60|
|37|80 A|KTS-R-80|JKS-80|JJS-80|5014006-080|KLS-R-075|A6K-80-R|HST-80|
|45|90 A|KTS-R-90|JKS-90|JJS-90|5014006-100|KLS-R-090|A6K-90-R|HST-90|
|55|100 A|KTS-R-100|JKS-100|JJS-100|5014006-100|KLS-R-100|A6K-100-R|HST-100|
|75|125 A|KTS-R-125|JKS-125|JJS-125|2028220-125|KLS-150|A6K-125-R|HST-125|
|90|150 A|KTS-R-150|JKS-150|JJS-150|2028220-150|KLS-175|A6K-150-R|HST-150|

**Tableau 6.32 *525-690 V, protections de types B et C**

* Conformité UL uniquement 525-600 V

<span id="page-118"></span>
