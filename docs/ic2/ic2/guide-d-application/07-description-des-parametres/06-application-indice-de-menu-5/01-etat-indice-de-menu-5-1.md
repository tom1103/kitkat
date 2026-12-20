# 7.6.1 État (indice de menu 5.1)

### P 5.1.1 Mot de défaut 1

Utiliser ce paramètre pour afficher le mot de défaut 1 en code hexadécimal.

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0-4294967295)|
|---|---|---|---|
|**Numéro de**|1690|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|uint32|**Type d’accès :**|Lecture|

### P 5.1.2 Mot de défaut 2

Utiliser ce paramètre pour afficher le mot de défaut 2 en code hexadécimal.

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0-4294967295)|
|---|---|---|---|
|**Numéro de**|1691|**Unité :**|–|
|**paramètre :**||||

![](../../_img/p0140-18.png){width=701px}

<span id="page-141"></span>

|**Type de données :**|uint32|**Type d’accès :**|Lecture|
|---|---|---|---|
|5.1.3 Mot de défau<br>tiliser ce paramètre p<br>**Valeur par défaut :**|t 3<br>our afficher le mot de défa<br>0|ut 3 en code hexadécimal.<br>**Type de paramètre :**|Plage (0-4294967295)|
|**Numéro de**|1697|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|uint32|**Type d’accès :**|Lecture|

### P 5.1.3 Mot de défaut 3

Utiliser ce paramètre pour afficher le mot de défaut 3 en code hexadécimal.

### P 5.1.4 Mot d’avertissement 1

Utiliser ce paramètre pour afficher le mot d’avertissement 1 en code hexadécimal.

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0-4294967295)|
|---|---|---|---|
|**Numéro de**|1692|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|uint32|**Type d’accès :**|Lecture|

### P 5.1.5 Mot d’avertissement 2

Utiliser ce paramètre pour afficher le mot d’avertissement 2 en code hexadécimal.

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0-4294967295)|
|---|---|---|---|
|**Numéro de**|1693|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|uint32|**Type d’accès :**|Lecture|

### P 5.1.6 Mot d’avertissement 3

Utiliser ce paramètre pour afficher le mot d’avertissement 3 en code hexadécimal.

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0-4294967295)|
|---|---|---|---|
|**Numéro de**|1698|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|uint32|**Type d’accès :**|Lecture|

### P 5.1.7 Mot de contrôle actif

Utiliser ce paramètre pour afficher le mot de contrôle transmis par le variateur en code hexadécimal.

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0-65535)|
|---|---|---|---|
|**Numéro de**|1600|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture|

### P 5.1.8 Mot d’état variateur

Utiliser ce paramètre pour afficher le mot d’état envoyé par le variateur via le bus.

|**Valeur par défaut :**<br>0|**Type de paramètre :**<br>Plage (0-65535)|
|---|---|

<span id="page-142"></span>

|**Numéro de**|1603|**Unité :**|–|
|---|---|---|---|
|**paramètre :**||||
|**Type de données :**<br>5.1.9 Mot d’état él|uint16<br>argi|**Type d’accès :**|Lecture|
|tiliser ce paramètre p<br>**Valeur par défaut :**|our afficher le mot d’état él<br>0|argi en code hexadécimal.<br>**Type de paramètre :**|Plage (0-4294967295)|
|**Numéro de**|1694|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|uint32|**Type d’accès :**|Lecture|

### P 5.1.9 Mot d’état élargi

Utiliser ce paramètre pour afficher le mot d’état élargi en code hexadécimal.

### P 5.1.10 Mot d’état élargi 2

Utiliser ce paramètre pour afficher le mot d’état élargi 2 en code hexadécimal.

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0-4294967295)|
|---|---|---|---|
|**Numéro de**|1695|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|uint32|**Type d’accès :**|Lecture|

### P 5.1.11 Numéro du défaut actif

Ce paramètre contient un tableau de max. 20 défauts qui sont actuellement actifs. « 0 » = aucun défaut.

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0-65535)|
|---|---|---|---|
|**Numéro de**|1855|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture|

### P 5.1.12 Numéro de l’avertissement actif

Ce paramètre contient un tableau de 20 d’avertissements max. qui sont actuellement actifs. « 0 » = aucun avertissement.

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0-65535)|
|---|---|---|---|
|**Numéro de**|1856|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture|

### P 5.1.16 Référence [unité]

Utiliser ce paramètre pour afficher la valeur de référence actuelle appliquée dans le variateur, calculée à partir de la configuration dans le P 5.4.2 Mod. exploitation.

|**Valeur par défaut :**|0.000|**Type de paramètre :**|Plage (-4999,000-4999,000)|
|---|---|---|---|
|**Numéro de**|1601|**Unité :**|ReferenceFeedbackUnit|
|**paramètre :**||||
|**Type de données :**|int32|**Type d’accès :**|Lecture|

<span id="page-143"></span>

### P 5.1.17 Référence [%]

Utiliser ce paramètre pour afficher la référence totale.

|**Valeur par défaut :**|0,0|**Type de paramètre :**|Plage (-200,0-200,0)|
|---|---|---|---|
|**Numéro de**|1602|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|int16|**Type d’accès :**|Lecture|

### P 5.1.18 Réf. externe

Utiliser ce paramètre pour afficher la somme de toutes les sources de réf. externe définies aux paramètres P 5.5.3.7 Source référence 1, P 5.5.3.8 Source référence 2 et P 5.5.3.9 Source référence 3.

|**Valeur par défaut :**|0,0|**Type de paramètre :**|Plage (-200,0-200,0)|
|---|---|---|---|
|**Numéro de**|1650|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|int16|**Type d’accès :**|Lecture|

### P 5.1.19 Valeur réelle princ. [%]

Utiliser ce paramètre pour afficher la valeur réelle principale envoyée par le variateur via le bus.

|**Valeur par défaut :**|0,00|**Type de paramètre :**|Plage (-200,00-200,00)|
|---|---|---|---|
|**Numéro de**|1605|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|int16|**Type d’accès :**|Lecture|

### P 5.1.20 Erreur de vitesse [tr/min]

Sélectionner l’erreur de vitesse.

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (-60000,000–60000,000)|
|---|---|---|---|
|**Numéro de**|1644|**Unité :**|tr/min|
|**paramètre :**||||
|**Type de données :**|int32|**Type d’accès :**|Lecture|

### P 5.1.21 Réf. vitesse après rampe [tr/min]

Ce paramètre spécifie la référence donnée au variateur après la rampe de vitesse en tr/min.

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (-30000–30000)|
|---|---|---|---|
|**Numéro de**|1648|**Unité :**|tr/min|
|**paramètre :**||||
|**Type de données :**|int32|**Type d’accès :**|Lecture|

### P 5.1.26 Mot ctrl.1 port FC

Utiliser ce paramètre pour afficher le mot de contrôle (CTW) à deux octets reçu du maître bus.

|**Valeur par défaut :**|1084|**Type de paramètre :**|Plage (0-65535)|
|---|---|---|---|
|**Numéro de**|1685|**Unité :**|–|
|**paramètre :**||||

![](../../_img/p0143-19.png){width=720px}

<span id="page-144"></span>

|**Type de données :**<br>uint16|**Type d’accès :**|Lecture|
|---|---|---|

### P 5.1.27 Réf.1 port FC

Utiliser ce paramètre pour afficher la dernière référence reçue du port FC.

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (-32768–32767)|
|---|---|---|---|
|**Numéro de**|1686|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|int16|**Type d’accès :**|Lecture|
