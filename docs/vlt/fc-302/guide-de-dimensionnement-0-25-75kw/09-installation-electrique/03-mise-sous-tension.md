# 9.3 Mise sous tension

Il est obligatoire de mettre l'alimentation à la terre en utilisant la borne 95 du variateur de fréquence (voir le chapitre 9.1.1 Mise à la terre).

La section de câble du raccordement à la terre doit être d'au moins 10 mm<sup>2</sup> ou 2 fils de tension secteur doivent comporter des terminaisons séparées conformément à la norme EN 50178. Utiliser un câble non blindé.

![](../_img/p0122-09.png){width=307px}

**AVIS!**

### Au-delà 480 V RMS

## RISQUE DE DOMMAGE SUR LE VARIATEUR DE FRÉQUENCE AVEC UN FILTRE RFI INSTALLÉ

**En cas d'installation sur un réseau mis à la terre en étoile ou IT (notamment un état de défaut de terre), la tension d'entrée secteur dans la plage de 380-500 V (T4, T5) ne doit pas dépasser 480 V RMS entre le secteur et la terre.**

Pour certaines protections, le montage est différent si le variateur de fréquence est configuré à l'usine avec un commutateur secteur. Les différents scénarii sont illustrés ci-après.

## Raccordement secteur des protections A1, A2 et A3 :AVIS!

**Le connecteur embrochable de puissance peut être utilisé sur les variateurs de fréquence jusqu'à 7,5 kW.**

1. Insérer les deux vis dans la plaque de découplage, positionner cette dernière et serrer les vis.

2. S'assurer que le variateur de fréquence est mis correctement à la terre. Raccorder à la prise de terre (borne 95). Utiliser une vis du sac d'accessoires.

3. Placer le connecteur embrochable 91 (L1), 92 (L2), 93 (L3) du sac d'accessoires sur les bornes étiquetées MAINS à la base du variateur de fréquence.

4. Fixer les fils secteur sur le connecteur embrochable secteur.

5. Soutenir le câble avec les supports fournis.

**Illustration 9.16 Mise sous tension**

**AVIS!**

**L'utilisation de fusibles et/ou de disjoncteurs du côté alimentation est obligatoire afin d'assurer la conformité aux normes CEI 60364 pour CE et NEC 2009 pour UL (voir le chapitre 9.3.1.4 Conformité UL).**

<span id="page-123"></span>

![](../_img/p0123-01.png){width=644px}

*Illustration 9.19 Montage de la fiche secteur et serrage des fils*

*Illustration 9.17 Plaque support*

*Illustration 9.20 Serrer la patte de fixation*

**Illustration 9.18 Serrage du câble de terre**

<span id="page-124"></span>

![](../_img/p0124-03.png){width=308px}

**Illustration 9.21 Connexion au secteur et à la terre sans sectionneur**

![](../_img/p0124-05.png){width=308px}

![](../_img/p0124-06.png){width=308px}

**Illustration 9.23 Raccordement au secteur des protections B1 et B2**

![](../_img/p0124-08.png){width=8px}

**Illustration 9.22 Connexion au secteur et à la terre avec sectionneur**

En cas d'utilisation d'un sectionneur (protections A4/A5), monter la terre sur le côté gauche du variateur de fréquence.

**Illustration 9.24 Raccordement au secteur de la protection B3**

<span id="page-125"></span>

![](../_img/p0125-03.png){width=641px}

*Illustration 9.25 Raccordement secteur protection B4*

**Illustration 9.26 Raccordement secteur des protections C1 et C2 (IP21/NEMA Type 1 et IP55/66/NEMA Type 12).**

<span id="page-126"></span>

![](../_img/p0126-03.png){width=308px}

**Illustration 9.27 Raccordement au secteur protections C3 (IP20).**

## 9.3.1 Fusibles et disjoncteurs

### 9.3.1.1 Fusibles

Il est recommandé d'utiliser des fusibles et/ou des disjoncteurs du côté de l'alimentation comme protection en cas de panne d'un composant interne au variateur de fréquence (première panne).

**AVIS!**

**L'utilisation de fusibles et/ou de disjoncteurs du côté alimentation est obligatoire afin d'assurer la conformité les normes CEI 60364 pour CE et NEC 2009 pour UL.**

### Protection du circuit de dérivation

Pour protéger l'installation contre les risques électriques et d'incendie, tous les circuits de dérivation d'une installation, d'un appareillage de connexion, de machines, etc. doivent être protégés contre les courts-circuits et les surcourants, conformément aux réglementations nationales et internationales.

**AVIS!**

**Pour UL, les recommandations données ne traitent pas la protection du circuit de dérivation.**

![](../_img/p0126-14.png){width=308px}

**Illustration 9.28 Raccordement au secteur protections C4 (IP20).**

### Protection contre les courts-circuits

Danfoss recommande d'utiliser les fusibles/disjoncteurs mentionnés ci-dessous pour protéger le personnel d'entretien et l'équipement en cas de panne d'un composant interne au variateur de fréquence.

### 9.3.1.2 Recommandations

Les tableaux du chapitre 9.3.1 Fusibles et disjoncteurs donnent la liste des courants nominaux recommandés. Les fusibles de type gG sont recommandés pour des puissances faibles à moyennes. Pour des puissances plus élevées, les fusibles aR sont recommandés. Les disjoncteurs de type Moeller sont recommandés. Il est possible d'utiliser d'autres types de disjoncteur à condition que leur énergie dans le variateur de fréquence se limite à un seuil inférieur ou équivalent à celui des disjoncteurs de type Moeller.

Si des fusibles/disjoncteurs conformes aux recommandations sont utilisés, les dommages éventuels du variateur de fréquence se limitent principalement à des dommages internes à l'unité.

Voir la note applicative Fusibles et disjoncteurs MN90T pour plus d'informations.

<span id="page-127"></span>

### 9.3.1.3 Conformité CE

Les fusibles et les disjoncteurs doivent obligatoirement être conformes à la norme CEI 60364. Danfoss recommande l'utilisation de la sélection suivante :

L'utilisation des fusibles ci-dessous convient sur un circuit capable de fournir 100 000 Arms (symétriques), 240 V, 500 V, 600 V ou 690 V en fonction de la tension nominale du variateur de fréquence. Avec des fusibles adaptés, le courant nominal de court-circuit du variateur de fréquence (SCCR) s'élève à 100 000 Arms.

Les fusibles homologués UL suivants conviennent :

- Fusibles UL248-4 classe CC

- Fusibles UL248-8 classe J

- Fusibles UL248-12 classe R (RK1)

- Fusibles UL248-15 classe T

Les tailles max. et les types de fusible suivants ont été testés :

|**Protection**|**Puissance [kW]**|**Taille de fusible**<br>**recommandée**|**Fusible**<br>**max. recommandé**|**Disjoncteur**<br>**recommandé**<br>**Moeller**|**Seuil de déclen-**<br>**chement max. [A]**|
|---|---|---|---|---|---|
|A1|0.25-1.5|gG-10|gG-25|PKZM0-10|10|
|A2|0.25-2.2|gG-10 (0,25-1,5)<br>gG-16 (2,2)|gG-25|PKZM0-16|16|
|A3|3.0-3.7|gG-16 (3)<br>gG-20 (3,7)|gG-32|PKZM0-25|25|
|A4|0.25-2.2|gG-10 (0,25-1,5)<br>gG-16 (2,2)|gG-32|PKZM0-25|25|
|A5|0.25-3.7|gG-10 (0,25-1,5)<br>gG-16 (2,2-3)<br>gG-20 (3,7)|gG-32|PKZM0-25|25|
|B1|5.5-7.5|gG-25 (5,5)<br>gG-32 (7,5)|gG-80|PKZM4-63|63|
|B2|11|gG-50|gG-100|NZMB1-A100|100|
|B3|5,5|gG-25|gG-63|PKZM4-50|50|
|B4|7,5-15|gG-32 (7,5)<br>gG-50 (11)<br>gG-63 (15)|gG-125|NZMB1-A100|100|
|C1|15-22|gG-63 (15)<br>gG-80 (18,5)<br>gG-100 (22)|gG-160 (15-18,5)<br>aR-160 (22)|NZMB2-A200|160|
|C2|30-37|aR-160 (30)<br>aR-200 (37)|aR-200 (30)<br>aR-250 (37)|NZMB2-A250|250|
|C3|18,5-22|gG-80 (18,5)<br>aR-125 (22)|gG-150 (18,5)<br>aR-160 (22)|NZMB2-A200|150|
|C4|30-37|aR-160 (30)<br>aR-200 (37)|aR-200 (30)<br>aR-250 (37)|NZMB2-A250|250|

**Tableau 9.3 200-240 V, types de protection A, B et C**

<span id="page-128"></span>

|**Protection**|**Puissance [kW]**|**Taille de fusible**<br>**recommandée**|**Fusible**<br>**max. recommandé**|**Disjoncteur**<br>**recommandé Moeller**|**Seuil de déclen-**<br>**chement max. [A]**|
|---|---|---|---|---|---|
|A1|0.37-1.5|gG-10|gG-25|PKZM0-10|10|
|A2|0.37-4.0|gG-10 (0,37-3)<br>gG-16 (4)|gG-25|PKZM0-16|16|
|A3|5.5-7.5|gG-16|gG-32|PKZM0-25|25|
|A4|0,37-4|gG-10 (0,37-3)<br>gG-16 (4)|gG-32|PKZM0-25|25|
|A5|0.37-7.5|gG-10 (0,37-3)<br>gG-16 (4-7,5)|gG-32|PKZM0-25|25|
|B1|11-15|gG-40|gG-80|PKZM4-63|63|
|B2|18,5-22|gG-50 (18,5)<br>gG-63 (22)|gG-100|NZMB1-A100|100|
|B3|11-15|gG-40|gG-63|PKZM4-50|50|
|B4|18,5-30|gG-50 (18,5)<br>gG-63 (22)<br>gG-80 (30)|gG-125|NZMB1-A100|100|
|C1|30-45|gG-80 (30)<br>gG-100 (37)<br>gG-160 (45)|gG-160|NZMB2-A200|160|
|C2|55-75|aR-200 (55)<br>aR-250 (75)|aR-250|NZMB2-A250|250|
|C3|37-45|gG-100 (37)<br>gG-160 (45)|gG-150 (37)<br>gG-160 (45)|NZMB2-A200|150|
|C4|55-75|aR-200 (55)<br>aR-250 (75)|aR-250|NZMB2-A250|250|

<span id="page-129"></span>

|**Protection**|**Puissance [kW]**|**Taille de fusible**<br>**recommandée**|**Fusible**<br>**max. recommandé**|**Disjoncteur**<br>**recommandé**<br>**Moeller**|**Seuil de déclen-**<br>**chement max. [A]**|
|---|---|---|---|---|---|
|A2|0-75-4,0|gG-10|gG-25|PKZM0-16|16|
|A3|5.5-7.5|gG-10 (5,5)<br>gG-16 (7,5)|gG-32|PKZM0-25|25|
|A5|0.75-7.5|gG-10 (0,75-5,5)<br>gG-16 (7,5)|gG-32|PKZM0-25|25|
|B1|11-18|gG-25 (11)<br>gG-32 (15)<br>gG-40 (18,5)|gG-80|PKZM4-63|63|
|B2|22-30|gG-50 (22)<br>gG-63 (30)|gG-100|NZMB1-A100|100|
|B3|11-15|gG-25 (11)<br>gG-32 (15)|gG-63|PKZM4-50|50|
|B4|18,5-30|gG-40 (18,5)<br>gG-50 (22)<br>gG-63 (30)|gG-125|NZMB1-A100|100|
|C1|37-55|gG-63 (37)<br>gG-100 (45)<br>aR-160 (55)|gG-160 (37-45)<br>aR-250 (55)|NZMB2-A200|160|
|C2|75|aR-200 (75)|aR-250|NZMB2-A250|250|
|C3|37-45|gG-63 (37)<br>gG-100 (45)|gG-150|NZMB2-A200|150|
|C4|55-75|aR-160 (55)<br>aR-200 (75)|aR-250|NZMB2-A250|250|

**Tableau 9.5 525-600 V, types de protection A, B et C**

|**Protection**|**Puissance [kW]**|**Taille de fusible**<br>**recommandée**|**Fusible**<br>**max. recommandé**|**Disjoncteur**<br>**recommandé**<br>**Moeller**|**Seuil de déclen-**<br>**chement max. [A]**|
|---|---|---|---|---|---|
|A3|1,1|gG-6|gG-25|PKZM0-16|16|
||1,5|gG-6|gG-25|||
||2,2|gG-6|gG-25|||
||3|gG-10|gG-25|||
||4|gG-10|gG-25|||
||5,5|gG-16|gG-25|||
||7,5|gG-16|gG-25|||
|B2/B4|11<br>15|gG-25 (11)<br>gG-32 (15)|gG-63|-|-|
||18<br>22|gG-32 (18)<br>gG-40 (22)||||
|B4/C2|30|gG-63 (30)|gG-80 (30)|-|-|
|C2/C3|37<br>45|gG-63 (37)<br>gG-80 (45)|gG-100 (37)<br>gG-125 (45)|||
|C2|55|gG-100 (55)|gG-160 (55-75)|||
||75|gG-125 (75)||||

<span id="page-130"></span>

### 9.3.1.4 Conformité UL

L'utilisation des fusibles ci-dessous convient sur un circuit capable de fournir 100 000 Arms (symétriques), 240 V, 500 V ou 600 V en fonction de la tension nominale du variateur de fréquence. Avec des fusibles adaptés, le courant nominal de courtcircuit du variateur de fréquence (SCCR) est de 100 000 Arms.

Les fusibles et les disjoncteurs doivent obligatoirement être conformes à la norme NEC 2009. Danfoss recommande l'utilisation de la sélection suivante :

|||**Taille**|**de fusible max. reco**|**mmandée**|||
|---|---|---|---|---|---|---|
|**Puissance**<br>**[kW]**|**Bussmann**<br>**Type RK1**<sup>**1)**</sup>|**Bussmann**<br>**Type J**|**Bussmann**<br>**Type T**|**Bussmann**<br>**Type CC**|**Bussmann**<br>**Type CC**|**Bussmann**<br>**Type CC**|
|0.25-0.37|KTN-R-05|JKS-05|JJN-05|FNQ-R-5|KTK-R-5|LP-CC-5|
|0.55-1.1|KTN-R-10|JKS-10|JJN-10|FNQ-R-10|KTK-R-10|LP-CC-10|
|1,5|KTN-R-15|JKS-15|JJN-15|FNQ-R-15|KTK-R-15|LP-CC-15|
|2,2|KTN-R-20|JKS-20|JJN-20|FNQ-R-20|KTK-R-20|LP-CC-20|
|3,0|KTN-R-25|JKS-25|JJN-25|FNQ-R-25|KTK-R-25|LP-CC-25|
|3,7|KTN-R-30|JKS-30|JJN-30|FNQ-R-30|KTK-R-30|LP-CC-30|
|5.5|KTN-R-50|KS-50|JJN-50|-|-|-|
|7,5|KTN-R-60|JKS-60|JJN-60|-|-|-|
|11|KTN-R-80|JKS-80|JJN-80|-|-|-|
|15-18,5|KTN-R-125|JKS-125|JJN-125|-|-|-|
|22|KTN-R-150|JKS-150|JJN-150|-|-|-|
|30|KTN-R-200|JKS-200|JJN-200|-|-|-|
|37|KTN-R-250|JKS-250|JJN-250|-|-|-|

**Tableau 9.7 200-240 V, Protections de types A, B et C**

|||**Taille de fusible m**|**ax. recommandée**||
|---|---|---|---|---|
|**Puissance**<br>**[kW]**|**SIBA**<br>**Type RK1**|**Littel fuse**<br>**Type RK1**|**Ferraz-**<br>**Shawmut**<br>**Type CC**|**Ferraz-**<br>**Shawmut**<br>**Type RK1**<sup>**3)**</sup>|
|0.25-0.37|5017906-005|KLN-R-05|ATM-R-05|A2K-05-R|
|0.55-1.1|5017906-010|KLN-R-10|ATM-R-10|A2K-10-R|
|1,5|5017906-016|KLN-R-15|ATM-R-15|A2K-15-R|
|2,2|5017906-020|KLN-R-20|ATM-R-20|A2K-20-R|
|3,0|5017906-025|KLN-R-25|ATM-R-25|A2K-25-R|
|3,7|5012406-032|KLN-R-30|ATM-R-30|A2K-30-R|
|5.5|5014006-050|KLN-R-50|-|A2K-50-R|
|7,5|5014006-063|KLN-R-60|-|A2K-60-R|
|11|5014006-080|KLN-R-80|-|A2K-80-R|
|15-18,5|2028220-125|KLN-R-125|-|A2K-125-R|
|22|2028220-150|KLN-R-150|-|A2K-150-R|
|30|2028220-200|KLN-R-200|-|A2K-200-R|
|37|2028220-250|KLN-R-250|-|A2K-250-R|

<span id="page-131"></span>

||**T**|**aille de fusible max. recomma**|**ndée**||
|---|---|---|---|---|
|**Puissance**<br>**[kW]**|**Bussmann**<br>**Type JFHR2**<sup>**2)**</sup>|**Littel fuse**<br>**JFHR2**|**Ferraz-**<br>**Shawmut**<br>**JFHR2**<sup>**4)**</sup>|**Ferraz-**<br>**Shawmut J**|
|0.25-0.37|FWX-5|-|-|HSJ-6|
|0.55-1.1|FWX-10|-|-|HSJ-10|
|1,5|FWX-15|-|-|HSJ-15|
|2,2|FWX-20|-|-|HSJ-20|
|3,0|FWX-25|-|-|HSJ-25|
|3,7|FWX-30|-|-|HSJ-30|
|5.5|FWX-50|-|-|HSJ-50|
|7,5|FWX-60|-|-|HSJ-60|
|11|FWX-80|-|-|HSJ-80|
|15-18,5|FWX-125|-|-|HSJ-125|
|22|FWX-150|L25S-150|A25X-150|HSJ-150|
|30|FWX-200|L25S-200|A25X-200|HSJ-200|
|37|FWX-250|L25S-250|A25X-250|HSJ-250|

**Tableau 9.9 200-240 V, Protections de types A, B et C**

- 1) Les fusibles KTS de Bussmann peuvent remplacer les fusibles KTN pour les variateurs de fréquence de 240 V.

- 2) Les fusibles FWH de Bussmann peuvent remplacer les fusibles FWX pour les variateurs de fréquence de 240 V.

- 3) Les fusibles A6KR de FERRAZ SHAWMUT peuvent remplacer les fusibles A2KR pour les variateurs de fréquence de 240 V.

- 4) Les fusibles A50X de FERRAZ SHAWMUT peuvent remplacer les fusibles A25X pour les variateurs de fréquence de 240 V.

|||**Taille**|**de fusible max. reco**|**mmandée**|||
|---|---|---|---|---|---|---|
|**Puissance**<br>**[kW]**|**Bussmann**<br>**Type RK1**|**Bussmann**<br>**Type J**|**Bussmann**<br>**Type T**|**Bussmann**<br>**Type CC**|**Bussmann**<br>**Type CC**|**Bussmann**<br>**Type CC**|
|0,37-1.1|KTS-R-6|JKS-6|JJS-6|FNQ-R-6|KTK-R-6|LP-CC-6|
|1.5-2.2|KTS-R-10|JKS-10|JJS-10|FNQ-R-10|KTK-R-10|LP-CC-10|
|3|KTS-R-15|JKS-15|JJS-15|FNQ-R-15|KTK-R-15|LP-CC-15|
|4|KTS-R-20|JKS-20|JJS-20|FNQ-R-20|KTK-R-20|LP-CC-20|
|5.5|KTS-R-25|JKS-25|JJS-25|FNQ-R-25|KTK-R-25|LP-CC-25|
|7,5|KTS-R-30|JKS-30|JJS-30|FNQ-R-30|KTK-R-30|LP-CC-30|
|11|KTS-R-40|JKS-40|JJS-40|-|-|-|
|15|KTS-R-50|JKS-50|JJS-50|-|-|-|
|18|KTS-R-60|JKS-60|JJS-60|-|-|-|
|22|KTS-R-80|JKS-80|JJS-80|-|-|-|
|30|KTS-R-100|JKS-100|JJS-100|-|-|-|
|37|KTS-R-125|JKS-125|JJS-125|-|-|-|
|45|KTS-R-150|JKS-150|JJS-150|-|-|-|
|55|KTS-R-200|JKS-200|JJS-200|-|-|-|
|75|KTS-R-250|JKS-250|JJS-250|-|-|-|

<span id="page-132"></span>

|||**Taille de fusible m**|**ax. recommandée**||
|---|---|---|---|---|
|**Puissance**<br>**[kW]**|**SIBA**<br>**Type RK1**|**Littel fuse**<br>**Type RK1**|**Ferraz-**<br>**Shawmut**<br>**Type CC**|**Ferraz-**<br>**Shawmut**<br>**Type RK1**|
|0,37-1.1|5017906-006|KLS-R-6|ATM-R-6|A6K-6-R|
|1.5-2.2|5017906-010|KLS-R-10|ATM-R-10|A6K-10-R|
|3|5017906-016|KLS-R-15|ATM-R-15|A6K-15-R|
|4|5017906-020|KLS-R-20|ATM-R-20|A6K-20-R|
|5.5|5017906-025|KLS-R-25|ATM-R-25|A6K-25-R|
|7,5|5012406-032|KLS-R-30|ATM-R-30|A6K-30-R|
|11|5014006-040|KLS-R-40|-|A6K-40-R|
|15|5014006-050|KLS-R-50|-|A6K-50-R|
|18|5014006-063|KLS-R-60|-|A6K-60-R|
|22|2028220-100|KLS-R-80|-|A6K-80-R|
|30|2028220-125|KLS-R-100|-|A6K-100-R|
|37|2028220-125|KLS-R-125|-|A6K-125-R|
|45|2028220-160|KLS-R-150|-|A6K-150-R|
|55|2028220-200|KLS-R-200|-|A6K-200-R|
|75|2028220-250|KLS-R-250|-|A6K-250-R|

**Tableau 9.11 380-500 V, protections de types A, B et C**

|||**Taille de fusible**|**max. recommandée**||
|---|---|---|---|---|
|**Puissance**<br>**[kW]**|**Bussmann**<br>**JFHR2**|**Ferraz- Shawmut J**|**Ferraz- Shawmut**<br>**JFHR2**<sup>**1)**</sup>|**Littel fuse**<br>**JFHR2**|
|0,37-1.1|FWH-6|HSJ-6|-|-|
|1.5-2.2|FWH-10|HSJ-10|-|-|
|3|FWH-15|HSJ-15|-|-|
|4|FWH-20|HSJ-20|-|-|
|5.5|FWH-25|HSJ-25|-|-|
|7,5|FWH-30|HSJ-30|-|-|
|11|FWH-40|HSJ-40|-|-|
|15|FWH-50|HSJ-50|-|-|
|18|FWH-60|HSJ-60|-|-|
|22|FWH-80|HSJ-80|-|-|
|30|FWH-100|HSJ-100|-|-|
|37|FWH-125|HSJ-125|-|-|
|45|FWH-150|HSJ-150|-|-|
|55|FWH-200|HSJ-200|A50-P-225|L50-S-225|
|75|FWH-250|HSJ-250|A50-P-250|L50-S-250|

1) Les fusibles A50QS de Ferraz-Shawmut peuvent remplacer les fusibles A50P.

<span id="page-133"></span>

|||**Taille**|**de fusible max. reco**|**mmandée**|||
|---|---|---|---|---|---|---|
|**Puissance**<br>**[kW]**|**Bussmann**<br>**Type RK1**|**Bussmann**<br>**Type J**|**Bussmann**<br>**Type T**|**Bussmann**<br>**Type CC**|**Bussmann**<br>**Type CC**|**Bussmann**<br>**Type CC**|
|0.75-1.1|KTS-R-5|JKS-5|JJS-6|FNQ-R-5|KTK-R-5|LP-CC-5|
|1.5-2.2|KTS-R-10|JKS-10|JJS-10|FNQ-R-10|KTK-R-10|LP-CC-10|
|3|KTS-R15|JKS-15|JJS-15|FNQ-R-15|KTK-R-15|LP-CC-15|
|4|KTS-R20|JKS-20|JJS-20|FNQ-R-20|KTK-R-20|LP-CC-20|
|5,5|KTS-R-25|JKS-25|JJS-25|FNQ-R-25|KTK-R-25|LP-CC-25|
|7,5|KTS-R-30|JKS-30|JJS-30|FNQ-R-30|KTK-R-30|LP-CC-30|
|11|KTS-R-35|JKS-35|JJS-35|-|-|-|
|15|KTS-R-45|JKS-45|JJS-45|-|-|-|
|18|KTS-R-50|JKS-50|JJS-50|-|-|-|
|22|KTS-R-60|JKS-60|JJS-60|-|-|-|
|30|KTS-R-80|JKS-80|JJS-80|-|-|-|
|37|KTS-R-100|JKS-100|JJS-100|-|-|-|
|45|KTS-R-125|JKS-125|JJS-125|-|-|-|
|55|KTS-R-150|JKS-150|JJS-150|-|-|-|
|75|KTS-R-175|JKS-175|JJS-175|-|-|-|

**Tableau 9.13 525-600 V, types de protection A, B et C**

||**Taill**|**e de fusible max. recommand**|**ée**||
|---|---|---|---|---|
|**Puissance**<br>**[kW]**|**SIBA**<br>**Type RK1**|**Littel fuse**<br>**Type RK1**|**Ferraz-**<br>**Shawmut**<br>**Type RK1**|**Ferraz-**<br>**Shawmut J**|
|0.75-1.1|5017906-005|KLS-R-005|A6K-5-R|HSJ-6|
|1.5-2.2|5017906-010|KLS-R-010|A6K-10-R|HSJ-10|
|3|5017906-016|KLS-R-015|A6K-15-R|HSJ-15|
|4|5017906-020|KLS-R-020|A6K-20-R|HSJ-20|
|5,5|5017906-025|KLS-R-025|A6K-25-R|HSJ-25|
|7,5|5017906-030|KLS-R-030|A6K-30-R|HSJ-30|
|11|5014006-040|KLS-R-035|A6K-35-R|HSJ-35|
|15|5014006-050|KLS-R-045|A6K-45-R|HSJ-45|
|18|5014006-050|KLS-R-050|A6K-50-R|HSJ-50|
|22|5014006-063|KLS-R-060|A6K-60-R|HSJ-60|
|30|5014006-080|KLS-R-075|A6K-80-R|HSJ-80|
|37|5014006-100|KLS-R-100|A6K-100-R|HSJ-100|
|45|2028220-125|KLS-R-125|A6K-125-R|HSJ-125|
|55|2028220-150|KLS-R-150|A6K-150-R|HSJ-150|
|75|2028220-200|KLS-R-175|A6K-175-R|HSJ-175|

**Tableau 9.14 525-600 V, types de protection A, B et C**

<span id="page-134"></span>

### Manuel de configuration

|||**Taille**|**de fusible max. reco**|**mmandée**|||
|---|---|---|---|---|---|---|
|**Puissance**<br>**[kW]**|**Bussmann**<br>**Type RK1**|**Bussmann**<br>**Type J**|**Bussmann**<br>**Type T**|**Bussmann**<br>**Type CC**|**Bussmann**<br>**Type CC**|**Bussmann**<br>**Type CC**|
|1,1|KTS-R-5|JKS-5|JJS-6|FNQ-R-5|KTK-R-5|LP-CC-5|
|1.5-2.2|KTS-R-10|JKS-10|JJS-10|FNQ-R-10|KTK-R-10|LP-CC-10|
|3|KTS-R15|JKS-15|JJS-15|FNQ-R-15|KTK-R-15|LP-CC-15|
|4|KTS-R20|JKS-20|JJS-20|FNQ-R-20|KTK-R-20|LP-CC-20|
|5,5|KTS-R-25|JKS-25|JJS-25|FNQ-R-25|KTK-R-25|LP-CC-25|
|7,5|KTS-R-30|JKS-30|JJS-30|FNQ-R-30|KTK-R-30|LP-CC-30|
|11|KTS-R-35|JKS-35|JJS-35|-|-|-|
|15|KTS-R-45|JKS-45|JJS-45|-|-|-|
|18|KTS-R-50|JKS-50|JJS-50|-|-|-|
|22|KTS-R-60|JKS-60|JJS-60|-|-|-|
|30|KTS-R-80|JKS-80|JJS-80|-|-|-|
|37|KTS-R-100|JKS-100|JJS-100|-|-|-|
|45|KTS-R-125|JKS-125|JJS-125|-|-|-|
|55|KTS-R-150|JKS-150|JJS-150|-|-|-|
|75|KTS-R-175|JKS-175|JJS-175|-|-|-|

**Tableau 9.15 525-690 V, protections de types A, B et C**

|||||**Taille de f**|**usible max. recom**|**mandée**|||
|---|---|---|---|---|---|---|---|---|
|**Puissance**<br>**[kW]**|**Fusible**<br>**d'entrée**<br>**max.**|**Bussmann**<br>**E52273**<br>**RK1/JDDZ**|**Bussmann**<br>**E4273**<br>**J/JDDZ**|**Bussmann**<br>**E4273**<br>**T/JDDZ**|**SIBA**<br>**E180276**<br>**RK1/JDDZ**|**LittelFuse**<br>**E81895**<br>**RK1/JDDZ**|**Ferraz-**<br>**Shawmut**<br>**E163267/E2137**<br>**RK1/JDDZ**|**Ferraz-**<br>**Shawmut**<br>**E2137**<br>**J/HSJ**|
|11|30 A|KTS-R-30|JKS-30|JKJS-30|5017906-030|KLS-R-030|A6K-30-R|HST-30|
|15-18,5|45 A|KTS-R-45|JKS-45|JJS-45|5014006-050|KLS-R-045|A6K-45-R|HST-45|
|22|60 A|KTS-R-60|JKS-60|JJS-60|5014006-063|KLS-R-060|A6K-60-R|HST-60|
|30|80 A|KTS-R-80|JKS-80|JJS-80|5014006-080|KLS-R-075|A6K-80-R|HST-80|
|37|90 A|KTS-R-90|JKS-90|JJS-90|5014006-100|KLS-R-090|A6K-90-R|HST-90|
|45|100 A|KTS-R-100|JKS-100|JJS-100|5014006-100|KLS-R-100|A6K-100-R|HST-100|
|55|125 A|KTS-R-125|JKS-125|JJS-125|2028220-125|KLS-150|A6K-125-R|HST-125|
|75|150 A|KTS-R-150|JKS-150|JJS-150|2028220-150|KLS-175|A6K-150-R|HST-150|

**Tableau 9.16 525-690 V, protections de types B et C**

<span id="page-135"></span>
