# 6.6.3 Protection (indice de menu 5.2)

## 6.6.3.1 Surveillance de refroidissement (indice de menu 5.2.1)

### P 5.2.1.1 Entrée surveillance de refroidissement

Sélectionne l’entrée pour le signal de la surveillance de refroidissement neutralisé.

|**Valeur par défaut :**<br>–|**Type de paramètre :**|Sélection|
|---|---|---|
|**Numéro de**<br>2400|**Unité :**|–|
|**paramètre :**|||
|**Type de données :**<br>UINT|**Type d’accès :**|Lecture/écriture|

### P 5.2.1.2 Temporisation de défaut surveillance de refroidissement

Configurer une temporisation à respecter pour émettre un défaut sur la surveillance de refroidissement. Valide uniquement si le défaut est sélectionné.

|**Valeur par défaut :**|3|**Type de paramètre :**|Plage (0 à 100)|
|---|---|---|---|
|**Numéro de**|2401|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### P 5.2.1.3 Réponse surveillance refroidissement

Sélectionner la réponse en cas de signal d’absence de surveillance de refroidissement. La réponse est sélectionnée pour les états d’arrêt et de marche.

|**Valeur par défaut :**|2 (Avertissement, défaut après<br>temporisation en cours de<br>fonctionnement)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|2402|**Unité :**|–|
|**paramètre :**||||

![](../../_img/p0135-17.png){width=701px}

<span id="page-136"></span>

|**Type de données :**|UINT|**Type d’accès :**<br>Lecture/écriture|
|---|---|---|
|oici les sélections po<br>**Numéro de**<br>**sélection**|ur le paramètre.<br>**Nom de la sélection**|**Description de la sélection**|
|0|Avertissement en cours de fonctionnement|Le variateur émet un avertissement s’il est en marche.|
|1|Avertissement|Le variateur émet immédiatement un avertissement.|
|2|Avertissement, défaut après temporisation<br>en cours de fonctionnement|Le variateur émet immédiatement un avertissement et, si le<br>variateur est en cours de fonctionnement, l’avertissement se<br>transforme en défaut après temporisation.|
|3|Avertissement et défaut après<br>temporisation en cours de fonctionnement|À l’arrêt, aucune réponse n’est donnée. En cours de<br>fonctionnement, le variateur émet immédiatement un<br>avertissement. L’avertissement se transforme en défaut après<br>temporisation.|

Voici les sélections pour le paramètre.

## 6.6.3.2 Événement externe (indice de menu 5.2.2)

### P 5.2.2.1 Entrée événement externe 1

Sélectionner une entrée pour l’événement externe.

|**Valeur par défaut :**|–|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|4557|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**<br>**5.2.2.3 Réponse é**|UINT<br>**vénement externe 1**|**Type d’accès :**|Lecture/écriture|
|électionner la répon<br>**Valeur par défaut :**|se à un événement externe.<br>9 (Défaut, rampe vers roue libre)|**Type de paramètre :**|Sélection|
|**Numéro de**|4559|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

### P 5.2.2.3 Réponse événement externe 1

Sélectionner la réponse à un événement externe.

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Pas de réponse|L’événement est ignoré.|
|1|Info|L’événement est enregistré dans le journal des événements.|
|3|Avertissement|Le variateur émet un avertissement.|
|9|Défaut, rampe vers roue libre|Émet un défaut, décélère et se met en roue libre.|
|10|Défaut|Le variateur émet un défaut et met le moteur en roue libre.|

### P 5.2.2.4 Entrée événement externe 2

Sélectionner une entrée pour l’événement externe.

|**Valeur par défaut :**<br>–|**Type de paramètre :**<br>Sélection|
|---|---|

<span id="page-137"></span>

|**Numéro de**|4560|**Unité :**|–|
|---|---|---|---|
|**paramètre :**||||
|**Type de données :**<br>**5.2.2.6 Réponse é**<br>électionner la répons|UINT<br>**vénement externe 2**<br>e à un événement externe.|**Type d’accès :**|Lecture/écriture|
|**Valeur par défaut :**|9 (Défaut, rampe vers roue libre)|**Type de paramètre :**|Sélection|
|**Numéro de**|4562|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

### P 5.2.2.6 Réponse événement externe 2

Sélectionner la réponse à un événement externe.

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Pas de réponse|L’événement est ignoré.|
|1|Info|L’événement est enregistré dans le journal des événements.|
|3|Avertissement|Le variateur émet un avertissement.|
|9|Défaut, rampe vers roue libre|Émet un défaut, décélère et se met en roue libre.|
|10|Défaut|Le variateur émet un défaut et met le moteur en roue libre.|

### P 5.2.2.7 Sortie active événement externe

Sélectionner une sortie indiquant un événement externe.

|**Valeur par défaut :**<br>–|**Type de paramètre :**|Sélection|
|---|---|---|
|**Numéro de**<br>5184|**Unité :**|–|
|**paramètre :**|||
|**Type de données :**<br>UINT|**Type d’accès :**|Lecture/écriture|

### P 5.2.2.9 Retard événement externe 1

Configurer le retard avant qu’un événement externe 1 ne soit émis.

|**Valeur par défaut :**|–|**Type de paramètre :**|Plage (0 à 600)|
|---|---|---|---|
|**Numéro de**|4592|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### P 5.2.2.10 Retard événement externe 2

Configurer le retard avant qu’un événement externe 2 ne soit émis.

|**Valeur par défaut :**|–|**Type de paramètre :**|Plage (0 à 600)|
|---|---|---|---|
|**Numéro de**|4593|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

<span id="page-138"></span>

## 6.6.3.3 Protection thermique mesurée (indice de menu 5.2.3)

### 6.6.3.3.1 Statut protection thermique mesurée (indice de menu 5.2.3.1)

P 5.2.3.1.1 Temp. protection 1

Indique la température mesurée pour la protection thermique.

|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (-300 à 300)|
|---|---|---|---|
|**Numéro de**|5200|**Unité :**|°C|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture seule|

P 5.2.3.1.2 Temp. protection 2

Indique la température mesurée pour la protection thermique.

|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (-300 à 300)|
|---|---|---|---|
|**Numéro de**|5201|**Unité :**|°C|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture seule|

P 5.2.3.1.3 Temp. protection 3

Indique la température mesurée pour la protection thermique.

|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (-300 à 300)|
|---|---|---|---|
|**Numéro de**<br>**paramètre :**|5202|**Unité :**|°C|
|**Type de données :**|REAL|**Type d’accès :**|Lecture seule|
|P 5.2.3.1.4 Temp. pr<br>Indique la températur<br>**Valeur par défaut :**|otection 4<br>e mesurée pour la protection thermique.<br>NA|**Type de paramètre :**|Plage (-300 à 300)|
|**Numéro de**<br>**paramètre :**|5203|**Unité :**|°C|
|**Type de données :**|REAL|**Type d’accès :**|Lecture seule|
|P 5.2.3.1.5 Temp. pr|otection 5|||

Indique la température mesurée pour la protection thermique.

|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (-300 à 300)|
|---|---|---|---|
|**Numéro de**|5204|**Unité :**|°C|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture seule|
|P 5.2.3.1.6 Temp. pr|otection 6|||
|Indique la températur<br>**Valeur par défaut :**|e mesurée pour la protection thermique.<br>NA|**Type de paramètre :**|Plage (-300 à 300)|

<span id="page-139"></span>

|**Numéro de**<br>**paramètre :**|5205|**Unité :**|°C|
|---|---|---|---|
|**Type de données :**<br>.6.3.3.2**Protectio**<br>5.2.3.2.1 Entrée te<br>électionner l’entrée d|REAL<br>**n temp. 1 (indice de menu 5.2.3.2)**<br>mp. 1<br>u capteur de température pour la protection th|**Type d’accès :**<br>ermique.|Lecture seule|
|**Valeur par défaut :**|–|**Type de paramètre :**|Sélection|
|**Numéro de**<br>**paramètre :**|5206|**Unité :**|–|
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|
|5.2.3.2.2 Temp. 1 l<br>onfigurer le niveau d<br>**Valeur par défaut :**|imite 1<br>e température pour émettre un avertissement.<br>120|**Type de paramètre :**|Plage (-300 à 300)|
|**Numéro de**<br>**paramètre :**|5207|**Unité :**|°C|
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

6.6.3.3.2 **Protection temp. 1 (indice de menu 5.2.3.2)** P 5.2.3.2.1 Entrée temp. 1

Sélectionner l’entrée du capteur de température pour la protection thermique.

P 5.2.3.2.2 Temp. 1 limite 1

Configurer le niveau de température pour émettre un avertissement.

P 5.2.3.2.3 Temp. 1 limite 2

Configurer le niveau de température pour générer une réponse de protection.

|**Valeur par défaut :**|150|**Type de paramètre :**|Plage (-300 à 300)|
|---|---|---|---|
|**Numéro de**|5208|**Unité :**|°C|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

P 5.2.3.2.4 Réponse temp. 1 limite 2

Sélectionner la réponse en cas de dépassement de limite.

|**Valeur par défaut :**|9 (Défaut, rampe vers roue libre)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|5209|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|3|Avertissement|Le variateur émet un avertissement.|
|9|Défaut, rampe vers roue libre|Émet un défaut, décélère et se met en roue libre.|
|10|Défaut|Le variateur émet un défaut et met le moteur en roue libre.|

### 6.6.3.3.3 Protection temp. 2 (indice de menu 5.2.3.3)

P 5.2.3.3.1 Entrée temp. 2

<span id="page-140"></span>

Sélectionner l’entrée du capteur de température pour la protection thermique.

|**Valeur par défaut :**|–|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|5210|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

P 5.2.3.3.2 Temp. 2 limite 1

Configurer le niveau de température pour émettre un avertissement.

|**Valeur par défaut :**|120|**Type de paramètre :**|Plage (-300 à 300)|
|---|---|---|---|
|**Numéro de**|5211|**Unité :**|°C|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

P 5.2.3.3.3 Temp. 2 limite 2

Configurer le niveau de température pour générer une réponse de protection.

|**Valeur par défaut :**|150|**Type de paramètre :**|Plage (-300 à 300)|
|---|---|---|---|
|**Numéro de**|5212|**Unité :**|°C|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

P 5.2.3.3.4 Réponse temp. 2 limite 2

Sélectionner la réponse en cas de dépassement de limite.

|**Valeur par défaut :**|9 (Défaut, rampe vers roue libre)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|5213|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|3|Avertissement|Le variateur émet un avertissement.|
|9|Défaut, rampe vers roue libre|Émet un défaut, décélère et se met en roue libre.|
|10|Défaut|Le variateur émet un défaut et met le moteur en roue libre.|

### 6.6.3.3.4 Protection temp. 3 (indice de menu 5.2.3.4)

#### P 5.2.3.4.1 Entrée temp. 3

Sélectionner l’entrée du capteur de température pour la protection thermique.

|**Valeur par défaut :**<br>–|**Type de paramètre :**|Sélection|
|---|---|---|
|**Numéro de**<br>5214|**Unité :**|–|
|**paramètre :**|||
|**Type de données :**<br>UINT|**Type d’accès :**|Lecture/écriture|

![](../../_img/p0140-19.png){width=701px}

<span id="page-141"></span>

#### P 5.2.3.4.2 Temp. 3 limite 1

Configurer le niveau de température pour émettre un avertissement.

|**Valeur par défaut :**|120|**Type de paramètre :**|Plage (-300 à 300)|
|---|---|---|---|
|**Numéro de**|5215|**Unité :**|°C|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

P 5.2.3.4.3 Temp. 3 limite 2

Configurer le niveau de température pour générer une réponse de protection.

|**Valeur par défaut :**|150|**Type de paramètre :**|Plage (-300 à 300)|
|---|---|---|---|
|**Numéro de**|5216|**Unité :**|°C|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

P 5.2.3.4.4 Réponse temp. 3 limite 2

Sélectionner la réponse en cas de dépassement de limite.

|**Valeur par défaut :**|9 (Défaut, rampe vers roue libre)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|5217|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|3|Avertissement|Le variateur émet un avertissement.|
|9|Défaut, rampe vers roue libre|Émet un défaut, décélère et se met en roue libre.|
|10|Défaut|Le variateur émet un défaut et met le moteur en roue libre.|

### 6.6.3.3.5 Protection temp. 4 (indice de menu 5.2.3.5)

P 5.2.3.5.1 Entrée temp. 4

Sélectionner l’entrée du capteur de température pour la protection thermique.

|**Valeur par défaut :**<br>–|**Type de paramètre :**|Sélection|
|---|---|---|
|**Numéro de**<br>5218|**Unité :**|–|
|**paramètre :**|||
|**Type de données :**<br>UINT|**Type d’accès :**|Lecture/écriture|

P 5.2.3.5.2 Temp. 4 limite 1

Configurer le niveau de température pour émettre un avertissement.

|**Valeur par défaut :**|120|**Type de paramètre :**|Plage (-300 à 300)|
|---|---|---|---|
|**Numéro de**|5219|**Unité :**|°C|
|**paramètre :**||||

![](../../_img/p0141-20.png){width=701px}

<span id="page-142"></span>

|**Type de données :**<br>REAL|**Type d’accès :**|Lecture/écriture|
|---|---|---|
|5.2.3.5.3 Temp. 4 limite 2<br>onfigurer le niveau de température pour génére<br>**Valeur par défaut :**<br>150|r une réponse de protection.<br>**Type de paramètre :**|Plage (-300 à 300)|
|**Numéro de**<br>5220|**Unité :**|°C|
|**paramètre :**|||
|**Type de données :**<br>REAL|**Type d’accès :**|Lecture/écriture|

P 5.2.3.5.3 Temp. 4 limite 2

Configurer le niveau de température pour générer une réponse de protection.

P 5.2.3.5.4 Réponse temp. 4 limite 2

Sélectionner la réponse en cas de dépassement de limite.

|**Valeur par défaut :**|9 (Défaut, rampe vers roue libre)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|5221|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|3|Avertissement|Le variateur émet un avertissement.|
|9|Défaut, rampe vers roue libre|Émet un défaut, décélère et se met en roue libre.|
|10|Défaut|Le variateur émet un défaut et met le moteur en roue libre.|

### 6.6.3.3.6 Protection temp. 5 (indice de menu 5.2.3.6)

P 5.2.3.6.1 Entrée temp. 5

Sélectionner l’entrée du capteur de température pour la protection thermique.

|**Valeur par défaut :**|–<br>**Type de paramètre :**|Sélection|
|---|---|---|
|**Numéro de**<br>**paramètre :**|5222<br>**Unité :**|–|
|**Type de données :**|UINT<br>**Type d’accès :**|Lecture/écriture|
|5.2.3.6.2 Temp. 5 l<br>onfigurer le niveau d<br>**Valeur par défaut :**|imite 1<br>e température pour émettre un avertissement.<br>120<br>**Type de paramètre :**|Plage (-300 à 300)|
|**Numéro de**<br>**paramètre :**|5223<br>**Unité :**|°C|
|**Type de données :**<br>5.2.3.6.3 Temp. 5 l|REAL<br>**Type d’accès :**<br>imite 2|Lecture/écriture|
|onfigurer le niveau d<br>**Valeur par défaut :**|e température pour générer une réponse de protection.<br>150<br>**Type de paramètre :**|Plage (-300 à 300)|

P 5.2.3.6.2 Temp. 5 limite 1

Configurer le niveau de température pour émettre un avertissement.

P 5.2.3.6.3 Temp. 5 limite 2

Configurer le niveau de température pour générer une réponse de protection.

![](../../_img/p0142-18.png){width=701px}

<span id="page-143"></span>

|**Numéro de**|5224|**Unité :**|°C|
|---|---|---|---|
|**paramètre :**||||
|**Type de données :**<br>5.2.3.6.4 Réponse<br>électionner la répons|REAL<br>temp. 5 limite 2<br>e en cas de dépassement de limite.|**Type d’accès :**|Lecture/écriture|
|**Valeur par défaut :**|9 (Défaut, rampe vers roue libre)|**Type de paramètre :**|Sélection|
|**Numéro de**|5225|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

P 5.2.3.6.4 Réponse temp. 5 limite 2

Sélectionner la réponse en cas de dépassement de limite.

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|3|Avertissement|Le variateur émet un avertissement.|
|9|Défaut, rampe vers roue libre|Émet un défaut, décélère et se met en roue libre.|
|10|Défaut|Le variateur émet un défaut et met le moteur en roue libre.|

### 6.6.3.3.7 Protection temp. 6 (indice de menu 5.2.3.7)

P 5.2.3.7.1 Entrée temp. 6

Sélectionner l’entrée du capteur de température pour la protection thermique.

|**Valeur par défaut :**<br>–|**Type de paramètre :**|Sélection|
|---|---|---|
|**Numéro de**<br>5226|**Unité :**|–|
|**paramètre :**|||
|**Type de données :**<br>UINT|**Type d’accès :**|Lecture/écriture|

P 5.2.3.7.2 Temp. 6 limite 1

Configurer le niveau de température pour émettre un avertissement.

|**Valeur par défaut :**|120|**Type de paramètre :**|Plage (-300 à 300)|
|---|---|---|---|
|**Numéro de**|5227|**Unité :**|°C|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

P 5.2.3.7.3 Temp. 6 limite 2

Configurer le niveau de température pour générer une réponse de protection.

|**Valeur par défaut :**|150|**Type de paramètre :**|Plage (-300 à 300)|
|---|---|---|---|
|**Numéro de**|5228|**Unité :**|°C|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

P 5.2.3.7.4 Réponse temp. 6 limite 2

Sélectionner la réponse en cas de dépassement de limite.

<span id="page-144"></span>

|**Valeur par défaut :**|9 (Défaut, rampe vers roue libre)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|5229|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|3|Avertissement|Le variateur émet un avertissement.|
|9|Défaut, rampe vers roue libre|Émet un défaut, décélère et se met en roue libre.|
|10|Défaut|Le variateur émet un défaut et met le moteur en roue libre.|

## 6.6.3.4 Détection de rotor bloqué (indice de menu 5.2.6)

### P 5.2.6.1 Réponse rotor bloqué

Sélectionner la réaction du variateur en cas de détection d’un rotor bloqué.

|**Valeur par défaut :**|0 (Pas de réponse)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|2370|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Pas de réponse|L’événement est ignoré.|
|3|Avertissement|Le variateur émet un avertissement.|
|1|Défaut|Le variateur émet un défaut et met le moteur en roue libre.|

### P 5.2.6.2 Vitesse max. rotor bloqué

Définit la vitesse maximale pour la vérification d’un rotor bloqué.

|**Valeur par défaut :**|10|**Type de paramètre :**|Plage (0 à 100)|
|---|---|---|---|
|**Numéro de**|2371|**Unité :**|Hz|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### P 5.2.6.3 Temps de détection de rotor bloqué

Configurer la durée pendant laquelle le rotor peut être bloqué avant qu’une réponse ne se déclenche.

|**Valeur par défaut :**|0,5|**Type de paramètre :**|Plage (0.1 à 100)|
|---|---|---|---|
|**Numéro de**|2372|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

<span id="page-145"></span>

## 6.6.3.5 Détection perte de charge (indice de menu 5.2.7)

### P 5.2.7.1 Réponse perte de charge

Sélectionner une action pour la détection de perte de charge. La détection de perte de charge est active si la vitesse du moteur est supérieure à 15 Hz.

|**Valeur par défaut :**|0 (Pas de réponse)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|9072|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Pas de réponse|L’événement est ignoré.|
|1|Info|L’événement est enregistré dans le journal des événements.|
|3|Avertissement|Le variateur émet un avertissement.|
|9|Défaut, rampe vers roue libre|Émet un défaut, décélère et se met en roue libre.|
|10|Défaut|Le variateur émet un défaut et met le moteur en roue libre.|

### P 5.2.7.2 Niveau de couple de détection de perte de charge

Configurer le niveau minimal du couple moteur autorisé en % du couple moteur nominal. La détection de perte de charge peut être activée en dessous du niveau défini.

|**Valeur par défaut :**|10|**Type de paramètre :**|Plage (5 à 100)|
|---|---|---|---|
|**Numéro de**|9070|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### P 5.2.7.3 Temporisation de détection de perte de charge

Configurer la durée minimale pendant laquelle le couple doit être inférieur à la limite de détection avant l’activation de l’exception de perte de charge.

|**Valeur par défaut :**|10|**Type de paramètre :**|Plage (0 à 600)|
|---|---|---|---|
|**Numéro de**|9071|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

## 6.6.3.6 Perte de connexion IHM (indice de menu 5.2.9)

### P 5.2.9.1 Réponse de perte de connexion IHM

Sélectionner la réponse en cas de perte de connexion au panneau de commande ou à l’outil PC alors qu’ils ont le contrôle. La réponse se produit après la temporisation définie au point 5.2.9.2. Temporisation de perte de connexion IHM.

|**Valeur par défaut :**|10 (Défaut)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|5420|**Unité :**|–|
|**paramètre :**||||

![](../../_img/p0145-18.png){width=701px}

<span id="page-146"></span>

|**Type de données :**<br>oici les sélections po|UINT<br>ur le paramètre.|**Type d’accès :**<br>Lecture/écriture|
|---|---|---|
|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|**sélection**|||
|0|Pas de réponse|L’événement est ignoré.|
|2|Info|L’événement est enregistré dans le journal des événements.|
|4|Avertissement – Non volatile|Le variateur émet un avertissement qui reste actif jusqu’à ce qu’il<br>soit acquitté par une réinitialisation.|
|9|Défaut, rampe vers roue libre|Émet un défaut, décélère et se met en roue libre.|
|10|Défaut|Le variateur émet un défaut et met le moteur en roue libre.|

Voici les sélections pour le paramètre.

### P 5.2.9.2 Temporisation de perte connexion IHM

Configurer la temporisation en secondes avant que la réponse sélectionnée ne soit déclenchée après perte de connexion entre le variateur et le panneau de commande ou l’outil PC.

|**Valeur par défaut :**|5|**Type de paramètre :**|Plage (0 à 120)|
|---|---|---|---|
|**Numéro de**|5421|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

## 6.6.3.7 Zéro signal (indice de menu 5.2.15)

### P 5.2.15.2 Réponse zéro signal

Sélectionner la réponse du variateur en cas d’absence de signal d’entrée (zéro signal).

|**Valeur par défaut :**|3 (Avertissement)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|4555|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Aucune action|L’événement est ignoré.|
|1|Info|L’événement est enregistré dans le journal des événements.|
|3|Avertissement|Le variateur émet un avertissement.|
|10|Défaut|Le variateur émet un défaut.|

## 6.6.3.8 Gestion du retour (indice de menu 5.2.16)

### P 5.2.16.1 Réponse gestion perte retour

Sélectionner la réponse du variateur en cas de panne du codeur/résolveur.

|**Valeur par défaut :**<br>10 (Roue libre)|**Type de paramètre :**<br>Sélection|
|---|---|

<span id="page-147"></span>

|**Numéro de**|4600|**Unité :**<br>–|
|---|---|---|
|**paramètre :**|||
|**Type de données :**|UINT|**Type d’accès :**<br>Lecture/écriture|
|oici les sélections po<br>**Numéro de**<br>**sélection**|ur le paramètre.<br>**Nom de la sélection**|**Description de la sélection**|
|3|Passer en boucle ouverte et continuer|Le variateur passe en mode boucle ouverte et continue de<br>fonctionner.|
|9|Basculer en boucle ouverte et décélérer|Le variateur passe en mode boucle ouverte et décélère jusqu’à|
||jusqu’à l’arrêt|s’arrêter.|
|10|Roue libre|Le variateur met le moteur en roue libre.|

Voici les sélections pour le paramètre.
