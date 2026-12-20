# 6.6.9.3 Contrôleur de vitesse (indice de menu 5.8.2)

## 6.6.9.3.1 Réglages de base (indice de menu 5.8.2.1)

P 5.8.2.1.1 Type de contrôleur de vitesse

Sélectionner le type de contrôleur de vitesse.

|**Valeur par défaut :**|1 (Contrôleur PI)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|5005|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/Écriture conditionnelle|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Contrôleur P|Sélectionner le contrôleur P (contrôle proportionnel).|
|1|Contrôleur PI|Sélectionner le contrôleur PI (contrôle proportionnel et|
|||d’intégration).|

P 5.8.2.1.2 Contrôleur de vitesse FVC+ Kp

Configurer le gain proportionnel du contrôleur de vitesse.

|**Valeur par défaut :**|15|**Type de paramètre :**|Plage (0 à 1000)|
|---|---|---|---|
|**Numéro de**|4020|**Unité :**|PourCentParHertz|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

P 5.8.2.1.3 Contrôleur de vitesse FVC+ Ti

Configurer le temps d’intégration du contrôleur de vitesse.

|**Valeur par défaut :**|0,1|**Type de paramètre :**|Plage (0 à 100)|
|---|---|---|---|
|**Numéro de**|4021|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

P 5.8.2.1.4 Gain d’anticipation d’accélération

Configurer le gain d’anticipation d’accélération. Cette option contourne le contrôleur de vitesse en ajoutant une référence de couple basée sur l’accélération demandée et l’inertie du système. Améliore le suivi des changements de référence de vitesse.

|**Valeur par défaut :**|–|**Type de paramètre :**|Plage (0 à 10000)|
|---|---|---|---|
|**Numéro de**|4022|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

P 5.8.2.1.5 Cste temps filtre d’anticipation d’accélération

Configurer la constante de temps de filtrage de l’anticipation d’accélération.

|**Valeur par défaut :**<br>–|**Type de paramètre :**|Plage (0.00 à 1000000.00)|
|---|---|---|

<span id="page-188"></span>

|**Numéro de**|4039|**Unité :**|ms|
|---|---|---|---|
|**paramètre :**||||
|**Type de données :**<br>5.8.2.1.7 Contrôle<br>onfigurer le gain pro|REAL<br>ur de vitesse VVC+ Kp<br>portionnel du contrôleur de vitesse.|**Type d’accès :**|Lecture/écriture|
|**Valeur par défaut :**|0.015|**Type de paramètre :**|Plage (0 à 1)|
|**Numéro de**|4080|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

P 5.8.2.1.7 Contrôleur de vitesse VVC+ Kp

Configurer le gain proportionnel du contrôleur de vitesse.

P 5.8.2.1.8 Contrôleur de vitesse VVC+ Ti

Configurer le temps d’intégration du contrôleur de vitesse.

|**Valeur par défaut :**|0.008|**Type de paramètre :**|Plage (0,001 à 20)|
|---|---|---|---|
|**Numéro de**|4081|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

## 6.6.9.3.2 Réglages avancés (indice de menu 5.8.2.2)

P 5.8.2.2.1 Gain de friction virtuelle

Configurer le gain de friction virtuelle, en ajoutant une friction à la boucle de commande de vitesse pour augmenter l’amortissement et la stabilité. Il est automatiquement ajusté lorsque l’inertie du système est modifiée et que le paramètre « 5.8.11.1 Réglage automatique du contrôleur de vitesse » est actif.

|**Valeur par défaut :**|–|**Type de paramètre :**|Plage (0 à 10000)|
|---|---|---|---|
|**Numéro de**|4549|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### P 5.8.2.2.2 Contrôleur vitesse faible

Active le contrôleur vitesse faible. Il doit être actif si une réponse de couple rapide est nécessaire à des références de vitesse faibles.

|**Valeur par défaut :**|Faux|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|4070|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|BOOL|**Type d’accès :**|Lecture/écriture|

![](../../../_img/p0188-15.png){width=362px}

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Désactivé|Désactive la fonction.|
|1|Activée|Active cette fonction.|

P 5.8.2.2.3 Gain du contrôleur vitesse faible

<span id="page-189"></span>

Configurer la partie proportionnelle du contrôleur vitesse faible. Une valeur plus élevée entraîne une dynamique plus élevée.

|**Valeur par défaut :**|50|**Type de paramètre :**|Plage (0 à 1000)|
|---|---|---|---|
|**Numéro de**|4071|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### P 5.8.2.2.4 Ratio Kp à vitesse faible

Configurer le rapport de gain pour la partie proportionnelle du contrôleur de vitesse à des fréquences inférieures à la valeur définie dans « 5.8.2.2.5 Adaptation Kp vitesse faible ».

|**Valeur par défaut :**|100|**Type de paramètre :**|Plage (1 à 1000)|
|---|---|---|---|
|**Numéro de**|4072|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### P 5.8.2.2.5 Adaptation Kp vitesse faible

Configurer la vitesse en dessous de laquelle le gain proportionnel du contrôleur de vitesse utilise pleinement la valeur définie dans « 5.8.2.2.4 Rapport Kp à vitesse faible ».

|**Valeur par défaut :**|–|**Type de paramètre :**|Plage (0 à 10000)|
|---|---|---|---|
|**Numéro de**|4073|**Unité :**|Hz|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### P 5.8.2.2.6 Adaptation Kp haute vitesse

Configurer la vitesse au-dessus de laquelle le gain proportionnel du contrôleur de vitesse utilise pleinement la valeur définie dans « 5.8.2.1.2 Contrôleur de vitesse FVC+ Kp».

|**Valeur par défaut :**<br>–|**Type de paramètre :**|Plage (0 à 10000)|
|---|---|---|
|**Numéro de**<br>4074|**Unité :**|Hz|
|**paramètre :**|||
|**Type de données :**<br>REAL|**Type d’accès :**|Lecture/écriture|

### P 5.8.2.2.7 Ratio Kp à couple faible

Configurer le rapport de gain pour la partie proportionnelle du contrôleur de vitesse à un niveau de couple inférieur à la limite inférieure de couple.

|**Valeur par défaut :**|100|**Type de paramètre :**|Plage (1 à 1000)|
|---|---|---|---|
|**Numéro de**|4075|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### P 5.8.2.2.8 Adaptation Kp couple faible

Configurer le niveau de couple en dessous duquel le gain proportionnel du contrôleur de vitesse utilise pleinement la valeur définie dans « 5.8.2.2.7 Rapport Kp à couple faible ».

|**Valeur par défaut :**<br>–|**Type de paramètre :**<br>Plage (0 à 1000)|
|---|---|

<span id="page-190"></span>

|**Numéro de**|4077|**Unité :**|%|
|---|---|---|---|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### P 5.8.2.2.9 Adaptation Kp Couple élevé

Configurer le niveau de couple au-dessus duquel le gain proportionnel du contrôleur de vitesse utilise pleinement la valeur définie dans « 5.8.2.1.2 Contrôleur de vitesse FVC+ Kp ».

|**Valeur par défaut :**|–|**Type de paramètre :**|Plage (0 à 1000)|
|---|---|---|---|
|**Numéro de**|4078|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### P 5.8.2.2.10 Adaptation Kp min. à flux faible

Configurer le rapport de gain pour la partie proportionnelle, si le flux est réduit par l’affaiblissement du champ ou l’optimisation automatique de l’énergie (AEO).

|**Valeur par défaut :**|40|**Type de paramètre :**|Plage (0 à 100)|
|---|---|---|---|
|**Numéro de**|4079|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### P 5.8.2.2.11 Gain d’amortissement vitesse nulle

Configurer le gain d’amortissement à vitesse nulle. Cela atténue les fluctuations de vitesse lorsque la référence de vitesse est 0.

|**Valeur par défaut :**|100|**Type de paramètre :**|Plage (0 à 1000)|
|---|---|---|---|
|**Numéro de**|5434|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### P 5.8.2.2.12 Anticipation de couple supplémentaire

Active l’anticipation de couple supplémentaire à l’aide de la chaîne de référence de couple. Un couple supplémentaire peut être ajouté à la sortie du contrôleur de vitesse à l’aide de la référence de couple normale.

|**Valeur par défaut :**|Faux|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|5020|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|BOOL|**Type d’accès :**|Lecture/écriture|

![](../../../_img/p0190-15.png){width=362px}

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Désactivé|Désactive la fonction.|
|1|Activée|Active cette fonction.|
