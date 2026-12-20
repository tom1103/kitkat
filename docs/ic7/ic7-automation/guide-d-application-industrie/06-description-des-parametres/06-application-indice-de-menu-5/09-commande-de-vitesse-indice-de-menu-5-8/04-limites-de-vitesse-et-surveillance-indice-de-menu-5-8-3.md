# 6.6.9.4 Limites de vitesse et surveillance (indice de menu 5.8.3)

## P 5.8.3.1 Vitesse limite positive

<span id="page-191"></span>

Configurer la vitesse limite pour le sens positif.

|**Valeur par défaut :**|50|**Type de paramètre :**|Plage (0 à \*)|
|---|---|---|---|
|**Numéro de**|1729|**Unité :**|Hz|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

## P 5.8.3.2 Vitesse limite négative

Configurer la vitesse limite pour le sens négatif.

|**Valeur par défaut :**|-50|**Type de paramètre :**|Plage (\* à 0)|
|---|---|---|---|
|**Numéro de**|1728|**Unité :**|Hz|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

## P 5.8.3.3 Vitesse limite minimale

Configurer la vitesse minimale pour le sens positif et négatif.

|**Valeur par défaut :**<br>–|**Type de paramètre :**|Plage (\* à \*)|
|---|---|---|
|**Numéro de**<br>1722|**Unité :**|Hz|
|**paramètre :**|||
|**Type de données :**<br>REAL|**Type d’accès :**|Lecture/écriture|

## P 5.8.3.4 Avertissement vitesse élevée

Configurer la valeur de vitesse qui déclenche l’avertissement de vitesse élevée. Activation au bout d’1 s.

|**Valeur par défaut :**|1100|**Type de paramètre :**|Plage (0 à 1100)|
|---|---|---|---|
|**Numéro de**|1200|**Unité :**|Hz|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

## P 5.8.3.5 Défaut vitesse élevée

Configurer la valeur de la vitesse qui déclenche le défaut vitesse élevée après une temporisation.

|**Valeur par défaut :**|1100|**Type de paramètre :**|Plage (0 à 1100)|
|---|---|---|---|
|**Numéro de**|1201|**Unité :**|Hz|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

## P 5.8.3.6 Temporisation défaut vitesse élevée

Configurer la temporisation à respecter pour émettre un défaut est émis si la vitesse définie pour le défaut de vitesse élevée est dépassée.

|**Valeur par défaut :**|10|**Type de paramètre :**|Plage (0 à 360)|
|---|---|---|---|
|**Numéro de**|1202|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|UDINT|**Type d’accès :**|Lecture/écriture|

<span id="page-192"></span>

## P 5.8.3.7 Défaut vitesse de démarrage

Configurer la vitesse à atteindre dans la temporisation après le démarrage. Dans le cas contraire, un défaut est émis.

|**Valeur par défaut :**|–|**Type de paramètre :**|Plage (0 à 1100)|
|---|---|---|---|
|**Numéro de**|1203|**Unité :**|Hz|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

## P 5.8.3.8 Temporisation défaut vitesse de démarrage

Configurer le temps au bout duquel un défaut est généré si la valeur par défaut de la vitesse de démarrage n’est pas atteinte.

|**Valeur par défaut :**|20|**Type de paramètre :**|Plage (0 à 360)|
|---|---|---|---|
|**Numéro de**|1204|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|UDINT|**Type d’accès :**|Lecture/écriture|

## P 5.8.3.9 Défaut vitesse faible

Configurer la valeur de vitesse qui déclenche le défaut vitesse faible après une temporisation.

|**Valeur par défaut :**|–|**Type de paramètre :**|Plage (0 à 10000)|
|---|---|---|---|
|**Numéro de**|1205|**Unité :**|Hz|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

## P 5.8.3.10 Temporisation défaut vitesse faible

Configurer la temporisation à respecter avant d’émettre un défaut si la vitesse descend en dessous du niveau défini pour le défaut vitesse faible.

|**Valeur par défaut :**|20|**Type de paramètre :**|Plage (0 à 360)|
|---|---|---|---|
|**Numéro de**|1206|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|UDINT|**Type d’accès :**|Lecture/écriture|
