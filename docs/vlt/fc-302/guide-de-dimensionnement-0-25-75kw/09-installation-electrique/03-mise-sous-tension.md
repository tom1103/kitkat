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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Protection</strong></th><th><strong>Puissance [kW]</strong></th><th><strong>Taille de fusible recommandée</strong></th><th><strong>Fusible</strong><br><strong>max. recommandé</strong></th><th><strong>Disjoncteur recommandé Moeller</strong></th><th><strong>Seuil de déclen-chement max. [A]</strong></th></tr>
<tr><td>A1</td><td>0.25-1.5</td><td>gG-10</td><td>gG-25</td><td>PKZM0-10</td><td>10</td></tr>
<tr><td>A2</td><td>0.25-2.2</td><td>gG-10 (0,25-1,5) gG-16 (2,2)</td><td>gG-25</td><td>PKZM0-16</td><td>16</td></tr>
<tr><td>A3</td><td>3.0-3.7</td><td>gG-16 (3)<br>gG-20 (3,7)</td><td>gG-32</td><td>PKZM0-25</td><td>25</td></tr>
<tr><td>A4</td><td>0.25-2.2</td><td>gG-10 (0,25-1,5) gG-16 (2,2)</td><td>gG-32</td><td>PKZM0-25</td><td>25</td></tr>
<tr><td>A5</td><td>0.25-3.7</td><td>gG-10 (0,25-1,5) gG-16 (2,2-3)<br>gG-20 (3,7)</td><td>gG-32</td><td>PKZM0-25</td><td>25</td></tr>
<tr><td>B1</td><td>5.5-7.5</td><td>gG-25 (5,5)<br>gG-32 (7,5)</td><td>gG-80</td><td>PKZM4-63</td><td>63</td></tr>
<tr><td>B2</td><td>11</td><td>gG-50</td><td>gG-100</td><td>NZMB1-A100</td><td>100</td></tr>
<tr><td>B3</td><td>5,5</td><td>gG-25</td><td>gG-63</td><td>PKZM4-50</td><td>50</td></tr>
<tr><td>B4</td><td>7,5-15</td><td>gG-32 (7,5)<br>gG-50 (11)<br>gG-63 (15)</td><td>gG-125</td><td>NZMB1-A100</td><td>100</td></tr>
<tr><td>C1</td><td>15-22</td><td>gG-63 (15)<br>gG-80 (18,5) gG-100 (22)</td><td>gG-160 (15-18,5) aR-160 (22)</td><td>NZMB2-A200</td><td>160</td></tr>
<tr><td>C2</td><td>30-37</td><td>aR-160 (30)<br>aR-200 (37)</td><td>aR-200 (30)<br>aR-250 (37)</td><td>NZMB2-A250</td><td>250</td></tr>
<tr><td>C3</td><td>18,5-22</td><td>gG-80 (18,5) aR-125 (22)</td><td>gG-150 (18,5) aR-160 (22)</td><td>NZMB2-A200</td><td>150</td></tr>
<tr><td>C4</td><td>30-37</td><td>aR-160 (30)<br>aR-200 (37)</td><td>aR-200 (30)<br>aR-250 (37)</td><td>NZMB2-A250</td><td>250</td></tr>
</table>
</div>

**Tableau 9.3 200-240 V, types de protection A, B et C**

<span id="page-128"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Protection</strong></th><th><strong>Puissance [kW]</strong></th><th><strong>Taille de fusible recommandée</strong></th><th><strong>Fusible</strong><br><strong>max. recommandé</strong></th><th><strong>Disjoncteur recommandé Moeller</strong></th><th><strong>Seuil de déclen-chement max. [A]</strong></th></tr>
<tr><td>A1</td><td>0.37-1.5</td><td>gG-10</td><td>gG-25</td><td>PKZM0-10</td><td>10</td></tr>
<tr><td>A2</td><td>0.37-4.0</td><td>gG-10 (0,37-3) gG-16 (4)</td><td>gG-25</td><td>PKZM0-16</td><td>16</td></tr>
<tr><td>A3</td><td>5.5-7.5</td><td>gG-16</td><td>gG-32</td><td>PKZM0-25</td><td>25</td></tr>
<tr><td>A4</td><td>0,37-4</td><td>gG-10 (0,37-3) gG-16 (4)</td><td>gG-32</td><td>PKZM0-25</td><td>25</td></tr>
<tr><td>A5</td><td>0.37-7.5</td><td>gG-10 (0,37-3) gG-16 (4-7,5)</td><td>gG-32</td><td>PKZM0-25</td><td>25</td></tr>
<tr><td>B1</td><td>11-15</td><td>gG-40</td><td>gG-80</td><td>PKZM4-63</td><td>63</td></tr>
<tr><td>B2</td><td>18,5-22</td><td>gG-50 (18,5)<br>gG-63 (22)</td><td>gG-100</td><td>NZMB1-A100</td><td>100</td></tr>
<tr><td>B3</td><td>11-15</td><td>gG-40</td><td>gG-63</td><td>PKZM4-50</td><td>50</td></tr>
<tr><td>B4</td><td>18,5-30</td><td>gG-50 (18,5)<br>gG-63 (22)<br>gG-80 (30)</td><td>gG-125</td><td>NZMB1-A100</td><td>100</td></tr>
<tr><td>C1</td><td>30-45</td><td>gG-80 (30)<br>gG-100 (37) gG-160 (45)</td><td>gG-160</td><td>NZMB2-A200</td><td>160</td></tr>
<tr><td>C2</td><td>55-75</td><td>aR-200 (55)<br>aR-250 (75)</td><td>aR-250</td><td>NZMB2-A250</td><td>250</td></tr>
<tr><td>C3</td><td>37-45</td><td>gG-100 (37) gG-160 (45)</td><td>gG-150 (37) gG-160 (45)</td><td>NZMB2-A200</td><td>150</td></tr>
<tr><td>C4</td><td>55-75</td><td>aR-200 (55)<br>aR-250 (75)</td><td>aR-250</td><td>NZMB2-A250</td><td>250</td></tr>
</table>
</div>

<span id="page-129"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Protection</strong></th><th><strong>Puissance [kW]</strong></th><th><strong>Taille de fusible recommandée</strong></th><th><strong>Fusible</strong><br><strong>max. recommandé</strong></th><th><strong>Disjoncteur recommandé Moeller</strong></th><th><strong>Seuil de déclen-chement max. [A]</strong></th></tr>
<tr><td>A2</td><td>0-75-4,0</td><td>gG-10</td><td>gG-25</td><td>PKZM0-16</td><td>16</td></tr>
<tr><td>A3</td><td>5.5-7.5</td><td>gG-10 (5,5)<br>gG-16 (7,5)</td><td>gG-32</td><td>PKZM0-25</td><td>25</td></tr>
<tr><td>A5</td><td>0.75-7.5</td><td>gG-10 (0,75-5,5) gG-16 (7,5)</td><td>gG-32</td><td>PKZM0-25</td><td>25</td></tr>
<tr><td>B1</td><td>11-18</td><td>gG-25 (11)<br>gG-32 (15)<br>gG-40 (18,5)</td><td>gG-80</td><td>PKZM4-63</td><td>63</td></tr>
<tr><td>B2</td><td>22-30</td><td>gG-50 (22)<br>gG-63 (30)</td><td>gG-100</td><td>NZMB1-A100</td><td>100</td></tr>
<tr><td>B3</td><td>11-15</td><td>gG-25 (11)<br>gG-32 (15)</td><td>gG-63</td><td>PKZM4-50</td><td>50</td></tr>
<tr><td>B4</td><td>18,5-30</td><td>gG-40 (18,5)<br>gG-50 (22)<br>gG-63 (30)</td><td>gG-125</td><td>NZMB1-A100</td><td>100</td></tr>
<tr><td>C1</td><td>37-55</td><td>gG-63 (37)<br>gG-100 (45)<br>aR-160 (55)</td><td>gG-160 (37-45) aR-250 (55)</td><td>NZMB2-A200</td><td>160</td></tr>
<tr><td>C2</td><td>75</td><td>aR-200 (75)</td><td>aR-250</td><td>NZMB2-A250</td><td>250</td></tr>
<tr><td>C3</td><td>37-45</td><td>gG-63 (37)<br>gG-100 (45)</td><td>gG-150</td><td>NZMB2-A200</td><td>150</td></tr>
<tr><td>C4</td><td>55-75</td><td>aR-160 (55)<br>aR-200 (75)</td><td>aR-250</td><td>NZMB2-A250</td><td>250</td></tr>
</table>
</div>

**Tableau 9.5 525-600 V, types de protection A, B et C**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Protection</strong></th><th><strong>Puissance [kW]</strong></th><th><strong>Taille de fusible recommandée</strong></th><th><strong>Fusible</strong><br><strong>max. recommandé</strong></th><th><strong>Disjoncteur recommandé Moeller</strong></th><th><strong>Seuil de déclen-chement max. [A]</strong></th></tr>
<tr><td>A3</td><td>1,1<br>1,5<br>2,2<br>3<br>4<br>5,5<br>7,5</td><td>gG-6<br>gG-6<br>gG-6<br>gG-10<br>gG-10<br>gG-16<br>gG-16</td><td>gG-25<br>gG-25<br>gG-25<br>gG-25<br>gG-25<br>gG-25<br>gG-25</td><td>PKZM0-16</td><td>16</td></tr>
<tr><td>B2/B4</td><td>11<br>15<br>18<br>22</td><td>gG-25 (11)<br>gG-32 (15)<br>gG-32 (18)<br>gG-40 (22)</td><td>gG-63</td><td>-</td><td>-</td></tr>
<tr><td>B4/C2</td><td>30</td><td>gG-63 (30)</td><td>gG-80 (30)</td><td>-</td><td>-</td></tr>
<tr><td>C2/C3</td><td>37<br>45</td><td>gG-63 (37)<br>gG-80 (45)</td><td>gG-100 (37) gG-125 (45)</td><td></td><td></td></tr>
<tr><td>C2</td><td>55<br>75</td><td>gG-100 (55) gG-125 (75)</td><td>gG-160 (55-75)</td><td></td><td></td></tr>
</table>
</div>

<span id="page-130"></span>

### 9.3.1.4 Conformité UL

L'utilisation des fusibles ci-dessous convient sur un circuit capable de fournir 100 000 Arms (symétriques), 240 V, 500 V ou 600 V en fonction de la tension nominale du variateur de fréquence. Avec des fusibles adaptés, le courant nominal de courtcircuit du variateur de fréquence (SCCR) est de 100 000 Arms.

Les fusibles et les disjoncteurs doivent obligatoirement être conformes à la norme NEC 2009. Danfoss recommande l'utilisation de la sélection suivante :

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th></th><th colspan="5"><strong>Taille de fusible max. recommandée</strong></th><th></th></tr>
<tr><td><strong>Puissance [kW]</strong></td><td><strong>Bussmann Type RK1<sup>1)</sup></strong></td><td><strong>Bussmann Type J</strong></td><td><strong>Bussmann Type T</strong></td><td><strong>Bussmann Type CC</strong></td><td><strong>Bussmann Type CC</strong></td><td><strong>Bussmann Type CC</strong></td></tr>
<tr><td>0.25-0.37</td><td>KTN-R-05</td><td>JKS-05</td><td>JJN-05</td><td>FNQ-R-5</td><td>KTK-R-5</td><td>LP-CC-5</td></tr>
<tr><td>0.55-1.1</td><td>KTN-R-10</td><td>JKS-10</td><td>JJN-10</td><td>FNQ-R-10</td><td>KTK-R-10</td><td>LP-CC-10</td></tr>
<tr><td>1,5</td><td>KTN-R-15</td><td>JKS-15</td><td>JJN-15</td><td>FNQ-R-15</td><td>KTK-R-15</td><td>LP-CC-15</td></tr>
<tr><td>2,2</td><td>KTN-R-20</td><td>JKS-20</td><td>JJN-20</td><td>FNQ-R-20</td><td>KTK-R-20</td><td>LP-CC-20</td></tr>
<tr><td>3,0</td><td>KTN-R-25</td><td>JKS-25</td><td>JJN-25</td><td>FNQ-R-25</td><td>KTK-R-25</td><td>LP-CC-25</td></tr>
<tr><td>3,7</td><td>KTN-R-30</td><td>JKS-30</td><td>JJN-30</td><td>FNQ-R-30</td><td>KTK-R-30</td><td>LP-CC-30</td></tr>
<tr><td>5.5</td><td>KTN-R-50</td><td>KS-50</td><td>JJN-50</td><td>-</td><td>-</td><td>-</td></tr>
<tr><td>7,5</td><td>KTN-R-60</td><td>JKS-60</td><td>JJN-60</td><td>-</td><td>-</td><td>-</td></tr>
<tr><td>11</td><td>KTN-R-80</td><td>JKS-80</td><td>JJN-80</td><td>-</td><td>-</td><td>-</td></tr>
<tr><td>15-18,5</td><td>KTN-R-125</td><td>JKS-125</td><td>JJN-125</td><td>-</td><td>-</td><td>-</td></tr>
<tr><td>22</td><td>KTN-R-150</td><td>JKS-150</td><td>JJN-150</td><td>-</td><td>-</td><td>-</td></tr>
<tr><td>30</td><td>KTN-R-200</td><td>JKS-200</td><td>JJN-200</td><td>-</td><td>-</td><td>-</td></tr>
<tr><td>37</td><td>KTN-R-250</td><td>JKS-250</td><td>JJN-250</td><td>-</td><td>-</td><td>-</td></tr>
</table>
</div>

**Tableau 9.7 200-240 V, Protections de types A, B et C**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th></th><th colspan="4"><strong>Taille de fusible max. recommandée</strong></th></tr>
<tr><td><strong>Puissance [kW]</strong></td><td><strong>SIBA</strong><br><strong>Type RK1</strong></td><td><strong>Littel fuse</strong><br><strong>Type RK1</strong></td><td><strong>Ferraz-Shawmut</strong><br><strong>Type CC</strong></td><td><strong>Ferraz-</strong><br><strong>Shawmut</strong><br><strong>Type RK1<sup>3)</sup></strong></td></tr>
<tr><td>0.25-0.37</td><td>5017906-005</td><td>KLN-R-05</td><td>ATM-R-05</td><td>A2K-05-R</td></tr>
<tr><td>0.55-1.1</td><td>5017906-010</td><td>KLN-R-10</td><td>ATM-R-10</td><td>A2K-10-R</td></tr>
<tr><td>1,5</td><td>5017906-016</td><td>KLN-R-15</td><td>ATM-R-15</td><td>A2K-15-R</td></tr>
<tr><td>2,2</td><td>5017906-020</td><td>KLN-R-20</td><td>ATM-R-20</td><td>A2K-20-R</td></tr>
<tr><td>3,0</td><td>5017906-025</td><td>KLN-R-25</td><td>ATM-R-25</td><td>A2K-25-R</td></tr>
<tr><td>3,7</td><td>5012406-032</td><td>KLN-R-30</td><td>ATM-R-30</td><td>A2K-30-R</td></tr>
<tr><td>5.5</td><td>5014006-050</td><td>KLN-R-50</td><td>-</td><td>A2K-50-R</td></tr>
<tr><td>7,5</td><td>5014006-063</td><td>KLN-R-60</td><td>-</td><td>A2K-60-R</td></tr>
<tr><td>11</td><td>5014006-080</td><td>KLN-R-80</td><td>-</td><td>A2K-80-R</td></tr>
<tr><td>15-18,5</td><td>2028220-125</td><td>KLN-R-125</td><td>-</td><td>A2K-125-R</td></tr>
<tr><td>22</td><td>2028220-150</td><td>KLN-R-150</td><td>-</td><td>A2K-150-R</td></tr>
<tr><td>30</td><td>2028220-200</td><td>KLN-R-200</td><td>-</td><td>A2K-200-R</td></tr>
<tr><td>37</td><td>2028220-250</td><td>KLN-R-250</td><td>-</td><td>A2K-250-R</td></tr>
</table>
</div>

<span id="page-131"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th></th><th colspan="3"><strong>Taille de fusible max. recommandée</strong></th><th></th></tr>
<tr><td><strong>Puissance [kW]</strong></td><td><strong>Bussmann</strong><br><strong>Type JFHR2<sup>2)</sup></strong></td><td><strong>Littel fuse</strong><br><strong>JFHR2</strong></td><td><strong>Ferraz-</strong><br><strong>Shawmut</strong><br><strong>JFHR2<sup>4)</sup></strong></td><td><strong>Ferraz-</strong><br><strong>Shawmut J</strong></td></tr>
<tr><td>0.25-0.37</td><td>FWX-5</td><td>-</td><td>-</td><td>HSJ-6</td></tr>
<tr><td>0.55-1.1</td><td>FWX-10</td><td>-</td><td>-</td><td>HSJ-10</td></tr>
<tr><td>1,5</td><td>FWX-15</td><td>-</td><td>-</td><td>HSJ-15</td></tr>
<tr><td>2,2</td><td>FWX-20</td><td>-</td><td>-</td><td>HSJ-20</td></tr>
<tr><td>3,0</td><td>FWX-25</td><td>-</td><td>-</td><td>HSJ-25</td></tr>
<tr><td>3,7</td><td>FWX-30</td><td>-</td><td>-</td><td>HSJ-30</td></tr>
<tr><td>5.5</td><td>FWX-50</td><td>-</td><td>-</td><td>HSJ-50</td></tr>
<tr><td>7,5</td><td>FWX-60</td><td>-</td><td>-</td><td>HSJ-60</td></tr>
<tr><td>11</td><td>FWX-80</td><td>-</td><td>-</td><td>HSJ-80</td></tr>
<tr><td>15-18,5</td><td>FWX-125</td><td>-</td><td>-</td><td>HSJ-125</td></tr>
<tr><td>22</td><td>FWX-150</td><td>L25S-150</td><td>A25X-150</td><td>HSJ-150</td></tr>
<tr><td>30</td><td>FWX-200</td><td>L25S-200</td><td>A25X-200</td><td>HSJ-200</td></tr>
<tr><td>37</td><td>FWX-250</td><td>L25S-250</td><td>A25X-250</td><td>HSJ-250</td></tr>
</table>
</div>

**Tableau 9.9 200-240 V, Protections de types A, B et C**

- 1) Les fusibles KTS de Bussmann peuvent remplacer les fusibles KTN pour les variateurs de fréquence de 240 V.

- 2) Les fusibles FWH de Bussmann peuvent remplacer les fusibles FWX pour les variateurs de fréquence de 240 V.

- 3) Les fusibles A6KR de FERRAZ SHAWMUT peuvent remplacer les fusibles A2KR pour les variateurs de fréquence de 240 V.

- 4) Les fusibles A50X de FERRAZ SHAWMUT peuvent remplacer les fusibles A25X pour les variateurs de fréquence de 240 V.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th></th><th colspan="5"><strong>Taille de fusible max. recommandée</strong></th><th></th></tr>
<tr><td><strong>Puissance [kW]</strong></td><td><strong>Bussmann Type RK1</strong></td><td><strong>Bussmann Type J</strong></td><td><strong>Bussmann Type T</strong></td><td><strong>Bussmann Type CC</strong></td><td><strong>Bussmann Type CC</strong></td><td><strong>Bussmann Type CC</strong></td></tr>
<tr><td>0,37-1.1</td><td>KTS-R-6</td><td>JKS-6</td><td>JJS-6</td><td>FNQ-R-6</td><td>KTK-R-6</td><td>LP-CC-6</td></tr>
<tr><td>1.5-2.2</td><td>KTS-R-10</td><td>JKS-10</td><td>JJS-10</td><td>FNQ-R-10</td><td>KTK-R-10</td><td>LP-CC-10</td></tr>
<tr><td>3</td><td>KTS-R-15</td><td>JKS-15</td><td>JJS-15</td><td>FNQ-R-15</td><td>KTK-R-15</td><td>LP-CC-15</td></tr>
<tr><td>4</td><td>KTS-R-20</td><td>JKS-20</td><td>JJS-20</td><td>FNQ-R-20</td><td>KTK-R-20</td><td>LP-CC-20</td></tr>
<tr><td>5.5</td><td>KTS-R-25</td><td>JKS-25</td><td>JJS-25</td><td>FNQ-R-25</td><td>KTK-R-25</td><td>LP-CC-25</td></tr>
<tr><td>7,5</td><td>KTS-R-30</td><td>JKS-30</td><td>JJS-30</td><td>FNQ-R-30</td><td>KTK-R-30</td><td>LP-CC-30</td></tr>
<tr><td>11</td><td>KTS-R-40</td><td>JKS-40</td><td>JJS-40</td><td>-</td><td>-</td><td>-</td></tr>
<tr><td>15</td><td>KTS-R-50</td><td>JKS-50</td><td>JJS-50</td><td>-</td><td>-</td><td>-</td></tr>
<tr><td>18</td><td>KTS-R-60</td><td>JKS-60</td><td>JJS-60</td><td>-</td><td>-</td><td>-</td></tr>
<tr><td>22</td><td>KTS-R-80</td><td>JKS-80</td><td>JJS-80</td><td>-</td><td>-</td><td>-</td></tr>
<tr><td>30</td><td>KTS-R-100</td><td>JKS-100</td><td>JJS-100</td><td>-</td><td>-</td><td>-</td></tr>
<tr><td>37</td><td>KTS-R-125</td><td>JKS-125</td><td>JJS-125</td><td>-</td><td>-</td><td>-</td></tr>
<tr><td>45</td><td>KTS-R-150</td><td>JKS-150</td><td>JJS-150</td><td>-</td><td>-</td><td>-</td></tr>
<tr><td>55</td><td>KTS-R-200</td><td>JKS-200</td><td>JJS-200</td><td>-</td><td>-</td><td>-</td></tr>
<tr><td>75</td><td>KTS-R-250</td><td>JKS-250</td><td>JJS-250</td><td>-</td><td>-</td><td>-</td></tr>
</table>
</div>

<span id="page-132"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th></th><th colspan="4"><strong>Taille de fusible max. recommandée</strong></th></tr>
<tr><td><strong>Puissance [kW]</strong></td><td><strong>SIBA</strong><br><strong>Type RK1</strong></td><td><strong>Littel fuse</strong><br><strong>Type RK1</strong></td><td><strong>Ferraz-Shawmut</strong><br><strong>Type CC</strong></td><td><strong>Ferraz-</strong><br><strong>Shawmut</strong><br><strong>Type RK1</strong></td></tr>
<tr><td>0,37-1.1</td><td>5017906-006</td><td>KLS-R-6</td><td>ATM-R-6</td><td>A6K-6-R</td></tr>
<tr><td>1.5-2.2</td><td>5017906-010</td><td>KLS-R-10</td><td>ATM-R-10</td><td>A6K-10-R</td></tr>
<tr><td>3</td><td>5017906-016</td><td>KLS-R-15</td><td>ATM-R-15</td><td>A6K-15-R</td></tr>
<tr><td>4</td><td>5017906-020</td><td>KLS-R-20</td><td>ATM-R-20</td><td>A6K-20-R</td></tr>
<tr><td>5.5</td><td>5017906-025</td><td>KLS-R-25</td><td>ATM-R-25</td><td>A6K-25-R</td></tr>
<tr><td>7,5</td><td>5012406-032</td><td>KLS-R-30</td><td>ATM-R-30</td><td>A6K-30-R</td></tr>
<tr><td>11</td><td>5014006-040</td><td>KLS-R-40</td><td>-</td><td>A6K-40-R</td></tr>
<tr><td>15</td><td>5014006-050</td><td>KLS-R-50</td><td>-</td><td>A6K-50-R</td></tr>
<tr><td>18</td><td>5014006-063</td><td>KLS-R-60</td><td>-</td><td>A6K-60-R</td></tr>
<tr><td>22</td><td>2028220-100</td><td>KLS-R-80</td><td>-</td><td>A6K-80-R</td></tr>
<tr><td>30</td><td>2028220-125</td><td>KLS-R-100</td><td>-</td><td>A6K-100-R</td></tr>
<tr><td>37</td><td>2028220-125</td><td>KLS-R-125</td><td>-</td><td>A6K-125-R</td></tr>
<tr><td>45</td><td>2028220-160</td><td>KLS-R-150</td><td>-</td><td>A6K-150-R</td></tr>
<tr><td>55</td><td>2028220-200</td><td>KLS-R-200</td><td>-</td><td>A6K-200-R</td></tr>
<tr><td>75</td><td>2028220-250</td><td>KLS-R-250</td><td>-</td><td>A6K-250-R</td></tr>
</table>
</div>

**Tableau 9.11 380-500 V, protections de types A, B et C**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th></th><th colspan="4"><strong>Taille de fusible max. recommandée</strong></th></tr>
<tr><td><strong>Puissance [kW]</strong></td><td><strong>Bussmann</strong><br><strong>JFHR2</strong></td><td><strong>Ferraz- Shawmut J</strong></td><td><strong>Ferraz- Shawmut JFHR2<sup>1)</sup></strong></td><td><strong>Littel fuse</strong><br><strong>JFHR2</strong></td></tr>
<tr><td>0,37-1.1</td><td>FWH-6</td><td>HSJ-6</td><td>-</td><td>-</td></tr>
<tr><td>1.5-2.2</td><td>FWH-10</td><td>HSJ-10</td><td>-</td><td>-</td></tr>
<tr><td>3</td><td>FWH-15</td><td>HSJ-15</td><td>-</td><td>-</td></tr>
<tr><td>4</td><td>FWH-20</td><td>HSJ-20</td><td>-</td><td>-</td></tr>
<tr><td>5.5</td><td>FWH-25</td><td>HSJ-25</td><td>-</td><td>-</td></tr>
<tr><td>7,5</td><td>FWH-30</td><td>HSJ-30</td><td>-</td><td>-</td></tr>
<tr><td>11</td><td>FWH-40</td><td>HSJ-40</td><td>-</td><td>-</td></tr>
<tr><td>15</td><td>FWH-50</td><td>HSJ-50</td><td>-</td><td>-</td></tr>
<tr><td>18</td><td>FWH-60</td><td>HSJ-60</td><td>-</td><td>-</td></tr>
<tr><td>22</td><td>FWH-80</td><td>HSJ-80</td><td>-</td><td>-</td></tr>
<tr><td>30</td><td>FWH-100</td><td>HSJ-100</td><td>-</td><td>-</td></tr>
<tr><td>37</td><td>FWH-125</td><td>HSJ-125</td><td>-</td><td>-</td></tr>
<tr><td>45</td><td>FWH-150</td><td>HSJ-150</td><td>-</td><td>-</td></tr>
<tr><td>55</td><td>FWH-200</td><td>HSJ-200</td><td>A50-P-225</td><td>L50-S-225</td></tr>
<tr><td>75</td><td>FWH-250</td><td>HSJ-250</td><td>A50-P-250</td><td>L50-S-250</td></tr>
</table>
</div>

1) Les fusibles A50QS de Ferraz-Shawmut peuvent remplacer les fusibles A50P.

<span id="page-133"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th></th><th colspan="5"><strong>Taille de fusible max. recommandée</strong></th><th></th></tr>
<tr><td><strong>Puissance [kW]</strong></td><td><strong>Bussmann Type RK1</strong></td><td><strong>Bussmann Type J</strong></td><td><strong>Bussmann Type T</strong></td><td><strong>Bussmann Type CC</strong></td><td><strong>Bussmann Type CC</strong></td><td><strong>Bussmann Type CC</strong></td></tr>
<tr><td>0.75-1.1</td><td>KTS-R-5</td><td>JKS-5</td><td>JJS-6</td><td>FNQ-R-5</td><td>KTK-R-5</td><td>LP-CC-5</td></tr>
<tr><td>1.5-2.2</td><td>KTS-R-10</td><td>JKS-10</td><td>JJS-10</td><td>FNQ-R-10</td><td>KTK-R-10</td><td>LP-CC-10</td></tr>
<tr><td>3</td><td>KTS-R15</td><td>JKS-15</td><td>JJS-15</td><td>FNQ-R-15</td><td>KTK-R-15</td><td>LP-CC-15</td></tr>
<tr><td>4</td><td>KTS-R20</td><td>JKS-20</td><td>JJS-20</td><td>FNQ-R-20</td><td>KTK-R-20</td><td>LP-CC-20</td></tr>
<tr><td>5,5</td><td>KTS-R-25</td><td>JKS-25</td><td>JJS-25</td><td>FNQ-R-25</td><td>KTK-R-25</td><td>LP-CC-25</td></tr>
<tr><td>7,5</td><td>KTS-R-30</td><td>JKS-30</td><td>JJS-30</td><td>FNQ-R-30</td><td>KTK-R-30</td><td>LP-CC-30</td></tr>
<tr><td>11</td><td>KTS-R-35</td><td>JKS-35</td><td>JJS-35</td><td>-</td><td>-</td><td>-</td></tr>
<tr><td>15</td><td>KTS-R-45</td><td>JKS-45</td><td>JJS-45</td><td>-</td><td>-</td><td>-</td></tr>
<tr><td>18</td><td>KTS-R-50</td><td>JKS-50</td><td>JJS-50</td><td>-</td><td>-</td><td>-</td></tr>
<tr><td>22</td><td>KTS-R-60</td><td>JKS-60</td><td>JJS-60</td><td>-</td><td>-</td><td>-</td></tr>
<tr><td>30</td><td>KTS-R-80</td><td>JKS-80</td><td>JJS-80</td><td>-</td><td>-</td><td>-</td></tr>
<tr><td>37</td><td>KTS-R-100</td><td>JKS-100</td><td>JJS-100</td><td>-</td><td>-</td><td>-</td></tr>
<tr><td>45</td><td>KTS-R-125</td><td>JKS-125</td><td>JJS-125</td><td>-</td><td>-</td><td>-</td></tr>
<tr><td>55</td><td>KTS-R-150</td><td>JKS-150</td><td>JJS-150</td><td>-</td><td>-</td><td>-</td></tr>
<tr><td>75</td><td>KTS-R-175</td><td>JKS-175</td><td>JJS-175</td><td>-</td><td>-</td><td>-</td></tr>
</table>
</div>

**Tableau 9.13 525-600 V, types de protection A, B et C**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th></th><th colspan="3"><strong>Taille de fusible max. recommandée</strong></th><th></th></tr>
<tr><td><strong>Puissance [kW]</strong></td><td><strong>SIBA</strong><br><strong>Type RK1</strong></td><td><strong>Littel fuse</strong><br><strong>Type RK1</strong></td><td><strong>Ferraz-</strong><br><strong>Shawmut</strong><br><strong>Type RK1</strong></td><td><strong>Ferraz-</strong><br><strong>Shawmut J</strong></td></tr>
<tr><td>0.75-1.1</td><td>5017906-005</td><td>KLS-R-005</td><td>A6K-5-R</td><td>HSJ-6</td></tr>
<tr><td>1.5-2.2</td><td>5017906-010</td><td>KLS-R-010</td><td>A6K-10-R</td><td>HSJ-10</td></tr>
<tr><td>3</td><td>5017906-016</td><td>KLS-R-015</td><td>A6K-15-R</td><td>HSJ-15</td></tr>
<tr><td>4</td><td>5017906-020</td><td>KLS-R-020</td><td>A6K-20-R</td><td>HSJ-20</td></tr>
<tr><td>5,5</td><td>5017906-025</td><td>KLS-R-025</td><td>A6K-25-R</td><td>HSJ-25</td></tr>
<tr><td>7,5</td><td>5017906-030</td><td>KLS-R-030</td><td>A6K-30-R</td><td>HSJ-30</td></tr>
<tr><td>11</td><td>5014006-040</td><td>KLS-R-035</td><td>A6K-35-R</td><td>HSJ-35</td></tr>
<tr><td>15</td><td>5014006-050</td><td>KLS-R-045</td><td>A6K-45-R</td><td>HSJ-45</td></tr>
<tr><td>18</td><td>5014006-050</td><td>KLS-R-050</td><td>A6K-50-R</td><td>HSJ-50</td></tr>
<tr><td>22</td><td>5014006-063</td><td>KLS-R-060</td><td>A6K-60-R</td><td>HSJ-60</td></tr>
<tr><td>30</td><td>5014006-080</td><td>KLS-R-075</td><td>A6K-80-R</td><td>HSJ-80</td></tr>
<tr><td>37</td><td>5014006-100</td><td>KLS-R-100</td><td>A6K-100-R</td><td>HSJ-100</td></tr>
<tr><td>45</td><td>2028220-125</td><td>KLS-R-125</td><td>A6K-125-R</td><td>HSJ-125</td></tr>
<tr><td>55</td><td>2028220-150</td><td>KLS-R-150</td><td>A6K-150-R</td><td>HSJ-150</td></tr>
<tr><td>75</td><td>2028220-200</td><td>KLS-R-175</td><td>A6K-175-R</td><td>HSJ-175</td></tr>
</table>
</div>

**Tableau 9.14 525-600 V, types de protection A, B et C**

<span id="page-134"></span>

### Manuel de configuration

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th></th><th colspan="5"><strong>Taille de fusible max. recommandée</strong></th><th></th></tr>
<tr><td><strong>Puissance [kW]</strong></td><td><strong>Bussmann Type RK1</strong></td><td><strong>Bussmann Type J</strong></td><td><strong>Bussmann Type T</strong></td><td><strong>Bussmann Type CC</strong></td><td><strong>Bussmann Type CC</strong></td><td><strong>Bussmann Type CC</strong></td></tr>
<tr><td>1,1</td><td>KTS-R-5</td><td>JKS-5</td><td>JJS-6</td><td>FNQ-R-5</td><td>KTK-R-5</td><td>LP-CC-5</td></tr>
<tr><td>1.5-2.2</td><td>KTS-R-10</td><td>JKS-10</td><td>JJS-10</td><td>FNQ-R-10</td><td>KTK-R-10</td><td>LP-CC-10</td></tr>
<tr><td>3</td><td>KTS-R15</td><td>JKS-15</td><td>JJS-15</td><td>FNQ-R-15</td><td>KTK-R-15</td><td>LP-CC-15</td></tr>
<tr><td>4</td><td>KTS-R20</td><td>JKS-20</td><td>JJS-20</td><td>FNQ-R-20</td><td>KTK-R-20</td><td>LP-CC-20</td></tr>
<tr><td>5,5</td><td>KTS-R-25</td><td>JKS-25</td><td>JJS-25</td><td>FNQ-R-25</td><td>KTK-R-25</td><td>LP-CC-25</td></tr>
<tr><td>7,5</td><td>KTS-R-30</td><td>JKS-30</td><td>JJS-30</td><td>FNQ-R-30</td><td>KTK-R-30</td><td>LP-CC-30</td></tr>
<tr><td>11</td><td>KTS-R-35</td><td>JKS-35</td><td>JJS-35</td><td>-</td><td>-</td><td>-</td></tr>
<tr><td>15</td><td>KTS-R-45</td><td>JKS-45</td><td>JJS-45</td><td>-</td><td>-</td><td>-</td></tr>
<tr><td>18</td><td>KTS-R-50</td><td>JKS-50</td><td>JJS-50</td><td>-</td><td>-</td><td>-</td></tr>
<tr><td>22</td><td>KTS-R-60</td><td>JKS-60</td><td>JJS-60</td><td>-</td><td>-</td><td>-</td></tr>
<tr><td>30</td><td>KTS-R-80</td><td>JKS-80</td><td>JJS-80</td><td>-</td><td>-</td><td>-</td></tr>
<tr><td>37</td><td>KTS-R-100</td><td>JKS-100</td><td>JJS-100</td><td>-</td><td>-</td><td>-</td></tr>
<tr><td>45</td><td>KTS-R-125</td><td>JKS-125</td><td>JJS-125</td><td>-</td><td>-</td><td>-</td></tr>
<tr><td>55</td><td>KTS-R-150</td><td>JKS-150</td><td>JJS-150</td><td>-</td><td>-</td><td>-</td></tr>
<tr><td>75</td><td>KTS-R-175</td><td>JKS-175</td><td>JJS-175</td><td>-</td><td>-</td><td>-</td></tr>
</table>
</div>

**Tableau 9.15 525-690 V, protections de types A, B et C**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th></th><th colspan="8"><strong>Taille de fusible max. recommandée</strong></th></tr>
<tr><td><strong>Puissance [kW]</strong></td><td><strong>Fusible d'entrée max.</strong></td><td><strong>Bussmann E52273 RK1/JDDZ</strong></td><td><strong>Bussmann E4273 J/JDDZ</strong></td><td><strong>Bussmann E4273 T/JDDZ</strong></td><td><strong>SIBA E180276 RK1/JDDZ</strong></td><td><strong>LittelFuse E81895 RK1/JDDZ</strong></td><td><strong>Ferraz-Shawmut E163267/E2137 RK1/JDDZ</strong></td><td><strong>Ferraz-Shawmut E2137 J/HSJ</strong></td></tr>
<tr><td>11</td><td>30 A</td><td>KTS-R-30</td><td>JKS-30</td><td>JKJS-30</td><td>5017906-030</td><td>KLS-R-030</td><td>A6K-30-R</td><td>HST-30</td></tr>
<tr><td>15-18,5</td><td>45 A</td><td>KTS-R-45</td><td>JKS-45</td><td>JJS-45</td><td>5014006-050</td><td>KLS-R-045</td><td>A6K-45-R</td><td>HST-45</td></tr>
<tr><td>22</td><td>60 A</td><td>KTS-R-60</td><td>JKS-60</td><td>JJS-60</td><td>5014006-063</td><td>KLS-R-060</td><td>A6K-60-R</td><td>HST-60</td></tr>
<tr><td>30</td><td>80 A</td><td>KTS-R-80</td><td>JKS-80</td><td>JJS-80</td><td>5014006-080</td><td>KLS-R-075</td><td>A6K-80-R</td><td>HST-80</td></tr>
<tr><td>37</td><td>90 A</td><td>KTS-R-90</td><td>JKS-90</td><td>JJS-90</td><td>5014006-100</td><td>KLS-R-090</td><td>A6K-90-R</td><td>HST-90</td></tr>
<tr><td>45</td><td>100 A</td><td>KTS-R-100</td><td>JKS-100</td><td>JJS-100</td><td>5014006-100</td><td>KLS-R-100</td><td>A6K-100-R</td><td>HST-100</td></tr>
<tr><td>55</td><td>125 A</td><td>KTS-R-125</td><td>JKS-125</td><td>JJS-125</td><td>2028220-125</td><td>KLS-150</td><td>A6K-125-R</td><td>HST-125</td></tr>
<tr><td>75</td><td>150 A</td><td>KTS-R-150</td><td>JKS-150</td><td>JJS-150</td><td>2028220-150</td><td>KLS-175</td><td>A6K-150-R</td><td>HST-150</td></tr>
</table>
</div>

**Tableau 9.16 525-690 V, protections de types B et C**

<span id="page-135"></span>
