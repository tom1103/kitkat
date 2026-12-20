# 6.6.12 Marche par à-coups (indice de menu 5.11)

### P 5.11.1 Mode marche par à-coups

Sélectionner le mode marche par à-coups. La marche par à-coups est utilisée pour faire fonctionner le moteur pendant des périodes avec une référence de marche par à-coups spécifique.

|**Valeur par défaut :**|1 (Mode Jogging)|**Type de paramètre :**<br>Sélection|
|---|---|---|
|**Numéro de**<br>**paramètre :**|1081|**Unité :**<br>–|
|**Type de données :**|UINT|**Type d’accès :**<br>Lecture/écriture|
|oici les sélections po<br>**Numéro de**<br>**sélection**|ur le paramètre.<br>**Nom de la sélection**|**Description de la sélection**|
|0|Mode ralentissement|Réduire la vitesse à la vitesse de marche par à-coups. En cas<br>d’activation de la marche par à-coups dans ce mode, la vitesse du<br>moteur est limitée à la référence correspondante dans la même<br>direction que la référence.|
|1|Mode Jogging|Le jogging démarrera le variateur et fonctionnera à la vitesse de<br>marche par à-coups définie. Le jogging sera ignoré si le variateur<br>est déjà en marche ou si l’arrêt ou la marche en roue libre sont<br>activés.|
|2|Mode Ignorer|Le mode Ignorer permet de remplacer la référence par la référence<br>définie comme vitesse de marche par à-coups.|

Voici les sélections pour le paramètre.

### P 5.11.2 Activer l’entrée de marche par à-coups

Sélectionner une borne pour activer la marche par à-coups.

|**Valeur par défaut :**<br>–|**Type de paramètre :**|Sélection|
|---|---|---|
|**Numéro de**<br>1080|**Unité :**|–|
|**paramètre :**|||
|**Type de données :**<br>UINT|**Type d’accès :**|Lecture/écriture|

### P 5.11.3 Temps de rampe marche par à-coups

Configurer le temps de rampe pour la marche par à-coups.

|**Valeur par défaut :**<br>10|**Type de paramètre :**|Plage (0.01 à 3600)|
|---|---|---|

<span id="page-241"></span>

|**Numéro de**|1083|**Unité :**|s|
|---|---|---|---|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|
|**5.11.4 Référence**<br>onfigurer la référenc<br>**Valeur par défaut :**|**de marche par à-coups 1**<br>e 1 pour la marche par à-coups.<br>15|**Type de paramètre :**|Plage (-1000 à 1000)|
|**Numéro de**|1082|**Unité :**|Hz|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### P 5.11.4 Référence de marche par à-coups 1

Configurer la référence 1 pour la marche par à-coups.

### P 5.11.5 Entrée activation marche par à-coups 1

Sélectionner la borne à utiliser pour la marche par à-coups avec la référence 1. L’entrée Activer la marche par à-coups doit être active.

|**Valeur par défaut :**<br>–|**Type de paramètre :**|Sélection|
|---|---|---|
|**Numéro de**<br>1084|**Unité :**|–|
|**paramètre :**|||
|**Type de données :**<br>UINT|**Type d’accès :**|Lecture/écriture|

### P 5.11.6 Référence de marche par à-coups 2

Configurer la référence 2 pour la marche par à-coups.

|**Valeur par défaut :**|-15|**Type de paramètre :**|Plage (-1000 à 1000)|
|---|---|---|---|
|**Numéro de**|1085|**Unité :**|Hz|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### P 5.11.7 Entrée activation marche par à-coups 2

Sélectionner la borne à utiliser pour la marche par à-coups avec la référence 2. L’entrée Activer la marche par à-coups doit être active.

|**Valeur par défaut :**<br>–|**Type de paramètre :**|Sélection|
|---|---|---|
|**Numéro de**<br>1086|**Unité :**|–|
|**paramètre :**|||
|**Type de données :**<br>UINT|**Type d’accès :**|Lecture/écriture|

### P 5.11.8 Sortie marche par à-coups active

Sélectionner la borne de sortie ou le bit d’état indiquant que la marche par à-coups est active.

|**Valeur par défaut :**<br>–|**Type de paramètre :**|Sélection|
|---|---|---|
|**Numéro de**<br>1087|**Unité :**|–|
|**paramètre :**|||
|**Type de données :**<br>UINT|**Type d’accès :**|Lecture/écriture|

<span id="page-242"></span>
