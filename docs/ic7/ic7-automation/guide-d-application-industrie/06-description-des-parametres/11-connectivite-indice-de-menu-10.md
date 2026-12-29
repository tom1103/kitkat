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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>\*</td><td><strong>Type de paramètre :</strong></td><td>Plage (\* à \*)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>7036</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>STRING</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 (Négociation auto)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>7047</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>USINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Négociation auto.</td><td>Le variateur gère les réglages de vitesse et duplex.</td></tr>
<tr><td>1</td><td>Duplex intégral 10 Mbit/s</td><td>10 Mbit/s avec duplex intégral.</td></tr>
<tr><td>2</td><td>Semi-duplex 10 Mbit/s</td><td>10 Mbit/s avec semi-duplex.</td></tr>
<tr><td>3</td><td>Duplex intégral 100 Mbit/s</td><td>100 Mbit/s avec duplex intégral.</td></tr>
<tr><td>4</td><td>100 Mbit/s semi-duplex</td><td>100 Mbit/s avec semi-duplex.</td></tr>
</table>
</div>

<span id="page-331"></span>

### 6.11.2.5 Port Ethernet X1 (indice de menu 10.2.5)

#### 6.11.2.5.1 Réglages X1 (indice de menu 10.2.5.2)

P 10.2.5.2.5 Configuration de la liaison X1

Sélectionner la configuration des paramètres de la liaison Ethernet.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 (Négociation auto)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>7048</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>USINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Négociation auto.</td><td>Le variateur gère les réglages de vitesse et duplex.</td></tr>
<tr><td>1</td><td>Duplex intégral 10 Mbit/s</td><td>10 Mbit/s avec duplex intégral.</td></tr>
<tr><td>2</td><td>Semi-duplex 10 Mbit/s</td><td>10 Mbit/s avec semi-duplex.</td></tr>
<tr><td>3</td><td>Duplex intégral 100 Mbit/s</td><td>100 Mbit/s avec duplex intégral.</td></tr>
<tr><td>4</td><td>100 Mbit/s semi-duplex</td><td>100 Mbit/s avec semi-duplex.</td></tr>
</table>
</div>

### 6.11.2.6 Port Ethernet X2 (indice de menu 10.2.6)

#### 6.11.2.6.1 Réglages X2 (indice de menu 10.2.6.2)

P 10.2.6.2.5 Configuration de la liaison X2

Sélectionner la configuration des paramètres de la liaison Ethernet.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 (Négociation auto)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>7049</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>USINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Négociation auto.</td><td>Le variateur gère les réglages de vitesse et duplex.</td></tr>
<tr><td>1</td><td>Duplex intégral 10 Mbit/s</td><td>10 Mbit/s avec duplex intégral.</td></tr>
<tr><td>2</td><td>Semi-duplex 10 Mbit/s</td><td>10 Mbit/s avec semi-duplex.</td></tr>
<tr><td>3</td><td>Duplex intégral 100 Mbit/s</td><td>100 Mbit/s avec duplex intégral.</td></tr>
<tr><td>4</td><td>100 Mbit/s semi-duplex</td><td>100 Mbit/s avec semi-duplex.</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>101 (Profil de vitesse iC)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1301</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>101</td><td>Profil de vitesse iC</td><td>Le mot de contrôle du bus de terrain et le mot d’état sont interprétés conformément au paramètre Profil de vitesse iC.</td></tr>
<tr><td>201</td><td>Télégramme standard 1 PROFIdrive</td><td>Le mot de contrôle du bus de terrain et le mot d’état sont interprétés conformément à la norme PROFIdrive Télégramme standard 1.</td></tr>
<tr><td>302</td><td>Mode de vitesse CiA402</td><td>Le mot de contrôle du bus de terrain et le mot d’état sont interprétés conformément à la norme mode de vitesse CiA402.</td></tr>
</table>
</div>

#### P 10.3.1.3 Réponse défaut du bus de terrain

Sélectionner la réponse en cas de défaut du bus de terrain.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1 (Info)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1303</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>1</td><td>Info</td><td>L’événement est enregistré dans le journal des événements.</td></tr>
<tr><td>3</td><td>Avertissement</td><td>Le variateur émet un avertissement.</td></tr>
<tr><td>9</td><td>Défaut, rampe vers roue libre</td><td>Émet un défaut, décélère et se met en roue libre.</td></tr>
<tr><td>10</td><td>Défaut</td><td>Le variateur émet un défaut et met le moteur en roue libre.</td></tr>
</table>
</div>

#### P 10.3.1.4 Réponse pas de connexion au bus de terrain

Sélectionner la réponse en cas d’absence de connexion au bus de terrain.

<span id="page-333"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1 (Info)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1327</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>1</td><td>Info</td><td>L’événement est enregistré dans le journal des événements.</td></tr>
<tr><td>3</td><td>Avertissement</td><td>Le variateur émet un avertissement.</td></tr>
<tr><td>9</td><td>Défaut, rampe vers roue libre</td><td>Émet un défaut, décélère et se met en roue libre.</td></tr>
<tr><td>10</td><td>Défaut</td><td>Le variateur émet un défaut et met le moteur en roue libre.</td></tr>
</table>
</div>

#### P 10.3.1.6 Temps dépassement données de process

Configurer le temps de dépassement. Si les données de process ne sont pas reçues dans le délai imparti, une temporisation des données de process se déclenche.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 18000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1340</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

#### P 10.3.1.12 Réponse temps dépassement données de process

Sélectionner la réponse en cas de temporisation des données de process.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>10 (Défaut)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1341</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>1</td><td>Info</td><td>L’événement est enregistré dans le journal des événements.</td></tr>
<tr><td>3</td><td>Avertissement</td><td>Le variateur émet un avertissement.</td></tr>
<tr><td>5</td><td>Avertissement – Changement de source de commande</td><td>Le variateur émet un avertissement et la source de commande passe à l’option sélectionnée lorsque l’avertissement de temporisation est actif. La source de commande revient à la source d’origine lorsque les données de traitement du bus de terrain sont rétablies.</td></tr>
<tr><td>6</td><td>Avertissement – Changement de la source de commande – Non volatil</td><td>Le variateur émet un avertissement et la source de commande passe à l’option sélectionnée lorsque l’avertissement de temporisation est actif. La source de commande nécessite un ordre de réinitialisation pour revenir à l’ordre d’origine après le retour des données de traitement du bus de terrain.</td></tr>
</table>
</div>

![](../_img/p0333-13.png){width=702px}

<span id="page-334"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>9</td><td>Défaut, rampe vers roue libre</td><td>Émet un défaut, décélère et se met en roue libre.</td></tr>
<tr><td>10</td><td>Défaut</td><td>Le variateur émet un défaut et met le moteur en roue libre.</td></tr>
</table>
</div>

#### P 10.3.1.13 Source de commande temps de dépassement données de process

Sélectionner la source de commande alternative à utiliser en cas de dépassement de temps du bus de terrain. Ceci n’est valable qu’en cas d’avertissement ou d’information de temporisation.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1 (Local Control)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>112</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>1</td><td>Commande locale</td><td>Le variateur est contrôlé par un panneau de commande connecté.</td></tr>
<tr><td>2</td><td>Contrôle par bus de terrain</td><td>Le variateur est contrôlé via un bus de terrain.</td></tr>
<tr><td>3</td><td>Contrôle E/S</td><td>Le variateur est contrôlé par les E/S.</td></tr>
<tr><td>4</td><td>Contrôle avancé</td><td>Le variateur est contrôlé par une combinaison d’E/S et de bus de terrain.</td></tr>
</table>
</div>

### 6.11.3.2 PROFINET (indice de menu 10.3.2)

#### 6.11.3.2.1 État (indice de menu 10.3.2.1)

S 10.3.2.1.1 Rapport PROFINET

#### 6.11.3.2.2 Configuration (indice de menu 10.3.2.2)

P 10.3.2.2.1 Nom de la station

Configurer le nom de la station. L’appareil PROFINET est identifié par son nom de station. Chaque nom doit être unique sur le réseau.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Plage (\* à \*)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>7080</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>STRING</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

#### 6.11.3.2.3 Diagnostic (indice de menu 10.3.2.3)

##### P 10.3.2.3.1 Diagnostic de défaut

Active le défaut de diagnostic. Lorsque cette option est désactivée, l’appareil n’envoie aucun message de diagnostic PROFINET portant la mention de gravité « Défaut » en présence d’un défaut sur l’appareil.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1 (Activé)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
</table>
</div>

<span id="page-335"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Numéro de paramètre :</strong></td><td>7081</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>BOOL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Désactivé</td><td>Désactive la fonction.</td></tr>
<tr><td>1</td><td>Activée</td><td>Active cette fonction.</td></tr>
</table>
</div>

P 10.3.2.3.2 Diagnostic d'avertissement

Active l’avertissement de diagnostic. Si cette option est désactivée, l’appareil n’envoie aucun message de diagnostic PROFINET avec la mention de gravité « Maintenance requise » en présence d’un avertissement.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1 (Activé)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>7083</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>BOOL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

![](../_img/p0335-07.png){width=362px}

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Désactivé</td><td>Désactive la fonction.</td></tr>
<tr><td>1</td><td>Activée</td><td>Active cette fonction.</td></tr>
</table>
</div>

### 6.11.3.3 Modbus (indice de menu 10.3.3)

#### 6.11.3.3.1 Configuration (indice de menu 10.3.3.2)

P 10.3.3.2.1 Stockage non volatil

Sélectionner si le stockage non volatil est actif pour les écritures Modbus.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 (désactivé)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>7061</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>BOOL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Désactivé</td><td>Les écritures Modbus ne sont pas consignées dans le stockage non volatil.</td></tr>
<tr><td>1</td><td>Activée</td><td>Les écritures Modbus sont consignées sur un stockage non volatil.</td></tr>
</table>
</div>

P 10.3.3.2.3 Ordre des octets

Sélectionner l’ordre des octets.

<span id="page-336"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 (Big Endian (gros-boutiste))</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>7062</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>USINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Big Endian (gros-boutiste)</td><td>L’ordre des octets est défini comme big-endian– Valeur la plus significative à gauche.</td></tr>
<tr><td>1</td><td>Little Endian</td><td>L’ordre des octets est défini comme little endian (petit-boutiste) – La valeur la moins importante à gauche.</td></tr>
</table>
</div>

P 10.3.3.2.4 Ordre des mots

Sélectionner l’ordre des mots.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1 (Little Endian)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>7063</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>USINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Big Endian (gros-boutiste)</td><td>L’ordre des octets est défini comme big-endian– Valeur la plus significative à gauche.</td></tr>
<tr><td>1</td><td>Little Endian</td><td>L’ordre des octets est défini comme little endian (petit-boutiste) – La valeur la moins importante à gauche.</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 65535)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>7084</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### 6.11.3.6 OPC UA (indice de menu 10.3.6)

#### 6.11.3.6.1 État (indice de menu 10.3.6.1)

S 10.3.6.1.1 Rapport OPC UA

#### 6.11.3.6.2 Configuration (indice de menu 10.3.6.2)

P 10.3.6.2.1 Sélection d’interface

Sélectionner l’interface pour OPC UA.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1 (X0)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>7086</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>USINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

![](../_img/p0337-10.png){width=362px}

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Aucun</td><td>Aucune interface pour OPC UA.</td></tr>
<tr><td>1</td><td>X0</td><td>Interface X0 pour OPC UA.</td></tr>
<tr><td>2</td><td>X1/X2</td><td>Interface X1/X2 pour OPC UA.</td></tr>
</table>
</div>

P 10.3.6.2.2 URL de connexion inversée

Configurer l’URL de connexion inversée OPC UA. Effacer pour supprimer la connexion inversée.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Plage (\* à \*)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>7085</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>STRING</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

<span id="page-338"></span>
