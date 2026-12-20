# 6.4 Filtres et hâcheur de freinage (indice de menu 3)

## 6.4.1 Vue d’ensemble des filtres et du hâcheur de freinage

Ce groupe de paramètres contient les paramètres de configuration, de surveillance et de commande des filtres d’entrée, des filtres de sortie, du hâcheur de freinage et des résistances de freinage.

## 6.4.2 État des filtres et du hâcheur de freinage (indice de menu 3.1)

#### P 3.1.1 Puissance de freinage

Indique la puissance dissipée dans la résistance de freinage.

|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (0.00 à \*)|
|---|---|---|---|
|**Numéro de**|2933|**Unité :**|kW|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture seule|

#### P 3.1.2 Puissance de freinage moyenne

Indique la puissance moyenne dissipée dans la résistance de freinage, calculée sur 120 s.

|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (0.00 à \*)|
|---|---|---|---|
|**Numéro de**|2934|**Unité :**|kW|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture seule|

![](../_img/p0105-21.png){width=701px}

<span id="page-106"></span>

#### P 3.1.3 Condensateur AHF connecté

Indique si le condensateur du filtre harmonique avancé (AHF) est connecté.

|**Valeur par défaut :**|NA|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|5410|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|BOOL|**Type d’accès :**|Lecture seule|

![](../_img/p0106-05.png){width=362px}

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Faux|Valeur fixe – Faux|
|1|Vrai|Valeur fixe - Vrai.|

## 6.4.3 Hacheur de freinage (indice de menu 3.2)

#### P 3.2.1 Hacheur de freinage

Sélectionner le mode de fonctionnement du hâcheur de freinage.

|**Valeur par défaut :**|0 (désactivé)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|2935|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Désactivé||
|1|Activé en marche et en roue libre|Active le hâcheur de freinage en marche et en roue libre.|
|2|Activé en mode fonctionnement<br>uniquement|Active le hâcheur de freinage en cours d’exécution.|

#### P 3.2.2 Réduction de la tension du hacheur de freinage

Configurer le niveau d’activation du hâcheur de freinage. S’il est réglé sur 0, le hâcheur de freinage est actif si la tension dépasse le niveau d’activation du contrôle de surtension. La valeur définie est soustraite du niveau d’activation du contrôle de surtension, ce qui abaisse le niveau d’activation du hâcheur de freinage.

|**Valeur par défaut :**|–|**Type de paramètre :**|Plage (0 à 50)|
|---|---|---|---|
|**Numéro de**|2938|**Unité :**|V|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

<span id="page-107"></span>

## 6.4.4 Résistance de freinage (indice de menu 3.3)

#### P 3.3.1 Test de résistance de freinage

Active le test de la résistance de freinage. Le variateur effectue un test de résistance de freinage lorsque le variateur est en roue libre. Le démarrage du variateur est interdit tant que le test n’est pas terminé.

|**Valeur par défaut :**|NA|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|430|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/Écriture conditionnelle|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Off||
|1|Activer le test du hâcheur de freinage|Exécute un test du hâcheur de freinage et de la résistance de<br>freinage pour vérifier s’ils sont opérationnels.|

#### P 3.3.2 Résistance de freinage

Configurer la valeur de la résistance de freinage.

|**Valeur par défaut :**|5|**Type de paramètre :**|Plage (\* à \*)|
|---|---|---|---|
|**Numéro de**|2936|**Unité :**|Ω|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/Écriture conditionnelle|

#### P 3.3.3 Limite puissance résistance freinage

Configurer la limite de puissance pour le freinage par résistance.

|**Valeur par défaut :**|1|**Type de paramètre :**|Plage (0 à \*)|
|---|---|---|---|
|**Numéro de**|2937|**Unité :**|kW|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

## 6.4.5 Filtre harmonique avancé (indice de menu 3.4)

#### P 3.4.1 Filtre harmonique avancé

Sélectionner si le filtre harmonique avancé est connecté au variateur.

|**Valeur par défaut :**|Faux|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|3410|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|BOOL|**Type d’accès :**|Lecture/écriture|

<span id="page-108"></span>

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Désactivé|Désactive la fonction.|
|1|Activée|Active cette fonction.|

#### P 3.4.2 Sortie déconnexion du condensateur

Sélectionner la borne de sortie destinée à la déconnexion du condensateur.

|**Valeur par défaut :**<br>–|**Type de paramètre :**|Sélection|
|---|---|---|
|**Numéro de**<br>3412|**Unité :**|–|
|**paramètre :**|||
|**Type de données :**<br>UINT|**Type d’accès :**|Lecture/écriture|

#### P 3.4.3 Réponse contact thermique

Sélectionner la fonction à activer si l’entrée thermique indique une température trop élevée.

|**Valeur par défaut :**|1 (Défaut, rampe vers roue libre)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|3413|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|1|Défaut, rampe vers roue libre|Émet un défaut, décélère et se met en roue libre.|
|2|Déclasser|Le variateur émet un défaut, continue de fonctionner et se|
|||déclasse pour protéger le filtre.|

#### P 3.4.4 Entrée contact thermique

Sélectionner la borne d’entrée digitale pour le contact thermique.

|**Valeur par défaut :**<br>–|**Type de paramètre :**|Sélection|
|---|---|---|
|**Numéro de**<br>3414|**Unité :**|–|
|**paramètre :**|||
|**Type de données :**<br>UINT|**Type d’accès :**|Lecture/écriture|

#### P 3.4.5 Gain du stabilisateur de puissance

Configurer le gain du contrôleur pour la stabilisation de la puissance. Le stabilisateur de puissance atténue les éventuelles résonances avec le réseau. Si elle est réglée sur -1, la valeur est sélectionnée automatiquement. Si elle est réglée sur 0, le contrôleur est désactivé.

|**Valeur par défaut :**|-1|**Type de paramètre :**|Plage (-1 à 500)|
|---|---|---|---|
|**Numéro de**|3415|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

<span id="page-109"></span>

#### P 3.4.6 Largeur de bande du stabilisateur de puissance

Configurer la largeur de bande du contrôleur pour stabiliser la puissance.

|**Valeur par défaut :**|100|**Type de paramètre :**|Plage (1 à 10000)|
|---|---|---|---|
|**Numéro de**|3416|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

## 6.4.6 Filtre de sortie (indice de menu 3.5)

#### P 3.5.1 Type de filtre de sortie

Sélectionner le type de filtre de sortie.

|**Valeur par défaut :**|0 (Aucun)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|5501|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/Écriture conditionnelle|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Aucun|Aucun filtre de sortie connecté.|
|1|Filtre sinus|En cas d’utilisation d’un filtre si|

En cas d’utilisation d’un filtre sinus, le courant de sortie maximal du variateur peut être réduit pour protéger le filtre et le variateur. Veuillez vérifier et corriger les valeurs de capacité et d’inductance du filtre.

#### P 3.5.2 Valeur de condensateur du filtre

Configurer la valeur de condensateur du filtre de sortie.

|**Valeur par défaut :**|\*|**Type de paramètre :**|Plage (0.00 à 1000000.00)|
|---|---|---|---|
|**Numéro de**|5502|**Unité :**|μF|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/Écriture conditionnelle|

#### P 3.5.3 Valeur de l’inductance du filtre

Configurer la valeur d’inductance du filtre de sortie.

|**Valeur par défaut :**|\*|**Type de paramètre :**|Plage (0.00 à 1000.00)|
|---|---|---|---|
|**Numéro de**|5503|**Unité :**|mH|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/Écriture conditionnelle|

#### P 3.5.4 Résistance équivalente du filtre

Configurer la résistance équivalente pour l’inductance du filtre de sortie conformément à la plaque signalétique du filtre.

|**Valeur par défaut :**<br>\*|**Type de paramètre :**<br>Plage (0 à 1000000)|
|---|---|

<span id="page-110"></span>

|**Numéro de**|5499|**Unité :**|Ω|
|---|---|---|---|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/Écriture conditionnelle|
