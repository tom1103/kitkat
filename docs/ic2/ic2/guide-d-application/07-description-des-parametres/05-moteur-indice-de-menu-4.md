# 7.5 Moteur (indice de menu 4)

## 7.5.1 État (indice de menu 4.1)

#### P 4.1.1 Courant moteur

Afficher le courant moteur mesuré comme valeur moyenne, Irms.

|**Valeur par défaut :**|0,00|**Type de paramètre :**|Plage (0,00-655,35)|
|---|---|---|---|
|**Numéro de**|1614|**Unité :**|A|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture|

#### P 4.1.2 Tension moteur

Indiquer la tension du moteur, une valeur calculée utilisée pour contrôler le moteur.

|**Valeur par défaut :**<br>0|**Type de paramètre :**<br>Plage (0-65535)|
|---|---|

<span id="page-120"></span>

|**Numéro de**|1612|**Unité :**|V|
|---|---|---|---|
|**paramètre :**||||
|**Type de données :**|uint32|**Type d’accès :**|Lecture|

#### P 4.1.3 Puissance électrique du moteur

Consommation de puissance du moteur en kW. La valeur affichée est calculée d’après la tension et le courant réels du bus CC.

|**Valeur par défaut :**|0.000|**Type de paramètre :**|Plage (0,000-1000,000)|
|---|---|---|---|
|**Numéro de**|1610|**Unité :**|kW|
|**paramètre :**||||
|**Type de données :**|uint32|**Type d’accès :**|Lecture|

#### P 4.1.4 Puissance moteur ch

Consommation de puissance du moteur en ch. La valeur affichée est calculée d’après la tension et le courant réels du bus CC.

|**Valeur par défaut :**|0.000|**Type de paramètre :**|Plage (0,000-1000,000)|
|---|---|---|---|
|**Numéro de**|1611|**Unité :**|ch|
|**paramètre :**||||
|**Type de données :**|uint32|**Type d’accès :**|Lecture|

#### P 4.1.5 Charge thermique moteur

Afficher la température du moteur calculée sous forme de pourcentage de la valeur maximale autorisée. À 100 %, un déclenchement se produit, si la fonction ETR a été sélectionnée au P 4.6.7 Protect. thermique mot.

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0-100)|
|---|---|---|---|
|**Numéro de**|1618|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|uint8|**Type d’accès :**|Lecture|

#### P 4.1.6 Fréquence

Indiquer val. de fréq. réelle du moteur.

|**Valeur par défaut :**|0,0|**Type de paramètre :**|Plage (0,0-6553,5)|
|---|---|---|---|
|**Numéro de**|1613|**Unité :**|Hz|
|**paramètre :**||||
|**Type de données :**|uint32|**Type d’accès :**|Lecture|

#### P 4.1.7 Fréquence %

Afficher la fréquence réelle du moteur en % du P 5.8.2 Vitesse moteur limite haute.

|**Valeur par défaut :**|0,0|**Type de paramètre :**|Plage (0-6553.5)|
|---|---|---|---|
|**Numéro de**|1615|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture|

<span id="page-121"></span>

#### P 4.1.8 Vitesse de l’arbre moteur

Afficher la vitesse réelle du moteur en tr/min. En contrôle de process en boucle fermée ou ouverte, le régime du moteur est estimé. Il est mesuré dans les modes vitesse en boucle fermée.

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (-30000.0-30000.0)|
|---|---|---|---|
|**Numéro de**|1617|**Unité :**|tr/min|
|**paramètre :**||||
|**Type de données :**|int32|**Type d’accès :**|Lecture|

#### P 4.1.10 Couple moteur

Indiquer la valeur du couple appliqué à l’arbre moteur. Certains moteurs fournissent un couple supérieur à 160 %. Par conséquent, les valeurs min. et max. dépendent du courant maximal du moteur ainsi que du moteur utilisé.

|**Valeur par défaut :**|0,0|**Type de paramètre :**|Plage (-30000.0-30000.0)|
|---|---|---|---|
|**Numéro de**|1616|**Unité :**|Nm|
|**paramètre :**||||
|**Type de données :**|int32|**Type d’accès :**|Lecture|

#### P 4.1.11 Couple moteur %

Affiche le couple en % du couple nominal, avec signe, appliqué à l’arbre moteur.

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (-200-200)|
|---|---|---|---|
|**Numéro de**|1622|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|int16|**Type d’accès :**|Lecture|

## 7.5.2 Données moteur (indice de menu 4.2)

### 7.5.2.1 Réglages généraux (indice de menu 4.2.1)

#### P 4.2.1.1 Type de moteur

Sélectionner le type de moteur. Sélectionner [0] Moteur à induction asynchrone, IM pour les moteurs asynchrones. Sélectionner [1] PM, SPM non saillant ou [3] PM, IPM saillant pour les moteurs PM saillants ou non saillants. Les moteurs PM sont divisés en deux groupes : avec aimants de surface (non saillants) ou internes (saillants).

|**Valeur par défaut :**|0 [Moteur à induction asynchrone, IM]|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|110|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

<span id="page-122"></span>

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Moteur à induction asynchrone, IM|Pour moteur à induction asynchrone, IM.|
|1|PM, SPM non saillant|Pour les moteurs à magnétisation permanente (PM) avec<br>aimants montés en surface (non saillants). VoirP 4.4.4.7 Gain<br>d’amortissementàP 4.4.4.10 Const. temps de filtre tensionpour<br>plus de détails sur l’optimisation du fonctionnement du moteur.|
|3|PM, IPM saillant|Pour les moteurs à magnétisation permanente (PM) avec aimants<br>internes (saillants).|

#### P4.2.1.2 Nombre de pôles

Saisir le nombre de pôles du moteur.

|**Valeur par défaut :**|4|**Type de paramètre :**|Plage (2-100)|
|---|---|---|---|
|**Numéro de**|139|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|uint8|**Type d’accès :**|Lecture/écriture|

La relation entre la vitesse synchrone du moteur ns en tr/min de la fréquence f de l’alimentation en Hz (P 1.1.1 Fréquence du réseau) et le nombre de paires de pôles p du P 4.2.1.2 Données de la plaque signalétique est donnée par la formule suivante :

##### P 4.2.2.4 Fréquence nominale *120/P 4.2.2.5 Vitesse nominale

Par ex. pour un moteur à 2 paires de pôles (4 pôles) et une fréquence d’alimentation de 50 Hz, la vitesse synchrone du moteur est de 1 500 tr/min. Le tableau suivant présente le nombre de paires de pôles pour les plages de vitesses normales de différents types de moteurs.

|**Paires de pôles**|**~nn à 50 Hz**|**~nn à 60 Hz**|
|---|---|---|
|1|2700-2880|3250-3460|
|2|1350-1450|1625-1730|
|3|700-960|840-1153|

#### P 4.2.1.3 Mode AMA

Sélectionner type AMA. La fonction AMA optimise la performance dynamique du moteur en optimisant automatiquement les paramètres avancés du moteur. Sélectionner [0] Pas de fonction, [1] Activer AMA complète, [2] Activer AMA réduite.

|**Valeur par défaut :**|0 [Inactif]|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|129|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

<span id="page-123"></span>

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Inactif|Pas de fonction.|
|1|AMA activée compl.|En fonction de l’option sélectionnée auP 4.2.1.1 Type de moteur,<br>l’AMA est réalisée sur différents paramètres.|
|||l<br>Si[0] Moteur à induction asynchrone, IMest sélectionné, l’AMA<br>est exécutée sur :P 4.2.3.1 Résistance stator (Rs),P 4.2.3.2|
|||Résistance rotor (Rr),P 4.2.3.4 Réactance de fuite du stator - Xls<br>etP 4.2.3.6 Réactance de magnétisation - Xm.|
|||l<br>Si[1] PM, SPM non saillantest sélectionné, l’AMA est effectuée<br>sur :P 4.2.3.1 Résistance stator (Rs)etP 4.2.4.3 Inductance axe<br>d (Ld).|
|||l<br>Si[3] PM, IPM saillantest sélectionné, l’AMA est exécutée sur :<br>P 4.2.3.1 Résistance stator (Rs),P 4.2.4.3 Inductance axe d (Ld),|
|||P 4.2.4.7 Inductance axe q (Lq),P 4.2.4.4 Sat. inductance axe d<br>(LdSat)etP 4.2.4.8 Sat. inductance axe q (LqSat).|
|2|AMA activée réduite|Effectue une AMA réduite de la résistance du stator Rs.P 4.2.3.1<br>Résistance stator (Rs)dans le système uniquement. (Cette option<br>ne concerne que les moteurs asynchrones.) Réaliser l’AMA sur<br>moteur froid.|

**REMARQUE**

Après l’exécution de l’AMA, le paramètre revient automatiquement à l’état _Inactif_ .

#### P 4.2.1.4 Longueur câble moteur

Saisir la longueur du câble du moteur en mètres.

|**Valeur par défaut :**|50|**Type de paramètre :**|Plage (0-100)|
|---|---|---|---|
|**Numéro de**|142|**Unité :**|m|
|**paramètre :**||||
|**Type de données :**|uint8|**Type d’accès :**|Lecture/écriture|

#### P 4.2.1.5 Longueur câble moteur (pieds)

Longueur du câble moteur.

|**Valeur par défaut :**|164|**Type de paramètre :**|Plage (0-328)|
|---|---|---|---|
|**Numéro de**|143|**Unité :**|pi|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture/écriture|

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
|La modification de|ce paramètre affecte les réglag|es des autres paramètres.||
|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (0,01-1000,00)|
|**Numéro de**|124|**Unité :**|A|
|**paramètre :**||||
|**Type de données :**|uint32|**Type d’accès :**|Lecture/écriture|

#### P 4.2.2.4 Fréquence nominale

Sélectionner la valeur de fréquence du moteur indiquée dans les données de la plaque signalétique du moteur.

|||**REMARQUE**||
|---|---|---|---|
|La modification de|ce paramètre affecte les réglag|es des autres paramètres.||
|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (dépend de la taille)|
|**Numéro de**|123|**Unité :**|Hz|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture/écriture|

#### P4.2.2.5 Vitesse nominale

Saisir la vitesse nominale du moteur en fonction des données de la plaque signalétique du moteur.

<span id="page-125"></span>

**REMARQUE**

La modification de ce paramètre affecte les réglages des autres paramètres.

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (dépend de la taille)|
|---|---|---|---|
|**Numéro de**|125|**Unité :**|tr/min|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture/écriture|

### 7.5.2.3 Moteur à induction async. (indice de menu 4.2.3)

#### P 4.2.3.1 Résistance stator (Rs)

Définir la valeur de la résistance du stator. Saisir la valeur de la fiche technique du moteur ou effectuer une AMA sur un moteur froid.

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (dépend de la taille)|
|---|---|---|---|
|**Numéro de**|130|**Unité :**|Ω|
|**paramètre :**||||
|**Type de données :**|uint32|**Type d’accès :**|Lecture/écriture|

#### P 4.2.3.2 Résistance rotor Rr

Régler la valeur de la résistance du rotor. Obtenir la valeur à l’aide de la fiche technique du moteur ou en réalisant une AMA sur moteur froid. Le réglage par défaut est calculé par le variateur à partir des données de la plaque signalétique du moteur.

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (dépend de la taille)|
|---|---|---|---|
|**Numéro de**|131|**Unité :**|Ω|
|**paramètre :**||||
|**Type de données :**|uint32|**Type d’accès :**|Lecture/écriture|

#### P 4.2.3.4 Réactance de fuite du stator - Xls

Régler la valeur de réactance de fuite du stator. Saisir la valeur de la fiche technique du moteur ou effectuer une AMA sur un moteur froid. Le réglage par défaut est calculé par le variateur à partir des données de la plaque signalétique du moteur.

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (dépend de la taille)|
|---|---|---|---|
|**Numéro de**|133|**Unité :**|Ω|
|**paramètre :**||||
|**Type de données :**|uint32|**Type d’accès :**|Lecture/écriture|

#### P 4.2.3.6 Réactance de magnétisation - Xm

Régler la valeur de la réactance principale. Saisir la valeur de la fiche technique du moteur ou effectuer une AMA sur un moteur froid. Le réglage par défaut est calculé par le variateur à partir des données de la plaque signalétique du moteur.

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (dépend de la taille)|
|---|---|---|---|
|**Numéro de**|135|**Unité :**|Ω|
|**paramètre :**||||
|**Type de données :**|uint32|**Type d’accès :**|Lecture/écriture|

#### P 4.2.3.7 Couple nominal cont. moteur

<span id="page-126"></span>

Saisir la valeur selon les données de la plaque signalétique du moteur. Ce paramètre est disponible uniquement si le P 4.2.1.1 Type de moteur est réglé sur [1] PM, PM non saillant.

Remarque : La modification de ce paramètre affecte les réglages des autres paramètres.

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (0,1-10000,0)|
|---|---|---|---|
|**Numéro de**|126|**Unité :**|Nm|
|**paramètre :**||||
|**Type de données :**|uint32|**Type d’accès :**|Lecture/écriture|

### 7.5.2.4 Moteur à magnétisation permanente (indice de menu 4.2.4)

### P 4.2.4.1 FCEM à 1 000 tr/min

Régler la force contre-électromotrice nominale du moteur fonctionnant à 1 000 tr/min. La FCEM est la tension générée par un moteur PM lorsqu’aucun variateur de fréquence n’est connecté et que l’arbre est entraîné.

Généralement, la FCEM est spécifiée comme mesure entre deux phases pour la vitesse nominale du moteur ou pour 1 000 tr/min.

Si la valeur n’est pas disponible pour une vitesse de moteur de 1 000 tr/min, calculer la valeur correcte comme suit. Si la FCEM est p. ex. de 320 V à 1 800 tr/min, sa valeur à 1 000 tr/min peut être calculée : FCEM = (tension / tr/min) * 1 000 = (320/1 800) * 1 000 = 178.

Ce paramètre n’est actif que si le P 4.2.1.1 Construction moteur est réglé sur les options activant les moteurs à magnétisation permanente (PM).

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (dépend de la taille)|
|---|---|---|---|
|**Numéro de**|140|**Unité :**|V|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture/écriture|

**REMARQUE**

En cas d’utilisation des moteurs PM, il est recommandé d’utiliser des résistances de freinage.

### P 4.2.4.3 Inductance axe d Ld

Saisir la valeur d’inductance de l’axe d. Obtenir la valeur à l’aide de la fiche technique du moteur à magnétisation permanente ou réaliser une AMA sur moteur froid.

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (dépend de la taille)|
|---|---|---|---|
|**Numéro de**|137|**Unité :**|mH|
|**paramètre :**||||
|**Type de données :**|int32|**Type d’accès :**|Lecture/écriture|

### P 4.2.4.4 Inductance axe d LdSat

Ce paramètre correspond à la saturation de l’inductance de Ld. Idéalement, ce paramètre a la même valeur que P 4.2.2.3 Courant nominal. Toutefois, si le fournisseur du moteur fournit une courbe d’inductance, la valeur d’inductance à 100 % de P 4.2.2.3 Courant nominal doit être saisie ici.

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (dépend de la taille)|
|---|---|---|---|
|**Numéro de**|144|**Unité :**|mH|
|**paramètre :**||||
|**Type de données :**|int32|**Type d’accès :**|Lecture/écriture|

<span id="page-127"></span>

### P 4.2.4.6 Point de courant Ld

Spécifier la courbe de saturation des valeurs d’inductance de l’axe d. La valeur d’inductance de l’axe d est proche linéairement de P 4.2.4.3 Inductance axe d Ld.

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (dépend de la taille)|
|---|---|---|---|
|**Numéro de**|148|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|int16|**Type d’accès :**|Lecture/écriture|

### P 4.2.4.7 Inductance axe q Lq

Saisir la valeur d’inductance de l’axe q. Obtenir la valeur à l’aide de la fiche technique du moteur à magnétisation permanente ou réaliser une AMA sur moteur froid.

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (dépend de la taille)|
|---|---|---|---|
|**Numéro de**|138|**Unité :**|mH|
|**paramètre :**||||
|**Type de données :**|int32|**Type d’accès :**|Lecture/écriture|

### P 4.2.4.8 Inductance axe q LqSat

Ce paramètre correspond à la saturation de l’inductance de Lq. Idéalement, ce paramètre à la même valeur que P 4.2.4.7 Inductance axe q Lq. Lorsque le fournisseur du moteur fournit une courbe d’inductance, la valeur d’inductance à 100 % de P 4.2.2.3 Courant nominal doit être spécifiée.

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (dépend de la taille)|
|---|---|---|---|
|**Numéro de**|145|**Unité :**|mH|
|**paramètre :**||||
|**Type de données :**|int32|**Type d’accès :**|Lecture/écriture|

### P 4.2.4.10 Point de courant Lq

Spécifier la courbe de saturation des valeurs d’inductance de l’axe q. La valeur d’inductance de l’axe q Lq est proche linéairement de P

### 4.2.4.7 Inductance axe q Lq et P 4.2.4.8 Inductance axe q LqSat.

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (dépend de la taille)|
|---|---|---|---|
|**Numéro de**|149|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture/écriture|

## 7.5.3 Contrôle moteur (indice de menu 4.4)

### 7.5.3.1 Réglages généraux (indice de menu 4.4.1)

### P 4.4.1.2 Magnétisation minimale AEO

Saisir la magnétisation minimale autorisée pour le mode d’optimisation automatique de l’énergie (AEO). Sélectionner une valeur faible pour réduire les pertes d’énergie dans le moteur, mais également la résistance aux changements soudains de charge.

|**Valeur par défaut :**<br>40|**Type de paramètre :**|Plage (10-100)|
|---|---|---|
|**Numéro de**<br>1441|**Unité :**|%|
|**paramètre :**|||

![](../_img/p0127-19.png){width=720px}

<span id="page-128"></span>

|**Type de données :**<br>uint8|**Type d’accès :**<br>Lecture/écriture|
|---|---|

### P 4.4.1.3 Caract. couple

Sélectionner la caractéristique de couple. Couple variable et Optim. AUTO énergie TC sont des opérations d’économie d’énergie.

|**Valeur par défaut :**|0 [Couple constant]|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|103|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Couple constant|La sortie de l’arbre moteur fournit un couple constant grâce à la<br>commande de vitesse variable.|
|1|Couple variable|La sortie de l’arbre moteur fournit un couple variable grâce à la<br>commande de vitesse variable. Régler le niveau de couple variable<br>auP 4.4.4.13 Niveau VT.|
|2|Optim. AUTO énergie TC|Optimise automatiquement la consommation d’énergie en<br>minimisant la magnétisation et la fréquence grâce auP 4.4.1.2<br>Magnétisation AEO minimale.|

### P 4.4.1.4 Sens horaire

Ce paramètre définit le terme de sens horaire correspondant à la flèche de direction du panneau de commande. Ce paramètre permet de changer facilement le sens de rotation de l’arbre sans permuter les fils du moteur.

|**Valeur par défaut :**|0 [Normal]|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|106|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Normal|L’arbre moteur tourne dans le sens horaire lorsque le variateur de<br>fréquence est raccordé au moteur comme suit : U⇒U ; V⇒V ; et<br>W⇒W.|
|1|Inverse|L’arbre moteur tourne dans le sens antihoraire lorsque le variateur|
|||de fréquence est raccordé au moteur comme suit : U⇒U ; V⇒V ; et|
|||W⇒W.|

### P 4.4.1.5 Largeur de bande de contrôle moteur

Sélectionner le type de largeur de bande de contrôle moteur.

**Valeur par défaut :** 1 [Moyen] **Type de paramètre :** Sélection

<span id="page-129"></span>

|**Numéro de**<br>**paramètre :**|108|**Unité :**<br>–|
|---|---|---|
|**Type de données :**|enum|**Type d’accès :**<br>Lecture/écriture|
|oici les sélections po<br>**Numéro de**<br>**sélection**|ur le paramètre.<br>**Nom de la sélection**|**Description de la sélection**|
|0|haute|Pour réponse ultradynamique.|
|1|Moyenne|Optimisé pour un fonctionnement en état stable et régulier.|
|2|basse|Optimisé pour un fonctionnement en état stable et régulier avec<br>la réponse dynamique la plus faible.|
|3|Adaptatif 1|Optimisé pour un fonctionnement en état stable et régulier, avec<br>une atténuation active supplémentaire.|
|4|Adaptatif 2|Se concentre sur les moteurs PM à faible inductance. Cette option<br>est une alternative à[3] Adaptatif 1.|

Voici les sélections pour le paramètre.

### 7.5.3.2 Freinage CA (indice de menu 4.4.2)

### P 4.4.2.1 Activation du freinage CA

Sélectionner la méthode de dissipation d’énergie de freinage excédentaire.

|**Valeur par défaut :**|0 [Inactif]|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|210|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|
|**Numéro de sélection**||**Nom de la sélection**||
|0||Désactiver||
|1||Activer||

### P 4.4.2.2 Courant max. frein CA

Saisir le courant maximal autorisé lors de l’utilisation d’un frein CA pour éviter une surchauffe des enroulements du moteur.

|**Valeur par défaut :**|100|**Type de paramètre :**|Plage (0-160)|
|---|---|---|---|
|**Numéro de**|216|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture/écriture|

**REMARQUE**

Ce paramètre n’est disponible que pour les moteurs à induction.

P 4.4.2.3 Contrôle tension frein CA Kp

<span id="page-130"></span>

Utiliser ce paramètre pour définir la capacité de puissance de freinage CA (définir la rampe de décélération lorsque l’inertie est constante). Si la tension du bus CC est inférieure à sa valeur d’avertissement, le couple générateur peut être ajusté à l’aide de ce paramètre. Plus le gain de freinage CA est élevé, plus la capacité de freinage est importante. S’il est égal à 1,0, il n’y aucune capacité de freinage CA.

|**Valeur par défaut :**|1.4|**Type de paramètre :**|Plage (1,0-2,0)|
|---|---|---|---|
|**Numéro de**|188|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture/écriture|

**REMARQUE**

Si le couple générateur est continu, il existe un risque plus important d’avoir un courant moteur élevé, ce qui conduit à un échauffement moteur. Utiliser P 4.4.2.2 Courant max. frein CA pour protéger le moteur contre la surchauffe.

### 7.5.3.3 Courbe U/f (indice de menu 4.4.3)

### P 4.4.3.1 Point de tension

Saisir la tension à chaque point de fréquence pour former manuellement une caractéristique U/f correspondant au moteur. Les points de fréquence sont définis au P 4.4.3.2 Point de fréquence.

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (0-1000)|
|---|---|---|---|
|**Numéro de**|155|**Unité :**|V|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture/écriture|

### P 4.4.3.2 Point de fréquence

Saisir les points de fréquence pour former manuellement une caractéristique U/f correspondant au moteur. La tension de chaque point est définie au P 4.4.3.1 Point de tension.

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (dépend de la taille)|
|---|---|---|---|
|**Numéro de**|156|**Unité :**|Hz|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture/écriture|

Obtenir une caractéristique U/f à partir de six tensions et fréquences définissables. Voir <u>Illustration 72.</u>

<span id="page-131"></span>

![](../_img/p0131-01.png){width=682px}

**Illustration 72: Exemple de caractéristique U/f**

### 7.5.3.4 Réglage dépendant (indice de menu 4.4.4)

### P 4.4.4.1 Gain comp. gliss.

Saisir la valeur en % de la compensation du glissement pour corriger les tolérances inhérentes à la valeur nM,N. La compensation du glissement se calcule automatiquement d’après la vitesse nominale du moteur nM,N. Cette fonction n’est pas active lorsque P 5.4.2 Mode Config. est réglé sur [1] Boucle fermée vit., [2] Boucle fermée couple ou [4] Boucle ouverte couple, lorsque P 5.4.3 Principe Contrôle Moteur est réglé sur [0] U/f, ou lorsque P 4.2.1.1 Type de moteur est réglé sur [1] PM, SPM non saillant ou [3] PM, IPM saillant.

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (dépend de la taille)|
|---|---|---|---|
|**Numéro de**|162|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|int16|**Type d’accès :**|Lecture/écriture|

### P 4.4.4.2 Cste tps comp.gliss.

Saisir le temps de réaction de la compensation du glissement. Une valeur élevée se traduit par une réaction lente, une valeur basse par une réaction rapide. Allonger ce temps si des résonances interviennent à basses fréquences.

|**Valeur par défaut :**|0,10|**Type de paramètre :**|Plage (0.05-5.00)|
|---|---|---|---|
|**Numéro de**|163|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture/écriture|

### P 4.4.4.3 Comp. charge vit. élevée

Saisir la valeur en % pour compenser la tension en fonction de la charge quand le moteur tourne à vitesse élevée et obtenir la caractéristique U/f optimale. La taille du moteur détermine la plage de fréquences à laquelle ce paramètre est actif.

|**Valeur par défaut :**|100|**Type de paramètre :**|Plage (0-300)|
|---|---|---|---|
|**Numéro de**|161|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|int16|**Type d’accès :**|Lecture/écriture|

### P 4.4.4.4 Comp. charge à vit. basse

<span id="page-132"></span>

Saisir la valeur en % pour compenser la tension en fonction de la charge quand le moteur tourne à vitesse élevée et obtenir la caractéristique U/f optimale. La taille du moteur détermine la plage de fréquences à laquelle ce paramètre est actif.

|**Valeur par défaut :**|100|**Type de paramètre :**|Plage (0-300)|
|---|---|---|---|
|**Numéro de**|160|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|int16|**Type d’accès :**|Lecture/écriture|

### P 4.4.4.5 Gain att. rés.

Saisir la valeur d’atténuation des résonances. Utiliser le paramètre et le P 4.4.4.6 Cste tps passe-haut att. rés. pour aider à éliminer les problèmes de résonance haute fréquence. Pour réduire l’oscillation des résonances, augmenter la valeur du P 4.4.4.5 Gain att. rés.

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (0-500)|
|---|---|---|---|
|**Numéro de**|164|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture/écriture|

### P 4.4.4.6 Cste tps passe-haut att. rés.

Régler le paramètre et le P 4.4.4.5 Gain att. rés. pour aider à éliminer les problèmes de résonance haute fréquence. Saisir la constante de temps permettant une atténuation maximale.

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (dépend de la taille)|
|---|---|---|---|
|**Numéro de**|165|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture/écriture|

### P 4.4.4.7 Gain d’amortissement

Le gain d’amortissement stabilise le moteur PM afin qu’il fonctionne de manière plus souple et stable. La valeur du gain d’amortissement contrôle la performance dynamique du moteur PM. Un gain d’amortissement élevé se traduit par une performance dynamique faible et un gain bas par une performance dynamique élevée. La performance dynamique est liée aux données de la machine et au type de la charge. Lorsque le gain d’amortissement est trop élevé ou trop faible, la commande devient instable.

|**Valeur par défaut :**|120|**Type de paramètre :**|Plage (dépend de la taille)|
|---|---|---|---|
|**Numéro de**|114|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|int16|**Type d’accès :**|Lecture/écriture|

### P 4.4.4.8 Const. temps de filtre vitesse élevée

Cette constante de temps est utilisée au-dessus de 10 % de la vitesse nominale. Une constante de temps d’amortissement de courte durée se traduit par une régulation rapide. Cependant, si cette valeur est trop courte, la régulation devient instable.

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (dépend de la taille)|
|---|---|---|---|
|**Numéro de**|116|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture/écriture|

### P 4.4.4.9 Const. temps de filtre faible vitesse

<span id="page-133"></span>

Cette constante de temps est utilisée au-dessus de 10 % de la vitesse nominale. Une constante de temps d’amortissement de courte durée se traduit par une régulation rapide. Cependant, si cette valeur est trop courte, la régulation devient instable.

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (dépend de la taille)|
|---|---|---|---|
|**Numéro de**|115|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture/écriture|

### P 4.4.4.10 Const. temps de filtre tension

Utiliser ce paramètre pour réduire l’influence de l’ondulation haute fréquence et de la résonance du système dans le calcul de la tension d’alimentation. Sans ce filtre, les ondulations présentes dans les courants peuvent déformer la tension calculée et nuire à la stabilité du système.

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (dépend de la taille)|
|---|---|---|---|
|**Numéro de**|117|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture/écriture|

### P 4.4.4.11 Magnétisation à vitesse nulle à couple variable

Utiliser ce paramètre avec le P 4.4.4.12 Magnétis. normale vitesse min [Hz] pour obtenir un courant de magnétisation différent sur le moteur lorsque celui-ci tourne à faible vitesse. Saisir une valeur en % du courant nominal de magnétisation. Si le réglage est trop bas, le couple sur l’arbre moteur peut être réduit.

|**Valeur par défaut :**|100|**Type de paramètre :**|Plage (0-300)|
|---|---|---|---|
|**Numéro de**|150|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture/écriture|

![](../_img/p0133-09.png){width=682px}

**Illustration 73: Magnétisation du moteur**

### P 4.4.4.12 Magnétis. normale vitesse min [Hz]

Définir la fréquence requise pour un courant de magnétisation normal. Utiliser ce paramètre avec le P 4.4.4.11 Magnétisation à vitesse nulle à couple variable.

|**Valeur par défaut :**|1,0|**Type de paramètre :**|Plage (dépend de la taille)|
|---|---|---|---|
|**Numéro de**|152|**Unité :**|Hz|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture/écriture|

### P 4.4.4.13 Niveau VT

Saisir le niveau de magnétisation du moteur à faible vitesse. La sélection d’une valeur faible réduit les pertes d’énergie dans le moteur, mais également la capacité de charge.

<span id="page-134"></span>

|**Valeur par défaut :**|66|**Type de paramètre :**|Plage (40-90)|
|---|---|---|---|
|**Numéro de**|1440|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|uint8|**Type d’accès :**|Lecture/écriture|

**REMARQUE**

Ce paramètre n’est pas actif lorsque P 4.2.1.1 Type de moteur est réglé sur les options activant le mode de moteur PM.

### P 4.4.4.14 Courant min. à faible vitesse

Saisir le courant moteur min. à faible vitesse. L’augmentation de ce courant améliore le couple du moteur à basse vitesse. Le paramètre n’est activé que pour les moteurs PM.

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (dépend de la taille)|
|---|---|---|---|
|**Numéro de**|166|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|uint32|**Type d’accès :**|Lecture/écriture|

### 7.5.3.5 Compensation temps mort (indice de menu 4.4.4.5)

### P 4.4.5.1 Niveau de compensation temps mort

Niveau de compensation des temps morts appliqué (%). Un niveau élevé (>90 %) optimise la réponse dynamique du moteur, un niveau compris entre 50 et 90 % convient pour minimiser l’ondulation du couple moteur et à la dynamique du moteur, un niveau zéro désactive la compensation.

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (0-100)|
|---|---|---|---|
|**Numéro de**|1407|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|uint8|**Type d’accès :**|Lecture/écriture|

### P 4.4.5.2 Niveau de courant polar. temps mort

Définir un signal de polarité (en %) à ajouter au signal du sens du courant pour la compensation du temps mort.

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (0-100)|
|---|---|---|---|
|**Numéro de**|1409|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|uint8|**Type d’accès :**|Lecture/écriture|

### P 4.4.5.3 Comp. temps mort Niveau de courant 0

Régler ce paramètre sur [1] Activé avec un câble moteur long afin de minimiser l’ondulation du couple moteur.

|**Valeur par défaut :**|[0] Désactivé|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|1464|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

<span id="page-135"></span>

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Désactivé|La fonction n’est pas active.|
|1|Activée|Lorsqu’un câble moteur long est utilisé, choisir cette option afin<br>de minimiser l’ondulation du couple moteur.|

### P 4.4.5.4 Compensation temps mort Déclass. vitesse

Le niveau de compensation du temps mort est réduit linéairement en fonction de la fréquence de sortie du niveau maximal défini au P 4.4.5.1 Niveau de compensation temps mort au niveau minimal défini dans ce paramètre.

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (dépend de la taille)|
|---|---|---|---|
|**Numéro de**|1465|**Unité :**|Hz|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture/écriture|

## 7.5.4 Protection (indice de menu 4.6)

### P 4.6.1 Avertissement fréq. haute

Utiliser ce paramètre pour définir une limite haute pour la plage de fréquences. Lorsque la vitesse du moteur est supérieure à cette limite, le bit d’avertissement 9 est réglé au P 5.1.9 Mot état élargi. Le relais de sortie ou la sortie digitale peuvent être configurés pour indiquer cet avertissement. Le voyant d’avertissement du panneau de commande ne s’allume pas lorsque la limite définie à ce paramètre est atteinte.

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (dépend de la taille)|
|---|---|---|---|
|**Numéro de**|441|**Unité :**|Hz|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture/écriture|

### P 4.6.2 Avertissement fréq. basse

Lorsque la vitesse du moteur chute en dessous de cette limite, le bit d’avertissement 10 est défini dans P 5.1.9 Mot état élargi. Le relais de sortie ou la sortie digitale peuvent être configurés pour indiquer cet avertissement. Le voyant d’avertissement du panneau de commande ne s’allume pas lorsque la limite définie à ce paramètre est atteinte.

|**Valeur par défaut :**<br>0|**Type de paramètre :**|Plage (dépend de la taille)|
|---|---|---|
|**Numéro de**<br>440|**Unité :**|Hz|
|**paramètre :**|||
|**Type de données :**<br>uint16|**Type d’accès :**|Lecture/écriture|

### P 4.6.3 Avertis. courant haut

Saisir la valeur de courant haut. Lorsque le courant du moteur dépasse cette limite, un bit du mot d’état du variateur est défini. Cette valeur peut également être programmée pour générer un signal sur la sortie digitale ou sur la sortie relais.

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (dépend de la taille)|
|---|---|---|---|
|**Numéro de**|451|**Unité :**|A|
|**paramètre :**||||
|**Type de données :**|uint32|**Type d’accès :**|Lecture/écriture|

<span id="page-136"></span>

### P 4.6.4 Avertis. courant bas

Saisir la valeur de courant bas. Lorsque le courant du moteur tombe sous cette limite, un bit du mot d’état du variateur est défini. Cette valeur peut également être programmée pour générer un signal sur la sortie digitale ou sur la sortie relais.

|**Valeur par défaut :**|0,00|**Type de paramètre :**|Plage (dépend de la taille)|
|---|---|---|---|
|**Numéro de**|450|**Unité :**|A|
|**paramètre :**||||
|**Type de données :**|uint32|**Type d’accès :**|Lecture/écriture|

### P 4.6.7 Protect. thermique mot.

La protection thermique du moteur peut être mise en œuvre via un capteur PTC dans les enroulements du moteur reliés à l’une des entrées analogiques ou digitales (P 4.6.8 Source thermistance), ou via un calcul (ETR = relais thermique électronique) de la charge thermique, en fonction de la charge réelle et du temps. La charge thermique calculée est comparée au courant nominal du moteur IM,N et à la fréquence nominale du moteur fM,N. Il est possible d’activer un avertissement ou un défaut de surchauffe.

|**Valeur par défaut :**|0 [Absence protection]|**Type de paramètre :**<br>Sélection|
|---|---|---|
|**Numéro de**<br>**paramètre :**|190|**Unité :**<br>–|
|**Type de données :**|enum|**Type d’accès :**<br>Lecture/écriture|
|**Numéro de**<br>**sélection**|**Nom de la sélection**|**Description de la sélection**|
|0|Absence protection|Surcharge continue du moteur, si aucun avertissement ou<br>déclenchement du variateur de fréquence n’est nécessaire.|
|1|Avertis. Thermist.|Active un avertissement lorsque la thermistance raccordée au<br>moteur réagit à une surtempérature du moteur.|
|2|Arrêt thermistance|Arrête (déclenche) le variateur de fréquence lorsque la<br>thermistance raccordée au moteur réagit à une surtempérature du<br>moteur. La valeur de déclenchement de la thermistance doit être<br>supérieure à 3 kΩ. Intégrer une thermistance (capteur PTC) dans le<br>moteur pour une protection des enroulements.|
|3|ETR Avertis. 1|Calcule la charge et active un avertissement sur l’affichage quand<br>le moteur est en surcharge. Programmer un signal d’avertissement<br>via l’une des sorties digitales.|
|4|ETR arrêt 1|Calcule la charge et arrête le variateur de fréquence<br>(déclenchement) quand le moteur est en surcharge. Programmer<br>un signal d’avertissement via l’une des sorties digitales. Le signal<br>apparaît en cas d’avertissement et si le variateur de fréquence se<br>déclenche (avertissement thermique).|
|22|Alarme ETR – Détection avancée||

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

|**Entrée digitale/analogique**|**Tension d’alimentation**|**Valeurs seuil de déclenchement**|
|---|---|---|
|Digitale|10 V|< 800 Ω-2,9 kΩ|
|Analogique|10 V|< 800 Ω-2,9 kΩ|

**REMARQUE**

Vérifier que la tension d’alimentation choisie respecte la spécification de l’élément de thermistance utilisé.

### P 4.6.8 Source Thermistance

Choisir l’entrée de raccordement à la thermistance (capteur PTC). En cas d’utilisation d’une entrée analogique, la même entrée analogique ne peut pas être utilisée à d’autres fins telles que la référence ou la source du retour.

|**Valeur par défaut :**<br>0 [Aucun]|**Type de paramètre :**|Sélection|
|---|---|---|
|**Numéro de**<br>193|**Unité :**|–|
|**paramètre :**|||
|**Type de données :**<br>enum|**Type d’accès :**|Lecture/écriture|
|**Numéro de sélection**|**Nom de la sélection**||
|0|Aucun||
|1|Entrée ANA 33||
|2|Entrée ANA 34||
|3|Entrée DIG 13||
|4|Entrée DIG 14||
|6|Entrée DIG 18||

**REMARQUE**

Régler l’entrée digitale sur [0] PNP - Actif à 24 V au mode entrée digitale.

### P 4.6.9 Ventil. ext. mot.

Sélectionner si une ventilation externe est nécessaire sur le moteur.

|**Valeur par défaut :**|0 [Non]|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**<br>**paramètre :**|191|**Unité :**|–|
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|
|**Numéro de**<br>**sélection**|**Nom de la sélection**|**Description de la sélection**||
|0|Non|Une ventilation externe est req<br>déclassé à faible vitesse.|uise, c’est-à-dire que le moteur est|
|1|Oui|Appliquer une ventilation de m<br>déclassement du moteur à faib|oteur externe, de telle sorte que le<br>le vitesse est inutile.|

<span id="page-139"></span>

### P 4.6.12 Fonc. abs. phase moteur

Sélectionner [1] Arrêt 10 s pour afficher un défaut en cas d’absence de phase moteur. Sélectionner [0] Inactif pour aucun défaut d’absence de phase moteur. Le réglage [1] Arrêt 10 s est recommandé pour éviter d’endommager le moteur.

|**Valeur par défaut :**|1 [Oui]|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|458|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|
|**Numéro de**|**Nom de la sélection**|**Description de la sélection**||
|**sélection**||||
|0|Off|Aucun défaut ne s’affiche en ca|s d’absence de phase moteur.|
|1|Arrêt 10 s|Un défaut s’affiche en cas d’ab|sence de phase moteur.|

### P 4.6.13 Niveau défaut

Utiliser ce paramètre pour personnaliser les niveaux de panne.

|**Valeur par défaut :**|3 [Alarme verrouillée]|**Type de paramètre :**<br>Sélection|
|---|---|---|
|**Numéro de**<br>**paramètre :**|1490|**Unité :**<br>–|
|**Type de données :**|enum|**Type d’accès :**<br>Lecture/écriture|
|**Numéro de**<br>**sélection**|**Nom de la sélection**|**Description de la sélection**|
|3|Trip Lock|Le défaut est réglé sur l’alarme verrouillée.|
|4|Arrêt & reset retardé|Le défaut est configuré en défaut d’arrêt, pouvant être réinitialisé<br>après une temporisation. Par exemple, si ledéfaut 13, Surcourant<br>est défini sur cette option, il peut être réinitialisé 3 minutes après<br>le défaut. Cette option utilise le 8e élément pour contrôler le<br>niveau dudéfaut 13, Surcourant.|
|5|Démarrage à la volée|Le variateur de fréquence essaie de rattraper un moteur en<br>rotation lors du démarrage. Si cette option est sélectionnée, leP<br>5.6.3 Activer démarrage à la voléeest forcé sur[1] Activé. Cette<br>option utilise le 8e élément pour contrôler le niveau dudéfaut 13,<br>Surcourant.|

**Tableau 63: Sélection d’une action lorsque le défaut sélectionné apparaît**

|**Indice**|**Défaut**|**Alarme verr.**|**Arrêt & reset retardé**|**Démarrage à la volée**|
|---|---|---|---|---|
|0|Réservé|–|–|–|
|1|Réservé|–|–|–|
|2|Réservé|–|–|–|
|3|Réservé|–|–|–|
|4|Réservé|–|–|–|
|5|Réservé|–|–|–|

<span id="page-140"></span>

**Tableau 63: Sélection d’une action lorsque le défaut sélectionné apparaît -** (suite)

|**Indice**|**Défaut**|**Alarme verr.**|**Arrêt & reset retardé**|**Démarrage à la volée**|
|---|---|---|---|---|
|6|Réservé|–|–|–|
|7|Surcourant|Pr|X|X|

D indique le réglage par défaut et X indique la sélection possible.

### P 4.6.14 Sync. protec. rotor bloq.

Détection de rotor bloqué pour le moteur PM.

|**Valeur par défaut :**|0 [Inactif]|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|3022|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|
|**Numéro de**|**Nom de la sélection**|**Description de la sélection**||
|**sélection**||||
|0|Inactif|La fonction n’est pas active.||
|1|Actif|Protection de rotor bloqué pou|r les moteurs PM.|

### P 4.6.15 Sync. tps détect° rotor bloqué [s]

Temps de détection de rotor bloqué pour le moteur PM.

|**Valeur par défaut :**|0,10|**Type de paramètre :**|Plage (0,05-1,0)|
|---|---|---|---|
|**Numéro de**|3023|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|uint8|**Type d’accès :**|Lecture/écriture|
