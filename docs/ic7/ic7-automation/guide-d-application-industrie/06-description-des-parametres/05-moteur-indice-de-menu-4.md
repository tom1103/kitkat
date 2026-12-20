# 6.5 Moteur (indice de menu 4)

## 6.5.1 Vue d’ensemble du moteur

Ce groupe de paramètres contient les paramètres configuration du moteur, du contrôle moteur et de la protection du moteur.

## 6.5.2 État moteur (indice de menu 4.1)

#### P 4.1.1 Courant moteur

Indique le courant actuel du moteur.

|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (0 à \*)|
|---|---|---|---|
|**Numéro de**|9000|**Unité :**|A|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture seule|

#### P 4.1.2 Courant relatif du moteur

Indique le courant actuel du moteur en % du courant nominal du moteur.

|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (0 à 200)|
|---|---|---|---|
|**Numéro de**|9001|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture seule|

#### P 4.1.3 Courant RMS de la phase U

Indique le courant RMS de la phase U.

|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (0 à \*)|
|---|---|---|---|
|**Numéro de**|9020|**Unité :**|A|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture seule|

#### P 4.1.4 Courant RMS de la phase V

Indique le courant RMS de la phase V.

|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (0 à \*)|
|---|---|---|---|
|**Numéro de**|9021|**Unité :**|A|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture seule|

#### P 4.1.5 Courant RMS de la phase W

Indique le courant RMS de la phase W.

|**Valeur par défaut :**<br>NA|**Type de paramètre :**|Plage (0 à \*)|
|---|---|---|

<span id="page-111"></span>

|**Numéro de**|9022|**Unité :**|A|
|---|---|---|---|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture seule|

#### P 4.1.6 Tension moteur

Indique la tension actuelle du moteur.

|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (0 à \*)|
|---|---|---|---|
|**Numéro de**|9005|**Unité :**|V|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture seule|

#### P 4.1.7 Tension relative du moteur

Indique la tension actuelle du moteur en % de la tension nominale du moteur.

|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (0 à 200)|
|---|---|---|---|
|**Numéro de**|9006|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture seule|

#### P 4.1.11 Couple moteur

Indique le couple actuel moteur.

|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (-10000000 à 10000000)|
|---|---|---|---|
|**Numéro de**|9009|**Unité :**|Nm|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture seule|

#### P 4.1.12 Couple relatif moteur

Indique le couple actuel moteur en % du couple moteur nominal.

|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (\* à \*)|
|---|---|---|---|
|**Numéro de**|1708|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture seule|

#### P 4.1.13 Puissance de l'arbre moteur

Indique la puissance actuelle au niveau de l’arbre moteur.

|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (\* à \*)|
|---|---|---|---|
|**Numéro de**|9008|**Unité :**|kW|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture seule|

#### P 4.1.14 Puissance relative de l’arbre moteur

Indique la puissance actuelle de l’arbre moteur en % de la puissance nominale de l’arbre moteur.

<span id="page-112"></span>

|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (-300 à 300)|
|---|---|---|---|
|**Numéro de**|1707|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture seule|

#### P 4.1.15 Puissance électrique du moteur

Indique la puissance électrique actuelle du moteur.

|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (\* à \*)|
|---|---|---|---|
|**Numéro de**|9043|**Unité :**|kW|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture seule|

#### P 4.1.16 Charge thermique du moteur (ETR)

Indique la charge thermique estimée du moteur calculée par la fonction ETR.

|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (0 à 100)|
|---|---|---|---|
|**Numéro de**|2951|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture seule|

#### P 4.1.17 Sortie courant du moteur

Sélectionner une sortie pour le signal de courant du moteur. L’échelle du signal est comprise entre 0 et 100 % du courant nominal.

|**Valeur par défaut :**|–|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|2302|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

#### P 4.1.18 Sortie tension du moteur

Sélectionner une sortie pour le signal de tension du moteur. L’échelle du signal est comprise entre 0 et 100 % de la tension nominale.

|**Valeur par défaut :**|–|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|2303|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

#### P 4.1.19 Sortie absolue couple moteur

Sélectionner une sortie pour le signal de couple moteur. L’échelle du signal est comprise entre 0 et 100 % de la valeur du couple nominal.

|**Valeur par défaut :**|–|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|2306|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

<span id="page-113"></span>

#### P 4.1.20 Sortie étendue couple moteur

Sélectionner une sortie pour le signal de couple moteur. L’échelle du signal est comprise entre -200 et 200 % du couple nominal.

|**Valeur par défaut :**<br>–|**Type de paramètre :**|Sélection|
|---|---|---|
|**Numéro de**<br>2310|**Unité :**|–|
|**paramètre :**|||
|**Type de données :**<br>UINT|**Type d’accès :**|Lecture/écriture|

#### P 4.1.21 Sortie absolue vitesse du moteur

Sélectionner une sortie pour le signal de vitesse du moteur. L’échelle du signal est comprise entre 0 et 100 % de la valeur absolue de la vitesse nominale.

|**Valeur par défaut :**<br>–|**Type de paramètre :**|Sélection|
|---|---|---|
|**Numéro de**<br>2301|**Unité :**|–|
|**paramètre :**|||
|**Type de données :**<br>UINT|**Type d’accès :**|Lecture/écriture|

#### P 4.1.22 Sortie étendue vitesse du moteur

Sélectionner une sortie pour le signal de vitesse du moteur. L’échelle du signal est comprise entre -200 et 200 % de la vitesse nominale.

|**Valeur par défaut :**<br>–|**Type de paramètre :**|Sélection|
|---|---|---|
|**Numéro de**<br>2309|**Unité :**|–|
|**paramètre :**|||
|**Type de données :**<br>UINT|**Type d’accès :**|Lecture/écriture|

#### P 4.1.23 Sortie de puissance du moteur

Sélectionner une sortie pour le signal de puissance du moteur. L’échelle du signal est comprise entre 0 et 100 % de la puissance nominale.

|**Valeur par défaut :**<br>–|**Type de paramètre :**|Sélection|
|---|---|---|
|**Numéro de**<br>2305|**Unité :**|–|
|**paramètre :**|||
|**Type de données :**<br>UINT|**Type d’accès :**|Lecture/écriture|

#### P 4.1.24 AMA en cours

Indique la progression de l’adaptation automatique au moteur (AMA).

|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (0 à 100)|
|---|---|---|---|
|**Numéro de**|429|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture seule|

#### P 4.1.26 T° moteur

Affiche la température réelle du moteur.

|**Valeur par défaut :**<br>NA<br>**Type de paramètre :**|Plage (-300 à 300)|
|---|---|

<span id="page-114"></span>

|**Numéro de**|1630|**Unité :**|°C|
|---|---|---|---|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture seule|

#### P 4.1.28 Rs mesurés

Lorsqu’une mesure Rs est enregistrée pour être utilisée après la remise sous tension du variateur, la valeur est affichée ici ; sinon elle est égale à zéro.

|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (0 à 100000)|
|---|---|---|---|
|**Numéro de**|433|**Unité :**|Ω|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture seule|

## 6.5.3 Données moteur (indice de menu 4.2)

### 6.5.3.1 Réglages généraux (indice de menu 4.2.1)

#### P 4.2.1.1 Type de moteur

Sélectionner le type de moteur.

|**Valeur par défaut :**|0 (Moteur à induction)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|407|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/Écriture conditionnelle|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|à induction asyn.|Moteur asynchrone|
|1|Moteur à magnétisation permanente|Moteur à aimants permanents.|
|2|Moteur à reluctance sync.|Moteur à réluctance synchrone|

#### P4.2.1.2 Nombre de paires de pôles

Configurer le nombre de paires de pôles. Par exemple, un moteur à 4 pôles est défini comme 2 paires de pôles.

|**Valeur par défaut :**|2|**Type de paramètre :**|Plage (0 à 65535)|
|---|---|---|---|
|**Numéro de**|406|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/Écriture conditionnelle|

#### P 4.2.1.3 Mode AMA

Sélectionner le mode Adaptation automatique au moteur (AMA).

|**Valeur par défaut :**|0 (Inactif)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|420|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/Écriture conditionnelle|

<span id="page-115"></span>

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Off|L’AMA est désactivée pour un fonctionnement normal.|
|3|Données moteur|La commande de démarrage suivante lance la mesure des|
|||données moteur.|
|4|Données moteur réduites (Rs)|La commande de démarrage suivante lance la mesure de la|
|||résistance stator du moteur – Rs.|

#### P 4.2.1.4 Mesure Rs au démarrage

Déterminer quand une mesure Rs est effectuée.

|**Valeur par défaut :**|0 (Inactif)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|432|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Off|Sélectionner ce réglage pour désactiver la mesure Rs. Pour<br>réinitialiser le déclenchement, ce réglage doit être sélectionné<br>parmi les autres méthodes.|
|1|Premier démarrage après une mise sous<br>tension|Sélectionner l’exécution d’une mesure Rs au premier démarrage<br>après la mise sous tension du variateur.|
|2|Chaque dém.|Une mesure Rs est effectuée avant chaque démarrage.|
|3|Premier démarrage avec sauvegarde|Permet d’effectuer une mesure Rs au premier démarrage. La<br>mesure est enregistrée.|

#### P 4.2.1.5 Longueur câble moteur

Configurer la longueur du câble moteur.

|**Valeur par défaut :**|100|**Type de paramètre :**|Plage (0 à 10000)|
|---|---|---|---|
|**Numéro de**|425|**Unité :**|m|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/Écriture conditionnelle|

#### P 4.2.1.6 Ordre des phases de sortie

Configurer l’ordre de phase de sortie. Cette fonction permute virtuellement les phases de sortie, ce qui peut être utilisé pour changer le sens de rotation du moteur sans avoir à rebrancher physiquement les câbles moteur.

|**Valeur par défaut :**|0 (UVW)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|431|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/Écriture conditionnelle|

<span id="page-116"></span>

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|UVW|Sélectionner la séquence de phase normale.|
|1|WVU|Sélectionner la séquence de phase inversée.|

### 6.5.3.2 Données de la plaque signalétique du moteur (indice de menu 4.2.2)

#### P4.2.2.1 Puissance nominale

Configurer la puissance nominale indiquée sur la plaque signalétique du moteur.

|**Valeur par défaut :**|5.50|**Type de paramètre :**|Plage (\* à \*)|
|---|---|---|---|
|**Numéro de**|405|**Unité :**|kW|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/Écriture conditionnelle|

#### P 4.2.2.2 Courant nominal

Configurer le courant nominal indiqué sur la plaque signalétique du moteur.

|**Valeur par défaut :**|11,5|**Type de paramètre :**|Plage (\* à \*)|
|---|---|---|---|
|**Numéro de**|400|**Unité :**|A|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/Écriture conditionnelle|

#### P4.2.2.3 Vitesse nominale

Configurer la vitesse nominale indiquée sur la plaque signalétique du moteur.

|**Valeur par défaut :**|1450|**Type de paramètre :**|Plage (0 à 100000)|
|---|---|---|---|
|**Numéro de**|402|**Unité :**|tr/min|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/Écriture conditionnelle|

#### P 4.2.2.4 Fréquence nominale

Configurer la fréquence nominale indiquée sur la plaque signalétique du moteur.

|**Valeur par défaut :**|50|**Type de paramètre :**|Plage (0 à 2000)|
|---|---|---|---|
|**Numéro de**|403|**Unité :**|Hz|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/Écriture conditionnelle|

#### P 4.2.2.5 Tension nominale

Configurer la tension nominale indiquée sur la plaque signalétique du moteur.

|**Valeur par défaut :**|400|**Type de paramètre :**|Plage (\* à \*)|
|---|---|---|---|
|**Numéro de**|401|**Unité :**|V|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/Écriture conditionnelle|

<span id="page-117"></span>

#### P 4.2.2.6 Couple nominal

Configurer le couple nominal indiqué sur la plaque signalétique du moteur.

|**Valeur par défaut :**|52521.13|**Type de paramètre :**|Plage (\* à \*)|
|---|---|---|---|
|**Numéro de**|9951|**Unité :**|CoupleNomSI|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/Écriture conditionnelle|

### 6.5.3.3 à induction async. (indice de menu 4.2.3)

#### P 4.2.3.1 Résistance stator (Rs)

Configurer la résistance stator du moteur. Remplacé par AMA.

|**Valeur par défaut :**|1.21|**Type de paramètre :**|Plage (0 à 1000000)|
|---|---|---|---|
|**Numéro de**|408|**Unité :**|Ω|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/Écriture conditionnelle|

#### P 4.2.3.2 Résistance rotor Rr

Configurer la résistance du rotor du moteur. Remplacé par AMA.

|**Valeur par défaut :**|0,79|**Type de paramètre :**|Plage (0 à 1000000)|
|---|---|---|---|
|**Numéro de**|409|**Unité :**|Ω|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/Écriture conditionnelle|

#### P 4.2.3.3 Résistance de perte fer - Rfe

Configurer la résistance équivalente de perte fer du moteur.

|**Valeur par défaut :**|874|**Type de paramètre :**|Plage (0 à 11000000000)|
|---|---|---|---|
|**Numéro de**|413|**Unité :**|Ω|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/Écriture conditionnelle|

#### P 4.2.3.4 Réactance de fuite du stator - Xls

Configurer la réactance de fuite du stator du moteur. Remplacé par AMA.

|**Valeur par défaut :**|0.03|**Type de paramètre :**|Plage (0.00 à 62.83)|
|---|---|---|---|
|**Numéro de**|440|**Unité :**|Ω|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/Écriture conditionnelle|

#### P 4.2.3.5 Réactance de fuite du rotor - Xlr

Configurer la réactance de fuite du rotor du moteur. Remplacé par AMA.

|**Valeur par défaut :**<br>0.03|**Type de paramètre :**|Plage (0.00 à 62.83)|
|---|---|---|
|**Numéro de**<br>441|**Unité :**|Ω|
|**paramètre :**|||

![](../_img/p0117-21.png){width=701px}

<span id="page-118"></span>

##### Description des paramètres

|**Type de données :**<br>REAL|**Type d’accès :**<br>Lecture/Écriture conditionnelle|
|---|---|

#### P 4.2.3.6 Réactance de magnétisation - Xm

Configurer la réactance de magnétisation du moteur. Remplacé par AMA.

|**Valeur par défaut :**|0.94|**Type de paramètre :**|Plage (0.00 à 62.83)|
|---|---|---|---|
|**Numéro de**|442|**Unité :**|Ω|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/Écriture conditionnelle|

### 6.5.3.4 Moteur à magnétisation permanente (indice de menu 4.2.4)

#### P 4.2.4.1 FCEM

Configurer la tension nominale induite du stator (tension FCEM) pendant le fonctionnement à 1 000 tr/min (RMS réseau). Remplacé par AMA.

|**Valeur par défaut :**|190|**Type de paramètre :**|Plage (0 à 10000)|
|---|---|---|---|
|**Numéro de**|415|**Unité :**|V|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/Écriture conditionnelle|

#### P 4.2.4.2 Résistance du stator - Rs

Configurer la résistance stator du moteur. Remplacé par AMA.

|**Valeur par défaut :**|1.21|**Type de paramètre :**|Plage (0 à 1000000)|
|---|---|---|---|
|**Numéro de**|408|**Unité :**|Ω|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/Écriture conditionnelle|

#### P 4.2.4.3 Inductance axe d Ld

Configurer l’inductance non saturée de l’axe d du moteur. Remplacé par AMA.

|**Valeur par défaut :**|23.00|**Type de paramètre :**|Plage (0.00 à 1000.00)|
|---|---|---|---|
|**Numéro de**|417|**Unité :**|mH|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/Écriture conditionnelle|

#### P 4.2.4.4 Inductance de l’axe d Ld-Sat

Configurer l’inductance saturée de l’axe d du moteur. Remplacé par AMA.

|**Valeur par défaut :**|23.00|**Type de paramètre :**|Plage (0.00 à 1000.00)|
|---|---|---|---|
|**Numéro de**|418|**Unité :**|mH|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/Écriture conditionnelle|

#### P 4.2.4.5 Point de saturation - Ld

Configurer le point (en % du courant nominal du moteur) auquel l’inductance Ld sature (moyenne des valeurs non saturées et saturées). Remplacé par AMA.

<span id="page-119"></span>

|**Valeur par défaut :**|100|**Type de paramètre :**|Plage (0 à 300)|
|---|---|---|---|
|**Numéro de**<br>**paramètre :**|426|**Unité :**|%|
|**Type de données :**|REAL|**Type d’accès :**|Lecture/Écriture conditionnelle|
|**4.2.4.6 Inductanc**<br>onfigurer l’inductanc<br>**Valeur par défaut :**|**e de l’axe q - Lq**<br>e non saturée de l’axe q du mote<br>85.00|ur. Remplacé par AMA.<br>**Type de paramètre :**|Plage (0.00 à 1000.00)|
|**Numéro de**<br>**paramètre :**|427|**Unité :**|mH|
|**Type de données :**|REAL|**Type d’accès :**|Lecture/Écriture conditionnelle|

#### P 4.2.4.6 Inductance de l’axe q - Lq

Configurer l’inductance non saturée de l’axe q du moteur. Remplacé par AMA.

#### P 4.2.4.7 Inductance de l’axe q Lq-Sat

Configurer l’inductance saturée de l’axe q du moteur. Remplacé par AMA.

|**Valeur par défaut :**|85.00|**Type de paramètre :**|Plage (0.00 à 1000.00)|
|---|---|---|---|
|**Numéro de**|422|**Unité :**|mH|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/Écriture conditionnelle|

#### P 4.2.4.8 Point de saturation - Lq

Configurer le point (en % du courant nominal du moteur) auquel l’inductance Lq sature (moyenne des valeurs non saturées et saturées). Remplacé par AMA.

|**Valeur par défaut :**|100|**Type de paramètre :**|Plage (0 à 300)|
|---|---|---|---|
|**Numéro de**|424|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/Écriture conditionnelle|

## 6.5.4 Contrôle moteur (indice de menu 4.3)

### 6.5.4.1 Réglages généraux (indice de menu 4.3.1)

#### P 4.3.1.1 Principe Contrôle Moteur

Sélectionner le principe de contrôle du moteur.

|**Valeur par défaut :**|1 (Contrôle VVC+)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|2503|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/Écriture conditionnelle|

<span id="page-120"></span>

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Commande U/f|Sélectionne la commande U/f comme commande du moteur.|
|1|Contrôle VVC+|Sélectionne le contrôle vectoriel de tension (VVC+) comme<br>contrôle moteur.|
|2|Contrôle FVC+|Sélectionne Contrôle vectoriel du flux (FVC+) comme contrôle<br>moteur.|

#### P 4.3.1.2 Boost du courant de décrochage

Active le boost du courant de démarrage, ce qui permet temporairement un courant de démarrage plus élevé.

|**Valeur par défaut :**|Faux|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|2930|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|BOOL|**Type d’accès :**|Lecture/écriture|

![](../_img/p0120-06.png){width=362px}

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Désactivé|Désactive la fonction.|
|1|Activée|Active cette fonction.|

#### P 4.3.1.5 Mode de retour du moteur

Sélectionner le mode de configuration.

|**Valeur par défaut :**|0 (Boucle ouverte)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|2502|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Boucle ouverte|Le moteur fonctionne sans retour. Le contrôle moteur estime la<br>vitesse réelle.|
|1|Boucle fermée avec retour codeur 1|Le moteur fonctionne avec un retour, assurant un retour<br>d’information sur la vitesse et la position pour le contrôle moteur<br>du retour codeur 1.|
|2|Boucle fermée avec retour codeur 2|Le moteur fonctionne avec un retour, assurant un retour<br>d’information sur la vitesse et la position pour le contrôle moteur<br>du retour codeur 2.|
|3|Boucle fermée avec retour Basic I/O|Le moteur fonctionne avec un retour, assurant un retour<br>d’information sur la vitesse et la position pour le contrôle moteur<br>du retour Basic I/O.|

#### P 4.3.1.6 Mode test de retour du moteur

<span id="page-121"></span>

Sélectionner le mode test de retour du moteur.

|**Valeur par défaut :**|0 (Inactif)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|421|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/Écriture conditionnelle|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Off|Le test de retour du moteur n’est pas activé.|
|1|Activer le test de retour du moteur|La commande de démarrage suivante lance un test du signal de<br>retour du moteur.|

#### P 4.3.1.9 Tension du moteur maximale

Configurer la tension de sortie maximale appliquée au moteur. Cette option peut être utilisée pour éviter une opération

d’affaiblissement du champ lors d’un fonctionnement à des vitesses supérieures à la vitesse nominale du moteur, lorsque le variateur est alimenté par une tension supérieure à la tension nominale du moteur.

|**Valeur par défaut :**|400|**Type de paramètre :**|Plage (0 à 1000)|
|---|---|---|---|
|**Numéro de**|5433|**Unité :**|V|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

#### P 4.3.1.10 Mode de limitation de la tension du moteur

Sélection du mode de limitation de la tension du moteur. La limitation est effectuée en fonction de la tension du bus CC.

|**Valeur par défaut :**|0 (Tension moyenne du bus CC)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|4620|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Tension moyenne du bus CC|La tension du moteur est limitée en fonction de la tension<br>moyenne du bus CC.|
|1|Tension minimale bus CC|La tension du moteur est limitée en fonction de la tension<br>minimale du bus CC.|

### 6.5.4.2 Réalisation d’un test de retour du moteur

Le test de retour du moteur optimise le fonctionnement du moteur en boucle fermée. Pendant le test, le moteur tourne en boucle ouverte et les données de retour sont recueillies. Les données de retour sont ensuite utilisées en fonctionnement en boucle fermée.

Le test de retour du moteur est exécuté pendant la mise en service.

**1.** Réglez le paramètre 4.3.1.6 Motor Feedback Test Mode sur Enable Motor Feedback Test.

<span id="page-122"></span>

## Mode test de retour du moteur
Rechercher

Off

Activer le test de retour du moteur

**Illustration 59: Mode de test du retour du moteur dans MyDrive® Insight**

      -  L’avertissement Feedback Test Active (5600) est émis et le démarrage normal est supprimé jusqu’à ce que le test soit exécuté.

   **2.** Donnez la commande de démarrage.

      -  Le moteur accélère jusqu’à 60 tr/min et tourne pendant 1 seconde. Le test échantillonne le signal de retour. Le moteur s’arrête au bout d’une seconde et le variateur signale le résultat du test. Le paramètre 4.3.1.6 Motor Feedback Test Mode est réglé sur Off.

-  Le résultat du test peut être :

   - Success : Le variateur émet le paramètre Info 5601 : Feedback Test Successful et une boîte de dialogue contextuelle avec le même message.

   - Le signal de retour était négatif alors que le moteur était positif : Le variateur émet un paramètre Fault 5604 : Motor Feedback Inversed.

   - Le signal de retour était nul ou très faible : Le variateur émet un paramètre Fault 5605 : No Motor Feedback.

   - Le signal de retour était plus rapide que prévu : Le variateur émet un paramètre Fault 5603 : Feedback Resolution/Poles Low.

   - Le signal de retour était plus lent que prévu : Le variateur émet un paramètre Fault 5602 : Feedback Resolution/Poles High.

   - Le signal de retour était incohérent : Le variateur indique Fault 5606 : Feedback Unstable.

### 6.5.4.3 Réglages U/f (indice de menu 4.3.2)

#### P 4.3.2.1 Point de tension 0

Configurer le point de tension 0 de la courbe U/f.

|**Valeur par défaut :**|8|**Type de paramètre :**|Plage (0 à \*)|
|---|---|---|---|
|**Numéro de**|2600|**Unité :**|V|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

#### P 4.3.2.2 Point de tension 1

Configurer le point de tension 1 de la courbe U/f.

|**Valeur par défaut :**|80|**Type de paramètre :**|Plage (0 à \*)|
|---|---|---|---|
|**Numéro de**|2601|**Unité :**|V|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

![](../_img/p0122-25.png){width=701px}

<span id="page-123"></span>

#### P 4.3.2.3 Point de tension 2

Configurer le point de tension 2 de la courbe U/f.

|**Valeur par défaut :**|160|**Type de paramètre :**|Plage (0 à \*)|
|---|---|---|---|
|**Numéro de**<br>**paramètre :**|2602|**Unité :**|V|
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|
|**4.3.2.4 Point de te**<br>onfigurer le point de<br>**Valeur par défaut :**|**nsion 3**<br>tension 3 de la courbe U/f.<br>240|**Type de paramètre :**|Plage (0 à \*)|
|**Numéro de**<br>**paramètre :**|2603|**Unité :**|V|
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

#### P 4.3.2.4 Point de tension 3

Configurer le point de tension 3 de la courbe U/f.

#### P 4.3.2.5 Point de tension 4

Configurer le point de tension 4 de la courbe U/f.

|**Valeur par défaut :**|320|**Type de paramètre :**|Plage (0 à \*)|
|---|---|---|---|
|**Numéro de**|2604|**Unité :**|V|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

#### P 4.3.2.6 Point de tension 5

Configurer le point de tension 5 de la courbe U/f.

|**Valeur par défaut :**|400|**Type de paramètre :**|Plage (0 à \*)|
|---|---|---|---|
|**Numéro de**|2605|**Unité :**|V|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

#### P 4.3.2.7 Point de fréquence 0

Configurer le point de fréquence 0 de la courbe U/f.

|**Valeur par défaut :**|–|**Type de paramètre :**|Plage (0 à 2000)|
|---|---|---|---|
|**Numéro de**|2610|**Unité :**|Hz|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

#### P 4.3.2.8 Point de fréquence 1

Configurer le point de fréquence 1 de la courbe U/f.

|**Valeur par défaut :**|10|**Type de paramètre :**|Plage (0 à 2000)|
|---|---|---|---|
|**Numéro de**|2611|**Unité :**|Hz|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

![](../_img/p0123-19.png){width=701px}

<span id="page-124"></span>

#### P 4.3.2.9 Point de fréquence 2

Configurer le point de fréquence 2 de la courbe U/f.

|**Valeur par défaut :**|20|**Type de paramètre :**|Plage (0 à 2000)|
|---|---|---|---|
|**Numéro de**|2612|**Unité :**|Hz|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

#### P 4.3.2.10 Point de fréquence 3

Configurer le point de fréquence 3 de la courbe U/f.

|**Valeur par défaut :**|30|**Type de paramètre :**|Plage (0 à 2000)|
|---|---|---|---|
|**Numéro de**|2613|**Unité :**|Hz|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

#### P 4.3.2.11 Point de fréquence 4

Configurer le point de fréquence 4 de la courbe U/f.

|**Valeur par défaut :**|40|**Type de paramètre :**|Plage (0 à 2000)|
|---|---|---|---|
|**Numéro de**|2614|**Unité :**|Hz|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

#### P 4.3.2.12 Point de fréquence 5

Configurer le point de fréquence 5 de la courbe U/f.

|**Valeur par défaut :**|50|**Type de paramètre :**|Plage (0 à 2000)|
|---|---|---|---|
|**Numéro de**|2615|**Unité :**|Hz|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### 6.5.4.4 Réglages FVC+ (indice de menu 4.3.3)

#### P 4.3.3.1 Estimation Rs continue

Active l’estimation Rs en cours de fonctionnement, pour compenser les changements de conditions de fonctionnement.

|**Valeur par défaut :**|1 (Activé)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|428|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|BOOL|**Type d’accès :**|Lecture/écriture|

![](../_img/p0124-18.png){width=362px}

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Désactivé|Désactive la fonction.|
|1|Activée|Active cette fonction.|

![](../_img/p0124-21.png){width=702px}

<span id="page-125"></span>

#### P 4.3.3.2 Contrôleur de courant Kp

Configurer la mise à l’échelle du gain proportionnel nominal du contrôleur de courant.

|**Valeur par défaut :**|100|**Type de paramètre :**|Plage (0 à 100000)|
|---|---|---|---|
|**Numéro de**|8021|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

#### P 4.3.3.3 Contrôleur de courant Ti

Configurer la mise à l’échelle du temps d’intégration nominal du contrôleur de courant.

|**Valeur par défaut :**|100|**Type de paramètre :**|Plage (0.1 à 100000)|
|---|---|---|---|
|**Numéro de**|8022|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

#### P 4.3.3.5 Mode vitesse faible

Sélectionner le mode de contrôle moteur utilisé à faible vitesse.

|**Valeur par défaut :**|0 (Contrôle moteur sélectionné)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|2816|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Contrôle moteur sélectionné|Utilise le contrôle moteur sélectionné à vitesse faible.|
|1|Mode courant forcé (contrôle I/f)|Sélectionne un contrôle robuste du courant I/f à vitesse faible.|
|2|Injection HF|Ajoute l’injection HF pour améliorer les performances d’estimation<br>de la vitesse à vitesse faible.|
|3|Courant minimal à faible vitesse|Garantit un courant minimal en mode vitesse FVC+ à faible|
||(uniquement mode vitesse FVC+)|vitesse.|
|4|Suivi de la saillance|Ajoute un suivi de saillance à faible vitesse.|

#### P 4.3.3.6 Référence de courant du contrôle I/f

Configurer la référence de courant du contrôle I/f en % du courant nominal du moteur.

|**Valeur par défaut :**|100|**Type de paramètre :**|Plage (0 à 500)|
|---|---|---|---|
|**Numéro de**|2817|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

#### P 4.3.3.7 Seuil de vitesse du contrôle I/f

Configurer la vitesse en dessous de laquelle le contrôle I/f est utilisé.

<span id="page-126"></span>

|**Valeur par défaut :**|10|**Type de paramètre :**|Plage (1 à \*)|
|---|---|---|---|
|**Numéro de**|2818|**Unité :**|Hz|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

#### P 4.3.3.8 Courant minimal à faible vitesse

Configurer la référence du courant nominal du moteur en % du courant nominal du moteur.

|**Valeur par défaut :**|50|**Type de paramètre :**|Plage (0 à 100)|
|---|---|---|---|
|**Numéro de**|2837|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

#### P 4.3.3.9 Seuil de vitesse du contrôle courant minimal à faible vitesse

Configurer la vitesse en dessous de laquelle le contrôle courant minimal à faible vitesse est utilisée.

|**Valeur par défaut :**|10|**Type de paramètre :**|Plage (1 à \*)|
|---|---|---|---|
|**Numéro de**<br>**paramètre :**|2838|**Unité :**|Hz|
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|
|**4.3.3.11 Gain de t**<br>onfigurer le gain de<br>**Valeur par défaut :**|**ension du contrôle injection HF**<br>tension pour l’injection HF par rapport à la<br>100|tension recommandée.<br>**Type de paramètre :**|Plage (5 à 2000)|
|**Numéro de**<br>**paramètre :**|2821|**Unité :**|%|
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

#### P 4.3.3.11 Gain de tension du contrôle injection HF

Configurer le gain de tension pour l’injection HF par rapport à la tension recommandée.

#### P 4.3.3.12 Largeur de bande du contrôle d'injection HF

Configurer la largeur de bande pour l’injection HF par rapport à la largeur de bande recommandée.

|**Valeur par défaut :**|100|**Type de paramètre :**|Plage (1 à 1000)|
|---|---|---|---|
|**Numéro de**|2826|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

#### P 4.3.3.13 Gain comp. angle d’injection HF

Configurer le gain de compensation de l’erreur d’angle d’injection HF en degrés par couple résistant nominal.

|**Valeur par défaut :**|–|**Type de paramètre :**|Plage (-35 à 35)|
|---|---|---|---|
|**Numéro de**|2822|**Unité :**|°|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

#### P 4.3.3.14 Décalage comp. angle d’injection HF

Configurer le décalage de compensation de l’erreur d’angle d’injection HF en degrés.

<span id="page-127"></span>

|**Valeur par défaut :**|–|**Type de paramètre :**|Plage (-25 à 25)|
|---|---|---|---|
|**Numéro de**|2824|**Unité :**|°|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

#### P 4.3.3.15 Fréquence d’injection HF

Configurer la fréquence d’injection HF. Le réglage 0 équivaut au réglage automatique de la fréquence d’injection.

|**Valeur par défaut :**|–|**Type de paramètre :**|Plage (0 à \*)|
|---|---|---|---|
|**Numéro de**|2823|**Unité :**|Hz|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

#### P 4.3.3.16 Rapport de référence IdIq

Configurer le rapport de référence du courant Id/Iq du moteur synchrone en %. Il est utilisé à la place du MTPA par défaut, s’il est défini sur une valeur différente de 0.

|**Valeur par défaut :**|–|**Type de paramètre :**|Plage (-100 à 100)|
|---|---|---|---|
|**Numéro de**|1219|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

#### P 4.3.3.18 Ajustement glissement du codeur

Active la fonction de correction du glissement du codeur pour les moteurs à aimants permanents dans le contrôle FVC+ en boucle fermée.

|**Valeur par défaut :**|Faux|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|4602|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|BOOL|**Type d’accès :**|Lecture/écriture|

![](../_img/p0127-12.png){width=362px}

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Désactivé|Désactive la fonction.|
|1|Activée|Active cette fonction.|

#### P 4.3.3.19 Bande passante d’estimation du couple

Facteur de mise à l’échelle pour la largeur de bande de correction de l’estimation du couple. 100 % = réglage par défaut, 0 % = désactivé. Concerne uniquement les moteurs à aimants permanents.

|**Valeur par défaut :**|100|**Type de paramètre :**|Plage (0 à 1000)|
|---|---|---|---|
|**Numéro de**|4612|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

<span id="page-128"></span>

### 6.5.4.5 Réglages VVC+ et U/f (indice de menu 4.3.4)

#### P 4.3.4.1 Compensation du glissement

Configurer la compensation du glissement en % du glissement nominal du moteur.

|**Valeur par défaut :**|100|**Type de paramètre :**|Plage (0 à 1000)|
|---|---|---|---|
|**Numéro de**|2804|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

#### P 4.3.4.2 Cste temps compensation du glissement

Configurer la constante de temps de la compensation du glissement.

|**Valeur par défaut :**|50.00|**Type de paramètre :**|Plage (0.00 à 100000.00)|
|---|---|---|---|
|**Numéro de**|2805|**Unité :**|ms|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

#### P 4.3.4.3 Comp. charge à vitesse haute

Configurer la compensation de charge à haute vitesse en % de la chute de tension du moteur.

|**Valeur par défaut :**|100|**Type de paramètre :**|Plage (0 à 1000)|
|---|---|---|---|
|**Numéro de**|2803|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

#### P 4.3.4.4 Comp. charge à vitesse faible

Configurer la compensation de charge à faible vitesse en % de la chute de tension du moteur.

|**Valeur par défaut :**|100|**Type de paramètre :**|Plage (0 à 1000)|
|---|---|---|---|
|**Numéro de**|2802|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

#### P 4.3.4.5 Gain atténuation résonances

Configurer le gain d’atténuation des résonances en % du glissement nominal pour les moteurs à induction et 0,1 fois la fréquence nominale pour les moteurs à aimants permanents.

|**Valeur par défaut :**|100<br>**Type de paramètre :**|Plage (0 à 50000)|
|---|---|---|
|**Numéro de**|2806<br>**Unité :**|%|
|**paramètre :**|||
|**Type de données :**<br>**4.3.4.6 Cste temp**<br>onfigurer la constant|REAL<br>**Type d’accès :**<br>**s Tc filtre passe-haut atténuation des résonnances**<br>e de temps passe-haut de l’atténuation des résonances.|Lecture/écriture|
|**Valeur par défaut :**|50.00<br>**Type de paramètre :**|Plage (0.00 à 100000.00)|

#### P 4.3.4.6 Cste temps Tc filtre passe-haut atténuation des résonnances

Configurer la constante de temps passe-haut de l’atténuation des résonances.

<span id="page-129"></span>

|**Numéro de**|2807|**Unité :**|ms|
|---|---|---|---|
|**paramètre :**||||
|**Type de données :**<br>**4.3.4.7 Cste temp**<br>onfigurer la constant|REAL<br>**s Tc filtre passe-bas atté**<br>e de temps passe-bas de l’a|**Type d’accès :**<br>**nuation des résonance**<br>tténuation des résonances.|Lecture/écriture|
|**Valeur par défaut :**|1,00|**Type de paramètre :**|Plage (0.00 à 100000.00)|
|**Numéro de**|2808|**Unité :**|ms|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

#### P 4.3.4.7 Cste temps Tc filtre passe-bas atténuation des résonance

Configurer la constante de temps passe-bas de l’atténuation des résonances.

#### P 4.3.4.9 Cste temps Tc filtre passe-haut atténuation des résonances (moteur synchrone)

Configurer la constante de temps (Ct) de l’atténuation des résonances pour la commande VVC+ des moteurs synchrones (SM).

|**Valeur par défaut :**<br>–|**Type de paramètre :**|Plage (0 à 1)|
|---|---|---|
|**Numéro de**<br>2819|**Unité :**|s|
|**paramètre :**|||
|**Type de données :**<br>REAL|**Type d’accès :**|Lecture/écriture|

#### P 4.3.4.10 Cste temps Tc modèle de moteur (moteur synchrone)

Configurer la constante de temps du modèle interne utilisé pour la commande VVC+ des moteurs synchrones. Une valeur inférieure améliore les performances de contrôle dynamique. Une valeur supérieure améliore la réduction du bruit.

|**Valeur par défaut :**|–|**Type de paramètre :**|Plage (0 à 1)|
|---|---|---|---|
|**Numéro de**|2820|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

#### P 4.3.4.11 Courant minimal à faible vitesse

Configurer la référence du courant nominal du moteur en % du courant nominal du moteur.

|**Valeur par défaut :**|50|**Type de paramètre :**|Plage (0 à 100)|
|---|---|---|---|
|**Numéro de**|2837|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

#### P 4.3.4.12 Vitesse nominale de magnétisation

Configurer la vitesse minimale pour la magnétisation du moteur. Utilisé par couple constant (CT).

|**Valeur par défaut :**|0,5|**Type de paramètre :**|Plage (0 à 1000)|
|---|---|---|---|
|**Numéro de**|2844|**Unité :**|Hz|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

#### P 4.3.4.13 Magnétisation à vitesse nulle

<span id="page-130"></span>

Configurer le pourcentage de magnétisation du moteur à vitesse nulle utilisée par le couple constant (CT). La sélection d’une valeur faible réduit les pertes d’énergie dans le moteur, mais également la capacité de charge.

|**Valeur par défaut :**|100|**Type de paramètre :**|Plage (0 à 1000)|
|---|---|---|---|
|**Numéro de**|2845|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

#### P 4.3.4.14 Contrôleur de limite de courant Kp

Configurer le gain proportionnel du contrôleur de limite de courant.

|**Valeur par défaut :**|100|**Type de paramètre :**|Plage (0 à 500)|
|---|---|---|---|
|**Numéro de**|3193|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

#### P 4.3.4.15 Contrôleur de limite de courant Ti

Configurer le temps d’intégration du contrôleur de limite de courant. La valeur est mise à l’échelle en % du réglage nominal.

|**Valeur par défaut :**|100|**Type de paramètre :**|Plage (0 à 500)|
|---|---|---|---|
|**Numéro de**|3194|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

## 6.5.5 Protection (indice de menu 4.5)

#### P 4.5.1 Détection d’absence de phase au démarrage

Permet de détecter une phase moteur manquante au démarrage.

|**Valeur par défaut :**|0 (désactivé)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|6070|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

![](../_img/p0130-14.png){width=362px}

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Désactivé|Désactive la fonction.|
|1|Activée|Active cette fonction.|

#### P 4.5.2 Réponse absence de phase moteur

Sélectionner la réponse en cas d’absence de phase moteur.

|**Valeur par défaut :**|1 (Défaut)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|2348|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

![](../_img/p0130-20.png){width=701px}

<span id="page-131"></span>

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Pas de réponse|L’événement est ignoré.|
|2|Avertissement|Le variateur émet un avertissement.|
|1|Défaut|Le variateur émet un défaut et met le moteur en roue libre.|

#### P 4.5.3 Réponse moteur déconnecté

Sélectionner la réponse en cas de moteur déconnecté.

|**Valeur par défaut :**|0 (Pas de réponse)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|2349|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Pas de réponse|L’événement est ignoré.|
|2|Avertissement|Le variateur émet un avertissement.|
|1|Défaut|Le variateur émet un défaut et met le moteur en roue libre.|
|3|Vérification moteur|Le variateur vérifie si le moteur est reconnecté et reprend son|
|||fonctionnement.|

#### P 4.5.4 Réponse surtempérature ETR

Sélectionner la réponse en cas de surtempérature du moteur indiquée par le relais thermique électronique (ETR).

|**Valeur par défaut :**|0 (Pas de réponse)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|2825|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Pas de réponse|L’événement est ignoré.|
|1|Info|L’événement est enregistré dans le journal des événements.|
|3|Avertissement|Le variateur émet un avertissement.|
|9|Défaut, rampe vers roue libre|Émet un défaut, décélère et se met en roue libre.|
|10|Défaut|Le variateur émet un défaut et met le moteur en roue libre.|

#### P 4.5.5 Entrée thermistance moteur

Sélectionner une entrée pour le retour de thermistance du moteur.

<span id="page-132"></span>

##### Description des paramètres

|**Valeur par défaut :**|–|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|2839|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

#### P 4.5.6 Réponse thermistance moteur

Sélectionner la réponse à un événement de thermistance moteur.

|**Valeur par défaut :**|9 (Défaut, rampe vers roue libre)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|2846|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|3|Avertissement|Le variateur émet un avertissement.|
|9|Défaut, rampe vers roue libre|Émet un défaut, décélère et se met en roue libre.|
|10|Défaut|Le variateur émet un défaut et met le moteur en roue libre.|

#### P 4.5.7 Entrée de température moteur

Sélectionner l’entrée pour le capteur de température du moteur.

|**Valeur par défaut :**|–|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|2847|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

#### P 4.5.8 Niveau d’avertissement temp. moteur

Configurer le niveau de température pour émettre un avertissement.

|**Valeur par défaut :**|120|**Type de paramètre :**|Plage (-300 à 300)|
|---|---|---|---|
|**Numéro de**|2848|**Unité :**|°C|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

#### P 4.5.9 Niveau de défaut temp. moteur

Configurer le niveau de température pour émettre un défaut. La réponse est rampe de décélération et roue libre.

|**Valeur par défaut :**|150|**Type de paramètre :**|Plage (-300 à 300)|
|---|---|---|---|
|**Numéro de**|2919|**Unité :**|°C|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

<span id="page-133"></span>

#### P 4.5.10 Perte de synchronisation moteur

Sélectionnez la réponse du variateur en cas de perte de la synchronisation entre le moteur et le variateur. Ceci est valable uniquement en cas d’utilisation d’un aimant permanent ou d’un moteur à réluctance.

|**Valeur par défaut :**|3 (Avertissement)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|2922|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Désactiver|La détection de perte de synchronisation est désactivée.|
|1|Défaut|Le variateur émet un défaut si cet événement se produit.|
|3|Avertissement|Le variateur émettra un avertissement si cet événement se<br>produit.|

#### P 4.5.11 Temps de réessai de vérification présence du moteur

Utilisé en combinaison avec Vérification du moteur comme réponse Moteur déconnecté. Définit le temps de réessai de vérification présence du moteur. Si le réessai de vérification échoue, une occurrence Moteur déconnecté est émise. Lorsqu’il est réglé sur zéro, il continue à vérifier la présence d’un moteur connecté à intervalles de temps réguliers.

|**Valeur par défaut :**|–|**Type de paramètre :**|Plage (0 à 5)|
|---|---|---|---|
|**Numéro de**|2350|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|
