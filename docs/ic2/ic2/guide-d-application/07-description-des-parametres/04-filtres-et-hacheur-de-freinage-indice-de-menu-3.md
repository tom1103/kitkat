# 7.4 Filtres et hacheur de freinage (indice de menu 3)

## 7.4.1 État (indice de menu 3.1)

#### P 3.1.1 Énergie de freinage

Indiquer la puissance de freinage transmise à une résistance de freinage externe. La puissance moyenne est calculée sur une base moyenne pour les 120 dernières secondes.

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0,000-10000,000)|
|---|---|---|---|
|**Numéro de**|1633|**Unité :**|kW|
|**paramètre :**||||
|**Type de données :**|uint32|**Type d’accès :**|Lecture|

## 7.4.2 Hacheur de freinage (indice de menu 3.2)

#### P 3.2.1 Activer hacheur de freinage

Sélectionner méthode dissipation énergie freinage excédentaire.

|**Valeur par défaut :**|0 [Inactif]|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|215|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

|**Numéro de sélection**|**Nom de la sélection**|
|---|---|
|0|Désactiver|
|1|Activer|

#### P 3.2.2 Réduction de la tension du hacheur de freinage

Ce paramètre peut réduire la tension CC à laquelle la résistance de freinage est active. Il est uniquement valide pour l’unité T4.

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (dépend de la taille)|
|---|---|---|---|
|**Numéro de**|214|**Unité :**|V|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture/écriture|

## 7.4.3 Résistance de freinage (indice de menu 3.3)

#### P 3.3.2 Valeur de résistance de freinage

Régler la valeur de la résistance de freinage en Ω. Cette valeur est utilisée pour surveiller l’alimentation de la résistance de freinage. P 3.3.2 Valeur de résistance de freinage est seulement actif dans des variateurs de fréquence avec module de freinage dynamique. Utiliser ce paramètre pour des valeurs sans décimale.

|**Valeur par défaut :**<br>Dépend de la taille|**Type de paramètre :**|Plage (dépend de la taille)|
|---|---|---|

<span id="page-119"></span>

|**Numéro de**|211|**Unité :**|Ω|
|---|---|---|---|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture/écriture|

#### P 3.3.3 Limite puissance résistance freinage

Régler la limite de surveillance de la puissance de freinage transmise à la résistance. Ce paramètre est actif uniquement dans des variateurs avec module de freinage dynamique.

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (0,001–2000)|
|---|---|---|---|
|**Numéro de**|212|**Unité :**|kW|
|**paramètre :**||||
|**Type de données :**|uint32|**Type d’accès :**|Lecture/écriture|

La formule suivante peut être utilisée pour calculer la valeur du P 3.3.3 Limite puissance de freinage.

Voici les éléments de la formule :

- Pfr, moy est la puissance moyenne dissipée dans la résistance de freinage.

- Rfr est la valeur de la résistance de freinage.

- tfr est le temps de freinage actif sur une période de 120 s, Tfr.

- Ufr est la tension CC à laquelle la résistance de freinage est active.

Pour les unités T4, la tension CC est de 770 V, valeur qui peut être réduite au P 3.2.2 Réduction de la tension du hacheur de freinage.

**REMARQUE**

Si Rfr est inconnue ou si Tfr est différent de 120 s, l’approche pratique consiste à exécuter l’application de freinage, à lire le P 3.1.1 Énergie de freinage, puis à saisir cette valeur + 20 % au P 3.3.3 Limite puissance résistance freinage.

La sélection d’une valeur faible réduit les pertes d’énergie dans le moteur, mais elle peut également réduire la résistance aux changements soudains de charge. P 4.4.1.3 Caract. couple doit être réglé sur AEO.
