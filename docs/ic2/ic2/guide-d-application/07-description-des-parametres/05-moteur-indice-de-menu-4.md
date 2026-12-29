# 7.5 Moteur (indice de menu 4)

## 7.5.1 État (indice de menu 4.1)

#### P 4.1.1 Courant moteur

Afficher le courant moteur mesuré comme valeur moyenne, Irms.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0,00</td><td><strong>Type de paramètre :</strong></td><td>Plage (0,00-655,35)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1614</td><td><strong>Unité :</strong></td><td>A</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture</td></tr>
</table>
</div>

#### P 4.1.2 Tension moteur

Indiquer la tension du moteur, une valeur calculée utilisée pour contrôler le moteur.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0-65535)</td></tr>
</table>
</div>

<span id="page-120"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Numéro de paramètre :</strong></td><td>1612</td><td><strong>Unité :</strong></td><td>V</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint32</td><td><strong>Type d’accès :</strong></td><td>Lecture</td></tr>
</table>
</div>

#### P 4.1.3 Puissance électrique du moteur

Consommation de puissance du moteur en kW. La valeur affichée est calculée d’après la tension et le courant réels du bus CC.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0.000</td><td><strong>Type de paramètre :</strong></td><td>Plage (0,000-1000,000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1610</td><td><strong>Unité :</strong></td><td>kW</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint32</td><td><strong>Type d’accès :</strong></td><td>Lecture</td></tr>
</table>
</div>

#### P 4.1.4 Puissance moteur ch

Consommation de puissance du moteur en ch. La valeur affichée est calculée d’après la tension et le courant réels du bus CC.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0.000</td><td><strong>Type de paramètre :</strong></td><td>Plage (0,000-1000,000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1611</td><td><strong>Unité :</strong></td><td>ch</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint32</td><td><strong>Type d’accès :</strong></td><td>Lecture</td></tr>
</table>
</div>

#### P 4.1.5 Charge thermique moteur

Afficher la température du moteur calculée sous forme de pourcentage de la valeur maximale autorisée. À 100 %, un déclenchement se produit, si la fonction ETR a été sélectionnée au P 4.6.7 Protect. thermique mot.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0-100)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1618</td><td><strong>Unité :</strong></td><td>%</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint8</td><td><strong>Type d’accès :</strong></td><td>Lecture</td></tr>
</table>
</div>

#### P 4.1.6 Fréquence

Indiquer val. de fréq. réelle du moteur.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0,0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0,0-6553,5)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1613</td><td><strong>Unité :</strong></td><td>Hz</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint32</td><td><strong>Type d’accès :</strong></td><td>Lecture</td></tr>
</table>
</div>

#### P 4.1.7 Fréquence %

Afficher la fréquence réelle du moteur en % du P 5.8.2 Vitesse moteur limite haute.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0,0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0-6553.5)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1615</td><td><strong>Unité :</strong></td><td>%</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture</td></tr>
</table>
</div>

<span id="page-121"></span>

#### P 4.1.8 Vitesse de l’arbre moteur

Afficher la vitesse réelle du moteur en tr/min. En contrôle de process en boucle fermée ou ouverte, le régime du moteur est estimé. Il est mesuré dans les modes vitesse en boucle fermée.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (-30000.0-30000.0)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1617</td><td><strong>Unité :</strong></td><td>tr/min</td></tr>
<tr><td><strong>Type de données :</strong></td><td>int32</td><td><strong>Type d’accès :</strong></td><td>Lecture</td></tr>
</table>
</div>

#### P 4.1.10 Couple moteur

Indiquer la valeur du couple appliqué à l’arbre moteur. Certains moteurs fournissent un couple supérieur à 160 %. Par conséquent, les valeurs min. et max. dépendent du courant maximal du moteur ainsi que du moteur utilisé.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0,0</td><td><strong>Type de paramètre :</strong></td><td>Plage (-30000.0-30000.0)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1616</td><td><strong>Unité :</strong></td><td>Nm</td></tr>
<tr><td><strong>Type de données :</strong></td><td>int32</td><td><strong>Type d’accès :</strong></td><td>Lecture</td></tr>
</table>
</div>

#### P 4.1.11 Couple moteur %

Affiche le couple en % du couple nominal, avec signe, appliqué à l’arbre moteur.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (-200-200)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1622</td><td><strong>Unité :</strong></td><td>%</td></tr>
<tr><td><strong>Type de données :</strong></td><td>int16</td><td><strong>Type d’accès :</strong></td><td>Lecture</td></tr>
</table>
</div>

## 7.5.2 Données moteur (indice de menu 4.2)

### 7.5.2.1 Réglages généraux (indice de menu 4.2.1)

#### P 4.2.1.1 Type de moteur

Sélectionner le type de moteur. Sélectionner [0] Moteur à induction asynchrone, IM pour les moteurs asynchrones. Sélectionner [1] PM, SPM non saillant ou [3] PM, IPM saillant pour les moteurs PM saillants ou non saillants. Les moteurs PM sont divisés en deux groupes : avec aimants de surface (non saillants) ou internes (saillants).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 [Moteur à induction asynchrone, IM]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>110</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

<span id="page-122"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Moteur à induction asynchrone, IM</td><td>Pour moteur à induction asynchrone, IM.</td></tr>
<tr><td>1</td><td>PM, SPM non saillant</td><td>Pour les moteurs à magnétisation permanente (PM) avec<br>aimants montés en surface (non saillants). Voir P 4.4.4.7 Gain d’amortissement à P 4.4.4.10 Const. temps de filtre tension pour plus de détails sur l’optimisation du fonctionnement du moteur.</td></tr>
<tr><td>3</td><td>PM, IPM saillant</td><td>Pour les moteurs à magnétisation permanente (PM) avec aimants internes (saillants).</td></tr>
</table>
</div>

#### P4.2.1.2 Nombre de pôles

Saisir le nombre de pôles du moteur.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>4</td><td><strong>Type de paramètre :</strong></td><td>Plage (2-100)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>139</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint8</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

La relation entre la vitesse synchrone du moteur ns en tr/min de la fréquence f de l’alimentation en Hz (P 1.1.1 Fréquence du réseau) et le nombre de paires de pôles p du P 4.2.1.2 Données de la plaque signalétique est donnée par la formule suivante :

##### P 4.2.2.4 Fréquence nominale *120/P 4.2.2.5 Vitesse nominale

Par ex. pour un moteur à 2 paires de pôles (4 pôles) et une fréquence d’alimentation de 50 Hz, la vitesse synchrone du moteur est de 1 500 tr/min. Le tableau suivant présente le nombre de paires de pôles pour les plages de vitesses normales de différents types de moteurs.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Paires de pôles</strong></th><th><strong>~nn à 50 Hz</strong></th><th><strong>~nn à 60 Hz</strong></th></tr>
<tr><td>1</td><td>2700-2880</td><td>3250-3460</td></tr>
<tr><td>2</td><td>1350-1450</td><td>1625-1730</td></tr>
<tr><td>3</td><td>700-960</td><td>840-1153</td></tr>
</table>
</div>

#### P 4.2.1.3 Mode AMA

Sélectionner type AMA. La fonction AMA optimise la performance dynamique du moteur en optimisant automatiquement les paramètres avancés du moteur. Sélectionner [0] Pas de fonction, [1] Activer AMA complète, [2] Activer AMA réduite.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 [Inactif]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>129</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

<span id="page-123"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Inactif</td><td>Pas de fonction.</td></tr>
<tr><td>1</td><td>AMA activée compl.</td><td>En fonction de l’option sélectionnée au P 4.2.1.1 Type de moteur, l’AMA est réalisée sur différents paramètres.<br>• Si [0] Moteur à induction asynchrone, IM est sélectionné, l’AMA est exécutée sur : P 4.2.3.1 Résistance stator (Rs), P 4.2.3.2 Résistance rotor (Rr), P 4.2.3.4 Réactance de fuite du stator - Xls et P 4.2.3.6 Réactance de magnétisation - Xm.<br>• Si [1] PM, SPM non saillant est sélectionné, l’AMA est effectuée sur : P 4.2.3.1 Résistance stator (Rs) et P 4.2.4.3 Inductance axe d (Ld).<br>• Si [3] PM, IPM saillant est sélectionné, l’AMA est exécutée sur : P 4.2.3.1 Résistance stator (Rs), P 4.2.4.3 Inductance axe d (Ld), P 4.2.4.7 Inductance axe q (Lq), P 4.2.4.4 Sat. inductance axe d (LdSat) et P 4.2.4.8 Sat. inductance axe q (LqSat).</td></tr>
<tr><td>2</td><td>AMA activée réduite</td><td>Effectue une AMA réduite de la résistance du stator Rs. P 4.2.3.1 Résistance stator (Rs) dans le système uniquement. (Cette option ne concerne que les moteurs asynchrones.) Réaliser l’AMA sur moteur froid.</td></tr>
</table>
</div>

**REMARQUE**

Après l’exécution de l’AMA, le paramètre revient automatiquement à l’état _Inactif_ .

#### P 4.2.1.4 Longueur câble moteur

Saisir la longueur du câble du moteur en mètres.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>50</td><td><strong>Type de paramètre :</strong></td><td>Plage (0-100)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>142</td><td><strong>Unité :</strong></td><td>m</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint8</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

#### P 4.2.1.5 Longueur câble moteur (pieds)

Longueur du câble moteur.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>164</td><td><strong>Type de paramètre :</strong></td><td>Plage (0-328)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>143</td><td><strong>Unité :</strong></td><td>pi</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Dans certains produits, en fonction de la configuration CEM, ce paramètre peut ajuster automatiquement la fréquence de commutation autorisée afin d’obtenir des performances optimales du système de variateur.

### 7.5.2.2 Données de la plaque signalétique (indice de menu 4.2.2)

P4.2.2.1 Puissance nominale

Régler la puissance nominale du moteur en fonction des données de la plaque signalétique du moteur.

<span id="page-124"></span>

**REMARQUE**

|La modification de|ce paramètre affecte les réglages|des autres paramètres.||
|---|---|---|---|
|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (dépend de la taille)|
|**Numéro de**|120|**Unité :**|kW|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture/écriture|

#### P 4.2.2.2 Tension nominale

Définir la tension nominale du moteur en fonction de la plaque signalétique du moteur.

||**REMARQUE**||
|---|---|---|
|La modification de|ce paramètre affecte les réglages des autres paramètres.||
|**Valeur par défaut :**|Dépend de la taille<br>**Type de paramètre :**|Plage (50-1000)|
|**Numéro de**|122<br>**Unité :**|V|
|**paramètre :**|||
|**Type de données :**|uint16<br>**Type d’accès :**|Lecture/écriture|

#### P 4.2.2.3 Courant nominal

Saisir le courant nominal du moteur indiqué sur la plaque signalétique du moteur.

|||**REMARQUE**||
|---|---|---|---|
|La modification de|ce paramètre affecte les réglages des autres paramètres.|||
|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (0,01-1000,00)|
|**Numéro de**|124|**Unité :**|A|
|**paramètre :**||||
|**Type de données :**|uint32|**Type d’accès :**|Lecture/écriture|

#### P 4.2.2.4 Fréquence nominale

Sélectionner la valeur de fréquence du moteur indiquée dans les données de la plaque signalétique du moteur.

|||**REMARQUE**||
|---|---|---|---|
|La modification de|ce paramètre affecte les réglages des autres paramètres.|||
|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (dépend de la taille)|
|**Numéro de**|123|**Unité :**|Hz|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture/écriture|

#### P4.2.2.5 Vitesse nominale

Saisir la vitesse nominale du moteur en fonction des données de la plaque signalétique du moteur.

<span id="page-125"></span>

**REMARQUE**

La modification de ce paramètre affecte les réglages des autres paramètres.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (dépend de la taille)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>125</td><td><strong>Unité :</strong></td><td>tr/min</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### 7.5.2.3 Moteur à induction async. (indice de menu 4.2.3)

#### P 4.2.3.1 Résistance stator (Rs)

Définir la valeur de la résistance du stator. Saisir la valeur de la fiche technique du moteur ou effectuer une AMA sur un moteur froid.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (dépend de la taille)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>130</td><td><strong>Unité :</strong></td><td>Ω</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint32</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

#### P 4.2.3.2 Résistance rotor Rr

Régler la valeur de la résistance du rotor. Obtenir la valeur à l’aide de la fiche technique du moteur ou en réalisant une AMA sur moteur froid. Le réglage par défaut est calculé par le variateur à partir des données de la plaque signalétique du moteur.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (dépend de la taille)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>131</td><td><strong>Unité :</strong></td><td>Ω</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint32</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

#### P 4.2.3.4 Réactance de fuite du stator - Xls

Régler la valeur de réactance de fuite du stator. Saisir la valeur de la fiche technique du moteur ou effectuer une AMA sur un moteur froid. Le réglage par défaut est calculé par le variateur à partir des données de la plaque signalétique du moteur.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (dépend de la taille)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>133</td><td><strong>Unité :</strong></td><td>Ω</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint32</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

#### P 4.2.3.6 Réactance de magnétisation - Xm

Régler la valeur de la réactance principale. Saisir la valeur de la fiche technique du moteur ou effectuer une AMA sur un moteur froid. Le réglage par défaut est calculé par le variateur à partir des données de la plaque signalétique du moteur.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (dépend de la taille)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>135</td><td><strong>Unité :</strong></td><td>Ω</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint32</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

#### P 4.2.3.7 Couple nominal cont. moteur

<span id="page-126"></span>

Saisir la valeur selon les données de la plaque signalétique du moteur. Ce paramètre est disponible uniquement si le P 4.2.1.1 Type de moteur est réglé sur [1] PM, PM non saillant.

Remarque : La modification de ce paramètre affecte les réglages des autres paramètres.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (0,1-10000,0)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>126</td><td><strong>Unité :</strong></td><td>Nm</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint32</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### 7.5.2.4 Moteur à magnétisation permanente (indice de menu 4.2.4)

### P 4.2.4.1 FCEM à 1 000 tr/min

Régler la force contre-électromotrice nominale du moteur fonctionnant à 1 000 tr/min. La FCEM est la tension générée par un moteur PM lorsqu’aucun variateur de fréquence n’est connecté et que l’arbre est entraîné.

Généralement, la FCEM est spécifiée comme mesure entre deux phases pour la vitesse nominale du moteur ou pour 1 000 tr/min.

Si la valeur n’est pas disponible pour une vitesse de moteur de 1 000 tr/min, calculer la valeur correcte comme suit. Si la FCEM est p. ex. de 320 V à 1 800 tr/min, sa valeur à 1 000 tr/min peut être calculée : FCEM = (tension / tr/min) * 1 000 = (320/1 800) * 1 000 = 178.

Ce paramètre n’est actif que si le P 4.2.1.1 Construction moteur est réglé sur les options activant les moteurs à magnétisation permanente (PM).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (dépend de la taille)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>140</td><td><strong>Unité :</strong></td><td>V</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

**REMARQUE**

En cas d’utilisation des moteurs PM, il est recommandé d’utiliser des résistances de freinage.

### P 4.2.4.3 Inductance axe d Ld

Saisir la valeur d’inductance de l’axe d. Obtenir la valeur à l’aide de la fiche technique du moteur à magnétisation permanente ou réaliser une AMA sur moteur froid.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (dépend de la taille)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>137</td><td><strong>Unité :</strong></td><td>mH</td></tr>
<tr><td><strong>Type de données :</strong></td><td>int32</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 4.2.4.4 Inductance axe d LdSat

Ce paramètre correspond à la saturation de l’inductance de Ld. Idéalement, ce paramètre a la même valeur que P 4.2.2.3 Courant nominal. Toutefois, si le fournisseur du moteur fournit une courbe d’inductance, la valeur d’inductance à 100 % de P 4.2.2.3 Courant nominal doit être saisie ici.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (dépend de la taille)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>144</td><td><strong>Unité :</strong></td><td>mH</td></tr>
<tr><td><strong>Type de données :</strong></td><td>int32</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

<span id="page-127"></span>

### P 4.2.4.6 Point de courant Ld

Spécifier la courbe de saturation des valeurs d’inductance de l’axe d. La valeur d’inductance de l’axe d est proche linéairement de P 4.2.4.3 Inductance axe d Ld.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (dépend de la taille)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>148</td><td><strong>Unité :</strong></td><td>%</td></tr>
<tr><td><strong>Type de données :</strong></td><td>int16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 4.2.4.7 Inductance axe q Lq

Saisir la valeur d’inductance de l’axe q. Obtenir la valeur à l’aide de la fiche technique du moteur à magnétisation permanente ou réaliser une AMA sur moteur froid.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (dépend de la taille)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>138</td><td><strong>Unité :</strong></td><td>mH</td></tr>
<tr><td><strong>Type de données :</strong></td><td>int32</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 4.2.4.8 Inductance axe q LqSat

Ce paramètre correspond à la saturation de l’inductance de Lq. Idéalement, ce paramètre à la même valeur que P 4.2.4.7 Inductance axe q Lq. Lorsque le fournisseur du moteur fournit une courbe d’inductance, la valeur d’inductance à 100 % de P 4.2.2.3 Courant nominal doit être spécifiée.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (dépend de la taille)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>145</td><td><strong>Unité :</strong></td><td>mH</td></tr>
<tr><td><strong>Type de données :</strong></td><td>int32</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 4.2.4.10 Point de courant Lq

Spécifier la courbe de saturation des valeurs d’inductance de l’axe q. La valeur d’inductance de l’axe q Lq est proche linéairement de P

### 4.2.4.7 Inductance axe q Lq et P 4.2.4.8 Inductance axe q LqSat.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (dépend de la taille)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>149</td><td><strong>Unité :</strong></td><td>%</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

## 7.5.3 Contrôle moteur (indice de menu 4.4)

### 7.5.3.1 Réglages généraux (indice de menu 4.4.1)

### P 4.4.1.2 Magnétisation minimale AEO

Saisir la magnétisation minimale autorisée pour le mode d’optimisation automatique de l’énergie (AEO). Sélectionner une valeur faible pour réduire les pertes d’énergie dans le moteur, mais également la résistance aux changements soudains de charge.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>40</td><td><strong>Type de paramètre :</strong></td><td>Plage (10-100)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1441</td><td><strong>Unité :</strong></td><td>%</td></tr>
</table>
</div>

![](../_img/p0127-19.png){width=720px}

<span id="page-128"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Type de données :</strong></td><td>uint8</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 4.4.1.3 Caract. couple

Sélectionner la caractéristique de couple. Couple variable et Optim. AUTO énergie TC sont des opérations d’économie d’énergie.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 [Couple constant]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>103</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Couple constant</td><td>La sortie de l’arbre moteur fournit un couple constant grâce à la commande de vitesse variable.</td></tr>
<tr><td>1</td><td>Couple variable</td><td>La sortie de l’arbre moteur fournit un couple variable grâce à la commande de vitesse variable. Régler le niveau de couple variable au P 4.4.4.13 Niveau VT.</td></tr>
<tr><td>2</td><td>Optim. AUTO énergie TC</td><td>Optimise automatiquement la consommation d’énergie en minimisant la magnétisation et la fréquence grâce au P 4.4.1.2 Magnétisation AEO minimale.</td></tr>
</table>
</div>

### P 4.4.1.4 Sens horaire

Ce paramètre définit le terme de sens horaire correspondant à la flèche de direction du panneau de commande. Ce paramètre permet de changer facilement le sens de rotation de l’arbre sans permuter les fils du moteur.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 [Normal]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>106</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Normal</td><td>L’arbre moteur tourne dans le sens horaire lorsque le variateur de fréquence est raccordé au moteur comme suit : U⇒U ; V⇒V ; et W⇒W.</td></tr>
<tr><td>1</td><td>Inverse</td><td>L’arbre moteur tourne dans le sens antihoraire lorsque le variateur de fréquence est raccordé au moteur comme suit : U⇒U ; V⇒V ; et W⇒W.</td></tr>
</table>
</div>

### P 4.4.1.5 Largeur de bande de contrôle moteur

Sélectionner le type de largeur de bande de contrôle moteur.

**Valeur par défaut :** 1 [Moyen] **Type de paramètre :** Sélection

<span id="page-129"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Numéro de paramètre :</strong></td><td>108</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>haute</td><td>Pour réponse ultradynamique.</td></tr>
<tr><td>1</td><td>Moyenne</td><td>Optimisé pour un fonctionnement en état stable et régulier.</td></tr>
<tr><td>2</td><td>basse</td><td>Optimisé pour un fonctionnement en état stable et régulier avec la réponse dynamique la plus faible.</td></tr>
<tr><td>3</td><td>Adaptatif 1</td><td>Optimisé pour un fonctionnement en état stable et régulier, avec une atténuation active supplémentaire.</td></tr>
<tr><td>4</td><td>Adaptatif 2</td><td>Se concentre sur les moteurs PM à faible inductance. Cette option est une alternative à [3] Adaptatif 1.</td></tr>
</table>
</div>

### 7.5.3.2 Freinage CA (indice de menu 4.4.2)

### P 4.4.2.1 Activation du freinage CA

Sélectionner la méthode de dissipation d’énergie de freinage excédentaire.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 [Inactif]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>210</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th></tr>
<tr><td>0</td><td>Désactiver</td></tr>
<tr><td>1</td><td>Activer</td></tr>
</table>
</div>

### P 4.4.2.2 Courant max. frein CA

Saisir le courant maximal autorisé lors de l’utilisation d’un frein CA pour éviter une surchauffe des enroulements du moteur.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>100</td><td><strong>Type de paramètre :</strong></td><td>Plage (0-160)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>216</td><td><strong>Unité :</strong></td><td>%</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

**REMARQUE**

Ce paramètre n’est disponible que pour les moteurs à induction.

P 4.4.2.3 Contrôle tension frein CA Kp

<span id="page-130"></span>

Utiliser ce paramètre pour définir la capacité de puissance de freinage CA (définir la rampe de décélération lorsque l’inertie est constante). Si la tension du bus CC est inférieure à sa valeur d’avertissement, le couple générateur peut être ajusté à l’aide de ce paramètre. Plus le gain de freinage CA est élevé, plus la capacité de freinage est importante. S’il est égal à 1,0, il n’y aucune capacité de freinage CA.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1.4</td><td><strong>Type de paramètre :</strong></td><td>Plage (1,0-2,0)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>188</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

**REMARQUE**

Si le couple générateur est continu, il existe un risque plus important d’avoir un courant moteur élevé, ce qui conduit à un échauffement moteur. Utiliser P 4.4.2.2 Courant max. frein CA pour protéger le moteur contre la surchauffe.

### 7.5.3.3 Courbe U/f (indice de menu 4.4.3)

### P 4.4.3.1 Point de tension

Saisir la tension à chaque point de fréquence pour former manuellement une caractéristique U/f correspondant au moteur. Les points de fréquence sont définis au P 4.4.3.2 Point de fréquence.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (0-1000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>155</td><td><strong>Unité :</strong></td><td>V</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 4.4.3.2 Point de fréquence

Saisir les points de fréquence pour former manuellement une caractéristique U/f correspondant au moteur. La tension de chaque point est définie au P 4.4.3.1 Point de tension.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (dépend de la taille)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>156</td><td><strong>Unité :</strong></td><td>Hz</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Obtenir une caractéristique U/f à partir de six tensions et fréquences définissables. Voir <u>Illustration 72.</u>

<span id="page-131"></span>

![](../_img/p0131-01.png){width=682px}

**Illustration 72: Exemple de caractéristique U/f**

### 7.5.3.4 Réglage dépendant (indice de menu 4.4.4)

### P 4.4.4.1 Gain comp. gliss.

Saisir la valeur en % de la compensation du glissement pour corriger les tolérances inhérentes à la valeur nM,N. La compensation du glissement se calcule automatiquement d’après la vitesse nominale du moteur nM,N. Cette fonction n’est pas active lorsque P 5.4.2 Mode Config. est réglé sur [1] Boucle fermée vit., [2] Boucle fermée couple ou [4] Boucle ouverte couple, lorsque P 5.4.3 Principe Contrôle Moteur est réglé sur [0] U/f, ou lorsque P 4.2.1.1 Type de moteur est réglé sur [1] PM, SPM non saillant ou [3] PM, IPM saillant.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (dépend de la taille)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>162</td><td><strong>Unité :</strong></td><td>%</td></tr>
<tr><td><strong>Type de données :</strong></td><td>int16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 4.4.4.2 Cste tps comp.gliss.

Saisir le temps de réaction de la compensation du glissement. Une valeur élevée se traduit par une réaction lente, une valeur basse par une réaction rapide. Allonger ce temps si des résonances interviennent à basses fréquences.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0,10</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.05-5.00)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>163</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 4.4.4.3 Comp. charge vit. élevée

Saisir la valeur en % pour compenser la tension en fonction de la charge quand le moteur tourne à vitesse élevée et obtenir la caractéristique U/f optimale. La taille du moteur détermine la plage de fréquences à laquelle ce paramètre est actif.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>100</td><td><strong>Type de paramètre :</strong></td><td>Plage (0-300)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>161</td><td><strong>Unité :</strong></td><td>%</td></tr>
<tr><td><strong>Type de données :</strong></td><td>int16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 4.4.4.4 Comp. charge à vit. basse

<span id="page-132"></span>

Saisir la valeur en % pour compenser la tension en fonction de la charge quand le moteur tourne à vitesse élevée et obtenir la caractéristique U/f optimale. La taille du moteur détermine la plage de fréquences à laquelle ce paramètre est actif.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>100</td><td><strong>Type de paramètre :</strong></td><td>Plage (0-300)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>160</td><td><strong>Unité :</strong></td><td>%</td></tr>
<tr><td><strong>Type de données :</strong></td><td>int16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 4.4.4.5 Gain att. rés.

Saisir la valeur d’atténuation des résonances. Utiliser le paramètre et le P 4.4.4.6 Cste tps passe-haut att. rés. pour aider à éliminer les problèmes de résonance haute fréquence. Pour réduire l’oscillation des résonances, augmenter la valeur du P 4.4.4.5 Gain att. rés.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (0-500)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>164</td><td><strong>Unité :</strong></td><td>%</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 4.4.4.6 Cste tps passe-haut att. rés.

Régler le paramètre et le P 4.4.4.5 Gain att. rés. pour aider à éliminer les problèmes de résonance haute fréquence. Saisir la constante de temps permettant une atténuation maximale.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (dépend de la taille)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>165</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 4.4.4.7 Gain d’amortissement

Le gain d’amortissement stabilise le moteur PM afin qu’il fonctionne de manière plus souple et stable. La valeur du gain d’amortissement contrôle la performance dynamique du moteur PM. Un gain d’amortissement élevé se traduit par une performance dynamique faible et un gain bas par une performance dynamique élevée. La performance dynamique est liée aux données de la machine et au type de la charge. Lorsque le gain d’amortissement est trop élevé ou trop faible, la commande devient instable.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>120</td><td><strong>Type de paramètre :</strong></td><td>Plage (dépend de la taille)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>114</td><td><strong>Unité :</strong></td><td>%</td></tr>
<tr><td><strong>Type de données :</strong></td><td>int16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 4.4.4.8 Const. temps de filtre vitesse élevée

Cette constante de temps est utilisée au-dessus de 10 % de la vitesse nominale. Une constante de temps d’amortissement de courte durée se traduit par une régulation rapide. Cependant, si cette valeur est trop courte, la régulation devient instable.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (dépend de la taille)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>116</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 4.4.4.9 Const. temps de filtre faible vitesse

<span id="page-133"></span>

Cette constante de temps est utilisée au-dessus de 10 % de la vitesse nominale. Une constante de temps d’amortissement de courte durée se traduit par une régulation rapide. Cependant, si cette valeur est trop courte, la régulation devient instable.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (dépend de la taille)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>115</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 4.4.4.10 Const. temps de filtre tension

Utiliser ce paramètre pour réduire l’influence de l’ondulation haute fréquence et de la résonance du système dans le calcul de la tension d’alimentation. Sans ce filtre, les ondulations présentes dans les courants peuvent déformer la tension calculée et nuire à la stabilité du système.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (dépend de la taille)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>117</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 4.4.4.11 Magnétisation à vitesse nulle à couple variable

Utiliser ce paramètre avec le P 4.4.4.12 Magnétis. normale vitesse min [Hz] pour obtenir un courant de magnétisation différent sur le moteur lorsque celui-ci tourne à faible vitesse. Saisir une valeur en % du courant nominal de magnétisation. Si le réglage est trop bas, le couple sur l’arbre moteur peut être réduit.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>100</td><td><strong>Type de paramètre :</strong></td><td>Plage (0-300)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>150</td><td><strong>Unité :</strong></td><td>%</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

![](../_img/p0133-09.png){width=682px}

**Illustration 73: Magnétisation du moteur**

### P 4.4.4.12 Magnétis. normale vitesse min [Hz]

Définir la fréquence requise pour un courant de magnétisation normal. Utiliser ce paramètre avec le P 4.4.4.11 Magnétisation à vitesse nulle à couple variable.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1,0</td><td><strong>Type de paramètre :</strong></td><td>Plage (dépend de la taille)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>152</td><td><strong>Unité :</strong></td><td>Hz</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 4.4.4.13 Niveau VT

Saisir le niveau de magnétisation du moteur à faible vitesse. La sélection d’une valeur faible réduit les pertes d’énergie dans le moteur, mais également la capacité de charge.

<span id="page-134"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>66</td><td><strong>Type de paramètre :</strong></td><td>Plage (40-90)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1440</td><td><strong>Unité :</strong></td><td>%</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint8</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

**REMARQUE**

Ce paramètre n’est pas actif lorsque P 4.2.1.1 Type de moteur est réglé sur les options activant le mode de moteur PM.

### P 4.4.4.14 Courant min. à faible vitesse

Saisir le courant moteur min. à faible vitesse. L’augmentation de ce courant améliore le couple du moteur à basse vitesse. Le paramètre n’est activé que pour les moteurs PM.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (dépend de la taille)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>166</td><td><strong>Unité :</strong></td><td>%</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint32</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### 7.5.3.5 Compensation temps mort (indice de menu 4.4.4.5)

### P 4.4.5.1 Niveau de compensation temps mort

Niveau de compensation des temps morts appliqué (%). Un niveau élevé (>90 %) optimise la réponse dynamique du moteur, un niveau compris entre 50 et 90 % convient pour minimiser l’ondulation du couple moteur et à la dynamique du moteur, un niveau zéro désactive la compensation.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (0-100)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1407</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint8</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 4.4.5.2 Niveau de courant polar. temps mort

Définir un signal de polarité (en %) à ajouter au signal du sens du courant pour la compensation du temps mort.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (0-100)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1409</td><td><strong>Unité :</strong></td><td>%</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint8</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 4.4.5.3 Comp. temps mort Niveau de courant 0

Régler ce paramètre sur [1] Activé avec un câble moteur long afin de minimiser l’ondulation du couple moteur.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[0] Désactivé</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1464</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

<span id="page-135"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Désactivé</td><td>La fonction n’est pas active.</td></tr>
<tr><td>1</td><td>Activée</td><td>Lorsqu’un câble moteur long est utilisé, choisir cette option afin de minimiser l’ondulation du couple moteur.</td></tr>
</table>
</div>

### P 4.4.5.4 Compensation temps mort Déclass. vitesse

Le niveau de compensation du temps mort est réduit linéairement en fonction de la fréquence de sortie du niveau maximal défini au P 4.4.5.1 Niveau de compensation temps mort au niveau minimal défini dans ce paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (dépend de la taille)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1465</td><td><strong>Unité :</strong></td><td>Hz</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

## 7.5.4 Protection (indice de menu 4.6)

### P 4.6.1 Avertissement fréq. haute

Utiliser ce paramètre pour définir une limite haute pour la plage de fréquences. Lorsque la vitesse du moteur est supérieure à cette limite, le bit d’avertissement 9 est réglé au P 5.1.9 Mot état élargi. Le relais de sortie ou la sortie digitale peuvent être configurés pour indiquer cet avertissement. Le voyant d’avertissement du panneau de commande ne s’allume pas lorsque la limite définie à ce paramètre est atteinte.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (dépend de la taille)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>441</td><td><strong>Unité :</strong></td><td>Hz</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 4.6.2 Avertissement fréq. basse

Lorsque la vitesse du moteur chute en dessous de cette limite, le bit d’avertissement 10 est défini dans P 5.1.9 Mot état élargi. Le relais de sortie ou la sortie digitale peuvent être configurés pour indiquer cet avertissement. Le voyant d’avertissement du panneau de commande ne s’allume pas lorsque la limite définie à ce paramètre est atteinte.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (dépend de la taille)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>440</td><td><strong>Unité :</strong></td><td>Hz</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 4.6.3 Avertis. courant haut

Saisir la valeur de courant haut. Lorsque le courant du moteur dépasse cette limite, un bit du mot d’état du variateur est défini. Cette valeur peut également être programmée pour générer un signal sur la sortie digitale ou sur la sortie relais.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (dépend de la taille)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>451</td><td><strong>Unité :</strong></td><td>A</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint32</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

<span id="page-136"></span>

### P 4.6.4 Avertis. courant bas

Saisir la valeur de courant bas. Lorsque le courant du moteur tombe sous cette limite, un bit du mot d’état du variateur est défini. Cette valeur peut également être programmée pour générer un signal sur la sortie digitale ou sur la sortie relais.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0,00</td><td><strong>Type de paramètre :</strong></td><td>Plage (dépend de la taille)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>450</td><td><strong>Unité :</strong></td><td>A</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint32</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 4.6.7 Protect. thermique mot.

La protection thermique du moteur peut être mise en œuvre via un capteur PTC dans les enroulements du moteur reliés à l’une des entrées analogiques ou digitales (P 4.6.8 Source thermistance), ou via un calcul (ETR = relais thermique électronique) de la charge thermique, en fonction de la charge réelle et du temps. La charge thermique calculée est comparée au courant nominal du moteur IM,N et à la fréquence nominale du moteur fM,N. Il est possible d’activer un avertissement ou un défaut de surchauffe.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 [Absence protection]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>190</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Absence protection</td><td>Surcharge continue du moteur, si aucun avertissement ou déclenchement du variateur de fréquence n’est nécessaire.</td></tr>
<tr><td>1</td><td>Avertis. Thermist.</td><td>Active un avertissement lorsque la thermistance raccordée au moteur réagit à une surtempérature du moteur.</td></tr>
<tr><td>2</td><td>Arrêt thermistance</td><td>Arrête (déclenche) le variateur de fréquence lorsque la thermistance raccordée au moteur réagit à une surtempérature du moteur. La valeur de déclenchement de la thermistance doit être supérieure à 3 kΩ. Intégrer une thermistance (capteur PTC) dans le moteur pour une protection des enroulements.</td></tr>
<tr><td>3</td><td>ETR Avertis. 1</td><td>Calcule la charge et active un avertissement sur l’affichage quand le moteur est en surcharge. Programmer un signal d’avertissement via l’une des sorties digitales.</td></tr>
<tr><td>4</td><td>ETR arrêt 1</td><td>Calcule la charge et arrête le variateur de fréquence (déclenchement) quand le moteur est en surcharge. Programmer un signal d’avertissement via l’une des sorties digitales. Le signal apparaît en cas d’avertissement et si le variateur de fréquence se déclenche (avertissement thermique).</td></tr>
<tr><td>22</td><td>Alarme ETR – Détection avancée</td><td></td></tr>
</table>
</div>

<span id="page-137"></span>

![](../_img/p0137-01.png){width=682px}

**Illustration 74: Profil PTC**

Utilisation d’une entrée digitale et du 10 V comme alimentation ; exemple : Le variateur de fréquence se déclenche lorsque la température du moteur est trop élevée. Configuration des paramètres :

- Régler P 4.6.7 Protection thermique du moteur sur [2] Arrêt thermistance.

- Régler P 4.6.8 Source thermistance sur [6] Entrée DIG 18.

![](../_img/p0137-06.png){width=682px}

**Illustration 75: Connexion de la thermistance PTC - entrée digitale**

Utilisation d’une entrée analogique et du 10 V comme alimentation ; exemple : Le variateur de fréquence se déclenche lorsque la température du moteur est trop élevée. Configuration des paramètres :

- Régler P 4.6.7 Protection thermique du moteur sur [2] Arrêt thermistance.

- Régler P 4.6.8 Source thermistance sur [2] Entrée ANA 34.

![](../_img/p0137-11.png){width=682px}

**Illustration 76: Connexion de la thermistance PTC - entrée analogique**

<span id="page-138"></span>

**Tableau 62: Valeurs seuil de déclenchement**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Entrée digitale/analogique</strong></th><th><strong>Tension d’alimentation</strong></th><th><strong>Valeurs seuil de déclenchement</strong></th></tr>
<tr><td>Digitale</td><td>10 V</td><td>&lt; 800 Ω-2,9 kΩ</td></tr>
<tr><td>Analogique</td><td>10 V</td><td>&lt; 800 Ω-2,9 kΩ</td></tr>
</table>
</div>

**REMARQUE**

Vérifier que la tension d’alimentation choisie respecte la spécification de l’élément de thermistance utilisé.

### P 4.6.8 Source Thermistance

Choisir l’entrée de raccordement à la thermistance (capteur PTC). En cas d’utilisation d’une entrée analogique, la même entrée analogique ne peut pas être utilisée à d’autres fins telles que la référence ou la source du retour.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 [Aucun]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>193</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th></tr>
<tr><td>0</td><td>Aucun</td></tr>
<tr><td>1</td><td>Entrée ANA 33</td></tr>
<tr><td>2</td><td>Entrée ANA 34</td></tr>
<tr><td>3</td><td>Entrée DIG 13</td></tr>
<tr><td>4</td><td>Entrée DIG 14</td></tr>
<tr><td>6</td><td>Entrée DIG 18</td></tr>
</table>
</div>

**REMARQUE**

Régler l’entrée digitale sur [0] PNP - Actif à 24 V au mode entrée digitale.

### P 4.6.9 Ventil. ext. mot.

Sélectionner si une ventilation externe est nécessaire sur le moteur.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 [Non]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>191</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Non</td><td>Une ventilation externe est requise, c’est-à-dire que le moteur est déclassé à faible vitesse.</td></tr>
<tr><td>1</td><td>Oui</td><td>Appliquer une ventilation de moteur externe, de telle sorte que le déclassement du moteur à faible vitesse est inutile.</td></tr>
</table>
</div>

<span id="page-139"></span>

### P 4.6.12 Fonc. abs. phase moteur

Sélectionner [1] Arrêt 10 s pour afficher un défaut en cas d’absence de phase moteur. Sélectionner [0] Inactif pour aucun défaut d’absence de phase moteur. Le réglage [1] Arrêt 10 s est recommandé pour éviter d’endommager le moteur.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1 [Oui]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>458</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Off</td><td>Aucun défaut ne s’affiche en cas d’absence de phase moteur.</td></tr>
<tr><td>1</td><td>Arrêt 10 s</td><td>Un défaut s’affiche en cas d’absence de phase moteur.</td></tr>
</table>
</div>

### P 4.6.13 Niveau défaut

Utiliser ce paramètre pour personnaliser les niveaux de panne.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>3 [Alarme verrouillée]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1490</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>3</td><td>Trip Lock</td><td>Le défaut est réglé sur l’alarme verrouillée.</td></tr>
<tr><td>4</td><td>Arrêt &amp; reset retardé</td><td>Le défaut est configuré en défaut d’arrêt, pouvant être réinitialisé après une temporisation. Par exemple, si le défaut 13, Surcourant est défini sur cette option, il peut être réinitialisé 3 minutes après le défaut. Cette option utilise le 8e élément pour contrôler le niveau du défaut 13, Surcourant.</td></tr>
<tr><td>5</td><td>Démarrage à la volée</td><td>Le variateur de fréquence essaie de rattraper un moteur en rotation lors du démarrage. Si cette option est sélectionnée, le P 5.6.3 Activer démarrage à la volée est forcé sur [1] Activé. Cette option utilise le 8e élément pour contrôler le niveau du défaut 13, Surcourant.</td></tr>
</table>
</div>

**Tableau 63: Sélection d’une action lorsque le défaut sélectionné apparaît**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Indice</strong></th><th><strong>Défaut</strong></th><th><strong>Alarme verr.</strong></th><th><strong>Arrêt &amp; reset retardé</strong></th><th><strong>Démarrage à la volée</strong></th></tr>
<tr><td>0</td><td>Réservé</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>1</td><td>Réservé</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>2</td><td>Réservé</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>3</td><td>Réservé</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>4</td><td>Réservé</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>5</td><td>Réservé</td><td>–</td><td>–</td><td>–</td></tr>
</table>
</div>

<span id="page-140"></span>

**Tableau 63: Sélection d’une action lorsque le défaut sélectionné apparaît -** (suite)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Indice</strong></th><th><strong>Défaut</strong></th><th><strong>Alarme verr.</strong></th><th><strong>Arrêt &amp; reset retardé</strong></th><th><strong>Démarrage à la volée</strong></th></tr>
<tr><td>6</td><td>Réservé</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>7</td><td>Surcourant</td><td>Pr</td><td>X</td><td>X</td></tr>
</table>
</div>

D indique le réglage par défaut et X indique la sélection possible.

### P 4.6.14 Sync. protec. rotor bloq.

Détection de rotor bloqué pour le moteur PM.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 [Inactif]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>3022</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Inactif</td><td>La fonction n’est pas active.</td></tr>
<tr><td>1</td><td>Actif</td><td>Protection de rotor bloqué pour les moteurs PM.</td></tr>
</table>
</div>

### P 4.6.15 Sync. tps détect° rotor bloqué [s]

Temps de détection de rotor bloqué pour le moteur PM.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0,10</td><td><strong>Type de paramètre :</strong></td><td>Plage (0,05-1,0)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>3023</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint8</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>
