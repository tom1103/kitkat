# 6.6.9.2 État du contrôle en vitesse (indice de menu 5.8.1)

## P 5.8.1.2 Vitesse moteur

Indique la vitesse du moteur réelle.

|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (\* à \*)|
|---|---|---|---|
|**Numéro de**|9011|**Unité :**|Hz|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture seule|

## P 5.8.1.3 Fréquence de sortie

Affiche la fréquence de sortie.

|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (\* à \*)|
|---|---|---|---|
|**Numéro de**|9015|**Unité :**|Hz|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture seule|

## P 5.8.1.4 Vitesse de retour

Indique la vitesse de retour.

|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (-10000 à 10000)|
|---|---|---|---|
|**Numéro de**|9007|**Unité :**|tr/min|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture seule|

## P 5.8.1.5 Angle électrique du retour

Indique l’angle du capteur de retour dans le domaine électrique. Sa valeur est nécessaire pour le réglage manuel du décalage de l’angle de retour.

|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (0 à 360)|
|---|---|---|---|
|**Numéro de**|9016|**Unité :**|°|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture seule|

## P 5.8.1.6 Erreur vitesse

Affiche la différence entre la référence de vitesse après la rampe et la vitesse du moteur.

|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (\* à \*)|
|---|---|---|---|
|**Numéro de**|4023|**Unité :**|Hz|
|**paramètre :**||||
|**Type de données :**<br>**5.8.1.7 Référence**<br>ndique la référence d|REAL<br>**de vitesse**<br>e vitesse.|**Type d’accès :**|Lecture seule|
|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (-2000 à 2000)|

## P 5.8.1.7 Référence de vitesse

Indique la référence de vitesse.

<span id="page-185"></span>

|**Numéro de**|1718|**Unité :**|Hz|
|---|---|---|---|
|**paramètre :**||||
|**Type de données :**<br>**5.8.1.8 Référence**<br>ffiche la valeur de la|REAL<br>**de vitesse avant rampe**<br>référence de vitesse avant le générate|**Type d’accès :**<br>ur de rampe.|Lecture/écriture|
|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (-2000 à 2000)|
|**Numéro de**|6049|**Unité :**|Hz|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture seule|

## P 5.8.1.8 Référence de vitesse avant rampe

Affiche la valeur de la référence de vitesse avant le générateur de rampe.

## P 5.8.1.9 Référence de vitesse après rampe

Affiche la valeur de la référence de vitesse après le générateur de rampe.

|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (\* à \*)|
|---|---|---|---|
|**Numéro de**|6150|**Unité :**|Hz|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture seule|

## P 5.8.1.10 Référence de vitesse finale

Affiche la valeur de la référence de vitesse avant de l’envoyer au contrôleur de vitesse.

|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (\* à \*)|
|---|---|---|---|
|**Numéro de**|6151|**Unité :**|Hz|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture seule|

## P 5.8.1.11 Référence de vitesse du panneau de commande

Affiche la valeur de la référence de vitesse donnée par le panneau de commande.

|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (\* à \*)|
|---|---|---|---|
|**Numéro de**|6153|**Unité :**|Hz|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

## P 5.8.1.12 Sortie absolue fréquence de sortie

Sélectionner une borne de sortie pour la fréquence de sortie mise à l’échelle entre 0 Hz et les vitesses limites positives en Hz.

|**Valeur par défaut :**<br>–|**Type de paramètre :**|Sélection|
|---|---|---|
|**Numéro de**<br>2300|**Unité :**|–|
|**paramètre :**|||
|**Type de données :**<br>UINT|**Type d’accès :**|Lecture/écriture|

<span id="page-186"></span>

**REMARQUE :** Les listes de sélection avec entrées et/ou sorties se composent du nom de l’option matérielle et des numéros des bornes. Par exemple, le numéro de borne 13 de l’E/S de base est appelé Basic I/O T13 dans la liste de sélection.

## P 5.8.1.13 Sortie absolue référence de vitesse

Sélectionner une borne de sortie pour la référence de vitesse absolue, échelonnée entre 0 et la limite de vitesse positive.

|**Valeur par défaut :**<br>–|**Type de paramètre :**|Sélection|
|---|---|---|
|**Numéro de**<br>2304|**Unité :**|–|
|**paramètre :**|||
|**Type de données :**<br>UINT|**Type d’accès :**|Lecture/écriture|

**REMARQUE :** Les listes de sélection avec entrées et/ou sorties se composent du nom de l’option matérielle et des numéros des bornes. Par exemple, le numéro de borne 13 de l’E/S de base est appelé Basic I/O T13 dans la liste de sélection.

## P 5.8.1.14 Sortie fréquence de sortie

Sélectionner une borne de sortie pour la fréquence de sortie mise à l’échelle entre la vitesse limite minimale et la vitesse limite positive en Hz.

|**Valeur par défaut :**|–|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|2308|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

**REMARQUE :** Les listes de sélection avec entrées et/ou sorties se composent du nom de l’option matérielle et des numéros des bornes. Par exemple, le numéro de borne 13 de l’E/S de base est appelé Basic I/O T13 dans la liste de sélection.

## P 5.8.1.16 Vitesse du statisme

Indique la vitesse du statisme.

|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (0 à 2000)|
|---|---|---|---|
|**Numéro de**|674|**Unité :**|Hz|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture seule|

## P 5.8.1.17 Référence de vitesse logique

Indique la référence de vitesse logique.

|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (\* à \*)|
|---|---|---|---|
|**Numéro de**|21110|**Unité :**|Hz|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

![](../../../_img/p0186-17.png){width=701px}

<span id="page-187"></span>
