# 6.6.4 Charge (indice de menu 5.3)

## 6.6.4.1 État de la charge (indice de menu 5.3.1)

### P 5.3.1.1 État de l’estimation de l’inertie

Indique l’état de la procédure d’estimation de l’inertie. 0 = Inactif, 1 = En cours, 2 = Terminé correctement, 3 = Terminé incorrectement.

|**Valeur par défaut :**|NA|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|666|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture seule|

![](../../_img/p0147-09.png){width=362px}

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Inactif||
|1|En cours||
|2|Effectués correctement||
|3|Terminé de façon incorrecte||

## 6.6.4.2 Inertie (indice de menu 5.3.2)

### P 5.3.2.1 Mode estimation de l’inertie

Configurer le mode pour l’estimation de l’inertie.

|**Valeur par défaut :**|0 (Inactif)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|668|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/Écriture conditionnelle|

<span id="page-148"></span>

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Off|Cette caractéristique est désactivée.|
|1|Sans profil de charge|La commande de démarrage suivante lance une séquence de|
|||test – Sans charge dépendante de la vitesse.|
|2|Avec profil de charge|La commande de démarrage suivante lance une séquence de|
|||test – Avec charge dépendante de la vitesse.|

### P 5.3.2.2 Temporisation estimation de l’inertie

Configurer le temps avant qu’un message d’événement ne soit généré si l’estimation de l’inertie ne peut pas être finalisée.

|**Valeur par défaut :**|900|**Type de paramètre :**|Plage (120 à 1800)|
|---|---|---|---|
|**Numéro de**|669|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### P 5.3.2.3 Inertie du système

Configurer l’inertie du système.

|**Valeur par défaut :**|–|**Type de paramètre :**|Plage (0 à 10000)|
|---|---|---|---|
|**Numéro de**|667|**Unité :**|kgm²|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

## 6.6.4.3 Couple et AEO (indice de menu 5.3.3)

### P 5.3.3.1 Caractéristique de couple

Sélectionner les caractéristiques de couple correspondant aux besoins de l’application.

|**Valeur par défaut :**|0 (Couple constant (CT))|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|2809|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Couple constant (CT)|Généralement utilisé pour les applications où une charge élevée<br>est présente sur toute la plage de vitesse.|
|1|Couple variable (VT)|Généralement utilisé avec des charges quadratiques comme les<br>ventilateurs et les pompes centrifuges.|
|2|Optimisation automatique de l’énergie<br>(AEO)|La magnétisation du moteur est adaptée à la charge de courant.<br>Cette fonctionnalité optimise l’efficacité énergétique, mais réduit<br>la dynamique de changements de couple.|

### P 5.3.3.2 Vitesse minimale AEO

Configurer la vitesse à partir de laquelle l’optimisation automatique de l’énergie (AEO) est active.

<span id="page-149"></span>

|**Valeur par défaut :**|10|**Type de paramètre :**|Plage (0 à 2000)|
|---|---|---|---|
|**Numéro de**|2810|**Unité :**|Hz|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### P 5.3.3.3 Magnétisation minimale AEO

Configurer le courant de magnétisation minimale utilisé par la fonction AEO (optimisation automatique de l’énergie).

|**Valeur par défaut :**|40|**Type de paramètre :**|Plage (0 à 100)|
|---|---|---|---|
|**Numéro de**|2811|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### P 5.3.3.4 Magnétisation à vitesse nulle pour couple variable

Configurer le niveau de courant de magnétisation à vitesse nulle. Utilisé dans les réglages de couple variable (VT).

|**Valeur par défaut :**|66|**Type de paramètre :**|Plage (40 à 90)|
|---|---|---|---|
|**Numéro de**|8020|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|
