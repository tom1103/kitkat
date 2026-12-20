# 6.11 Connectivité (indice de menu 10)

## 6.11.1 Vue d’ensemble de la connectivité

Cette section contient des informations sur la configuration et la surveillance de tous les types d’interfaces de communication, ainsi que sur les protocoles de communication et de bus de terrain disponibles. Les interfaces suivantes sont disponibles :

- Interface de communication X0

- Interface communication X1/X2

Protocoles de gestion de réseau et de bus de terrain disponibles :

- SNMP

- PROFINET

- MODBUS TCP

- EtherNet/IP

- EtherCAT

- OPC UA

Pour plus d'informations, reportez-vous au guide du bus de terrain correspondant.

## 6.11.2 Interfaces de communication (indice de menu 10.2)

### 6.11.2.1 Réglages hôtes (indice de menu 10.2.1)

#### P 10.2.1.1 Nom de domaine pleinement qualifié

Nom de domaine entièrement qualifié. Se compose d’un libellé de nom d’hôte et d’au moins 1 domaine de niveau supérieur, séparé par le symbole « . » avec un max. de 240 caractères au total. Chaque étiquette contient jusqu’à 63 caractères, commence par une lettre en minuscule et se termine par un caractère alphanumérique en minuscule et comporte uniquement à l’intérieur des caractères alphanumériques en minuscule et « - ».

<span id="page-329"></span>

|**Valeur par défaut :**|\*|**Type de paramètre :**|Plage (\* à \*)|
|---|---|---|---|
|**Numéro de**|7036|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|STRING|**Type d’accès :**|Lecture/écriture|

### 6.11.2.2 Interface Ethernet X0 (indice de menu 10.2.2)

#### S 10.2.2.1 Réglages IPv4

Ce menu permet la configuration IP de l’interface.

#### S 10.2.2.2 État IPv4

Ce menu contient des informations sur la configuration IP de l’interface.

#### 6.11.2.2.1 Réglages IPv4 de l’interface X0

La vue des réglages IPv4 de l’interface Ethernet X0 contient les champs suivants :

- Interface X0 MAC address

- IPv4 addressing method

- Requested IPv4 address

- Requested IPv4 SUBNET mask

- Requested IPv4 gateway address

- Enable ACD

- DNS server 1

- DNS server 2

#### 6.11.2.2.2 Interface X0 IPv4 Status

La vue d’état IPv4 de l’interface Ethernet X0 contient les champs suivants :

- Interface X0 MAC address

- IPv4 addressing method

- Actual IPv4 address

- Actual IPv4 SUBNET mask

- Actual IPv4 gateway address

- DHCP server

- Actual DNS server 1

- Actual DNS server 2

- ACD activity

### 6.11.2.3 Réglages de l’interface Ethernet X1/X2 (indice de menu 10.2.3)

#### S 10.2.3.1 Réglages IPv4

Ce menu permet la configuration IP de l’interface.

#### S 10.2.3.2 État IPv4

Ce menu contient des informations sur la configuration IP de l’interface.

<span id="page-330"></span>

#### 6.11.2.3.1 Interface X1/X2 IPv4 Settings

La vue des réglages IPv4 de l’interface Ethernet X1/X2 contient les champs suivants :

- Interface X1 MAC address

- IPv4 addressing method

- Requested IPv4 address

- Requested IPv4 SUBNET mask

- Requested IPv4 gateway address

- Enable ACD

- DNS server 1

- DNS server 2

#### 6.11.2.3.2 État IPv4 de l’interface X1/X2

La vue d’état IPv4 de l’interface Ethernet X1/X2 contient les champs suivants :

- Interface X1 MAC address

- IPv4 addressing method

- Actual IPv4 address

- Actual IPv4 SUBNET mask

- Actual IPv4 gateway address

- DHCP server

- Actual DNS server 1

- Actual DNS server 2

- ACD activity

### 6.11.2.4 Port Ethernet X0 (indice de menu 10.2.4)

#### 6.11.2.4.1 Réglages X0 (indice de menu 10.2.4.2)

P 10.2.4.2.5 Configuration de la liaison X0

Sélectionner la configuration des paramètres de la liaison Ethernet.

|**Valeur par défaut :**|0 (Négociation auto)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|7047|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|USINT|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Négociation auto.|Le variateur gère les réglages de vitesse et duplex.|
|1|Duplex intégral 10 Mbit/s|10 Mbit/s avec duplex intégral.|
|2|Semi-duplex 10 Mbit/s|10 Mbit/s avec semi-duplex.|
|3|Duplex intégral 100 Mbit/s|100 Mbit/s avec duplex intégral.|
|4|100 Mbit/s semi-duplex|100 Mbit/s avec semi-duplex.|

<span id="page-331"></span>

### 6.11.2.5 Port Ethernet X1 (indice de menu 10.2.5)

#### 6.11.2.5.1 Réglages X1 (indice de menu 10.2.5.2)

P 10.2.5.2.5 Configuration de la liaison X1

Sélectionner la configuration des paramètres de la liaison Ethernet.

|**Valeur par défaut :**|0 (Négociation auto)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|7048|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|USINT|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Négociation auto.|Le variateur gère les réglages de vitesse et duplex.|
|1|Duplex intégral 10 Mbit/s|10 Mbit/s avec duplex intégral.|
|2|Semi-duplex 10 Mbit/s|10 Mbit/s avec semi-duplex.|
|3|Duplex intégral 100 Mbit/s|100 Mbit/s avec duplex intégral.|
|4|100 Mbit/s semi-duplex|100 Mbit/s avec semi-duplex.|

### 6.11.2.6 Port Ethernet X2 (indice de menu 10.2.6)

#### 6.11.2.6.1 Réglages X2 (indice de menu 10.2.6.2)

P 10.2.6.2.5 Configuration de la liaison X2

Sélectionner la configuration des paramètres de la liaison Ethernet.

|**Valeur par défaut :**|0 (Négociation auto)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|7049|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|USINT|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Négociation auto.|Le variateur gère les réglages de vitesse et duplex.|
|1|Duplex intégral 10 Mbit/s|10 Mbit/s avec duplex intégral.|
|2|Semi-duplex 10 Mbit/s|10 Mbit/s avec semi-duplex.|
|3|Duplex intégral 100 Mbit/s|100 Mbit/s avec duplex intégral.|
|4|100 Mbit/s semi-duplex|100 Mbit/s avec semi-duplex.|

### 6.11.2.7 Duplication de port (indice de menu 10.2.7)

#### S 10.2.7 Duplication de port

Activer/désactiver la fonction de duplication de port pour le dépannage du réseau à l’aide d’un outil d’analyse de réseau.

<span id="page-332"></span>

### 6.11.2.8 Port RS485 X4 (indice de menu 10.2.8)

#### Écran S non trouvé. ID = 9801414

## 6.11.3 Protocoles (indice de menu 10.3)

### 6.11.3.1 Réglages généraux (indice de menu 10.3.1)

#### P 10.3.1.2 Profil bus de terrain

Sélectionner le profil de bus de terrain. Cette sélection affecte l’interprétation du mot de contrôle et du mot d’état.

|**Valeur par défaut :**|101 (Profil de vitesse iC)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|1301|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|101|Profil de vitesse iC|Le mot de contrôle du bus de terrain et le mot d’état sont<br>interprétés conformément au paramètre Profil de vitesse iC.|
|201|Télégramme standard 1 PROFIdrive|Le mot de contrôle du bus de terrain et le mot d’état sont<br>interprétés conformément à la norme PROFIdrive Télégramme<br>standard 1.|
|302|Mode de vitesse CiA402|Le mot de contrôle du bus de terrain et le mot d’état sont<br>interprétés conformément à la norme mode de vitesse CiA402.|

#### P 10.3.1.3 Réponse défaut du bus de terrain

Sélectionner la réponse en cas de défaut du bus de terrain.

|**Valeur par défaut :**|1 (Info)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|1303|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|1|Info|L’événement est enregistré dans le journal des événements.|
|3|Avertissement|Le variateur émet un avertissement.|
|9|Défaut, rampe vers roue libre|Émet un défaut, décélère et se met en roue libre.|
|10|Défaut|Le variateur émet un défaut et met le moteur en roue libre.|

#### P 10.3.1.4 Réponse pas de connexion au bus de terrain

Sélectionner la réponse en cas d’absence de connexion au bus de terrain.

<span id="page-333"></span>

|**Valeur par défaut :**|1 (Info)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|1327|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|1|Info|L’événement est enregistré dans le journal des événements.|
|3|Avertissement|Le variateur émet un avertissement.|
|9|Défaut, rampe vers roue libre|Émet un défaut, décélère et se met en roue libre.|
|10|Défaut|Le variateur émet un défaut et met le moteur en roue libre.|

#### P 10.3.1.6 Temps dépassement données de process

Configurer le temps de dépassement. Si les données de process ne sont pas reçues dans le délai imparti, une temporisation des données de process se déclenche.

|**Valeur par défaut :**|1|**Type de paramètre :**|Plage (0 à 18000)|
|---|---|---|---|
|**Numéro de**|1340|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

#### P 10.3.1.12 Réponse temps dépassement données de process

Sélectionner la réponse en cas de temporisation des données de process.

|**Valeur par défaut :**|10 (Défaut)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|1341|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**<br>**sélection**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|1|Info|L’événement est enregistré dans le journal des événements.|
|3|Avertissement|Le variateur émet un avertissement.|
|5|Avertissement – Changement de source de<br>commande|Le variateur émet un avertissement et la source de commande<br>passe à l’option sélectionnée lorsque l’avertissement de<br>temporisation est actif. La source de commande revient à la<br>source d’origine lorsque les données de traitement du bus de<br>terrain sont rétablies.|
|6|Avertissement – Changement de la source<br>de commande – Non volatil|Le variateur émet un avertissement et la source de commande<br>passe à l’option sélectionnée lorsque l’avertissement de<br>temporisation est actif. La source de commande nécessite un<br>ordre de réinitialisation pour revenir à l’ordre d’origine après le<br>retour des données de traitement du bus de terrain.|

![](../_img/p0333-13.png){width=702px}

<span id="page-334"></span>

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|9|Défaut, rampe vers roue libre|Émet un défaut, décélère et se met en roue libre.|
|10|Défaut|Le variateur émet un défaut et met le moteur en roue libre.|

#### P 10.3.1.13 Source de commande temps de dépassement données de process

Sélectionner la source de commande alternative à utiliser en cas de dépassement de temps du bus de terrain. Ceci n’est valable qu’en cas d’avertissement ou d’information de temporisation.

|**Valeur par défaut :**|1 (Local Control)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|112|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|1|Commande locale|Le variateur est contrôlé par un panneau de commande connecté.|
|2|Contrôle par bus de terrain|Le variateur est contrôlé via un bus de terrain.|
|3|Contrôle E/S|Le variateur est contrôlé par les E/S.|
|4|Contrôle avancé|Le variateur est contrôlé par une combinaison d’E/S et de bus de|
|||terrain.|

### 6.11.3.2 PROFINET (indice de menu 10.3.2)

#### 6.11.3.2.1 État (indice de menu 10.3.2.1)

S 10.3.2.1.1 Rapport PROFINET

#### 6.11.3.2.2 Configuration (indice de menu 10.3.2.2)

P 10.3.2.2.1 Nom de la station

Configurer le nom de la station. L’appareil PROFINET est identifié par son nom de station. Chaque nom doit être unique sur le réseau.

|**Valeur par défaut :**|–|**Type de paramètre :**|Plage (\* à \*)|
|---|---|---|---|
|**Numéro de**|7080|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|STRING|**Type d’accès :**|Lecture/écriture|

#### 6.11.3.2.3 Diagnostic (indice de menu 10.3.2.3)

##### P 10.3.2.3.1 Diagnostic de défaut

Active le défaut de diagnostic. Lorsque cette option est désactivée, l’appareil n’envoie aucun message de diagnostic PROFINET portant la mention de gravité « Défaut » en présence d’un défaut sur l’appareil.

|**Valeur par défaut :**<br>1 (Activé)|**Type de paramètre :**<br>Sélection|
|---|---|

<span id="page-335"></span>

|**Numéro de**|7081|**Unité :**|–|
|---|---|---|---|
|**paramètre :**||||
|**Type de données :**|BOOL|**Type d’accès :**|Lecture/écriture|
|oici les sélections po<br>**Numéro de**|ur le paramètre.<br>**Nom de la sélection**|**Description de la sélection**||
|**sélection**||||
|0|Désactivé|Désactive la fonction.||
|1|Activée|Active cette fonction.||

Voici les sélections pour le paramètre.

P 10.3.2.3.2 Diagnostic d'avertissement

Active l’avertissement de diagnostic. Si cette option est désactivée, l’appareil n’envoie aucun message de diagnostic PROFINET avec la mention de gravité « Maintenance requise » en présence d’un avertissement.

|**Valeur par défaut :**|1 (Activé)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|7083|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|BOOL|**Type d’accès :**|Lecture/écriture|

![](../_img/p0335-07.png){width=362px}

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Désactivé|Désactive la fonction.|
|1|Activée|Active cette fonction.|

### 6.11.3.3 Modbus (indice de menu 10.3.3)

#### 6.11.3.3.1 Configuration (indice de menu 10.3.3.2)

P 10.3.3.2.1 Stockage non volatil

Sélectionner si le stockage non volatil est actif pour les écritures Modbus.

|**Valeur par défaut :**|0 (désactivé)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**<br>**paramètre :**|7061|**Unité :**|–|
|**Type de données :**|BOOL|**Type d’accès :**|Lecture/écriture|
|oici les sélections po<br>**Numéro de**<br>**sélection**|ur le paramètre.<br>**Nom de la sélection**|**Description de la sélection**||
|0|Désactivé|Les écritures Modbus ne sont p<br>non volatil.|as consignées dans le stockage|
|1|Activée|Les écritures Modbus sont cons|ignées sur un stockage non volatil.|

Voici les sélections pour le paramètre.

P 10.3.3.2.3 Ordre des octets

Sélectionner l’ordre des octets.

<span id="page-336"></span>

|**Valeur par défaut :**|0 (Big Endian (gros-boutiste))|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**<br>**paramètre :**|7062|**Unité :**|–|
|**Type de données :**<br>oici les sélections po|USINT<br>ur le paramètre.|**Type d’accès :**|Lecture/écriture|
|**Numéro de**<br>**sélection**|**Nom de la sélection**|**Description de la sélection**||
|0|Big Endian (gros-boutiste)|L’ordre des octets est défini co<br>significative à gauche.|mme big-endian– Valeur la plus|
|1<br>10.3.3.2.4 Ordre d<br>électionner l’ordre de|Little Endian<br>es mots<br>s mots.|L’ordre des octets est défini co<br>La valeur la moins importante|mme little endian (petit-boutiste) –<br>à gauche.|
|**Valeur par défaut :**|1 (Little Endian)|**Type de paramètre :**|Sélection|
|**Numéro de**<br>**paramètre :**|7063|**Unité :**|–|
|**Type de données :**|USINT|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

P 10.3.3.2.4 Ordre des mots

Sélectionner l’ordre des mots.

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Big Endian (gros-boutiste)|L’ordre des octets est défini comme big-endian– Valeur la plus<br>significative à gauche.|
|1|Little Endian|L’ordre des octets est défini comme little endian (petit-boutiste) –<br>La valeur la moins importante à gauche.|

### 6.11.3.4 EtherNet/IP (indice de menu 10.3.4)

#### 6.11.3.4.1 État (indice de menu 10.3.4.1)

S 10.3.4.1.1 Rapport Ethernet/IP

6.11.3.5 **EtherCAT (indice de menu 10.3.5)**

6.11.3.5.1 **État (indice de menu 10.3.5.1)**

S 10.3.5.2.1 Rapport EtherCAT

#### 6.11.3.5.2 Configuration (indice de menu 10.3.5.2)

P 10.3.5.2.1 ID de l’appareil

L’identification explicite de l’appareil EtherCAT est une fonction optionnelle permettant d’identifier explicitement un esclave EtherCAT. Si elle est définie, la valeur doit être unique dans une configuration réseau.

<span id="page-337"></span>

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0 à 65535)|
|---|---|---|---|
|**Numéro de**|7084|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

### 6.11.3.6 OPC UA (indice de menu 10.3.6)

#### 6.11.3.6.1 État (indice de menu 10.3.6.1)

S 10.3.6.1.1 Rapport OPC UA

#### 6.11.3.6.2 Configuration (indice de menu 10.3.6.2)

P 10.3.6.2.1 Sélection d’interface

Sélectionner l’interface pour OPC UA.

|**Valeur par défaut :**|1 (X0)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|7086|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|USINT|**Type d’accès :**|Lecture/écriture|

![](../_img/p0337-10.png){width=362px}

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Aucun|Aucune interface pour OPC UA.|
|1|X0|Interface X0 pour OPC UA.|
|2|X1/X2|Interface X1/X2 pour OPC UA.|

P 10.3.6.2.2 URL de connexion inversée

Configurer l’URL de connexion inversée OPC UA. Effacer pour supprimer la connexion inversée.

|**Valeur par défaut :**<br>–|**Type de paramètre :**|Plage (\* à \*)|
|---|---|---|
|**Numéro de**<br>7085|**Unité :**|–|
|**paramètre :**|||
|**Type de données :**<br>STRING|**Type d’accès :**|Lecture/écriture|

<span id="page-338"></span>
