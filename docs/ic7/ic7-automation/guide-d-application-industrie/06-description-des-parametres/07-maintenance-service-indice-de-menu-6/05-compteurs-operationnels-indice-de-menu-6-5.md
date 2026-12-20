# 6.7.5 Compteurs opérationnels (indice de menu 6.5)

### P 6.5.1 Temps de fonctionnement de l’unité de contrôle

Indique la durée de fonctionnement totale de l’unité de contrôle.

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0 à 4294967295)|
|---|---|---|---|
|**Numéro de**|2000|**Unité :**|h|
|**paramètre :**||||
|**Type de données :**|UDINT|**Type d’accès :**|Lecture seule|

### P 6.5.2 Temps de fonctionnement du module de puissance

Indique la durée totale de fonctionnement du module de puissance. Le compteur s’incrémente uniquement si le bus CC est alimenté.

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0 à 4294967295)|
|---|---|---|---|
|**Numéro de**|2001|**Unité :**|h|
|**paramètre :**||||
|**Type de données :**|UDINT|**Type d’accès :**|Lecture seule|

### P 6.5.3 Consommation d’énergie

Indique l’énergie consommée.

|**Valeur par défaut :**<br>0|**Type de paramètre :**|Plage (0 à|
|---|---|---|
|||18446744073709600000)|

<span id="page-277"></span>

|**Numéro de**|2002|**Unité :**|kWh|
|---|---|---|---|
|**paramètre :**||||
|**Type de données :**|ULINT|**Type d’accès :**|Lecture seule|
|**6.5.4 Défauts de t**<br>ndique le nombre tot<br>**Valeur par défaut :**|**erre**<br>al de défauts de terre.<br>0|**Type de paramètre :**|Plage (0 à 50000)|
|**Numéro de**|2004|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture seule|

### P 6.5.4 Défauts de terre

Indique le nombre total de défauts de terre.

### P 6.5.5 Défauts surtension

Indique le nombre total de défauts de surtension.

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0 à 50000)|
|---|---|---|---|
|**Numéro de**|2005|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture seule|

### P 6.5.6 Défauts de surcourant

Indique le nombre total de défauts de surcourant.

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0 à 50000)|
|---|---|---|---|
|**Numéro de**|2006|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture seule|

### P 6.5.7 Défauts court-circuit

Indique le nombre total de défauts de court-circuit.

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0 à 50000)|
|---|---|---|---|
|**Numéro de**|2007|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture seule|

### P 6.5.8 Nbr. de démarrages

Indique le nombre de démarrages du moteur.

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0 à 4294967295)|
|---|---|---|---|
|**Numéro de**|2008|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UDINT|**Type d’accès :**|Lecture seule|

### P 6.5.9 Heures de fonctionnement actif

Indique le nombre total d’heures de fonctionnement actif du moteur.

<span id="page-278"></span>

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0 à 4294967295)|
|---|---|---|---|
|**Numéro de**|2009|**Unité :**|h|
|**paramètre :**||||
|**Type de données :**|UDINT|**Type d’accès :**|Lecture seule|

### P 6.5.10 Fonctionnement du moteur en dessous de 10°Hz

Indique le nombre d’heures de fonctionnement en dessous de la fréquence de sortie de 10 Hz. Un fonctionnement à faible vitesse à pleine charge risque de diminuer la durée de vie du moteur.

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0 à 4294967295)|
|---|---|---|---|
|**Numéro de**|2010|**Unité :**|h|
|**paramètre :**||||
|**Type de données :**|UDINT|**Type d’accès :**|Lecture seule|
