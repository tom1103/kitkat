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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Type de protection</strong></th><th><strong>Puissance [kW]</strong></th><th><strong>Taille de fusible recommandée</strong></th><th><strong>Taille de fusible max. recommandée</strong></th><th><strong>Disjoncteur recommandé Moeller</strong></th><th><strong>Seuil de déclen-chement max. [A]</strong></th></tr>
<tr><td>A2</td><td>1.1-2.2</td><td>gG-10 (1,1-1,5) gG-16 (2,2)</td><td>gG-25</td><td>PKZM0-25</td><td>25</td></tr>
<tr><td>A3</td><td>3.0-3.7</td><td>gG-16 (3)<br>gG-20 (3,7)</td><td>gG-32</td><td>PKZM0-25</td><td>25</td></tr>
<tr><td>B3</td><td>5,5-11</td><td>gG-25 (5,5-7,5) gG-32 (11)</td><td>gG-63</td><td>PKZM4-50</td><td>50</td></tr>
<tr><td>B4</td><td>15-18</td><td>gG-50 (15)<br>gG-63 (18)</td><td>gG-125</td><td>NZMB1-A100</td><td>100</td></tr>
<tr><td>C3</td><td>22-30</td><td>gG-80 (22)<br>aR-125 (30)</td><td>gG-150 (22)<br>aR-160 (30)</td><td>NZMB2-A200</td><td>150</td></tr>
<tr><td>C4</td><td>37-45</td><td>aR-160 (37)<br>aR-200 (45)</td><td>aR-200 (37)<br>aR-250 (45)</td><td>NZMB2-A250</td><td>250</td></tr>
<tr><td>A4</td><td>1.1-2.2</td><td>gG-10 (1,1-1,5) gG-16 (2,2)</td><td>gG-32</td><td>PKZM0-25</td><td>25</td></tr>
<tr><td>A5</td><td>0.25-3.7</td><td>gG-10 (0,25-1,5) gG-16 (2,2-3)<br>gG-20 (3,7)</td><td>gG-32</td><td>PKZM0-25</td><td>25</td></tr>
<tr><td>B1</td><td>5,5-11</td><td>gG-25 (5,5)<br>gG-32 (7,5-11)</td><td>gG-80</td><td>PKZM4-63</td><td>63</td></tr>
<tr><td>B2</td><td>15</td><td>gG-50</td><td>gG-100</td><td>NZMB1-A100</td><td>100</td></tr>
<tr><td>C1</td><td>18-30</td><td>gG-63 (18,5)<br>gG-80 (22)<br>gG-100 (30)</td><td>gG-160 (18,5-22) aR-160 (30)</td><td>NZMB2-A200</td><td>160</td></tr>
<tr><td>C2</td><td>37-45</td><td>aR-160 (37)<br>aR-200 (45)</td><td>aR-200 (37)<br>aR-250 (45)</td><td>NZMB2-A250</td><td>250</td></tr>
</table>
</div>

<span id="page-110"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Type de protection</strong></th><th><strong>Puissance [kW]</strong></th><th><strong>Taille de fusible recommandée</strong></th><th><strong>Taille de fusible max. recommandée</strong></th><th><strong>Disjoncteur recommandé Moeller</strong></th><th><strong>Seuil de déclen-chement max. [A]</strong></th></tr>
<tr><td>A2</td><td>1.1-4.0</td><td>gG-10 (1,1-3)<br>gG-16 (4)</td><td>gG-25</td><td>PKZM0-25</td><td>25</td></tr>
<tr><td>A3</td><td>5.5-7.5</td><td>gG-16</td><td>gG-32</td><td>PKZM0-25</td><td>25</td></tr>
<tr><td>B3</td><td>11-18</td><td>gG-40</td><td>gG-63</td><td>PKZM4-50</td><td>50</td></tr>
<tr><td>B4</td><td>22-37</td><td>gG-50 (22)<br>gG-63 (30)<br>gG-80 (37)</td><td>gG-125</td><td>NZMB1-A100</td><td>100</td></tr>
<tr><td>C3</td><td>45-55</td><td>gG-100 (45) gG-160 (55)</td><td>gG-150 (45) gG-160 (55)</td><td>NZMB2-A200</td><td>150</td></tr>
<tr><td>C4</td><td>75-90</td><td>aR-200 (75)<br>aR-250 (90)</td><td>aR-250</td><td>NZMB2-A250</td><td>250</td></tr>
<tr><td>A4</td><td>1,1-4</td><td>gG-10 (1,1-3)<br>gG-16 (4)</td><td>gG-32</td><td>PKZM0-25</td><td>25</td></tr>
<tr><td>A5</td><td>1.1-7.5</td><td>gG-10 (1,1-3)<br>gG-16 (4-7,5)</td><td>gG-32</td><td>PKZM0-25</td><td>25</td></tr>
<tr><td>B1</td><td>11-18,5</td><td>gG-40</td><td>gG-80</td><td>PKZM4-63</td><td>63</td></tr>
<tr><td>B2</td><td>22-30</td><td>gG-50 (22)<br>gG-63 (30)</td><td>gG-100</td><td>NZMB1-A100</td><td>100</td></tr>
<tr><td>C1</td><td>37-55</td><td>gG-80 (37)<br>gG-100 (45) gG-160 (55)</td><td>gG-160</td><td>NZMB2-A200</td><td>160</td></tr>
<tr><td>C2</td><td>75-90</td><td>aR-200 (75)<br>aR-250 (90)</td><td>aR-250</td><td>NZMB2-A250</td><td>250</td></tr>
</table>
</div>

<span id="page-111"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Type de protection</strong></th><th><strong>Puissance [kW]</strong></th><th><strong>Taille de fusible recommandée</strong></th><th><strong>Taille de fusible max. recommandée</strong></th><th><strong>Disjoncteur recommandé Moeller</strong></th><th><strong>Seuil de déclen-chement max. [A]</strong></th></tr>
<tr><td>A3</td><td>5.5-7.5</td><td>gG-10 (5,5)<br>gG-16 (7,5)</td><td>gG-32</td><td>PKZM0-25</td><td>25</td></tr>
<tr><td>B3</td><td>11-18</td><td>gG-25 (11)<br>gG-32 (15-18)</td><td>gG-63</td><td>PKZM4-50</td><td>50</td></tr>
<tr><td>B4</td><td>22-37</td><td>gG-40 (22)<br>gG-50 (30)<br>gG-63 (37)</td><td>gG-125</td><td>NZMB1-A100</td><td>100</td></tr>
<tr><td>C3</td><td>45-55</td><td>gG-63 (45)<br>gG-100 (55)</td><td>gG-150</td><td>NZMB2-A200</td><td>150</td></tr>
<tr><td>C4</td><td>75-90</td><td>aR-160 (75)<br>aR-200 (90)</td><td>aR-250</td><td>NZMB2-A250</td><td>250</td></tr>
<tr><td>A5</td><td>1.1-7.5</td><td>gG-10 (1,1-5,5) gG-16 (7,5)</td><td>gG-32</td><td>PKZM0-25</td><td>25</td></tr>
<tr><td>B1</td><td>11-18</td><td>gG-25 (11)<br>gG-32 (15)<br>gG-40 (18,5)</td><td>gG-80</td><td>PKZM4-63</td><td>63</td></tr>
<tr><td>B2</td><td>22-30</td><td>gG-50 (22)<br>gG-63 (30)</td><td>gG-100</td><td>NZMB1-A100</td><td>100</td></tr>
<tr><td>C1</td><td>37-55</td><td>gG-63 (37)<br>gG-100 (45)<br>aR-160 (55)</td><td>gG-160 (37-45) aR-250 (55)</td><td>NZMB2-A200</td><td>160</td></tr>
<tr><td>C2</td><td>75-90</td><td>aR-200 (75-90)</td><td>aR-250</td><td>NZMB2-A250</td><td>250</td></tr>
</table>
</div>

**Tableau 6.21 525-600 V, protections de types A, B et C**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Type de protection</strong></th><th><strong>Puissance [kW]</strong></th><th><strong>Taille de fusible recommandée</strong></th><th><strong>Taille de fusible max. recommandée</strong></th><th><strong>Disjoncteur recommandé Moeller</strong></th><th><strong>Seuil de déclen-chement max. [A]</strong></th></tr>
<tr><td>A3</td><td>1,1<br>1,5<br>2,2<br>3<br>4<br>5,5<br>7,5</td><td>gG-6<br>gG-6<br>gG-6<br>gG-10<br>gG-10<br>gG-16<br>gG-16</td><td>gG-25<br>gG-25<br>gG-25<br>gG-25<br>gG-25<br>gG-25<br>gG-25</td><td>-</td><td>-</td></tr>
<tr><td>B2</td><td>11<br>15<br>18<br>22<br>30</td><td>gG-25 (11)<br>gG-32 (15)<br>gG-32 (18)<br>gG-40 (22)<br>gG-63 (30)</td><td>gG-63<br>gG-80 (30)</td><td>-</td><td>-</td></tr>
<tr><td>C2</td><td>37<br>45<br>55<br>75</td><td>gG-63 (37)<br>gG-80 (45)<br>gG-100 (55) gG-125 (75)</td><td>gG-100 (37) gG-125 (45) gG-160 (55-75)</td><td>-</td><td>-</td></tr>
<tr><td>C3</td><td>45<br>55</td><td>gG-80<br>gG-100</td><td>gG-100<br>gG-125</td><td>-</td><td>-</td></tr>
</table>
</div>

<span id="page-112"></span>

## Conformité UL

Les fusibles et les disjoncteurs doivent obligatoirement être conformes au NEC 2009. Danfoss recommande l'utilisation de composants appartenant à la liste ci-dessous.

L'utilisation des fusibles ci-dessous convient sur un circuit capable de fournir 100 000 Arms (symétriques), 240 V, 480 V, 500 V ou 600 V en fonction de la tension nominale du variateur de fréquence. Avec des fusibles adaptés, le courant nominal de court-circuit du variateur de fréquence (SCCR) s'élève à 100 000 Arms.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th></th><th colspan="5"><strong>Taille de fusible max. recommandée</strong></th><th></th></tr>
<tr><td><strong>Puissance [kW]</strong></td><td><strong>Bussmann Type RK1<sup>1)</sup></strong></td><td><strong>Bussmann Type J</strong></td><td><strong>Bussmann Type T</strong></td><td><strong>Bussmann Type CC</strong></td><td><strong>Bussmann Type CC</strong></td><td><strong>Bussmann Type CC</strong></td></tr>
<tr><td>1,1</td><td>KTN-R-10</td><td>JKS-10</td><td>JJN-10</td><td>FNQ-R-10</td><td>KTK-R-10</td><td>LP-CC-10</td></tr>
<tr><td>1,5</td><td>KTN-R-15</td><td>JKS-15</td><td>JJN-15</td><td>FNQ-R-15</td><td>KTK-R-15</td><td>LP-CC-15</td></tr>
<tr><td>2,2</td><td>KTN-R-20</td><td>JKS-20</td><td>JJN-20</td><td>FNQ-R-20</td><td>KTK-R-20</td><td>LP-CC-20</td></tr>
<tr><td>3,0</td><td>KTN-R-25</td><td>JKS-25</td><td>JJN-25</td><td>FNQ-R-25</td><td>KTK-R-25</td><td>LP-CC-25</td></tr>
<tr><td>3,7</td><td>KTN-R-30</td><td>JKS-30</td><td>JJN-30</td><td>FNQ-R-30</td><td>KTK-R-30</td><td>LP-CC-30</td></tr>
<tr><td>5,5-7,5</td><td>KTN-R-50</td><td>KS-50</td><td>JJN-50</td><td>-</td><td>-</td><td>-</td></tr>
<tr><td>11</td><td>KTN-R-60</td><td>JKS-60</td><td>JJN-60</td><td>-</td><td>-</td><td>-</td></tr>
<tr><td>15-18,5</td><td>KTN-R-80</td><td>JKS-80</td><td>JJN-80</td><td>-</td><td>-</td><td>-</td></tr>
<tr><td>22</td><td>KTN-R-125</td><td>JKS-125</td><td>JJN-125</td><td>-</td><td>-</td><td>-</td></tr>
<tr><td>30</td><td>KTN-R-150</td><td>JKS-150</td><td>JJN-150</td><td>-</td><td>-</td><td>-</td></tr>
<tr><td>37</td><td>KTN-R-200</td><td>JKS-200</td><td>JJN-200</td><td>-</td><td>-</td><td>-</td></tr>
<tr><td>45</td><td>KTN-R-250</td><td>JKS-250</td><td>JJN-250</td><td>-</td><td>-</td><td>-</td></tr>
</table>
</div>

**Tableau 6.23 200-240 V, protections de types A, B et C**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th></th><th colspan="4"><strong>Taille de fusible max. recommandée</strong></th></tr>
<tr><td><strong>Puissance [kW]</strong></td><td><strong>SIBA</strong><br><strong>Type RK1</strong></td><td><strong>Littelfuse</strong><br><strong>Type RK1</strong></td><td><strong>Ferraz-Shawmut</strong><br><strong>Type CC</strong></td><td><strong>Ferraz-</strong><br><strong>Shawmut</strong><br><strong>Type RK1<sup>3)</sup></strong></td></tr>
<tr><td>1,1</td><td>5017906-010</td><td>KLN-R-10</td><td>ATM-R-10</td><td>A2K-10-R</td></tr>
<tr><td>1,5</td><td>5017906-016</td><td>KLN-R-15</td><td>ATM-R-15</td><td>A2K-15-R</td></tr>
<tr><td>2,2</td><td>5017906-020</td><td>KLN-R-20</td><td>ATM-R-20</td><td>A2K-20-R</td></tr>
<tr><td>3,0</td><td>5017906-025</td><td>KLN-R-25</td><td>ATM-R-25</td><td>A2K-25-R</td></tr>
<tr><td>3,7</td><td>5012406-032</td><td>KLN-R-30</td><td>ATM-R-30</td><td>A2K-30-R</td></tr>
<tr><td>5,5-7,5</td><td>5014006-050</td><td>KLN-R-50</td><td>-</td><td>A2K-50-R</td></tr>
<tr><td>11</td><td>5014006-063</td><td>KLN-R-60</td><td>-</td><td>A2K-60-R</td></tr>
<tr><td>15-18,5</td><td>5014006-080</td><td>KLN-R-80</td><td>-</td><td>A2K-80-R</td></tr>
<tr><td>22</td><td>2028220-125</td><td>KLN-R-125</td><td>-</td><td>A2K-125-R</td></tr>
<tr><td>30</td><td>2028220-150</td><td>KLN-R-150</td><td>-</td><td>A2K-150-R</td></tr>
<tr><td>37</td><td>2028220-200</td><td>KLN-R-200</td><td>-</td><td>A2K-200-R</td></tr>
<tr><td>45</td><td>2028220-250</td><td>KLN-R-250</td><td>-</td><td>A2K-250-R</td></tr>
</table>
</div>

<span id="page-113"></span>

## Installation électrique

## Manuel de configuration

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th></th><th colspan="3"><strong>Taille de fusible max. recommandée</strong></th><th></th></tr>
<tr><td><strong>Puissance [kW]</strong></td><td><strong>Bussmann</strong><br><strong>Type JFHR2<sup>2)</sup></strong></td><td><strong>Littelfuse</strong><br><strong>JFHR2</strong></td><td><strong>Ferraz-</strong><br><strong>Shawmut</strong><br><strong>JFHR2<sup>4)</sup></strong></td><td><strong>Ferraz-</strong><br><strong>Shawmut J</strong></td></tr>
<tr><td>1,1</td><td>FWX-10</td><td>-</td><td>-</td><td>HSJ-10</td></tr>
<tr><td>1,5</td><td>FWX-15</td><td>-</td><td>-</td><td>HSJ-15</td></tr>
<tr><td>2,2</td><td>FWX-20</td><td>-</td><td>-</td><td>HSJ-20</td></tr>
<tr><td>3,0</td><td>FWX-25</td><td>-</td><td>-</td><td>HSJ-25</td></tr>
<tr><td>3,7</td><td>FWX-30</td><td>-</td><td>-</td><td>HSJ-30</td></tr>
<tr><td>5,5-7,5</td><td>FWX-50</td><td>-</td><td>-</td><td>HSJ-50</td></tr>
<tr><td>11</td><td>FWX-60</td><td>-</td><td>-</td><td>HSJ-60</td></tr>
<tr><td>15-18,5</td><td>FWX-80</td><td>-</td><td>-</td><td>HSJ-80</td></tr>
<tr><td>22</td><td>FWX-125</td><td>-</td><td>-</td><td>HSJ-125</td></tr>
<tr><td>30</td><td>FWX-150</td><td>L25S-150</td><td>A25X-150</td><td>HSJ-150</td></tr>
<tr><td>37</td><td>FWX-200</td><td>L25S-200</td><td>A25X-200</td><td>HSJ-200</td></tr>
<tr><td>45</td><td>FWX-250</td><td>L25S-250</td><td>A25X-250</td><td>HSJ-250</td></tr>
</table>
</div>

**Tableau 6.25 200-240 V, protections de types A, B et C**

- 1) Les fusibles KTS de Bussmann peuvent remplacer les fusibles KTN pour les variateurs de fréquence de 240 V.

- 2) Les fusibles FWH de Bussmann peuvent remplacer les fusibles FWX pour les variateurs de fréquence de 240 V.

- 3) Les fusibles A6KR de FERRAZ SHAWMUT peuvent remplacer les fusibles A2KR pour les variateurs de fréquence de 240 V.

- 4) Les fusibles A50X de FERRAZ SHAWMUT peuvent remplacer les fusibles A25X pour les variateurs de fréquence de 240 V.

<span id="page-114"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th></th><th colspan="5"><strong>Taille de fusible max. recommandée</strong></th><th></th></tr>
<tr><td><strong>Puissance [kW]</strong></td><td><strong>Bussmann Type RK1</strong></td><td><strong>Bussmann Type J</strong></td><td><strong>Bussmann Type T</strong></td><td><strong>Bussmann Type CC</strong></td><td><strong>Bussmann Type CC</strong></td><td><strong>Bussmann Type CC</strong></td></tr>
<tr><td>1,1</td><td>KTS-R-6</td><td>JKS-6</td><td>JJS-6</td><td>FNQ-R-6</td><td>KTK-R-6</td><td>LP-CC-6</td></tr>
<tr><td>1.5-2.2</td><td>KTS-R-10</td><td>JKS-10</td><td>JJS-10</td><td>FNQ-R-10</td><td>KTK-R-10</td><td>LP-CC-10</td></tr>
<tr><td>3</td><td>KTS-R-15</td><td>JKS-15</td><td>JJS-15</td><td>FNQ-R-15</td><td>KTK-R-15</td><td>LP-CC-15</td></tr>
<tr><td>4</td><td>KTS-R-20</td><td>JKS-20</td><td>JJS-20</td><td>FNQ-R-20</td><td>KTK-R-20</td><td>LP-CC-20</td></tr>
<tr><td>5,5</td><td>KTS-R-25</td><td>JKS-25</td><td>JJS-25</td><td>FNQ-R-25</td><td>KTK-R-25</td><td>LP-CC-25</td></tr>
<tr><td>7,5</td><td>KTS-R-30</td><td>JKS-30</td><td>JJS-30</td><td>FNQ-R-30</td><td>KTK-R-30</td><td>LP-CC-30</td></tr>
<tr><td>11-15</td><td>KTS-R-40</td><td>JKS-40</td><td>JJS-40</td><td>-</td><td>-</td><td>-</td></tr>
<tr><td>18</td><td>KTS-R-50</td><td>JKS-50</td><td>JJS-50</td><td>-</td><td>-</td><td>-</td></tr>
<tr><td>22</td><td>KTS-R-60</td><td>JKS-60</td><td>JJS-60</td><td>-</td><td>-</td><td>-</td></tr>
<tr><td>30</td><td>KTS-R-80</td><td>JKS-80</td><td>JJS-80</td><td>-</td><td>-</td><td>-</td></tr>
<tr><td>37</td><td>KTS-R-100</td><td>JKS-100</td><td>JJS-100</td><td>-</td><td>-</td><td>-</td></tr>
<tr><td>45</td><td>KTS-R-125</td><td>JKS-125</td><td>JJS-125</td><td>-</td><td>-</td><td>-</td></tr>
<tr><td>55</td><td>KTS-R-150</td><td>JKS-150</td><td>JJS-150</td><td>-</td><td>-</td><td>-</td></tr>
<tr><td>75</td><td>KTS-R-200</td><td>JKS-200</td><td>JJS-200</td><td>-</td><td>-</td><td>-</td></tr>
<tr><td>90</td><td>KTS-R-250</td><td>JKS-250</td><td>JJS-250</td><td>-</td><td>-</td><td>-</td></tr>
</table>
</div>

**Tableau 6.26 380-480 V, protections de types A, B et C**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th></th><th colspan="4"><strong>Taille de fusible max. recommandée</strong></th></tr>
<tr><td><strong>Puissance [kW]</strong></td><td><strong>SIBA</strong><br><strong>Type RK1</strong></td><td><strong>Littelfuse</strong><br><strong>Type RK1</strong></td><td><strong>Ferraz-Shawmut</strong><br><strong>Type CC</strong></td><td><strong>Ferraz-</strong><br><strong>Shawmut</strong><br><strong>Type RK1</strong></td></tr>
<tr><td>1.1-2.2</td><td>5017906-010</td><td>KLS-R-10</td><td>ATM-R-10</td><td>A6K-10-R</td></tr>
<tr><td>3</td><td>5017906-016</td><td>KLS-R-15</td><td>ATM-R-15</td><td>A6K-15-R</td></tr>
<tr><td>4</td><td>5017906-020</td><td>KLS-R-20</td><td>ATM-R-20</td><td>A6K-20-R</td></tr>
<tr><td>5,5</td><td>5017906-025</td><td>KLS-R-25</td><td>ATM-R-25</td><td>A6K-25-R</td></tr>
<tr><td>7,5</td><td>5012406-032</td><td>KLS-R-30</td><td>ATM-R-30</td><td>A6K-30-R</td></tr>
<tr><td>11-15</td><td>5014006-040</td><td>KLS-R-40</td><td>-</td><td>A6K-40-R</td></tr>
<tr><td>18</td><td>5014006-050</td><td>KLS-R-50</td><td>-</td><td>A6K-50-R</td></tr>
<tr><td>22</td><td>5014006-063</td><td>KLS-R-60</td><td>-</td><td>A6K-60-R</td></tr>
<tr><td>30</td><td>2028220-100</td><td>KLS-R-80</td><td>-</td><td>A6K-80-R</td></tr>
<tr><td>37</td><td>2028220-125</td><td>KLS-R-100</td><td>-</td><td>A6K-100-R</td></tr>
<tr><td>45</td><td>2028220-125</td><td>KLS-R-125</td><td>-</td><td>A6K-125-R</td></tr>
<tr><td>55</td><td>2028220-160</td><td>KLS-R-150</td><td>-</td><td>A6K-150-R</td></tr>
<tr><td>75</td><td>2028220-200</td><td>KLS-R-200</td><td>-</td><td>A6K-200-R</td></tr>
<tr><td>90</td><td>2028220-250</td><td>KLS-R-250</td><td>-</td><td>A6K-250-R</td></tr>
</table>
</div>

<span id="page-115"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th></th><th colspan="4"><strong>Taille de fusible max. recommandée</strong></th></tr>
<tr><td><strong>Puissance [kW]</strong></td><td><strong>Bussmann</strong><br><strong>JFHR2</strong></td><td><strong>Ferraz- Shawmut</strong><br><strong>J</strong></td><td><strong>Ferraz- Shawmut JFHR2<sup>1)</sup></strong></td><td><strong>Littelfuse</strong><br><strong>JFHR2</strong></td></tr>
<tr><td>1.1-2.2</td><td>FWH-10</td><td>HSJ-10</td><td>-</td><td>-</td></tr>
<tr><td>3</td><td>FWH-15</td><td>HSJ-15</td><td>-</td><td>-</td></tr>
<tr><td>4</td><td>FWH-20</td><td>HSJ-20</td><td>-</td><td>-</td></tr>
<tr><td>5,5</td><td>FWH-25</td><td>HSJ-25</td><td>-</td><td>-</td></tr>
<tr><td>7,5</td><td>FWH-30</td><td>HSJ-30</td><td>-</td><td>-</td></tr>
<tr><td>11-15</td><td>FWH-40</td><td>HSJ-40</td><td>-</td><td>-</td></tr>
<tr><td>18</td><td>FWH-50</td><td>HSJ-50</td><td>-</td><td>-</td></tr>
<tr><td>22</td><td>FWH-60</td><td>HSJ-60</td><td>-</td><td>-</td></tr>
<tr><td>30</td><td>FWH-80</td><td>HSJ-80</td><td>-</td><td>-</td></tr>
<tr><td>37</td><td>FWH-100</td><td>HSJ-100</td><td>-</td><td>-</td></tr>
<tr><td>45</td><td>FWH-125</td><td>HSJ-125</td><td>-</td><td>-</td></tr>
<tr><td>55</td><td>FWH-150</td><td>HSJ-150</td><td>-</td><td>-</td></tr>
<tr><td>75</td><td>FWH-200</td><td>HSJ-200</td><td>A50-P-225</td><td>L50-S-225</td></tr>
<tr><td>90</td><td>FWH-250</td><td>HSJ-250</td><td>A50-P-250</td><td>L50-S-250</td></tr>
</table>
</div>

**Tableau 6.28 380-480 V, protections de types A, B et C**

1) Les fusibles A50QS de Ferraz-Shawmut peuvent remplacer les fusibles A50P.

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
<tr><td>11-15</td><td>KTS-R-35</td><td>JKS-35</td><td>JJS-35</td><td>-</td><td>-</td><td>-</td></tr>
<tr><td>18</td><td>KTS-R-45</td><td>JKS-45</td><td>JJS-45</td><td>-</td><td>-</td><td>-</td></tr>
<tr><td>22</td><td>KTS-R-50</td><td>JKS-50</td><td>JJS-50</td><td>-</td><td>-</td><td>-</td></tr>
<tr><td>30</td><td>KTS-R-60</td><td>JKS-60</td><td>JJS-60</td><td>-</td><td>-</td><td>-</td></tr>
<tr><td>37</td><td>KTS-R-80</td><td>JKS-80</td><td>JJS-80</td><td>-</td><td>-</td><td>-</td></tr>
<tr><td>45</td><td>KTS-R-100</td><td>JKS-100</td><td>JJS-100</td><td>-</td><td>-</td><td>-</td></tr>
<tr><td>55</td><td>KTS-R-125</td><td>JKS-125</td><td>JJS-125</td><td>-</td><td>-</td><td>-</td></tr>
<tr><td>75</td><td>KTS-R-150</td><td>JKS-150</td><td>JJS-150</td><td>-</td><td>-</td><td>-</td></tr>
<tr><td>90</td><td>KTS-R-175</td><td>JKS-175</td><td>JJS-175</td><td>-</td><td>-</td><td>-</td></tr>
</table>
</div>

<span id="page-116"></span>

## Installation électrique

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th></th><th colspan="3"><strong>Taille de fusible max. recommandée</strong></th><th></th></tr>
<tr><td><strong>Puissance [kW]</strong></td><td><strong>SIBA</strong><br><strong>Type RK1</strong></td><td><strong>Littelfuse</strong><br><strong>Type RK1</strong></td><td><strong>Ferraz-</strong><br><strong>Shawmut</strong><br><strong>Type RK1</strong></td><td><strong>Ferraz-</strong><br><strong>Shawmut J</strong></td></tr>
<tr><td>1,1</td><td>5017906-005</td><td>KLS-R-005</td><td>A6K-5-R</td><td>HSJ-6</td></tr>
<tr><td>1.5-2.2</td><td>5017906-010</td><td>KLS-R-010</td><td>A6K-10-R</td><td>HSJ-10</td></tr>
<tr><td>3</td><td>5017906-016</td><td>KLS-R-015</td><td>A6K-15-R</td><td>HSJ-15</td></tr>
<tr><td>4</td><td>5017906-020</td><td>KLS-R-020</td><td>A6K-20-R</td><td>HSJ-20</td></tr>
<tr><td>5,5</td><td>5017906-025</td><td>KLS-R-025</td><td>A6K-25-R</td><td>HSJ-25</td></tr>
<tr><td>7,5</td><td>5017906-030</td><td>KLS-R-030</td><td>A6K-30-R</td><td>HSJ-30</td></tr>
<tr><td>11-15</td><td>5014006-040</td><td>KLS-R-035</td><td>A6K-35-R</td><td>HSJ-35</td></tr>
<tr><td>18</td><td>5014006-050</td><td>KLS-R-045</td><td>A6K-45-R</td><td>HSJ-45</td></tr>
<tr><td>22</td><td>5014006-050</td><td>KLS-R-050</td><td>A6K-50-R</td><td>HSJ-50</td></tr>
<tr><td>30</td><td>5014006-063</td><td>KLS-R-060</td><td>A6K-60-R</td><td>HSJ-60</td></tr>
<tr><td>37</td><td>5014006-080</td><td>KLS-R-075</td><td>A6K-80-R</td><td>HSJ-80</td></tr>
<tr><td>45</td><td>5014006-100</td><td>KLS-R-100</td><td>A6K-100-R</td><td>HSJ-100</td></tr>
<tr><td>55</td><td>2028220-125</td><td>KLS-R-125</td><td>A6K-125-R</td><td>HSJ-125</td></tr>
<tr><td>75</td><td>2028220-150</td><td>KLS-R-150</td><td>A6K-150-R</td><td>HSJ-150</td></tr>
<tr><td>90</td><td>2028220-200</td><td>KLS-R-175</td><td>A6K-175-R</td><td>HSJ-175</td></tr>
</table>
</div>

**Tableau 6.30 525-600 V, protections de types A, B et C**

1) Les fusibles 170M de Bussmann présentés utilisent l'indicateur visuel -/80 : les fusibles avec indicateur –TN/80 Type T, -/110 ou TN/110 Type T de même taille et même intensité peuvent être substitués.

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
<tr><td>11-15</td><td>KTS-R-35</td><td>JKS-35</td><td>JJS-35</td><td>-</td><td>-</td><td>-</td></tr>
<tr><td>18</td><td>KTS-R-45</td><td>JKS-45</td><td>JJS-45</td><td>-</td><td>-</td><td>-</td></tr>
<tr><td>22</td><td>KTS-R-50</td><td>JKS-50</td><td>JJS-50</td><td>-</td><td>-</td><td>-</td></tr>
<tr><td>30</td><td>KTS-R-60</td><td>JKS-60</td><td>JJS-60</td><td>-</td><td>-</td><td>-</td></tr>
<tr><td>37</td><td>KTS-R-80</td><td>JKS-80</td><td>JJS-80</td><td>-</td><td>-</td><td>-</td></tr>
<tr><td>45</td><td>KTS-R-100</td><td>JKS-100</td><td>JJS-100</td><td>-</td><td>-</td><td>-</td></tr>
<tr><td>55</td><td>KTS-R-125</td><td>JKS-125</td><td>JJS-125</td><td>-</td><td>-</td><td>-</td></tr>
<tr><td>75</td><td>KTS-R-150</td><td>JKS-150</td><td>JJS-150</td><td>-</td><td>-</td><td>-</td></tr>
<tr><td>90</td><td>KTS-R-175</td><td>JKS-175</td><td>JJS-175</td><td>-</td><td>-</td><td>-</td></tr>
</table>
</div>

<span id="page-117"></span>

## Installation électrique

## Manuel de configuration

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th></th><th colspan="8"><strong>Taille de fusible max. recommandée</strong></th></tr>
<tr><td><strong>Puissance [kW]</strong></td><td><strong>Fusible d'entrée max.</strong></td><td><strong>Bussmann E52273 RK1/JDDZ</strong></td><td><strong>Bussmann E4273 J/JDDZ</strong></td><td><strong>Bussmann E4273 T/JDDZ</strong></td><td><strong>SIBA E180276 RK1/JDDZ</strong></td><td><strong>LittelFuse E81895 RK1/JDDZ</strong></td><td><strong>Ferraz-Shawmut E163267/E2137 RK1/JDDZ</strong></td><td><strong>Ferraz-Shawmut E2137 J/HSJ</strong></td></tr>
<tr><td>11-15</td><td>30 A</td><td>KTS-R-30</td><td>JKS-30</td><td>JKJS-30</td><td>5017906-030</td><td>KLS-R-030</td><td>A6K-30-R</td><td>HST-30</td></tr>
<tr><td>18,5</td><td>45 A</td><td>KTS-R-45</td><td>JKS-45</td><td>JJS-45</td><td>5014006-050</td><td>KLS-R-045</td><td>A6K-45-R</td><td>HST-45</td></tr>
<tr><td>30</td><td>60 A</td><td>KTS-R-60</td><td>JKS-60</td><td>JJS-60</td><td>5014006-063</td><td>KLS-R-060</td><td>A6K-60-R</td><td>HST-60</td></tr>
<tr><td>37</td><td>80 A</td><td>KTS-R-80</td><td>JKS-80</td><td>JJS-80</td><td>5014006-080</td><td>KLS-R-075</td><td>A6K-80-R</td><td>HST-80</td></tr>
<tr><td>45</td><td>90 A</td><td>KTS-R-90</td><td>JKS-90</td><td>JJS-90</td><td>5014006-100</td><td>KLS-R-090</td><td>A6K-90-R</td><td>HST-90</td></tr>
<tr><td>55</td><td>100 A</td><td>KTS-R-100</td><td>JKS-100</td><td>JJS-100</td><td>5014006-100</td><td>KLS-R-100</td><td>A6K-100-R</td><td>HST-100</td></tr>
<tr><td>75</td><td>125 A</td><td>KTS-R-125</td><td>JKS-125</td><td>JJS-125</td><td>2028220-125</td><td>KLS-150</td><td>A6K-125-R</td><td>HST-125</td></tr>
<tr><td>90</td><td>150 A</td><td>KTS-R-150</td><td>JKS-150</td><td>JJS-150</td><td>2028220-150</td><td>KLS-175</td><td>A6K-150-R</td><td>HST-150</td></tr>
</table>
</div>

**Tableau 6.32 *525-690 V, protections de types B et C**

* Conformité UL uniquement 525-600 V

<span id="page-118"></span>
