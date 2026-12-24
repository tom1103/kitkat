# 6.6.9.6 Gel de référence (indice de menu 5.8.5)

Cette fonction permet de geler la référence active via une entrée digitale à la fréquence de sortie réelle et d’augmenter/diminuer la référence via 2 autres entrées digitales. De plus, il est possible de configurer des temps de rampe, des temporisations et des paliers de vitesse indépendants.

Lorsque la fonction de gel de référence est activée, la référence est gelée sur la sortie réelle. Si cette référence se situe en dehors de la plage de vitesse autorisée, la référence gelée est réglée sur la vitesse limite la plus proche. Après le démarrage ou après un cycle de marche/arrêt du variateur, la référence de la fonction gel est réglée soit sur la dernière référence gelée, soit sur la vitesse minimale du variateur. Voir le paramètre 5.8.5.7 Freeze Initialization.

Lorsque la vitesse limite supérieure ou inférieure du variateur est atteinte, la référence gelée n’est plus augmentée ou diminuée dans le sens limité. Si le variateur est configuré pour les deux sens de rotation et qu’une vitesse minimale a été définie, la référence contourne la zone entre la vitesse minimale positive et négative tandis que les fonctions Freeze Up ou Freeze Down sont utilisées.

<span id="page-197"></span>

![](../../../_img/p0197-02.png){width=684px}

**Illustration 67: Exemple de gel de référence**

|**1**|Temps de rampe gel progressif haut/bas|**2**<br>Retard de rampe gel progressif haut/bas|
|---|---|---|
|**3**|Gel delta progressif haut/bas||

## P 5.8.5.1 Entrée gel de référence

Sélectionner l’entrée digitale pour geler la référence. La fonction Gel de référence sert à contrôler la référence de vitesse avec 2 entrées digitales, l’une augmentant la référence et l’autre diminuant la référence.

|**Valeur par défaut :**<br>–|**Type de paramètre :**|Sélection|
|---|---|---|
|**Numéro de**<br>1000|**Unité :**|–|
|**paramètre :**|||
|**Type de données :**<br>UINT|**Type d’accès :**|Lecture/écriture|

## P 5.8.5.2 Entrée augmentation gel de référence

Sélectionner l’entrée digitale permettant d’augmenter la référence lorsque le gel de référence est actif.

|**Valeur par défaut :**<br>–|**Type de paramètre :**|Sélection|
|---|---|---|
|**Numéro de**<br>1001|**Unité :**|–|
|**paramètre :**|||
|**Type de données :**<br>UINT|**Type d’accès :**|Lecture/écriture|

## P 5.8.5.3 Entrée diminution gel de référence

Sélectionner l’entrée digitale permettant de diminuer la référence lorsque le gel de référence est actif.

|**Valeur par défaut :**<br>–|**Type de paramètre :**|Sélection|
|---|---|---|
|**Numéro de**<br>1002|**Unité :**|–|
|**paramètre :**|||
|**Type de données :**<br>UINT|**Type d’accès :**|Lecture/écriture|

## P 5.8.5.4 Temps de rampe gel de référence

Configurer le temps de rampe pour augmenter/diminuer la référence lorsque le gel de référence est actif.

<span id="page-198"></span>

### Description des paramètres

|**Valeur par défaut :**|10|**Type de paramètre :**|Plage (0 à 1000)|
|---|---|---|---|
|**Numéro de**|1003|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

## P 5.8.5.5 Retard de rampe gel de référence

Configurer la temporisation avant la rampe de la référence lorsque le gel de référence est actif.

|**Valeur par défaut :**<br>4|**Type de paramètre :**|Plage (0 à 3600)|
|---|---|---|
|**Numéro de**<br>1004|**Unité :**|s|
|**paramètre :**|||
|**Type de données :**<br>UDINT|**Type d’accès :**|Lecture/écriture|

## P 5.8.5.6 Pas gel de référence

Configurer le pas de référence pour augmenter/diminuer la référence lorsque le gel de référence est actif.

|**Valeur par défaut :**|1|**Type de paramètre :**|Plage (0 à 1000)|
|---|---|---|---|
|**Numéro de**|1005|**Unité :**|Hz|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

## P 5.8.5.7 Initialisation du gel de référence

Active l’initialisation du gel de référence. Si cette option est activée, la référence gelée est initialisée à la vitesse minimale après le démarrage ou après l’application d’un signal de démarrage. Si cette option est désactivée, la dernière valeur est utilisée.

|**Valeur par défaut :**|Faux|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|1006|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|BOOL|**Type d’accès :**|Lecture/écriture|

![](../../../_img/p0198-12.png){width=362px}

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Désactivé|Désactive la fonction.|
|1|Activée|Active cette fonction.|

## P 5.8.5.8 Mode Rampe/pas gel de référence

Sélectionner comment augmenter ou diminuer la référence lorsque le gel de référence est actif.

|**Valeur par défaut :**|0 (Étape et rampe)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|1007|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

<span id="page-199"></span>

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Étape et rampe|Incrémentation pas à pas et rampe par la suite.|
|1|Rampe|Incrément. rampe.|
|2|Étape|Incrément de pas.|
