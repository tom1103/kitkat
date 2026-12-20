# 6.7.4 Events (indice de menu 6.4)

## 6.7.4.1 Simulation d’événement (indice de menu 6.4.3)

### P 6.4.3.1 Simulation d’événement

Sélectionner une réponse pour déclencher un événement simulé.

|**Valeur par défaut :**|0 (Aucune action)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|1400|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

![](../../_img/p0274-14.png){width=362px}

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Aucune action|Aucun événement ne se déclenche.|
|1|Réponse 1|Activer la réponse d’événement 1.|
|2|Réponse 2|Activer la réponse d’événement 2.|
|3|Réponse 3|Activer la réponse d’événement 3.|
|4|Réponse 4|Activer la réponse d’événement 4.|
|5|Réponse 5|Activer la réponse d’événement 5.|
|6|Réponse 6|Activer la réponse d’événement 6.|
|7|Réponse 7|Activer la réponse d’événement 7.|
|8|Réponse 8|Activer la réponse d’événement 8.|
|9|Réponse 9|Activer la réponse d’événement 9.|
|10|Réponse 10|Activer la réponse d’événement 10.|

### P 6.4.3.2 Simulation d'événement persistant

<span id="page-275"></span>

Sélectionner une réaction pour déclencher un événement simulé persistant. Remettre à 0 pour permettre une réinitialisation.

|**Valeur par défaut :**|0 (Aucune action)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|1401|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

![](../../_img/p0275-04.png){width=362px}

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Aucune action|Aucun événement ne se déclenche.|
|1|Réponse 1|Activer la réponse d’événement 1.|
|2|Réponse 2|Activer la réponse d’événement 2.|
|3|Réponse 3|Activer la réponse d’événement 3.|
|4|Réponse 4|Activer la réponse d’événement 4.|
|5|Réponse 5|Activer la réponse d’événement 5.|
|6|Réponse 6|Activer la réponse d’événement 6.|
|7|Réponse 7|Activer la réponse d’événement 7.|
|8|Réponse 8|Activer la réponse d’événement 8.|
|9|Réponse 9|Activer la réponse d’événement 9.|
|10|Réponse 10|Activer la réponse d’événement 10.|

### P 6.4.3.3 Simuler numéro d’événement

Configurer le numéro de l’événement à simuler.

|**Valeur par défaut :**|5260|**Type de paramètre :**|Plage (0 à 65535)|
|---|---|---|---|
|**Numéro de**<br>**paramètre :**|1402|**Unité :**|–|
|**Type de données :**<br>.7.4.2**Reset auto**<br>**6.4.4.1 Reset auto**<br>ctiver le reset autom|UINT<br>**matique (indice de menu 6.4.4)**<br>**matique**<br>atique des défauts.|**Type d’accès :**|Lecture/écriture|
|**Valeur par défaut :**|Faux|**Type de paramètre :**|Sélection|
|**Numéro de**<br>**paramètre :**|1405|**Unité :**|–|
|**Type de données :**|BOOL|**Type d’accès :**|Lecture/écriture|

## 6.7.4.2 Reset automatique (indice de menu 6.4.4)

### P 6.4.4.1 Reset automatique

Activer le reset automatique des défauts.

<span id="page-276"></span>

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Désactivé|Désactive la fonction.|
|1|Activée|Active cette fonction.|

### P 6.4.4.2 Tentatives max. de resets automatiques

Configurer le nombre maximal autorisé de reset automatique avant qu’un reset manuel ne soit nécessaire. 0 signifie que le variateur se réinitialise automatiquement à l’infini. Certains événements ne peuvent pas être réinitialisés automatiquement à cause de la protection du hardware ou par mesure de sécurité.

|**Valeur par défaut :**|3|**Type de paramètre :**|Plage (0 à 20)|
|---|---|---|---|
|**Numéro de**|1406|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

### P 6.4.4.3 Intervalle de temps pour reset automatique

Configurer l’intervalle de temps entre le moment où un événement se produit et le moment où il est automatiquement réinitialisé.

|**Valeur par défaut :**|10|**Type de paramètre :**|Plage (1 à 600)|
|---|---|---|---|
|**Numéro de**|1407|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|
