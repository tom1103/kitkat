# 6.2.5 0-3* Lecture LCP

Il est possible de personnaliser les éléments d’affichage à des fins diverses :

- Lect.paramétr. Valeur proportionnelle à la vitesse (linéaire, au carré ou au cube selon l’unité sélectionnée dans le paramètre 0-30 Unité lect. déf. par utilisateur.

- Texte affiché. Chaîne de texte enregistrée dans un paramètre.

### Lect.paramétr.

La valeur calculée à afficher s’appuie sur les réglages des :

- Paramètre 0-30 Unité lect. déf. par utilisateur.

- Paramètre 0-31 Val.min.lecture déf.par utilis. (linéaire uniquement).

- Paramètre 0-32 Val.max. déf. par utilis..

- Paramètre 4-13 Vit.mot., limite supér. [tr/min].

- Paramètre 4-14 Vitesse moteur limite haute [Hz].

- Vitesse réelle.

<span id="page-65"></span>

![](../../_img/p0065-01.png){width=682px}

**Illustration 30: Lect.Paramétr**

La relation dépend du type d’unité sélectionné dans le paramètre 0-30 Unité lect. déf. par utilisateur.

**Tableau 13: Relations de vitesse pour différents types d’unités**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Type d’unité</strong></th><th><strong>Relation de vitesse</strong></th></tr>
<tr><td>Sans dimension</td><td rowspan="7">Linéaire</td></tr>
<tr><td>Vitesse</td></tr>
<tr><td>Débit, volume</td></tr>
<tr><td>Débit, masse</td></tr>
<tr><td>Vitesse</td></tr>
<tr><td>Longueur</td></tr>
<tr><td>Température</td></tr>
<tr><td>Pression</td><td>Quadratique</td></tr>
<tr><td>Puissance</td><td>Cubique</td></tr>
</table>
</div>

### 0-30 Unité lect. déf. par utilisateur

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[1] %</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Il est possible de programmer une valeur à afficher sur l’écran du LCP. La valeur sélectionnée présente une relation linéaire, carrée ou cubique par rapport à la vitesse. Cette relation dépend de l’unité sélectionnée (voir tableau 3.2). La valeur réelle calculée peut être consultée au paramètre 16-09 Lect.Paramétr. et/ou affichée à l’écran en sélectionnant [16-09] Lect.Paramétr. du paramètre 0-20 Affich. ligne 1.1 petit au paramètre 0-24 Affich. ligne 3 grand.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Aucun</td><td></td></tr>
<tr><td>[1]*</td><td>%</td><td></td></tr>
<tr><td>[5]</td><td>PPM</td><td></td></tr>
<tr><td>[10]</td><td>1/min</td><td></td></tr>
</table>
</div>

![](../../_img/p0065-10.png){width=720px}

<span id="page-66"></span>

- **Option Nom Description** [11] tr/min [12] Imp/s [20] l/s [21] l/min [22] l/h [23] m<sup>3</sup> /s [24] m<sup>3</sup> /min [25] m<sup>3</sup> /h [30] kg/s [31] kg/min [32] kg/h [33] t/min [34] t/h [40] m/s [41] m/min [45] m [60] °C [70] mbar [71] bar [72] Pa [73] kPa [74] m WG [75] mm Hg [80] kW [120] GPM [121] gal/s [122] gal/min [123] gal/h [124] CFM [125] ft<sup>3</sup> /s [126] ft<sup>3</sup> /min [127] ft<sup>3</sup> /h [130] lb/s [131] lb/min [132] lb/h [140] pi/s

![](../../_img/p0066-02.png){width=701px}

<span id="page-67"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[141]</td><td>pi/min</td><td></td></tr>
<tr><td>[145]</td><td>pi</td><td></td></tr>
<tr><td>[160]</td><td>°F</td><td></td></tr>
<tr><td>[170]</td><td>psi</td><td></td></tr>
<tr><td>[171]</td><td>lb/po<sup>2</sup></td><td></td></tr>
<tr><td>[172]</td><td>po WG</td><td></td></tr>
<tr><td>[173]</td><td>pi WG</td><td></td></tr>
<tr><td>[174]</td><td>in Hg</td><td></td></tr>
<tr><td>[180]</td><td>CV</td><td></td></tr>
</table>
</div>

### 0-31 Val.min.lecture déf.par utilis.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, -999999,99 CustomReadoutUnit à 100,00 CustomReadoutUnit</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre définit la valeur minimale de la lecture définie par l’utilisateur (à vitesse nulle). Il est uniquement possible de définir une valeur différente de 0 lors de la sélection d’une unité linéaire au paramètre 0-30 Unité lect. déf. par utilisateur. Pour les unités quadratique et cubique, la valeur minimale est 0.

### 0-32 Val.max. déf. par utilis.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>100 CustomReadoutUnit</td><td>Type de paramètre :</td><td>Plage, par. 0-31 à 999999.99 CustomReadoutUnit</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre définit la valeur maximale à afficher lorsque la vitesse du moteur a atteint la valeur définie au paramètre 4-13 Vit.mot., limite supér. [tr/min] ou au paramètre 4-14 Vitesse moteur limite haute [Hz] (selon le réglage du paramètre 0-02 Unité vit. mot.).

### Paramètre 0-37 Affich. texte 1

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 25</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>VisStr[25]</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir le texte pouvant être affiché sur l’affichage graphique en sélectionnant [37] Affich. texte 1 au

- Paramètre 0-20 Affich. ligne 1 petit

- Paramètre 0-21 Affich. ligne 1.2 petit

- Paramètre 0-22 Affich. ligne 1.3 petit

<span id="page-68"></span>

- Paramètre 0-23 Affich. ligne 2 grand

- Paramètre 0-24 Affich. ligne 3 grand

### 0-38 Affich. texte 2

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 25</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion</td><td>0</td></tr>
<tr><td>Type de données :</td><td>VisStr[25]</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir le texte à afficher sur l’affichage graphique en sélectionnant [38] Affich. texte 2 dans le

- Paramètre 0-20 Affich. ligne 1 petit

- Paramètre 0-21 Affich. ligne 1.2 petit

- Paramètre 0-22 Affich. ligne 1.3 petit

- Paramètre 0-23 Affich. ligne 2 grand

- Paramètre 0-24 Affich. ligne 3 grand

### 0-39 Affich. texte 3

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 25</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion</td><td>0</td></tr>
<tr><td>Type de données :</td><td>VisStr[25]</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir un texte pouvant être affiché sur l’affichage graphique en sélectionnant [39] Affich. texte 3 au

- Paramètre 0-20 Affich. ligne 1 petit

- Paramètre 0-21 Affich. ligne 1.2 petit

- Paramètre 0-22 Affich. ligne 1.3 petit

- Paramètre 0-23 Affich. ligne 2 grand

- Paramètre 0-24 Affich. ligne 3 grand
