# 6.6.10 Contôle de couple (indice de menu 5.9)

## 6.6.10.1 Vue d’ensemble de la commande de couple

![](../../_img/p0213-04.png){width=682px}

**Illustration 69: Utilisation des références pour la commande de couple**

<span id="page-214"></span>

Lorsque le variateur est en mode commande de couple, la vitesse du moteur n’est pas régulée. La vitesse du moteur peut atteindre les vitesses limites lorsque l’application de charge ou le système supérieur, comme le système PLC, ne fonctionne pas conformément aux vitesses limites. Si une vitesse limite est atteinte, le variateur s’empêche de dépasser cette limite en fonction de la sélection effectuée dans le paramètre Speed Limit Mode Torque Ctrl. Vous trouverez une description détaillée des sélections dans le paramètre Speed Limit Mode Torque Ctrl.

### Limite de fréquence pos./nég.

Par défaut, la sélection du paramètre Speed Limit Mode Torque Ctrl. est Pos./Neg. Frequency Limit. Lorsque le variateur est en mode commande de couple, la vitesse n’est pas limitée par la référence de vitesse, mais plutôt par la limite de fréquence positive et par la limite de fréquence négative.

![](../../_img/p0214-05.png){width=683px}

**Illustration 70: Limite de fréquence pos./nég.**

### Limité par la rampe

Lorsque le variateur est en mode commande de couple, la vitesse est limitée par la référence (après la rampe). La vitesse augmente avec le temps de rampe défini jusqu’à ce que le couple réel soit égal à la référence de couple. Si la vitesse est inférieure à la référence lorsque la charge est retirée de l’arbre, la vitesse augmente sans rampe.

![](../../_img/p0214-09.png){width=683px}

**Illustration 71: Limité par la rampe**

### Limite nég. vers rampe

Le contrôleur de couple fonctionne dans la plage entre la limite de fréquence pour le sens négatif et la vitesse limite donnée par la rampe.

<span id="page-215"></span>

![](../../_img/p0215-02.png){width=682px}

**Illustration 72: Limite nég. vers rampe**

### Rampe jusqu’à limite max.

Le maximum de la sortie du contrôleur de vitesse et la référence de couple sont sélectionnés comme référence de couple finale. Le contrôleur de couple fonctionne dans la plage correspondant à la limite de fréquence pour le sens positif et la vitesse limite donnée par la rampe.

![](../../_img/p0215-06.png){width=682px}

**Illustration 73: Rampe jusqu’à limite max.**

### Fenêtre

La commande de couple est active dans une fenêtre de vitesse autour de la référence de vitesse. La limite d’activation de la commande de vitesse est différente de la vitesse limite. Par conséquent, la vitesse doit d’abord atteindre la limite supérieure ou inférieure de la fenêtre avant que le contrôleur de vitesse ne s’active.

![](../../_img/p0215-10.png){width=682px}

**Illustration 74: Fenêtre**

## 6.6.10.2 État du contrôle de couple (indice de menu 5.9.1)

### P 5.9.1.1 Couple moteur

Indique le couple actuel moteur.

**Valeur par défaut :** NA **Type de paramètre :** Plage (-10000000 à 10000000)

<span id="page-216"></span>

|**Numéro de**|9009|**Unité :**|Nm|
|---|---|---|---|
|**paramètre :**||||
|**Type de données :**<br>**5.9.1.2 Couple rel**<br>ndique le couple actu|REAL<br>**atif moteur**<br>el moteur en % du couple moteur nominal.|**Type d’accès :**|Lecture seule|
|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (\* à \*)|
|**Numéro de**|1708|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture seule|

### P 5.9.1.2 Couple relatif moteur

Indique le couple actuel moteur en % du couple moteur nominal.

### P 5.9.1.3 Moteur limite de couple

Indique la limite de couple en mode moteur en % du couple moteur nominal.

|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (0 à 500)|
|---|---|---|---|
|**Numéro de**|1812|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### P 5.9.1.4 Limite de couple régénérateur

Indique la limite de couple régénérateur en % du couple moteur nominal.

|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (0 à 500)|
|---|---|---|---|
|**Numéro de**|1813|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### P 5.9.1.5 Référence de couple locale

Affiche la référence de couple locale définie sur le panneau de commande.

|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (-300 à 300)|
|---|---|---|---|
|**Numéro de**|6155|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### P 5.9.1.6 Référence de couple

Affiche la valeur de la référence de couple actuelle dans la chaîne de référence en % du couple moteur nominal.

|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (-300 à 300)|
|---|---|---|---|
|**Numéro de**|6152|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### P 5.9.1.7 Référence de couple final

Indique la valeur de la référence de couple final donnée au contrôleur du moteur en % du couple moteur nominal.

|**Valeur par défaut :**<br>NA<br>**Type de paramètre :**|Plage (-300 à 300)|
|---|---|

<span id="page-217"></span>

|**Numéro de**|6154|**Unité :**|%|
|---|---|---|---|
|**paramètre :**||||
|**Type de données :**<br>**5.9.1.8 Référence**<br>ffiche la référence de|REAL<br>**de couple logique**<br>couple logique.|**Type d’accès :**|Lecture seule|
|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (\* à \*)|
|**Numéro de**|21111|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### P 5.9.1.8 Référence de couple logique

Affiche la référence de couple logique.

## 6.6.10.3 Limites (indice de menu 5.9.2)

### P 5.9.2.1 Limite de couple positive

Configurer la limite de couple positive (quadrants 1 et 2) en % du couple moteur nominal.

|**Valeur par défaut :**|300|**Type de paramètre :**|Plage (0 à 500)|
|---|---|---|---|
|**Numéro de**|1810|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### P 5.9.2.2 Limite de couple négative

Configurer la limite de couple négative (quadrants 3 et 4) en % du couple moteur nominal.

|**Valeur par défaut :**|-300|**Type de paramètre :**|Plage (-500 à 0)|
|---|---|---|---|
|**Numéro de**|1811|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### P 5.9.2.3 Limite de couple mode moteur

Configurer la limite de couple en mode entraînement moteur (quadrants 1 et 3) en % du couple moteur nominal.

|**Valeur par défaut :**|300|**Type de paramètre :**|Plage (0 à 500)|
|---|---|---|---|
|**Numéro de**|1321|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### P 5.9.2.4 Limite couple mode générateur

Configurer la limite de couple en mode régénérateur (quadrants 2 et 4) en % du couple moteur nominal.

|**Valeur par défaut :**|300|**Type de paramètre :**|Plage (0 à 500)|
|---|---|---|---|
|**Numéro de**|1323|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### P 5.9.2.5 Limite de vitesse en mode contrôle de couple

Sélectionner le mode de limitation de la vitesse pendant le contrôle de couple.

<span id="page-218"></span>

|**Valeur par défaut :**|0 (Vitesse limite pos./nég.)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|2332|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/Écriture conditionnelle|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Vitesse limite pos./nég.|Limite entre vitesse limite positive et négative.|
|1|Point de consigne limite de vitesse|Limite entre le point de consigne de la limite de vitesse +/-.|
|2|Fenetre autour du point de consigne de<br>vitesse limite|Limite de fenetre autour de la vitesse limite en mode couple.|

### P 5.9.2.6 Plage de vitesse limite inférieure

Configurer la taille de la plage dans le sens de vitesse positive.

|**Valeur par défaut :**|–|**Type de paramètre :**|Plage (0 à 10)|
|---|---|---|---|
|**Numéro de**|2333|**Unité :**|Hz|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### P 5.9.2.7 Plage de vitesse limite supérieure

Configurer la plage dans le sens de vitesse négative.

|**Valeur par défaut :**|–|**Type de paramètre :**|Plage (0 à 10)|
|---|---|---|---|
|**Numéro de**|2334|**Unité :**|Hz|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### P 5.9.2.26 Point de consigne limite de vitesse

Configurer le point de consigne de la limite de vitesse variable en mode couple. Cette option est utilisée lorsque des vitesses limites fixes ne sont pas souhaitées.

|**Valeur par défaut :**|50|**Type de paramètre :**|Plage (0 à 1000)|
|---|---|---|---|
|**Numéro de**|1336|**Unité :**|Hz|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### P 5.9.2.27 Temps de rampe du point de consigne de la limite de vitesse

Configurer le temps de rampe du point de consigne de la vitesse limite. En cas de fonctionnement en vitesse limite en mode couple, le variateur accélère/décélère jusqu’au point de consigne de la vitesse limite en utilisant ce temps de rampe.

|**Valeur par défaut :**|5|**Type de paramètre :**|Plage (0 à 10000)|
|---|---|---|---|
|**Numéro de**|1337|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

<span id="page-219"></span>

### P 5.9.2.28 Entrée de mise à l’échelle limite de couple mode moteur

Sélectionner l’entrée de mise à l’échelle de la limite de couple moteur entre 0 % et 100 % définie dans la limite de couple moteur. Désactivé équivaut à 100 %.

|**Valeur par défaut :**<br>–|**Type de paramètre :**|Sélection|
|---|---|---|
|**Numéro de**<br>1324|**Unité :**|–|
|**paramètre :**|||
|**Type de données :**<br>UINT|**Type d’accès :**|Lecture/écriture|

### P 5.9.2.29 Entrée de mise à l’échelle limite de couple mode générateur

Sélectionner l’entrée pour la mise à l’échelle de la limite de couple régénérateur entre 0 % et 100 % de la valeur définie dans la limite de couple régénérateur. Désactivé équivaut à 100 %.

|**Valeur par défaut :**<br>–|**Type de paramètre :**|Sélection|
|---|---|---|
|**Numéro de**<br>1326|**Unité :**|–|
|**paramètre :**|||
|**Type de données :**<br>UINT|**Type d’accès :**|Lecture/écriture|

### P 5.9.2.30 Entrée de mise à l’échelle limite de couple négative

Sélectionner l’entrée pour la mise à l’échelle de la limite de couple négatif entre 0 % et 100 % de la valeur définie dans la limite de couple négatif. Désactivé équivaut à 100 %.

|**Valeur par défaut :**<br>–|**Type de paramètre :**|Sélection|
|---|---|---|
|**Numéro de**<br>1330|**Unité :**|–|
|**paramètre :**|||
|**Type de données :**<br>UINT|**Type d’accès :**|Lecture/écriture|

### P 5.9.2.31 Entrée de mise à l’échelle limite de couple positive

Sélectionner l’entrée de mise à l’échelle de la limite de couple positive entre 0 % et 100 % définie dans la limite de couple positive. Désactivé équivaut à 100 %.

|**Valeur par défaut :**<br>–|**Type de paramètre :**|Sélection|
|---|---|---|
|**Numéro de**<br>1333|**Unité :**|–|
|**paramètre :**|||
|**Type de données :**<br>UINT|**Type d’accès :**|Lecture/écriture|

### P 5.9.2.32 Entrée de mise à l’échelle consigne de limite de vitesse

Sélectionner l’entrée pour la mise à l’échelle du point de consigne de la limite de vitesse en mode couple entre 0 % et 100 % de la valeur du paramètre. Désactivé équivaut à 100 %.

|**Valeur par défaut :**<br>–|**Type de paramètre :**|Sélection|
|---|---|---|
|**Numéro de**<br>1334|**Unité :**|–|
|**paramètre :**|||
|**Type de données :**<br>UINT|**Type d’accès :**|Lecture/écriture|

### P 5.9.2.33 Réponse limite de couple mode moteur

Sélectionner la réponse en cas de fonctionnement en limite de couple moteur après le délai défini.

<span id="page-220"></span>

|**Valeur par défaut :**|0 (Pas de réponse)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|2361|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Pas de réponse|L’événement est ignoré.|
|1|Info|L’événement est enregistré dans le journal des événements.|
|10|Défaut|Le variateur émet un défaut et met le moteur en roue libre.|

### P 5.9.2.34 Temporisation limite couple mode moteur

Configurer le délai de limite de couple moteur autorisé sur le variateur avant l’émission d’une réponse.

|**Valeur par défaut :**|–|**Type de paramètre :**|Plage (0 à 65000)|
|---|---|---|---|
|**Numéro de**|2358|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### P 5.9.2.35 Réponse limite de couple mode générateur

Sélectionner la réponse en cas de fonctionnement en limite de couple régénérateur après le retard défini.

|**Valeur par défaut :**|0 (Pas de réponse)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|2362|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Pas de réponse|L’événement est ignoré.|
|1|Info|L’événement est enregistré dans le journal des événements.|
|10|Défaut|Le variateur émet un défaut et met le moteur en roue libre.|

### P 5.9.2.36 Temporisation limite de couple mode générateur

Configurer le délai pendant lequel le variateur est autorisé à se trouver dans la limite de couple régénérateur avant qu’une réponse ne soit émise.

|**Valeur par défaut :**|–|**Type de paramètre :**|Plage (0 à 65000)|
|---|---|---|---|
|**Numéro de**|2363|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

<span id="page-221"></span>

## 6.6.10.4 Référence de couple (indice de menu 5.9.3)

### P 5.9.3.1 Entrée référence de couple 1

Sélectionner la borne d’entrée ou une valeur fixe prédéfinie pour la référence de couple.

|**Valeur par défaut :**<br>–|**Type de paramètre :**|Sélection|
|---|---|---|
|**Numéro de**<br>4534|**Unité :**|–|
|**paramètre :**|||
|**Type de données :**<br>UINT|**Type d’accès :**|Lecture/écriture|

### P 5.9.3.2 Entrée référence de couple 2

Sélectionner la borne d’entrée ou une valeur fixe prédéfinie pour la référence de couple.

|**Valeur par défaut :**|–|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|4535|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

### P 5.9.3.3 Maximum référence de couple 1

Configurer la valeur de référence de couple maximale en % du couple moteur nominal.

|**Valeur par défaut :**|100|**Type de paramètre :**|Plage (-300 à 300)|
|---|---|---|---|
|**Numéro de**|4530|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### P 5.9.3.4 Minimum référence de couple 1

Configurer la valeur minimale de référence du couple en % du couple moteur nominal.

|**Valeur par défaut :**|–|**Type de paramètre :**|Plage (-300 à 300)|
|---|---|---|---|
|**Numéro de**|4531|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### P 5.9.3.5 Maximum référence de couple 2

Configurer la valeur de référence de couple maximale en % du couple moteur nominal.

|**Valeur par défaut :**|100|**Type de paramètre :**|Plage (-300 à 300)|
|---|---|---|---|
|**Numéro de**|4532|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### P 5.9.3.6 Minimum référence de couple 2

Configurer la valeur de référence minimale du couple en % du couple moteur nominal.

|**Valeur par défaut :**<br>–|**Type de paramètre :**|Plage (-300 à 300)|
|---|---|---|
|**Numéro de**<br>4533|**Unité :**|%|
|**paramètre :**|||

![](../../_img/p0221-21.png){width=701px}

<span id="page-222"></span>

|**Type de données :**<br>**5.9.3.7 Sélecteur**|REAL<br>**référence de couple prédéfinie**|**Type d’accès :**|Lecture/écriture|
|---|---|---|---|
|électionner le numér<br>**Valeur par défaut :**|o de référence du couple prédéfinie.<br>1 (Préréglage 1)|**Type de paramètre :**|Sélection|
|**Numéro de**|724|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

### P 5.9.3.7 Sélecteur référence de couple prédéfinie

Sélectionner le numéro de référence du couple prédéfinie.

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Sélection du bit|Utiliser les entrées digitales pour sélectionner le numéro de<br>référence prédéfini.|
|1|Préréglage 1|Utiliser le préréglage 1.|
|2|Préréglage 2|Utiliser le préréglage 2.|
|3|Préréglage 3|Utiliser le préréglage 3.|
|4|Préréglage 4|Utiliser le préréglage 4.|

### P 5.9.3.8 Couple référence prédéfinie 1

Configurer la valeur prédéfinie du couple moteur en % du couple moteur nominal.

|**Valeur par défaut :**|10|**Type de paramètre :**|Plage (-300 à 300)|
|---|---|---|---|
|**Numéro de**|725|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### P 5.9.3.9 Couple référence prédéfinie 2

Configurer la valeur prédéfinie du couple moteur en % du couple moteur nominal.

|**Valeur par défaut :**|25|**Type de paramètre :**|Plage (-300 à 300)|
|---|---|---|---|
|**Numéro de**|726|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### P 5.9.3.10 Couple référence prédéfinie 3

Configurer la valeur prédéfinie du couple moteur en % du couple moteur nominal.

|**Valeur par défaut :**|50|**Type de paramètre :**|Plage (-300 à 300)|
|---|---|---|---|
|**Numéro de**|727|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### P 5.9.3.11 Couple référence prédéfinie 4

Configurer la valeur prédéfinie du couple moteur en % du couple moteur nominal.

<span id="page-223"></span>

|**Valeur par défaut :**|100|**Type de paramètre :**|Plage (-300 à 300)|
|---|---|---|---|
|**Numéro de**<br>**paramètre :**|728|**Unité :**|%|
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|
|**5.9.3.12 Entrée co**<br>électionner l’entrée d<br>**Valeur par défaut :**|**uple référence prédéfinie bit 0**<br>igitale utilisée comme bit 0 pour l’adressa<br>–|ge de la référence prédéfinie.<br>**Type de paramètre :**|Sélection|
|**Numéro de**<br>**paramètre :**|721|**Unité :**|–|
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

### P 5.9.3.12 Entrée couple référence prédéfinie bit 0

Sélectionner l’entrée digitale utilisée comme bit 0 pour l’adressage de la référence prédéfinie.

### P 5.9.3.13 Entrée couple référence prédéfinie bit 1

Sélectionner l’entrée digitale utilisée comme bit 1 pour l’adressage de la référence prédéfinie.

|**Valeur par défaut :**<br>–|**Type de paramètre :**|Sélection|
|---|---|---|
|**Numéro de**<br>722|**Unité :**|–|
|**paramètre :**|||
|**Type de données :**<br>UINT|**Type d’accès :**|Lecture/écriture|
|**P 5.9.3.14 Temps de rampe référence de couple**|||

Configurer le temps de rampe de 0 au couple moteur nominal.

|**Valeur par défaut :**|–|**Type de paramètre :**|Plage (0 à 10000)|
|---|---|---|---|
|**Numéro de**|2330|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### P 5.9.3.15 Cste temps filtre passe-bas référence de couple

Configurer la constante de temps du filtre de référence. Le réglage sur 0 désactive le filtre.

|**Valeur par défaut :**|–|**Type de paramètre :**|Plage (0.00 à 1000000.00)|
|---|---|---|---|
|**Numéro de**|2335|**Unité :**|ms|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|
