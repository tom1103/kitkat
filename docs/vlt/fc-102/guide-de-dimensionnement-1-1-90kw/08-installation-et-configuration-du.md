# 8 Installation et configuration du

## 8.1 Installation et configuration du

### 8.1.1 Vue d'ensemble

Le RS-485 est une interface de bus à deux fils compatible avec une topologie de réseau multipoints, c.-à-d. que des nœuds peuvent être connectés comme un bus ou via des câbles de dérivation depuis un tronçon de ligne commun. Un total de 32 nœuds peut être connecté à un segment de réseau.

Les répéteurs divisent les segments de réseaux.

**AVIS!**

**Chaque répéteur fonctionne comme un nœud au sein du segment sur lequel il est installé. Chaque nœud connecté au sein d'un réseau donné doit disposer d'une adresse de nœud unique pour tous les segments.**

Terminer chaque segment aux deux extrémités, à l'aide soit du commutateur de terminaison (S801) du variateur de fréquence soit d'un réseau de résistances de terminaison polarisé. Utiliser toujours un câble blindé à paire torsadée (STP) pour le câblage du bus et toujours suivre les règles habituelles en matière d'installation.

Il est important de disposer d'une mise à la terre de faible impédance du blindage à chaque nœud, y compris à hautes fréquences. Relier alors une grande surface du blindage à la terre, par exemple à l'aide d'un étrier de serrage ou d'un presse-étoupe conducteur. Il peut être nécessaire d'appliquer des câbles d'égalisation de potentiel pour maintenir le même potentiel de terre dans tout le réseau, en particulier dans les installations comportant des câbles longs.

Pour éviter toute disparité d'impédance, utiliser toujours le même type de câble dans l'ensemble du réseau. Lors du raccordement d'un moteur au variateur de fréquence, utiliser toujours un câble de moteur blindé.

|**Câble**|**Paire torsadée blindée (STP)**|
|---|---|
|Impédance [Ω]|120|
|Longueur de<br>câble [m]|1200 max. (y compris les câbles de<br>dérivation)<br>500 max. de station à station|

**Tableau 8.1 Câble : spécifications**

Un ou plusieurs variateurs de fréquence peuvent être raccordés à un contrôleur (ou maître) à l'aide de l'interface normalisée RS-485. La borne 68 est raccordée au signal P (TX+, RX+) tandis que la borne 69 est raccordée au signal N (TX-, RX-). Voir les dessins au paragraphe chapitre 6.8.3 Mise à la terre des câbles de commande blindés.

Utiliser des liaisons parallèles pour raccorder plusieurs variateurs de fréquence au même maître.

![](_img/p0148-17.png){width=296px}

![](_img/p0148-18.png){width=52px}

**Illustration 8.1 Connexions parallèles**

Afin d'éviter des courants d'égalisation de potentiel dans le blindage, relier celui-ci à la terre via la borne 61 connectée au châssis par une liaison RC.

![](_img/p0148-21.png){width=290px}

![](_img/p0148-22.png){width=8px}

**Illustration 8.2 Bornes de la carte de commande**

### 8.1.2 Configuration matérielle du variateur de fréquence

Utiliser le commutateur DIP de terminaison sur la carte de commande principale du variateur de fréquence pour terminer le bus RS-485.

<span id="page-149"></span>

![](_img/p0149-03.png){width=153px}

**Illustration 8.3 Réglage d'usine du commutateur de terminaison**

Le réglage d'usine du commutateur DIP est OFF.

### 8.1.3 Réglage des paramètres du variateur de fréquence pour la communication Modbus

Les paramètres suivants s'appliquent à l'interface RS-485 (port FC) :

|**Paramètre**|**Fonction**|
|---|---|
|8-30 Protocole|Sélectionner le protocole d'application<br>fonctionnant sur l'interface RS-485|
|8-31 Adresse|Définir l'adresse du nœud. Remarque : la<br>plage d'adresse dépend du protocole<br>sélectionné aupar.8-30 Protocole|
|8-32 Vit.<br>transmission|Définir la vitesse de transmission.<br>Remarque : la vitesse de transmission par<br>défaut dépend du protocole sélectionné au<br>par.8-30 Protocole|
|8-33 Parité/bits<br>arrêt|Définir la parité et le nombre de bits d'arrêt.<br>Remarque : la sélection par défaut dépend<br>du protocole sélectionné au par.<br>8-30 Protocole|
|8-35 Retard<br>réponse min.|Spécifier une temporisation minimum entre<br>la réception d'une demande et la<br>transmission d'une réponse. Cela peut servir<br>à surmonter les délais d'exécution du<br>modem.|
|8-36 Retard<br>réponse max|Spécifier une temporisation maximum entre<br>la transmission d'une demande et l'attente<br>d'une réponse.|
|8-37 Retard inter-<br>char max|Spécifier une temporisation maximum entre<br>deux octets reçus pour garantir la tempori-<br>sation si la transmission est interrompue.|

### 8.1.4 Précautions CEM

Les précautions CEM suivantes sont recommandées pour assurer une exploitation sans interférence du réseau RS-485.

Respecter les réglementations nationales et locales en vigueur, par exemple à l'égard de la protection par mise à la terre. Maintenir le câble de communication RS-485 à l'écart des câbles de moteur et de résistance de freinage, afin d'éviter une nuisance réciproque des bruits liés aux hautes fréquences. Normalement, une distance de 200 mm (8 pouces) est suffisante, mais il est recommandé de garder la plus grande distance possible, notamment en cas d'installation de câbles en parallèle sur de grandes distances. Si le câble RS-485 doit croiser un câble de moteur et de résistance de freinage, il doit le croiser suivant un angle de 90 °.

![](_img/p0149-12.png){width=308px}

*Illustration 8.4 Passage des câbles*

**Tableau 8.2 Les paramètres s'appliquent à l'interface RS-485 (port FC)**

<span id="page-150"></span>

## 8.2 Vue d'ensemble du protocole FC

Le protocole FC, également appelé bus FC ou bus standard, est le bus de terrain standard de Danfoss. Il définit une technique d'accès selon le principe maîtresuiveur pour les communications via un bus série. Un maître et un maximum de 126 suiveurs peuvent être raccordés au bus. Le maître sélectionne chaque suiveur grâce à un caractère d'adresse dans le télégramme. Un suiveur ne peut jamais émettre sans y avoir été autorisé au préalable, et le transfert direct de messages entre les différents suiveurs n'est pas possible. Les communications ont lieu en mode semi-duplex.

La fonction du maître ne peut pas être transférée vers un autre nœud (système à maître unique).

La couche physique est la RS-485, qui utilise le port RS-485 intégré au variateur de fréquence. Le protocole FC prend en charge différents formats de télégramme :

- Un format court de 8 octets pour les données de process.

- Un format long de 16 octets qui comporte également un canal de paramètres.

- Un format utilisé pour les textes.

### 8.2.1 FC avec Modbus RTU

Le protocole FC offre l'accès au mot de contrôle et à la référence du bus du variateur de fréquence.

Le mot de contrôle permet au maître Modbus de contrôler plusieurs fonctions importantes du variateur de fréquence.

- Démarrage

- Arrêt du variateur de fréquence de plusieurs façons : Arrêt en roue libre Arrêt rapide Arrêt avec freinage CC Arrêt normal (rampe)

La référence du bus est généralement utilisée pour commander la vitesse. Il est également possible d'accéder aux paramètres, de lire leurs valeurs et le cas échéant, d'écrire leurs valeurs. Cela permet de disposer d'une gamme d'options de contrôle, comprenant le contrôle du point de consigne du variateur de fréquence lorsque le régulateur PID interne est utilisé.

## 8.3 Configuration du réseau

### 8.3.1 Configuration du variateur de fréquence

Définir les paramètres suivants pour activer le protocole FC du variateur de fréquence.

|**Numéro duparamètre**|**Réglage**|
|---|---|
|8-30 Protocole|FC|
|8-31 Adresse|1 - 126|
|8-32 Vit. transmission|2400 - 115200|
|8-33 Parité/bits arrêt|Parité à nombre pair, 1 bit d'arrêt<br>(défaut)|

**Tableau 8.3 Paramètres d'activation du protocole FC**

## 8.4 Structure des messages du protocole FC

### 8.4.1 Contenu d'un caractère (octet)

Chaque caractère transmis commence par un bit de départ. Ensuite, 8 bits de données, correspondant à un octet, sont transmis. Chaque caractère est sécurisé par un bit de parité. Ce bit est réglé sur "1" lorsqu'il atteint la parité. La parité est atteinte lorsqu'il y a un nombre égal de 1 binaires dans les 8 bits de données et le bit de parité au total. Le caractère se termine par un bit d'arrêt et se compose donc au total de 11 bits.

![](_img/p0150-24.png){width=307px}

**Illustration 8.5 Contenu d'un caractère**

- Reset après une disjonction

- Fonctionnement à plusieurs vitesses prédéfinies

- Fonctionnement en sens inverse

- Changement du process actif

- Contrôle des 2 relais intégrés au variateur de fréquence

<span id="page-151"></span>

### 8.4.2 Structure du télégramme

### 8.4.4 Adresse (ADR) du variateur de fréquence

Chaque télégramme présente la structure suivante :

1. Caractère de départ (STX)=02 Hex

Deux formats d'adresse différents sont utilisés. La plage d'adresse du variateur est soit de 1-31 soit de 1-126.

2. Un octet indiquant la longueur du télégramme (LGE)

   1. Format d'adresse 1-31 :

3. Un octet indiquant l'adresse (ADR) du variateur de fréquence

Viennent ensuite plusieurs octets de données (nombre variable, dépend du type de télégramme).

Un octet de contrôle des données (BCC) termine le télégramme.

![](_img/p0151-13.png){width=305px}

**Illustration 8.6 Structure du télégramme**

Bit 7 = 0 (format adresse 1-31 actif)

Bit 6 non utilisé

Bit 5 = 1 : diffusion, les bits d'adresse (0-4) ne sont pas utilisés

Bit 5 = 0 : pas de diffusion

Bit 0-4 = adresse du variateur de fréquence 1-31

2. Format d'adresse 1-126 :

Bit 7 = 1 (format d'adresse 1-126 actif)

Bit 0-6 = adresse du variateur de fréquence 1-126

Bit 0-6 = 0 diffusion

### 8.4.3 Longueur du télégramme (LGE)

La longueur du télégramme comprend le nombre d'octets de données auquel s'ajoutent l'octet d'adresse ADR et l'octet de contrôle des données BCC.

|4 octets de données|LGE = 4 + 1 + 1 = 6 octets|
|---|---|
|12 octets de données|LGE = 12 + 1 + 1 = 14 octets|
|Télégrammes contenant des|10<sup>1)</sup>+ n octets|
|textes||

Le suiveur renvoie l'octet d'adresse sans modification dans le télégramme de réponse au maître.

### 8.4.5 Octet de contrôle des données (BCC)

La somme de contrôle est calculée comme une fonction XOR. Avant de recevoir le premier octet du télégramme, la somme de contrôle calculée est égale à 0.

**Tableau 8.4 Longueur des télégrammes**

1) 10 correspond aux caractères fixes tandis que « n » est variable (dépend de la longueur du texte).

<span id="page-152"></span>

### 8.4.6 Champ de données

La construction de blocs de données dépend du type de télégramme. Il existe trois types de télégrammes et le type est valable aussi bien pour le télégramme de contrôle (maître⇒suiveur) que pour le télégramme de réponse (suiveur⇒maître).

Voici les 3 types de télégramme :

### Bloc de process (PCD)

Un PCD est composé d'un bloc de données de 4 octets (2 mots) et comprend :

- Mot de contrôle et valeur de référence (du maître au suiveur),

- Mot d'état et fréquence de sortie actuelle (du suiveur au maître).

![](_img/p0152-10.png){width=614px}

**Illustration 8.7 Bloc de process**

### Bloc de paramètres

Un bloc de paramètres est utilisé pour le transfert de paramètres entre le maître et le suiveur. Le bloc de données est composé de 12 octets (6 mots) et contient également le bloc de process.

![](_img/p0152-15.png){width=643px}

**Illustration 8.8 Bloc de paramètres**

### Bloc de texte

Un bloc de texte est utilisé pour lire ou écrire des textes via le bloc de données.

![](_img/p0152-19.png){width=641px}

**Illustration 8.9 Bloc de texte**

<span id="page-153"></span>

### 8.4.7 Champ PKE

Le champ PKE contient deux sous-champs : ordre et réponse de paramètres AK et numéro de paramètres PNU :

![](_img/p0153-05.png){width=307px}

![](_img/p0153-06.png){width=132px}

*Illustration 8.10 Champ PKE*

Les bits 12 à 15 sont utilisés pour le transfert d'ordres de paramètres du maître au suiveur ainsi que pour la réponse traitée par le suiveur et renvoyée au maître.

S'il est impossible d'exécuter l'ordre, le suiveur envoie cette réponse :

0111 Ordre impossible à exécuter

- et publie le message d'erreur suivant dans la valeur de paramètre (PWE) :

|**PWE bas**<br>**(Hex)**|**Message d'erreur**|
|---|---|
|0|Le numéro deparamètre utilisé n'existepas|
|1|Aucun accès en écriture auparamètre défini|
|2|La valeur des données dépasse les limites du<br>paramètre|
|3|L'indice utilisé n'existepas|
|4|Leparamètre n'estpas de type tableau|
|5|Le type de données ne correspond pas au<br>paramètre défini|
|11|La modification des données dans le paramètre<br>défini n'est pas possible dans l'état actuel du<br>variateur de fréquence. Certains paramètres ne<br>peuvent être modifiésqu'avec le moteur à l'arrêt.|
|82|Aucun accès du bus auparamètre défini|
|83|La modification des données est impossible car les<br>réglages d'usine ont été sélectionnés|

**Tableau 8.7 Rapports d'erreur des valeurs de paramètre**

### 8.4.8 Numéro de paramètre (PNU)

|**Bit n**|**°**|||**Ordre deparamètre**|
|---|---|---|---|---|
|15|14|13|12||
|0|0|0|0|Pas d'ordre|
|0|0|0|1|Lire valeur duparamètre|
|0|0|1|0|Écrire valeur duparamètre en RAM (mot)|
|0|0|1|1|Écrire valeur du paramètre en RAM (mot<br>double)|
|1|1|0|1|Écrire valeur du paramètre en RAM et<br>EEPROM (mot double)|
|1|1|1|0|Écrire valeur du paramètre en RAM et<br>EEPROM (mot)|
|1|1|1|1|Lire/écrire texte|

**Tableau 8.5 Ordres de paramètres Maître** ⇒ **Suiveur**

|**Bit n°**||||**Réponse**|
|---|---|---|---|---|
|15|14|13|12||
|0|0|0|0|Pas de réponse|
|0|0|0|1|Valeur duparamètre transmise (mot)|
|0|0|1|0|Valeur du paramètre transmise (mot<br>double)|
|0|1|1|1|Ordre impossible à exécuter|
|1|1|1|1|Texte transmis|

Les bits n° 0 à 11 sont utilisés pour le transfert des numéros de paramètre. La fonction du paramètre concerné est définie dans la description des paramètres disponible au chapitre chapitre 8.11.1  Mot de contrôle selon le profil FC (8-10 Profil de ctrl = profil FC).

### 8.4.9 Indice (IND)

L'indice est utilisé avec le numéro de paramètre pour l'accès lecture/écriture aux paramètres dotés d'un indice, p. ex. le par. 15-30 Journal alarme : code. L'indice est composé de 2 octets, un octet de poids faible et un octet de poids fort.

Seul l'octet de poids faible est utilisé comme un indice.

**Tableau 8.6 Réponse Suiveur** ⇒ **Maître**

<span id="page-154"></span>

### 8.4.10 Valeur du paramètre (PWE)

Le bloc valeur du paramètre se compose de 2 mots (4 octets) et la valeur dépend de l'ordre donné (AK). Le maître exige une valeur de paramètre lorsque le bloc PWE ne contient aucune valeur. Pour modifier une valeur de paramètre (écriture), écrire la nouvelle valeur dans le bloc PWE et l'envoyer du maître au suiveur.

Lorsqu'un suiveur répond à une demande de paramètre (ordre de lecture), la valeur actuelle du paramètre du bloc PWE est transmise et renvoyée au maître. Si un paramètre ne contient pas de valeur numérique, mais plusieurs options de données, par exemple 0-01 Langue [0] Anglais et [4] Danois, choisir la valeur de données en saisissant la valeur dans le bloc PWE. Voir Exemple - Choix d'une valeur de donnée. La communication série permet de lire uniquement les paramètres de type de données 9 (séquence de texte).

Les par. 15-40 Type. FC à 15-53 N° série carte puissance contiennent le type de données 9.

À titre d'exemple, le par. 15-40 Type. FC permet de lire l'unité et la plage de tension secteur. Lorsqu'une séquence de texte est transmise (lue), la longueur du télégramme est variable et les textes présentent des longueurs variables. La longueur du télégramme est indiquée dans le 2e octet du télégramme, LGE. Lors d'un transfert de texte, le caractère d'indice indique s'il s'agit d'un ordre de lecture ou d'écriture.

Afin de pouvoir lire un texte via le bloc PWE, régler l'ordre de paramètre (AK) sur « F » Hex. L'octet haut du caractère d'indice doit être « 4 ».

Certains paramètres contiennent du texte qui peut être écrit via le bus série. Pour écrire un texte via le bloc PWE, régler l'ordre de paramètre (AK) sur « F » Hex. L'octet haut du caractère d'indice doit être « 5 ».

### 8.4.11 Types de données pris en charge par le variateur de fréquence

Non signé signifie que le télégramme ne comporte pas de signe.

|**Types de données**|**Description**|
|---|---|
|3|Nombre entier 16 bits|
|4|Nombre entier 32 bits|
|5|Non signé 8 bits|
|6|Non signé 16 bits|
|7|Non signé 32 bits|
|9|Séquence de texte|
|10|Chaîne d'octets|
|13|Différence de temps|
|33|Réservé|
|35|Séquence de bits|

**Tableau 8.8 Types de données et description**

### 8.4.12 Conversion

Le chapitre Réglage d'usine montre les caractéristiques de chaque paramètre. Les valeurs de paramètre ne sont transmises que sous la forme de nombres entiers. Les facteurs de conversion sont donc utilisés pour transmettre des nombres décimaux.

Le par. 4-12 Vitesse moteur limite basse [Hz] a un facteur de conversion de 0,1. Pour prérégler la fréquence minimale sur 10 Hz, transmettre la valeur 100. Un facteur de conversion de 0,1 signifie que la valeur transmise est multipliée par 0,1. La valeur 100 est donc lue sous la forme 10,0.

### Exemples :

0 s ⇒ indice de conversion 0

0,00 s ⇒ indice de conversion -2

0 ms ⇒ indice de conversion -3

![](_img/p0154-21.png){width=307px}

0,00 ms ⇒ indice de conversion -5

**Illustration 8.11 Texte via le bloc PWE**

<span id="page-155"></span>

![](_img/p0155-03.png){width=311px}

**Tableau 8.9 Tableau de conversion**

Le télégramme ressemble à ce qui suit :

![](_img/p0155-06.png){width=305px}

*Illustration 8.12 Écrire les données en EEPROM*

**AVIS!**

- **4-14 Vitesse moteur limite haute [Hz] est un mot unique, et l'ordre de paramètre pour l'écriture dans l'EEPROM est « E ». Le numéro de paramètre 4-14 est 19E au format hexadécimal.**

La réponse du suiveur au maître est :

![](_img/p0155-10.png){width=305px}

### 8.4.13 Mots de process (PCD)

Le bloc de mots de process est divisé en deux blocs, chacun de 16 bits, qui apparaissent toujours dans l'ordre indiqué.

|**PCD 1**|**PCD 2**|
|---|---|
|Télégramme de contrôle (mot de contrôle|Référence-valeur|
|maître⇒suiveur)||
|Télégramme de contrôle (suiveur⇒maître)|Fréquence de|
|mot d'état|sortie actuelle|

**Tableau 8.10 Mots de process (PCD)**

## 8.5 Exemples

### 8.5.2 Lecture d'une valeur de paramètre

Lire la valeur au par. 3-41 Temps d'accél. rampe 1 PKE = 1155 Hex - Lire la valeur au par. 3-41 Temps d'accél. rampe 1 IND = 0000 Hex PWEHAUT = 0000 Hex PWEBAS = 0000 Hex

![](_img/p0155-18.png){width=305px}

*Illustration 8.14 Valeur de paramètre*

### 8.5.1 Écriture d'une valeur de paramètre

Changer le par. 4-14 Vitesse moteur limite haute [Hz] sur 100 Hz. Écrire les données en EEPROM.

PKE = E19E Hex - Écriture d'un mot unique au par. 4-14 Vitesse moteur limite haute [Hz] IND = 0000 Hex PWEHAUT = 0000 Hex PWEBAS = 03E8 Hex - Valeur de données 1000 correspondant à 100 Hz, voir chapitre 8.4.12 Conversion.

Si la valeur au par. 3-41 Temps d'accél. rampe 1 est égale à 10 s, la réponse du suiveur au maître est :

![](_img/p0155-23.png){width=307px}

**Illustration 8.15 Réponse du suiveur**

3E8 Hex correspond à 1000 au format décimal. L'indice de conversion du par. 3-41 Temps d'accél. rampe 1 est -2, c.-àd. 0,01. Le par. 3-41 Temps d'accél. rampe 1 est du type Non signé 32 bits.

<span id="page-156"></span>

## 8.6 Vue d'ensemble du Modbus RTU

### 8.6.1 Hypothèses de départ

Danfoss part du principe que le contrôleur installé prend en charge les interfaces mentionnées dans ce document et que toutes les exigences et restrictions concernant le contrôleur et le variateur de fréquence sont strictement respectées.

### 8.6.2 Ce que l'utilisateur devrait déjà savoir

Le Modbus RTU (terminal distant) est conçu pour communiquer avec n'importe quel contrôleur prenant en charge les interfaces définies dans ce document. Il est entendu que l'utilisateur connaît parfaitement les capacités et les limites du contrôleur.

### 8.6.3 Vue d'ensemble du Modbus RTU

L'aperçu sur le Modbus RTU décrit le procédé qu'utilise un contrôleur pour accéder à un autre dispositif, indépendamment du type de réseau de communication physique. Cela inclut la manière dont le Modbus RTU répond aux demandes d'un autre dispositif et comment les erreurs sont détectées et signalées. Il établit également un format commun pour la structure et le contenu des champs de message.

Pendant les communications sur un réseau Modbus RTU, le protocole détermine la façon :

- dont chaque contrôleur apprend l'adresse de son dispositif

- dont il reconnaît un message qui lui est adressé

- définit les actions à entreprendre

- extrait les données et les informations contenues dans le message.

Si une réponse est nécessaire, le contrôleur élabore et envoie le message de réponse. Les contrôleurs communiquent à l'aide d'une technique maître-suiveur dans lequel seul le maître peut initier des transactions (appelées requêtes). Les suiveurs répondent en fournissant au maître les données demandées ou en effectuant l'action demandée dans la requête. Le maître peut s'adresser à un suiveur en particulier ou transmettre un message à diffusion générale à tous les suiveurs. Les suiveurs renvoient une réponse aux requêtes qui leur sont adressées individuellement. Aucune réponse n'est renvoyée aux requêtes à diffusion générale du maître. Le protocole Modbus RTU établit le format de la requête du maître en y indiquant l'adresse du dispositif (ou de diffusion générale), un code de fonction définissant l'action demandée, toute donnée à envoyer et un champ de contrôle d'erreur.

Le message de réponse du suiveur est également construit en utilisant le protocole Modbus. Il contient des champs confirmant l'action entreprise, toute donnée à renvoyer et un champ de contrôle d'erreur. Si une erreur se produit lors de la réception du message ou si le suiveur est incapable d'effectuer l'action demandée, ce dernier élabore et renvoie un message d'erreur ou bien une temporisation se produit.

### 8.6.4 Variateur de fréquence avec Modbus RTU

Le variateur de fréquence communique au format Modbus RTU sur l'interface intégrée RS-485. Le Modbus RTU offre l'accès au mot de contrôle et à la référence du bus du variateur de fréquence.

Le mot de contrôle permet au maître Modbus de contrôler plusieurs fonctions importantes du variateur de fréquence.

- Démarrage

- Arrêt du variateur de fréquence de plusieurs façons :

   - Arrêt en roue libre

   - Arrêt rapide

   - Arrêt avec freinage par injection de courant continu

   - Arrêt normal (rampe)

- Reset après une disjonction

- Fonctionnement à plusieurs vitesses prédéfinies

- Fonctionnement en sens inverse

- Changement du process actif

- Contrôle du relais intégré du variateur de fréquence

La référence du bus est généralement utilisée pour commander la vitesse. Il est également possible d'accéder aux paramètres, de lire leurs valeurs et le cas échéant, d'écrire leurs valeurs. Cela permet de disposer d'une gamme d'options de contrôle, comprenant le contrôle du point de consigne du variateur de fréquence lorsque le régulateur PI interne est utilisé.

## 8.7 Configuration du réseau

Pour activer le Modbus RTU sur le variateur de fréquence, régler les paramètres suivants :

|**Paramètre**|**Réglage**|
|---|---|
|8-30 Protocole|Modbus RTU|
|8-31 Adresse|1-247|
|8-32 Vit. transmission|2400-115200|
|8-33 Parité/bits arrêt|Parité à nombre pair, 1 bit d'arrêt<br>(défaut)|

**Tableau 8.11 Paramètres du Modbus RTU**

<span id="page-157"></span>

## 8.8 Structure des messages du Modbus RTU

### 8.8.1 Variateur de fréquence avec Modbus RTU

Les contrôleurs sont configurés pour communiquer sur le réseau Modbus à l'aide du mode RTU (terminal distant) ; chaque octet d'un message contient 2 caractères de 4 bits hexadécimaux. Le format de chaque octet est indiqué dans le Tableau 8.12.

|**Bit de**|**Octet de données**|**Arrêt/**|**Arrêt**|
|---|---|---|---|
|**démar-**||**parité**||
|**rage**||||

**Tableau 8.12 Format de chaque octet**

|Système de<br>codage|Binaire 8 bits, hexadécimal 0-9, A-F. Deux<br>caractères hexadécimaux contenus dans<br>chaque champà 8 bits du message|
|---|---|
|Bits par octet|1 bit de démarrage<br>8 bits de données, bit de plus faible poids<br>envoyé en premier<br>1 bit pour parité paire/impaire ; pas de bit<br>en l'absence de parité<br>1 bit d'arrêt si la parité est utilisée ; 2 bits<br>en l'absence deparité|
|Champ de contrôle<br>d'erreur|Contrôle de redondance cyclique (CRC)|

### 8.8.2 Structure des messages Modbus RTU

Le dispositif de transmission place un message Modbus RTU dans un cadre avec un début connu et un point final. Cela permet aux dispositifs de réception de commencer au début du message, de lire la portion d'adresse, de déterminer à quel dispositif il s'adresse (ou tous les dispositifs si le message est à diffusion générale) et de reconnaître la fin du message. Les messages partiaux sont détectés et des erreurs apparaissent. Les caractères pour la transmission doivent être au format hexadécimal 00 à FF dans chaque champ. Le variateur de fréquence surveille en permanence le bus du réseau, même pendant les intervalles silencieux. Lorsqu'un variateur de fréquence ou un dispositif reçoit le premier champ (le champ d'adresse), il le décode pour déterminer à quel dispositif le message s'adresse. Les messages du Modbus RTU adressés à zéro sont les messages à diffusion générale. Aucune réponse n'est permise pour les messages à diffusion générale.

Une structure de message typique est présentée dans le Tableau 8.13.

|**Démar-**|**Adresse**|**Fonction**|**Données**|**Contrôle**|**Fin**|
|---|---|---|---|---|---|
|**rage**||||**CRC**||
|T1-T2-T3-|8 bits|8 bits|N x 8|16 bits|T1-T2-T3-|
|T4|||bits||T4|

**Tableau 8.13 Structure typique des messages du Modbus RTU**

### 8.8.3 Champ démarrage/arrêt

Les messages commencent avec une période silencieuse d'au moins 3,5 intervalles de caractère. Ceci est effectué grâce à un multiple d'intervalles de caractère en fonction de la vitesse de transmission du réseau sélectionnée (indiqué comme démarrage T1-T2-T3-T4). Le premier champ transmis est l'adresse du dispositif. Après transfert du dernier caractère, une période similaire d'au moins 3,5 intervalles de caractère marque la fin du message. Un nouveau message peut commencer après cette période. La structure entière du message doit être transmise comme **8 8** une suite ininterrompue. Si une période silencieuse de plus de 1,5 intervalle de caractère se produit avant achèvement de la structure, le dispositif de réception élimine le message incomplet et considère que le prochain octet est le champ d'adresse d'un nouveau message. De même, si un nouveau message commence avant 3,5 intervalles de caractère après un message, le dispositif de réception le considère comme la suite du message précédent. Cela entraîne une temporisation (pas de réponse du suiveur), puisque la valeur du champ CRC final n'est pas valide pour les messages combinés.

### 8.8.4 Champ d'adresse

Le champ d'adresse d'une structure de message contient 8 bits. Les adresses des dispositifs suiveurs valides sont comprises dans une plage de 0 à 247 décimal. Chaque dispositif suiveur dispose d'une adresse dans la plage de 1 à 247 (0 est réservé pour le mode de diffusion générale, que tous les suiveurs reconnaissent). Un maître s'adresse à un suiveur en plaçant l'adresse du suiveur dans le champ d'adresse du message. Lorsque le suiveur envoie sa réponse, il place sa propre adresse dans ce champ d'adresse pour faire savoir au maître quel suiveur est en train de répondre.

<span id="page-158"></span>

### 8.8.5 Champ de fonction

Le champ de fonction d'une structure de message contient 8 bits. Les codes valides sont dans une plage de 1 à FF. Les champs de fonction sont utilisés pour le transfert de paramètres entre le maître et le suiveur. Lorsqu'un message est envoyé par un maître à un dispositif suiveur, le champ de code de fonction indique au suiveur le type d'action à effectuer. Lorsque le suiveur répond au maître, il utilise le champ de code de fonction pour indiquer soit une réponse normale (sans erreur) soit le type d'erreur survenue (appelée réponse d'exception). Pour une réponse normale, le suiveur renvoie simplement le code de fonction d'origine. Pour une réponse d'exception, le suiveur renvoie un code équivalent au code de fonction d'origine avec son bit de plus fort poids réglé sur "1" logique. De plus, le suiveur place un code unique dans le champ de données du message de réponse. Cela indique au maître le type d'erreur survenue ou la raison de l'exception. Se reporter également aux sections chapitre 8.8.10 Codes de fonction pris en charge par le Modbus RTU et chapitre 8.8.11 Codes d'exceptions Modbus.

### 8.8.6 Champ de données

Le champ de données est construit en utilisant des ensembles de deux chiffres hexadécimaux, dans la plage de 00 à FF au format hexadécimal. Ceux-ci sont composés d'un caractère RTU. Le champ de données des messages envoyés par le maître au dispositif suiveur contient des informations complémentaires que le suiveur doit utiliser pour effectuer l'action définie par le code de fonction. Cela peut inclure des éléments tels que des adresses de bobines ou de registres, la quantité d'éléments à manier et le comptage des octets de données réels dans le champ.

### 8.8.7 Champ de contrôle CRC

Les messages comportent un champ de contrôle d'erreur, fonctionnant sur la base d'une méthode de contrôle de redondance cyclique (CRC). Le champ CRC vérifie le contenu du message entier. Il s'applique indépendamment de la méthode de contrôle de la parité utilisée pour chaque caractère du message. La valeur CRC est calculée par le dispositif de transmission, qui joint le CRC sous la forme du dernier champ du message. Le dispositif de réception recalcule un CRC lors de la réception du message et compare la valeur calculée à la valeur réelle reçue dans le champ CRC. Si les deux valeurs ne sont pas égales, une temporisation du temps du bus se produit. Le champ de contrôle d'erreur contient une valeur binaire de 16 bits mise en œuvre comme deux octets de 8 bits. Ensuite, l'octet de poids faible du champ est joint en premier, suivi de l'octet de poids fort. L'octet de poids fort du CRC est le dernier octet envoyé dans le message.

### 8.8.8 Adresse de registre des bobines

En Modbus, toutes les données sont organisées dans des registres de bobines et de maintien. Les bobines contiennent un seul bit, tandis que les registres de maintien contiennent un mot à 2 octets (c.-à-d. 16 bits). Toutes les adresses de données des messages du Modbus sont référencées sur zéro. La première occurrence d'un élément de données est adressée comme un nombre zéro d'élément. Par exemple : la bobine connue comme bobine 1 dans un contrôleur programmable est adressée comme bobine 0000 dans le champ d'adresse de données d'un message du Modbus. La bobine 127 décimal est adressée comme bobine 007EHEX (126 décimal).

Le registre de maintien 40001 est adressé comme registre 0000 dans le champ d'adresse de données du message. Le champ de code de fonction spécifie déjà une exploitation « registre de maintien ». La référence 4XXXX est donc implicite. Le registre de maintien 40108 est adressé comme registre 006BHEX (107 décimal).

|**Numéro**<br>**de**<br>**bobine**|**Description**|**Sens du signal**|
|---|---|---|
|1-16|Mot de contrôle du variateur de<br>fréquence|Maître au<br>suiveur|
|17-32|Référence de vitesse ou de point de<br>consigne du variateur Plage 0x0 -<br>0xFFFF (-200 % ... ~200 %)|Du maître au<br>suiveur|
|33-48|Mot d'état du variateur de<br>fréquence (voirTableau 8.16)|Du suiveur au<br>maître|
|49-64|Mode boucle ouverte : fréquence de<br>sortie du variateur de fréquence<br>Mode boucle fermée : signal de<br>retour du variateur de fréquence|Du suiveur au<br>maître|
|65|Contrôle d'écriture du paramètre<br>(du maître au suiveur)|Maître au<br>suiveur|
||0 = Les modifications de<br>paramètres sont écrites dans la<br>RAM du variateur||
||1 = Les modifications de<br>paramètres sont écrites dans la<br>RAM et l'EEPROM du variateur||
|66-65536|Réservé||

**Tableau 8.14 Descriptions de la bobine**

<span id="page-159"></span>

### Installation et configurati...

### Manuel de configuration

|**Bobine**|**0**|**1**|**Numéro de**|**Description**|
|---|---|---|---|---|
|01|Référenceprédéfinie LS|B|**registre**||
|02|Référenceprédéfinie MS|B|00001-00006|Réservé|
|03|Freinage CC|Pas de freinage CC|00007|Dernier code d'erreur depuis une interface d'objet|
|04|Arrêt en roue libre|Pas d'arrêt en roue libre||de données FC|
|05|Arrêt rapide|Pas d'arrêt rapide|00008|Réservé|
|06|Gel fréquence|Pas degel fréquence|00009|Indice deparamètres*|
|07|Arrêt rampe|Démarrage|00010-00990|Groupe de paramètres 000 (paramètres 001 à|
|08|Pas de reset|Reset||099)|
|09|Pas dejogging|Jogging|01000-01990|Groupe de paramètres 100 (paramètres 100 à|
|10|Rampe 1|Rampe 2||199)|
|11|Données non valides|Données valides|02000-02990|Groupe de paramètres 200 (paramètres 200 à|
|12|Relais 1 inactif|Relais 1 actif||299)|
|13|Relais 2 inactif|Relais 2 actif|03000-03990|Groupe de paramètres 300 (paramètres 300 à<br>|
|14|Process LSB|||399)|
|15|Process MSB||04000-04990|Groupe de paramètres 400 (paramètres 400 à<br>|
|16|Pas d'inversion|Inversion|...|499)<br>...|
|**Tableau**<br>**(profil**|**8.15 Mot de contrôle d**<br>**FC)**|**u variateur de fréquence**|49000-49990|Groupe de paramètres 4900 (paramètres 4900 à<br>4999)|
||||50000|Données d'entrée : registre du mot de contrôle|
|**Bobine**|**0**|**1**||du variateur de fréquence (CTW)|
|33|Commande nonprête|Commandeprête|50010|Données d'entrée : registre de référence du bus|
|34|Variateur de fréquence|Variateur de fréquence prêt||(REF)|
||nonprêt||...|...|
|35|Arrêt en roue libre|Arrêt de sécurité|50200|Données de sortie : registre du mot d'état du|
|36|Pas d'alarme|Alarme||<br>variateur de fréquence (STW)|
|37|Non utilisé|Non utilisé|50210|Données de sortie : registre de la valeur réelle|
|38|Non utilisé|Non utilisé||principale du variateur (MAV)|

|**Bobine**|**0**|**1**||du variateur de fréquence (CTW)|
|---|---|---|---|---|
|33|Commande nonprête|Commandeprête|50010|Données d'entrée : registre de référence du bus|
|34|Variateur de fréquence|Variateur de fréquence prêt||(REF)|
||nonprêt||...|...|
|35|Arrêt en roue libre|Arrêt de sécurité|50200|Données de sortie : registre du mot d'état du|
|36|Pas d'alarme|Alarme||variateur de fréquence (STW)|
|37|Non utilisé|Non utilisé|50210|Données de sortie : registre de la valeur réelle|
|38|Non utilisé|Non utilisé||principale du variateur (MAV)|
|39|Non utilisé|Non utilisé|||
|40|Absence d'avertissement|Avertissement|**Tableau 8.17**|**Registres de stockage**|
|41|Pas à référence|À référence|* Sert à spécifie|r le numéro d'indice à utiliser lors de l'accès à un|
|42|Mode Hand|Mode automatique|paramètre inde|xé.|
|43|Horsplage de fréq.|Dansplage de fréq.|||
|44|Arrêté|Fonctionne|8.8.9 Com|ment contrôler le variateur de|
|45|Non utilisé|Non utilisé|fréq|uence|
|46|Pas d'avertis. de tension|Avertissement de tension|||
|47|Pas dans limite de courant|Limite de courant|Ce chapitre d|écrit les codes pouvant être utilisés dans les|
|48|Sans avertis. thermique|Avertis. thermiq.|champs de fo<br>Modbus RTU.|nction et de données d'un message du<br>|

**Tableau 8.16 Mot d'état du variateur de fréquence (profil FC)**

<span id="page-160"></span>

### 8.8.10 Codes de fonction pris en charge par le Modbus RTU

Le Modbus RTU prend en charge l'utilisation des codes de fonction suivants dans le champ de fonction d'un message.

|**Fonction**|**Code de fonction**|
|---|---|
|Lecture bobines|1 hex|
|Lecture registres de maintien|3 Hex|
|Écriture bobine unique|5 Hex|
|Écriture registre unique|6 Hex|
|Écriture bobines multiples|F Hex|
|Écriture registres multiples|10 Hex|
|Obtention compteur événement|B Hex|
|comm.||
|Rapporter l'ID suiveur|11 Hex|

**Tableau 8.18 Codes de fonction**

![](_img/p0160-07.png){width=311px}

**Tableau 8.19 Codes de fonction**

### 8.8.11 Codes d'exceptions Modbus

Pour une plus ample explication de la structure d'une réponse d'exception, se reporter à chapitre 8.8.5 Champ de fonction.

|**Code**|**Nom**|**Signification**|
|---|---|---|
|1|Fonction non<br>autorisée|Le code de fonction reçu dans la requête<br>ne correspond pas une action autorisée<br>pour le serveur (ou suiveur). Cela peut<br>venir du fait que le code de fonction n'est<br>applicable qu'à des dispositifs plus récents<br>et n'a pas été implémenté dans l'unité<br>sélectionnée. Cela peut également<br>signifier que le serveur (ou suiveur) est<br>dans un état incorrect pour traiter une<br>demande de ce type, par exemple parce<br>qu'il n'est pas configuré pour renvoyer les<br>valeurs du registre.|
|2|Adresse de<br>données<br>illégale|L'adresse de données reçue dans la<br>requête n'est pas une adresse autorisée<br>pour le serveur (ou suiveur). Plus spécifi-<br>quement, la combinaison du numéro de<br>référence et de la longueur du transfert<br>n'est pas valide. Pour un contrôleur avec<br>100 registres, une requête avec offset de<br>96 et longueur de 4 peut réussir, une<br>requête avec offset de 96 et longueur de<br>5génère l'exception 02.|
|3|Valeur de<br>données<br>illégale|Une valeur contenue dans le champ de<br>données de la requête n'est pas autorisée<br>pour le serveur (ou suiveur). Cela signale<br>une erreur dans la structure du reste<br>d'une requête complexe, p. ex. la<br>longueur impliquée est incorrecte. Cela<br>NE signifie PAS spécifiquement qu'un<br>élément de données envoyé pour<br>stockage dans un registre présente une<br>valeur en dehors de l'attente du<br>programme d'application, puisque le<br>protocole Modbus n'a pas connaissance<br>de la signification d'une valeur particulière<br>dans un registreparticulier.|
|4|Échec du<br>dispositif<br>suiveur|Une erreur irréparable s'est produite alors<br>que le serveur (ou suiveur) tentait<br>d'effectuer l'action demandée.|

**Tableau 8.20 Codes d'exceptions Modbus**

<span id="page-161"></span>

## 8.9 Comment accéder aux paramètres

### 8.9.1 Gestion des paramètres

Le PNU (numéro de paramètre) est traduit depuis l'adresse du registre contenue dans le message lecture ou écriture Modbus. Le numéro du paramètre est traduit vers le Modbus en tant que DÉCIMAL (10 x numéro de paramètre). Exemple : Affichage 3-12 Rattrap/ralentiss (16 bits) : Le registre de maintien 3120 conserve la valeur des paramètres. Une valeur de 1352 (décimale) signifie que le paramètre est réglé sur 12,52 %.

Affichage 3-14 Réf.prédéf.relative (32 bits) : Les registres de maintien 3410 et 3411 conservent la valeur des paramètres. Une valeur de 11300 (décimale) signifie que le paramètre est réglé sur 1113.00 S.

Pour plus d'informations sur les paramètres, la taille et l'indice de conversion, consulter le guide de programmation correspondant.

### 8.9.2 Stockage des données

La bobine 65 décimal détermine si les données écrites sur le variateur de fréquence sont enregistrées sur l'EEPROM et sur la RAM (bobine 65 = 1) ou uniquement sur la RAM (bobine 65 = 0).

### 8.9.3 IND

Certains paramètres du variateur de fréquence sont des paramètres de tableau, par exemple 3-10 Réf.prédéfinie. Comme le Modbus ne prend pas en charge les tableaux dans les registres de maintien, le variateur de fréquence a réservé le registre de maintien 9 comme pointeur vers le tableau. Avant de lire ou d'écrire dans un paramètre de tableau, régler le registre de maintien 9. Le réglage du registre de maintien sur la valeur 2 entraîne le placement de la lecture/écriture suivante dans les paramètres de tableau de l'indice 2.

### 8.9.5 Facteur de conversion

Les caractéristiques de chaque paramètre sont indiquées dans le chapitre réglages d'usine. Une valeur de paramètre ne pouvant être transmise que sous la forme d'un nombre entier, il faut utiliser un facteur de conversion pour transmettre des chiffres à décimales.

### 8.9.6 Valeurs de paramètre

### Types de données standard

Les types de données standard sont int16, int32, uint8, uint16 et uint32. Ils sont stockés comme 4x registres (40001-4FFFF). Les paramètres sont lus à l'aide de la fonction 03HEX Lecture registres de maintien. Ils sont écrits à l'aide de la fonction 6HEX Prédéfinir registre unique pour 1 registre (16 bits) et de la fonction 10HEX Prédéfinir registres multiples pour 2 registres (32 bits). Les tailles lisibles vont de 1 registre (16 bits) à 10 registres (20 caractères).

### Types de données non standard

Les types de données non standard sont des chaînes de texte et sont stockés comme registres 4x (40001–4FFFF). Les paramètres sont lus à l'aide de la fonction 03HEX Lecture registres de maintien et sont écrits à l'aide de la fonction 10HEX Prédéfinir registres multiples. Les tailles lisibles vont de 1 registre (2 caractères) à 10 registres (20 caractères).

## 8.10 Exemples

Les exemples suivants illustrent divers ordres du Modbus RTU.

### 8.10.1 Lecture état bobines (01 HEX)

### Description

Cette fonction lit l'état ON/OFF des sorties discrètes (bobines) du variateur de fréquence. La diffusion générale n'est jamais prise en charge pour les lectures.

### Requête

### 8.9.4 Blocs de texte

On accède aux paramètres stockés sous forme de chaînes de texte comme on le fait pour les autres paramètres. La taille maximum d'un bloc de texte est de 20 caractères. Si une demande de lecture d'un paramètre contient plus de caractères que n'en contient le paramètre, la réponse est tronquée. Si la demande de lecture d'un paramètre contient moins de caractères que n'en contient le paramètre, la réponse comporte des espaces.

Le message de requête spécifie la bobine de démarrage et la quantité de bobines à lire. Les adresses des bobines partent de zéro, c.-à-d. que la bobine 33 est adressée comme étant la 32.

<span id="page-162"></span>

Exemple de requête de lecture des bobines 33-48 (mot d'état) depuis le dispositif suiveur 01.

|**Nom du champ**|**Exemple (HEX)**|
|---|---|
|Adresse suiveur|01 (adresse du variateur de<br>fréquence)|
|Fonction|01 (lecture bobines)|
|Adresse démarrage niveau<br>haut|00|
|Adresse démarrage niveau|20 (32 décimaux) Bobine 33|
|bas||
|Nb de points niveau haut|00|
|Nb de points niveau bas|10 (16 décimaux)|
|Contrôle d'erreur (CRC)|-|

**Tableau 8.21 Requête**

### Réponse

Dans le message de réponse, l'état des bobines est compressé sous forme d'une bobine par bit du champ de données. L'état est indiqué par : 1 = ON ; 0 = OFF. Le bit de plus faible poids du premier octet de données contient la bobine à qui s'adresse la requête. Les autres bobines se suivent vers le caractère de poids fort de cet octet et de « poids faible à poids fort » dans les octets suivants. Si la quantité de bobine renvoyée n'est pas un multiple de huit, les bits restants de l'octet de données final sont remplacés par des zéros (vers le caractère de poids fort de l'octet). Le champ de comptage des octets spécifie le nombre d'octets de données complets.

|**Nom du champ**|**Exemple (HEX)**|
|---|---|
|Adresse suiveur|01 (adresse du variateur de<br>fréquence)|
|Fonction|01 (lecture bobines)|
|Comptage d'octets|02 (2 octets de données)|
|Données (bobines 40-33)|07|
|Données (bobines 48-41)|06 (STW=0607hex)|
|Contrôle d'erreur (CRC)|-|

**Tableau 8.22 Réponse**

### 8.10.2 Forcer/écrire bobine unique (05 HEX)

### Description

Cette fonction force la bobine sur ON ou sur OFF. Lors d'une diffusion générale, la fonction force les mêmes références de bobines dans tous les suiveurs liés.

### Requête

Le message de requête spécifie de forcer la bobine 65 (contrôle d'écriture de paramètre). Les adresses des bobines partent de zéro, c.-à-d. la bobine 65 est adressée comme 64. Forcer données = 00 00HEX (OFF) ou FF 00HEX (ON).

|**Nom du champ**|**Exemple (HEX)**|
|---|---|
|Adresse suiveur|01 (adresse du variateur de<br>fréquence)|
|Fonction|05 (écriture bobine unique)|
|Adresse bobine niveau haut|00|
|Adresse bobine niveau bas|40 (64 au format décimal) Bobine<br>65|
|Forcer données niveau haut|FF|
|Forcer données niveau bas|00 (FF 00=ON)|
|Contrôle d'erreur (CRC)|-|

**Tableau 8.23 Requête**

### Réponse

La réponse normale est un écho de la requête envoyé après que l'état de la bobine a été forcé.

|**Nom du champ**|**Exemple (HEX)**|
|---|---|
|Adresse suiveur|01|
|Fonction|05|
|Forcer données niveau haut|FF|
|Forcer données niveau bas|00|
|Quantité bobines niveau haut|00|
|Quantité bobines niveau bas|01|
|Contrôle d'erreur (CRC)|-|

**Tableau 8.24 Réponse**

**AVIS!**

**Les bobines et registres sont adressés explicitement avec un décalage de -1 dans Modbus. C.-à-d. la bobine 33 est adressée comme 32.**

<span id="page-163"></span>

### 8.10.3 Forcer/écrire bobines multiples (0F HEX)

### Description

Cette fonction force chaque bobine d'une séquence de bobine sur ON ou sur OFF. Lors d'une diffusion générale, la fonction force les mêmes références de bobines dans tous les suiveurs liés.

### Requête

Le message de requête spécifie de forcer les bobines 17 à 32 (point de consigne de vitesse).

|**Nom du champ**|**Exemple (HEX)**|
|---|---|
|Adresse suiveur|01 (adresse du variateur de<br>fréquence)|
|Fonction|0F (écriture bobines multiples)|
|Adresse bobine niveau haut|00|
|Adresse bobine niveau bas|10 (adresse bobine 17)|
|Quantité bobines niveau haut|00|
|Quantité bobines niveau bas|10 (16 bobines)|
|Comptage d'octets|02|
|Forcer données niveau haut<br>(bobines 8-1)|20|
|Forcer données niveau bas<br>(bobines 16-9)|00 (réf. = 2000 hex)|
|Contrôle d'erreur (CRC)|-|

### 8.10.4 Lecture registres de maintien (03 HEX)

### Description

Cette fonction lit le contenu des registres de maintien dans le suiveur.

### Requête

Le message de requête spécifie le registre de démarrage et la quantité de registres à lire. Les adresses des registres partent de zéro, c.-à-d. les registres 1-4 sont adressés comme 0-3.

|**Nom du champ**|**Exemple (HEX)**|
|---|---|
|Adresse esclave|01|
|Fonction|03 (lecture registres de maintien)|
|Adresse démarrage niveau|0B (adresse du registre 3029)|
|haut||
|Adresse démarrage niveau|D5 (adresse du registre 3029)|
|bas||
|Nb depoints niveau haut|00|
|Nb de points niveau bas|02 - (Le par. 3-03 comporte 32<br>bits, soit 2 registres)|
|Contrôle d'erreur (CRC)|-|

**Tableau 8.27 Exemple : Lecture du par. 3-03 Réf. max., registre 03030**

**Tableau 8.25 Requête**

### Réponse

### Réponse

La réponse normale renvoie l'adresse du suiveur, le code de fonction, l'adresse de démarrage et la quantité de bobines forcées.

|**Nom du champ**|**Exemple (HEX)**|
|---|---|
|Adresse suiveur|01 (adresse du variateur de<br>fréquence)|
|Fonction|0F (écriture bobines multiples)|
|Adresse bobine niveau haut|00|
|Adresse bobine niveau bas|10 (adresse bobine 17)|
|Quantité bobines niveau haut|00|
|Quantité bobines niveau bas|10 (16 bobines)|
|Contrôle d'erreur (CRC)|-|

**Tableau 8.26 Réponse**

Les données de registre du message de réponse sont compressées en deux octets par registre, avec le contenu binaire justifié à droite dans chaque octet. Le premier octet de chaque registre contient les bits de poids fort et le second les bits de poids faible.

|**Nom du champ**|**Exemple (HEX)**|
|---|---|
|Adresse esclave|01|
|Fonction|03|
|Comptage d'octets|04|
|Données niveau haut<br>(registre 3030)|00|
|Données niveau bas|16|
|(registre 3030)||
|Données niveau haut<br>(registre 3031)|E3|
|Données niveau bas<br>(registre 3031)|60|
|Contrôle d'erreur<br>(CRC)|-|

**Tableau 8.28 Exemple : Hex 0016E360 = 1.500.000 = 1 500 tr/min.**

<span id="page-164"></span>

### 8.10.5 Prédéfinir registre unique (06 HEX)

### 8.10.6 Prédéfinir registres multiples (10 HEX)

### Description

Cette fonction prédéfinit une valeur dans un registre de maintien unique.

### Requête

Le message de requête spécifie la référence du registre à prédéfinir. Les adresses des registres partent de zéro, c.-àd. le registre 1 est adressé comme 0.

Exemple : Écrire au par. 1-00 Configuration Mode, registre 1000

|**Nom du champ**|**Exemple (HEX)**|
|---|---|
|Adresse suiveur|01|
|Fonction|06|
|Adresse registres niveau haut|03 (adresse du registre 999)|
|Adresse registres niveau bas|E7 (adresse du registre 999)|
|Prédéfinir données niveau|00|
|haut||
|Prédéfinir données niveau|01|
|bas||
|Contrôle d'erreur (CRC)|-|

**Tableau 8.29 Requête**

### Réponse

La réponse normale est un écho de la requête, renvoyé après que le contenu du registre a été accepté.

|**Nom du champ**|**Exemple (HEX)**|
|---|---|
|Adresse suiveur|01|
|Fonction|06|
|Adresse registres niveau haut|03|
|Adresse registres niveau bas|E7|
|Prédéfinir données niveau|00|
|haut||
|Prédéfinir données niveau|01|
|bas||
|Contrôle d'erreur (CRC)|-|

**Tableau 8.30 Réponse**

### Description

Cette fonction prédéfinit des valeurs dans une séquence de registres de maintien.

### Requête

Le message de requête spécifie les références des registres à prédéfinir. Les adresses des registres partent de zéro, c.à-d. le registre 1 est adressé comme 0. Exemple de requête pour prédéfinir deux registres (régler le paramètre 1-24 = 738 (7,38 A))

|**Nom du champ**|**Exemple (HEX)**|
|---|---|
|Adresse esclave|01|
|Fonction|10|
|Adresse démarrage niveau<br>haut|04|
|Adresse démarrage niveau<br>bas|D7|
|Nb de registres niveau haut|00|
|Nb de registres niveau bas|02|
|Comptage d'octets|04|
|Écriture données niveau haut<br>(registre 4 : 1049)|00|
|Écriture données niveau bas<br>(registre 4 : 1049)|00|
|Écriture données niveau haut<br>(registre 4 : 1050)|02|
|Écriture données niveau bas<br>(registre 4 : 1050)|E2|
|Contrôle d'erreur (CRC)|-|

**Tableau 8.31 Requête**

### Réponse

La réponse normale renvoie l'adresse de l'esclave, le code de fonction, l'adresse de démarrage et la quantité de registres prédéfinis.

|**Nom du champ**|**Exemple (HEX)**|
|---|---|
|Adresse esclave|01|
|Fonction|10|
|Adresse démarrage niveau|04|
|haut||
|Adresse démarrage niveau|D7|
|bas||
|Nb de registres niveau haut|00|
|Nb de registres niveau bas|02|
|Contrôle d'erreur (CRC)|-|

**Tableau 8.32 Réponse**

<span id="page-165"></span>

## 8.11 Danfoss Profil de contrôle FC

- 8.11.1 Mot de contrôle selon le profil FC (8-10 Profil de ctrl = profil FC)

![](_img/p0165-05.png){width=302px}

*Illustration 8.16 Mot contrôle*

|**Bit**|**Valeur de bit = 0**|**Valeur de bit = 1**|
|---|---|---|
|00|Valeur de référence|Sélection externe lsb|
|01|Valeur de référence|Sélection externe msb|
|02|Freinage CC|Rampe|
|03|Roue libre|Pas de roue libre|
|04|Arrêt rapide|Rampe|
|05|Maintien fréquence de<br>sortie|Utiliser rampe|
|06|Arrêt rampe|Démarrage|
|07|Pas de fonction|Reset|
|08|Pas de fonction|Jogging|
|09|Rampe 1|Rampe 2|
|10|Données non valides|Données valides|
|11|Pas de fonction|Relais 01 actif|
|12|Pas de fonction|Relais 02 actif|
|13|Basculement Process|Sélection lsb|
|14|Basculement Process|Sélection msb|
|15|Pas de fonction|Inversion|

**Tableau 8.33 Bits du mot de contrôle**

**AVIS!**

**Faire une sélection au par. 8-56 Sélect. réf. par défaut afin d'établir la liaison entre les bits 00/01 et la fonction correspondante des entrées digitales.**

### Bit 02, Freinage CC

Bit 02 = "0" entraîne le freinage par injection de courant continu et l'arrêt. Le courant de freinage et la durée sont définis aux par. 2-01 Courant frein CC et 2-02 Temps frein CC. Bit 02 = "1" mène à la rampe.

### Bit 03, Roue libre

Bit 03 = "0" : le variateur de fréquence « lâche » immédiatement le moteur (les transistors de sortie s'éteignent) et il s'arrête en roue libre. Bit 03 = "1" : le variateur de fréquence lance le moteur si les autres conditions de démarrage sont remplies.

Faire une sélection au par. 8-50 Sélect.roue libre afin d'établir la liaison entre le bit 03 et la fonction correspondante d'une entrée digitale.

### Bit 04, Arrêt rapide

Bit 04 = "0" : entraîne la vitesse du moteur à suivre la rampe de décélération rapide jusqu'à l'arrêt (réglé au par. 3-81 Temps rampe arrêt rapide).

### Bit 05, Maintien fréquence de sortie

Bit 05 = "0" : la fréquence de sortie actuelle (en Hz) est gelée. Modifier la fréquence de sortie gelée uniquement à l'aide des entrées digitales (5-10 E.digit.born.18 à 5-15 E.digit.born.33) programmées sur Accélération et Décélération.

**AVIS!**

**Si la fonction Gel sortie est active, le variateur de fréquence ne peut s'arrêter qu'en procédant comme suit :**

### Signification des bits de contrôle

- **Bit 03, Arrêt en roue libre**

### Bits 00/01

Utiliser les bits 00 et 01 pour choisir entre les quatre valeurs de référence préprogrammées au par. 3-10 Réf.prédéfinie selon le Tableau 8.34 :

|**Valeur de réf.**<br>**programmée**|**Paramètre**|**Bit 01**|**Bit 00**|
|---|---|---|---|
|1|3-10 Réf.prédéfi<br>nie[0]|0|0|
|2|3-10 Réf.prédéfi<br>nie[1]|0|1|
|3|3-10 Réf.prédéfi<br>nie[2]|1|0|
|4|3-10 Réf.prédéfi<br>nie[3]|1|1|

**Tableau 8.34 Valeurs de référence**

- **Bit 02, Freinage CC**

- **Entrée digitale (5-10 E.digit.born.18 à 5-15 E.digit.born.33) programmée sur Freinage CC, Arrêt roue libre ou Reset et Arrêt roue libre.**

### Bit 06, Arrêt/marche rampe

Bit 06 = "0" : entraîne l'arrêt, la vitesse du moteur suit la rampe de décélération jusqu'à l'arrêt via le paramètre de rampe de décélération sélectionné. Bit 06 = "1" : permet au variateur de fréquence de lancer le moteur si les autres conditions de démarrage sont remplies.

Faire une sélection au par. 8-53 Sélect.dém. afin d'établir la liaison entre le bit 06 Arrêt/marche rampe et la fonction correspondante d'une entrée digitale.

### Bit 07, Reset

Bit 07 = "0" : pas de reset. Bit 07 = "1" : remet à zéro un état de défaut. Le reset est activé au début du signal, c'està-dire au changement de "0" logique pour "1" logique.

<span id="page-166"></span>

### Bit 08, Jogging

Bit 08 = "1" : la fréquence de sortie est déterminée par le par. 3-19 Fréq.Jog. [tr/min].

### Bit 09, Choix de rampe 1/2

Bit 09 = "0" : la rampe 1 est active (3-41 Temps d'accél. rampe 1 à 3-42 Temps décél. rampe 1). Bit 09 = "1" : la rampe 2 (3-51 Temps d'accél. rampe 2 à 3-52 Temps décél. rampe 2) est active.

### Bit 10, Données non valides/valides

Indique au variateur de fréquence dans quelle mesure le mot de contrôle doit être utilisé ou ignoré. Bit 10 = "0" : le mot de contrôle est ignoré. Bit 10 = "1" : le mot de contrôle est utilisé. Cette fonction est pertinente car le télégramme contient toujours le mot de contrôle, indépendamment du type de télégramme. Désactiver le mot de contrôle si l'on ne souhaite pas l'utiliser pour mettre des paramètres à jour ou les lire.

### Bit 11, Relais 01

Bit 11 = "0" : le relais n'est pas activé. Bit 11 = "1" : le relais 01 est activé à condition d'avoir sélectionné Mot contrôle bit 11 au par. 5-40 Fonction relais.

### Bit 12, Relais 04

Bit 12 = "0" : le relais 04 n'est pas activé. Bit 12 = "1" : le relais 04 est activé à condition d'avoir sélectionné Mot contrôle bit 12 au par. 5-40 Fonction relais.

### Bits 13/14, Sélection de process

Utiliser les bits 13 et 14 pour choisir entre les quatre process selon le Tableau 8.35

|**Process**|**Bit 14**|**Bit 13**|
|---|---|---|
|1|0|0|
|2|0|1|
|3|1|0|
|4|1|1|

**Tableau 8.35 4 process de menu**

Cette fonction n'est possible que lorsque Multi process est sélectionné au par. 0-10 Process actuel.

Faire une sélection au par. 8-55 Sélect.proc. afin d'établir la liaison entre les bits 13/14 et la fonction correspondante des entrées digitales.

### Bit 15 Inverse

Bit 15 = "0" : pas d'inversion. Bit 15 = "1" : inversion. Dans le réglage par défaut, l'inversion est réglée sur Entrée dig. au par. 8-54 Sélect.Invers.Le bit 15 n'implique une inversion qu'à condition d'avoir sélectionné Bus, Digital et bus ou Digital ou bus.

### 8.11.2 Mot d'état selon le profil FC (STW) (8-10 Profil de ctrl = profil FC)

![](_img/p0166-22.png){width=306px}

**Illustration 8.17 Mot d'état**

|**Bit**|**Bit = 0**|**Bit = 1**|
|---|---|---|
|00|Commande nonprête|Commandeprête|
|01|Var.pasprêt|Variateurprêt|
|02|Roue libre|Activé (démarrage<br>possible)|
|03|Pas d'erreur|Alarme|
|04|Pas d'erreur|Erreur (pas de déclen-<br>chement)|
|05|Réservé|-|
|06|Pas d'erreur|Alarme verrouillée|
|07|Absence d'avertissement|Avertissement|
|08|Vitesse ≠ référence|Vitesse = référence|
|09|Commande locale|Contrôlepar bus|
|10|Hors limite fréquence|Limite de fréquence OK|
|11|Inactif|Fonctionne|
|12|Variateur OK|Arrêté, démarrage<br>automatique|
|13|Tension OK|Tension dépassée|
|14|Couple OK|Couple dépassé|
|15|Temporisation OK|Temporisation dépassée|

**Tableau 8.36 Bits de mot d'état**

### Explication des bits d'état

### Bit 00, Commande non prête/prête

Bit 00 = "0" : le variateur de fréquence disjoncte. Bit 00 = "1" : le variateur de fréquence est prêt à fonctionner mais l'étage de puissance n'est pas forcément alimenté (en cas d'alimentation 24 V externe de la commande).

### Bit 01, Variateur prêt

Bit 01 = "1" : le variateur de fréquence est prêt à fonctionner mais un ordre de roue libre est actif via les entrées digitales ou la communication série.

### Bit 02, Arrêt roue libre

Bit 02 = "0" : le variateur de fréquence lâche le moteur. Bit 02 = "1" : le variateur de fréquence démarre le moteur à l'aide d'un ordre de démarrage.

### Bit 03, Pas d'erreur/alarme

Bit 03 = "0" : le variateur de fréquence n'est pas en état de panne. Bit 03 = "1" : le variateur de fréquence disjoncte. Pour rétablir le fonctionnement, appuyer sur [Reset].

<span id="page-167"></span>

### Bit 04, Pas d'erreur/erreur (pas de déclenchement)

Bit 04 = "0" : le variateur de fréquence n'est pas en état de panne. Bit 04 = "1" : le variateur de fréquence indique une erreur mais ne disjoncte pas.

### Bit 05, Inutilisé

Le bit 05 du mot d'état n'est pas utilisé.

### Bit 06, Pas d'erreur/alarme verrouillée

Bit 06 = "0" : le variateur de fréquence n'est pas en état de panne. Bit 06 = "1" : le variateur de fréquence a disjoncté et est verrouillé.

### Bit 07, Absence d'avertissement/avertissement

Bit 07 = "0" : il n'y a pas d'avertissements. Bit 07 = "1" : un avertissement s'est produit.

### Bit 08, Vitesse ≠ référence/vitesse = référence

Bit 08 = "0" : le moteur tourne mais la vitesse actuelle est différente de la référence de vitesse réglée. Ceci peut par exemple être le cas au moment des accélérations et décélérations de rampe en cas d'arrêt/marche. Bit 08 = "1" : la vitesse du moteur est égale à la référence de vitesse réglée.

### Bit 15, Temporisation OK/limite dépassée

Bit 15 = "0" : les temporisations de protection thermique du moteur et de protection thermique n'ont pas dépassé 100 %. Bit 15 = "1" : l'une des temporisations a dépassé 100 %.

Tous les bits du STW sont réglés sur "0" si la connexion entre l'option Interbus et le variateur de fréquence est perdue ou si un problème de communication interne est survenu.

### 8.11.3 Valeur de référence de vitesse du bus

La vitesse de référence est transmise au variateur de fréquence par une valeur relative en %. La valeur est transmise sous forme d'un mot de 16 bits ; en nombres entiers (0-32767), la valeur 16384 (4000 hexadécimal) correspond à 100 %. Les nombres négatifs sont exprimés en complément de 2. La fréquence de sortie réelle (MAV) est mise à l'échelle de la même façon que la référence du bus.

### Bit 09, Commande locale/contrôle par bus

Bit 09 = "0" : [STOP/RESET] est activé sur l'unité de commande ou Commande locale est sélectionné au par. 3-13 Type référence. Le contrôle via la communication série est impossible. Bit 09 = "1" : il est possible de commander le variateur de fréquence via le bus de terrain/la communication série.

### Bit 10, Hors limite fréquence

Bit 10 = "0" : la fréquence de sortie a atteint la valeur réglée au par. 4-11 Vit. mot., limite infér. [tr/min] ou 4-13 Vit.mot., limite supér. [tr/min]. Bit 10 = "1" : la fréquence de sortie est comprise dans les limites mentionnées.

![](_img/p0167-22.png){width=305px}

**Illustration 8.18 Fréquence de sortie réelle (MAV)**

La référence et la MAV sont toujours mises à l'échelle de la façon suivante :

### Bit 11, Pas d'exploitation/exploitation

Bit 11 = "0" : le moteur ne fonctionne pas. Bit 11 = "1" : le variateur de fréquence a reçu un signal de démarrage ou la fréquence de sortie est supérieure à 0 Hz.

### Bit 12, Variateur OK/arrêté, démarrage auto

Bit 12 = "0" : l'onduleur n'est pas soumis à une surtempérature temporaire. Bit 12 = "1" : l'onduleur est arrêté à cause d'une surtempérature mais l'unité n'a pas disjoncté et poursuit son fonctionnement dès que la surtempérature disparaît.

### Bit 13, Tension OK/limite dépassée

Bit 13 = "0" : absence d'avertissement de tension. Bit 13 = "1" : la tension CC du circuit intermédiaire du variateur de fréquence est trop faible ou trop élevée.

![](_img/p0167-31.png){width=306px}

*Illustration 8.19 Référence et MAV*

### Bit 14, Couple OK/limite dépassée

Bit 14 = "0" : le courant du moteur est inférieur à la limite de couple sélectionnée au par. 4-18 Limite courant. Bit 14 = "1" : la limite de couple du par. 4-18 Limite courant a été dépassée.

<span id="page-168"></span>
