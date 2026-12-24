# 7.9 E/S (indice de menu 9)

## 7.9.1 E/S (indice de menu 9.3)

### 7.9.1.1 État des E/S (indice de menu 9.3)

#### P 9.3.1 État des entrées digitales

Afficher l’état réel des entrées digitales. La valeur doit être analysée à l’aide du type binaire. 0=aucun signal, 1=signal connecté. Du côté droit vers la gauche, les bits 0, 2, 3, 4, 5 représentent respectivement DI 18, 17, 15, 14, 13.

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0-4095)|
|---|---|---|---|
|**Numéro de**|1660|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture|

![](../../_img/p0215-08.png){width=720px}

<span id="page-216"></span>

Voici les descriptions des bits.

|**Numéro de bit**|**Description des bits**|
|---|---|
|bit 0|Borne d’entrée digitale 18|
|bit 2|Borne d’entrée digitale 17|
|Bit 3|Borne d’entrée digitale 15|
|Bit 4|Borne d’entrée digitale 14|
|Bit 5|Borne d’entrée digitale 13|

#### P 9.3.2 État des sorties digitales

Afficher la valeur binaire de toutes les sorties digitales. (0=sortie basse, 1=sortie haute, « _ »=pas de configuration de sortie digitale). Du côté droit vers la gauche, le bit 3 représente DO 15.

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0-63)|
|---|---|---|---|
|**Numéro de**|1666|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture|

Voici les descriptions des bits.

|**Numéro de bit**|**Description des bits**|
|---|---|
|Bit 3|Borne de sortie digitale 15|

#### P 9.3.3 Sortie ANA T31 [mA]

Afficher la valeur réelle en mA sur la sortie 31. La valeur affichée dépend de la sélection effectuée aux paramètres P 9.5.1.1 Mode T31 et P

### 9.5.1.2 Sortie ANA T31.

|**Valeur par défaut :**|0,00|**Type de paramètre :**|Plage (0,00-20,00)|
|---|---|---|---|
|**Numéro de**|1665|**Unité :**|mA|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture|

#### P 9.3.4 Réglage T33

Afficher le réglage de la borne d’entrée 33 (courant ou tension).

|**Valeur par défaut :**|1 [Mode tension]|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|1661|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture|

Voici les sélections pour le paramètre.

|**Numéro de sélection**|**Nom de la sélection**|
|---|---|
|0|Mode courant|
|1|Mode tension|

#### P 9.3.5 Sortie ANA T33

<span id="page-217"></span>

Afficher l’entrée réelle sur l’entrée analogique 33.

|**Valeur par défaut :**|1,00|**Type de paramètre :**|Plage (0,00-20,00)|
|---|---|---|---|
|**Numéro de**|1662|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture|

#### P 9.3.6 Réglage T34

Afficher le réglage de la borne d’entrée 34 (courant ou tension).

|**Valeur par défaut :**|1 [Mode tension]|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|1663|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture|

Voici les sélections pour le paramètre.

|**Numéro de sélection**|**Nom de la sélection**|
|---|---|
|0|Mode courant|
|1|Mode tension|

#### P 9.3.7 Entrée ANA T34

Afficher l’entrée réelle sur l’entrée analogique 34 (courant ou tension).

|**Valeur par défaut :**|1,00|**Type de paramètre :**|Plage (0,00-20,00)|
|---|---|---|---|
|**Numéro de**|1664|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture|

#### P 9.3.8 Entrée impulsions T18 [Hz]

Afficher la valeur réelle de la fréquence appliquée sur la borne 18 comme entrée impulsionnelle.

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0-130000)|
|---|---|---|---|
|**Numéro de**|1668|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|int32|**Type d’accès :**|Lecture|

#### P 9.3.9 Sortie impulsions T15 [Hz]

Afficher la valeur réelle des impulsions appliquées à la borne 15 en mode sortie digitale.

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0-40000)|
|---|---|---|---|
|**Numéro de**|1669|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|int32|**Type d’accès :**|Lecture|

#### P 9.3.10 Sortie relais

<span id="page-218"></span>

Afficher l’état des sorties relais. La valeur doit être analysée à l’aide du type binaire. (0=OFF, 1=ON) De la droite à la gauche, le bit 4 correspond à la sortie relais 1.

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0-31)|
|---|---|---|---|
|**Numéro de**|1671|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture|
