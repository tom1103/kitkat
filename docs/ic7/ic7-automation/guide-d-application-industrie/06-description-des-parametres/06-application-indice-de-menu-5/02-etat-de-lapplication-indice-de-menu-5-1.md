# 6.6.2 État de l’application (indice de menu 5.1)

### P 5.1.1 Mot d’état du contrôle moteur

Affiche le mot d’état du contrôle moteur.

|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (\* à \*)|
|---|---|---|---|
|**Numéro de**|1714|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|WORD|**Type d’accès :**|Lecture seule|

### P 5.1.2 Mot d’état du contrôle moteur prêt

Indique le mot d’état prêt du contrôle moteur. Tous les bits d’état doivent être à 1 avant que le variateur ne soit prêt.

|**Valeur par défaut :**<br>NA<br>**Type de paramètre :**<br>Plage (\* à \*)|
|---|

<span id="page-134"></span>

|**Numéro de**|1716|**Unité :**|–|
|---|---|---|---|
|**paramètre :**||||
|**Type de données :**|WORD|**Type d’accès :**|Lecture seule|

### P 5.1.3 Mot d’état des régulateurs des limites du moteur

Indique l’état actuel du mot d’état du contrôleur de limites du moteur. Le mot d’état indique si un contrôleur de limite est actif.

|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (\* à \*)|
|---|---|---|---|
|**Numéro de**|1715|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|WORD|**Type d’accès :**|Lecture seule|

### P 5.1.5 Mot d’état défaut 1

Affiche le mot d’état pour le défaut 1.

|**Valeur par défaut :**|–|**Type de paramètre :**|Plage (\* à \*)|
|---|---|---|---|
|**Numéro de**|6203|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|DWORD|**Type d’accès :**|–|

### P 5.1.8 Mot d’état avertissement 1

Affiche le mot d’état d’avertissement 1.

|**Valeur par défaut :**|–|**Type de paramètre :**|Plage (\* à \*)|
|---|---|---|---|
|**Numéro de**|6205|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|DWORD|**Type d’accès :**|–|

### P 5.1.13 Mot d’état de l’application

Affiche le mot d’état spécifique à l’application.

|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (\* à \*)|
|---|---|---|---|
|**Numéro de**|1608|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|WORD|**Type d’accès :**|Lecture seule|

### P 5.1.32 État logique

Indique l’état actif actuel dans la logique.

|**Valeur par défaut :**|NA|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|21094|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

<span id="page-135"></span>

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Aucun état|Aucun état actif.|
|1|État 1|État 1 actif.|
|2|État 2|État 2 actif.|
|3|État 3|État 3 actif.|
|4|État 4|État 4 actif.|
|5|État 5|État 5 actif.|

### P 5.1.33 Durée dans l’état actuel

Indique la durée pendant laquelle l’état actuel de la logique a été actif.

|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (\* à \*)|
|---|---|---|---|
|**Numéro de**|21095|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|
