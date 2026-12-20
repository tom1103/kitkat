# 7.10 Connectivité (indice de menu 10)

## 7.10.1 Réglages port FC (indice de menu 10.1)

#### P 10.1.1 Protocole

Sélectionner le protocole pour le port RS-485 intégré.

|**Valeur par défaut :**|0 [FC]|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|830|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|FC|Communication conforme au protocole FC.|
|2|Modbus RTU|Communication conforme au protocole Modbus RTU.|
|26|Modbus RTU FC 51 existant|Communication conforme au protocole Modbus RTU, et convertit|
|||les paramètres sélectionnés au format de VLT® Micro Drive FC 51.|

#### P 10.1.2 Adresse

Entrer l’adresse du port RS-485. Plage, valide : 1-126 pour bus FC ou 1-247 pour Modbus.

|**Valeur par défaut :**|1|**Type de paramètre :**|(0-247)|
|---|---|---|---|
|**Numéro de**|831|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|uint8|**Type d’accès :**|Lecture/écriture|

#### P 10.1.3 Vitesse de transmission

Choisir la vitesse de transmission du port RS-485.

|**Valeur par défaut :**|2 [9600]|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|832|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de sélection**|**Nom de la sélection**|
|---|---|
|0|2400 bauds|
|1|4800 bauds|
|2|9600 bauds|
|3|19200 bauds|
|4|38400 bauds|
|5|57600 bauds|

![](../_img/p0256-16.png){width=701px}

<span id="page-257"></span>

|**Numéro de sélection**|**Nom de la sélection**|
|---|---|
|6|76800 bauds|
|7|115200 bauds|

#### P 10.1.4 Parité/bits d’arrêt

Définit la parité et les bits d’arrêt du protocole à l’aide du port FC. Pour certains protocoles, les options ne sont pas toutes disponibles.

|**Valeur par défaut :**|0 [Parité paire, 1 bit d’arrêt]|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|833|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de sélection**|**Nom de la sélection**|
|---|---|
|0|Parité paire, 1 bit d’arrêt|
|1|Parité impaire, 1 bit d’arrêt|
|2|Pas de parité, 1 bit d’arrêt|
|3|Pas de parité, 2 bits d’arrêt|

#### P 10.1.5 Retard réponse max.

Spécifier le retard maximal autorisé entre la réception d’une demande et la transmission de la réponse. Si ce temps est dépassé, aucune réponse n’est envoyée.

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (0,100-10,000)|
|---|---|---|---|
|**Numéro de**|836|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture/écriture|

#### P 10.1.6 Retard réponse min.

Spécifier un retard minimum entre la réception d’une demande et la transmission d’une réponse. Cela permet de surmonter les délais d’exécution du modem.

|**Valeur par défaut :**|0,010|**Type de paramètre :**|Plage (1-500)|
|---|---|---|---|
|**Numéro de**|835|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture/écriture|

## 7.10.2 Diagnostics du port FC (indice de menu 10.2)

#### P 10.2.1 Compt. message bus

Ce paramètre indique le nombre de télégrammes valides détectés sur le bus.

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0-4294967295)|
|---|---|---|---|
|**Numéro de**|880|**Unité :**|–|
|**paramètre :**||||

![](../_img/p0257-17.png){width=720px}

<span id="page-258"></span>

|**Type de données :**|uint32|**Type d’accès :**|Lecture|
|---|---|---|---|
|10.2.1 Compt.erre<br>e paramètre indique<br>**Valeur par défaut :**|ur bus<br>le nombre de télégrammes<br>0|avec erreurs (p. ex. erreur CRC) détectés sur le bus.<br>**Type de paramètre :**|Plage (0-4294967295)|
|**Numéro de**|881|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|uint32|**Type d’accès :**|Lecture|

#### P 10.2.1 Compt.erreur bus

Ce paramètre indique le nombre de télégrammes avec erreurs (p. ex. erreur CRC) détectés sur le bus.

#### P 10.2.3 Compt.message suiveur

Ce paramètre indique le nombre de télégrammes valides envoyés au suiveur par le variateur de fréquence.

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0-4294967295)|
|---|---|---|---|
|**Numéro de**|882|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|uint32|**Type d’accès :**|Lecture|

#### P 10.2.4 Compt.erreur suiveur

Ce paramètre indique le nombre de télégrammes valides envoyés au suiveur par le variateur de fréquence.

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0-4294967295)|
|---|---|---|---|
|**Numéro de**|883|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|uint32|**Type d’accès :**|Lecture|

#### P 10.2.5 Mess. suiveurs envoyés

Ce paramètre indique le nombre de messages envoyés par le suiveur.

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0-4294967295)|
|---|---|---|---|
|**Numéro de**|884|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|uint32|**Type d’accès :**|Lecture|

#### P 10.2.6 Erreurs tempo suiveur

Ce paramètre indique le nombre d’erreurs de temporisation du suiveur.

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0-4294967295)|
|---|---|---|---|
|**Numéro de**|885|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|uint32|**Type d’accès :**|Lecture|

#### P 10.2.7 Reset diagnostics port FC

Réinitialiser ts compteurs diagnostics port FC.

|**Valeur par défaut :**<br>0|**Type de paramètre :**|Sélection|
|---|---|---|

<span id="page-259"></span>

|**Numéro de**<br>888|**Unité :**|–|
|---|---|---|
|**paramètre :**|||
|**Type de données :**<br>enum<br>oici les sélections pour le paramètre.|**Type d’accès :**|Lecture/écriture|
|**Numéro de sélection**|**Nom de la sélection**||
|0|Pas de reset||
|1|Reset compteur||

<span id="page-260"></span>
