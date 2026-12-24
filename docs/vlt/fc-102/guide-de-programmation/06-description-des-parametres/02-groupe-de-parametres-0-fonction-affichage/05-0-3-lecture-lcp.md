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

|**Type d’unité**|**Relation de vitesse**|
|---|---|
|Sans dimension||
|Vitesse||
|Débit, volume||
|Débit, masse|Linéaire|
|Vitesse||
|Longueur||
|Température||
|Pression|Quadratique|
|Puissance|Cubique|

### 0-30 Unité lect. déf. par utilisateur

|Valeur par défaut :|[1] %|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Il est possible de programmer une valeur à afficher sur l’écran du LCP. La valeur sélectionnée présente une relation linéaire, carrée ou cubique par rapport à la vitesse. Cette relation dépend de l’unité sélectionnée (voir tableau 3.2). La valeur réelle calculée peut être consultée au paramètre 16-09 Lect.Paramétr. et/ou affichée à l’écran en sélectionnant [16-09] Lect.Paramétr. du paramètre 0-20 Affich. ligne 1.1 petit au paramètre 0-24 Affich. ligne 3 grand.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Aucun||
|[1]*|%||
|[5]|PPM||
|[10]|1/min||

![](../../_img/p0065-10.png){width=720px}

<span id="page-66"></span>

- **Option Nom Description** [11] tr/min [12] Imp/s [20] l/s [21] l/min [22] l/h [23] m<sup>3</sup> /s [24] m<sup>3</sup> /min [25] m<sup>3</sup> /h [30] kg/s [31] kg/min [32] kg/h [33] t/min [34] t/h [40] m/s [41] m/min [45] m [60] °C [70] mbar [71] bar [72] Pa [73] kPa [74] m WG [75] mm Hg [80] kW [120] GPM [121] gal/s [122] gal/min [123] gal/h [124] CFM [125] ft<sup>3</sup> /s [126] ft<sup>3</sup> /min [127] ft<sup>3</sup> /h [130] lb/s [131] lb/min [132] lb/h [140] pi/s

![](../../_img/p0066-02.png){width=701px}

<span id="page-67"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[141]|pi/min||
|[145]|pi||
|[160]|°F||
|[170]|psi||
|[171]|lb/po<sup>2</sup>||
|[172]|po WG||
|[173]|pi WG||
|[174]|in Hg||
|[180]|CV||

### 0-31 Val.min.lecture déf.par utilis.

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, -999999,99<br>CustomReadoutUnit à 100,00<br>CustomReadoutUnit|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Int32|Changement pendant<br>l’exploitation :|Vrai|

Ce paramètre définit la valeur minimale de la lecture définie par l’utilisateur (à vitesse nulle). Il est uniquement possible de définir une valeur différente de 0 lors de la sélection d’une unité linéaire au paramètre 0-30 Unité lect. déf. par utilisateur. Pour les unités quadratique et cubique, la valeur minimale est 0.

### 0-32 Val.max. déf. par utilis.

|Valeur par défaut :|100 CustomReadoutUnit|Type de paramètre :|Plage, par. 0-31 à 999999.99<br>CustomReadoutUnit|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Int32|Changement pendant<br>l’exploitation :|Vrai|

Ce paramètre définit la valeur maximale à afficher lorsque la vitesse du moteur a atteint la valeur définie au paramètre 4-13 Vit.mot., limite supér. [tr/min] ou au paramètre 4-14 Vitesse moteur limite haute [Hz] (selon le réglage du paramètre 0-02 Unité vit. mot.).

### Paramètre 0-37 Affich. texte 1

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 25|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|0|
|Type de données :|VisStr[25]|Changement pendant|Vrai|
|||l’exploitation :||

Saisir le texte pouvant être affiché sur l’affichage graphique en sélectionnant [37] Affich. texte 1 au

- Paramètre 0-20 Affich. ligne 1 petit

- Paramètre 0-21 Affich. ligne 1.2 petit

- Paramètre 0-22 Affich. ligne 1.3 petit

<span id="page-68"></span>

- Paramètre 0-23 Affich. ligne 2 grand

- Paramètre 0-24 Affich. ligne 3 grand

### 0-38 Affich. texte 2

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 25|
|---|---|---|---|
|Process :|1 process|Indice de conversion|0|
|Type de données :|VisStr[25]|Changement pendant|Vrai|
|||l’exploitation :||

Saisir le texte à afficher sur l’affichage graphique en sélectionnant [38] Affich. texte 2 dans le

- Paramètre 0-20 Affich. ligne 1 petit

- Paramètre 0-21 Affich. ligne 1.2 petit

- Paramètre 0-22 Affich. ligne 1.3 petit

- Paramètre 0-23 Affich. ligne 2 grand

- Paramètre 0-24 Affich. ligne 3 grand

### 0-39 Affich. texte 3

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 25|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|0|
|Type de données :|VisStr[25]|Changement pendant|Vrai|
|||l’exploitation :||

Saisir un texte pouvant être affiché sur l’affichage graphique en sélectionnant [39] Affich. texte 3 au

- Paramètre 0-20 Affich. ligne 1 petit

- Paramètre 0-21 Affich. ligne 1.2 petit

- Paramètre 0-22 Affich. ligne 1.3 petit

- Paramètre 0-23 Affich. ligne 2 grand

- Paramètre 0-24 Affich. ligne 3 grand
