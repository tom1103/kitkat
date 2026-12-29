# 12 Installation et configuration de l'interface RS-485

## 12.1 Installation et configuration

### 12.1.1 Vue d'ensemble

Le RS-485 est une interface de bus à deux fils compatible avec une topologie de réseau multipoints, c.-à-d. que des nœuds peuvent être connectés comme un bus ou via des câbles de dérivation depuis un tronçon de ligne commun. Un total de 32 nœuds peuvent être connectés à un segment de réseau.

Les répéteurs divisent les segments de réseaux (voir l'Illustration 12.1).

![](_img/p0179-08.png){width=490px}

**Illustration 12.1 Interface bus RS-485**

**AVIS!**

**Chaque répéteur fonctionne comme un nœud au sein du segment sur lequel il est installé. Chaque nœud connecté au sein d'un réseau donné doit disposer d'une adresse de nœud unique pour tous les segments.**

Terminer chaque segment aux deux extrémités, à l'aide du commutateur de terminaison (S801) du variateur de fréquence ou d'un réseau de résistances de terminaison polarisé. Utiliser toujours un câble blindé à paire torsadée (STP) pour le câblage du bus et suivre les règles habituelles en matière d'installation.

Il est important de disposer d'une mise à la terre de faible impédance du blindage à chaque nœud, y compris à hautes fréquences. Relier alors une grande surface du blindage à la terre, par exemple à l'aide d'un étrier de serrage ou d'un presse-étoupe conducteur. Il peut être nécessaire d'appliquer des câbles d'égalisation de potentiel pour maintenir le même potentiel de terre dans tout le réseau, en particulier dans les installations comportant des câbles longs. Pour éviter toute disparité d'impédance, utiliser toujours le même type de câble dans l'ensemble du réseau. Lors du raccordement d'un moteur au variateur de fréquence, utiliser toujours un câble de moteur blindé.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Câble</strong></th><th><strong>Paire torsadée blindée (STP)</strong></th></tr>
<tr><td>Impédance [Ω]</td><td>120</td></tr>
<tr><td>Longueur de câble [m]</td><td>1 200 max. (y compris les câbles de dérivation)<br>500 max. de station à station</td></tr>
</table>
</div>

**Tableau 12.1 Câble : spécifications**

<span id="page-180"></span>

## 12.2 Raccordement du réseau

Un ou plusieurs variateurs de fréquence peuvent être raccordés à un contrôleur (ou maître) à l'aide de l'interface normalisée RS-485. La borne 68 est raccordée au signal P (TX+, RX+) tandis que la borne 69 est raccordée au signal N (TX-, RX-). Voir les dessins au chapitre 3.5 Schéma de câblage.

Utiliser des liaisons parallèles pour raccorder plusieurs variateurs de fréquence au même maître.

![](_img/p0180-06.png){width=308px}

**Illustration 12.2 Connexions parallèles**

Afin d'éviter des courants d'égalisation de potentiel dans le blindage, relier celui-ci à la terre via la borne 61 connectée au châssis par une liaison RC.

![](_img/p0180-09.png){width=305px}

**Illustration 12.3 Bornes de la carte de commande**

## 12.3 Terminaison du bus

Le bus RS-485 doit être terminé par un réseau de résistances à chaque extrémité. À cette fin, placer le commutateur S801 de la carte de commande sur ON.

Le protocole de communication doit être réglé au par. 8-30 Protocole.

## 12.4 Installation et configuration de l'interface RS-485

### 12.4.1 Précautions CEM

Les précautions CEM suivantes sont recommandées pour assurer une exploitation sans interférence du réseau RS-485.

Respecter les réglementations nationales et locales en vigueur, par exemple à l'égard de la protection par mise à la terre. Maintenir le câble de communication RS-485 à l'écart des câbles du moteur et de résistance de freinage, afin d'éviter une nuisance réciproque des bruits liés aux hautes fréquences. Normalement, une distance de 200 mm (8 pouces) est suffisante, mais il est recommandé de garder la plus grande distance possible, notamment en cas d'installation de câbles en parallèle sur de grandes distances. Si le câble RS-485 doit croiser un câble de moteur et de résistance de freinage, il doit le croiser suivant un angle de 90°.

![](_img/p0180-18.png){width=308px}

**Illustration 12.4 Passage des câbles**

<span id="page-181"></span>

## 12.5 Vue d'ensemble du protocole FC

Le protocole FC, également appelé bus FC ou bus standard, est le bus de terrain standard de Danfoss. Il définit une technique d'accès selon le principe maîtresuiveur pour les communications via un bus série. Un maître et un maximum de 126 suiveurs peuvent être raccordés au bus. Le maître sélectionne chaque suiveur grâce à un caractère d'adresse dans le télégramme. Un suiveur ne peut jamais émettre sans y avoir été autorisé au préalable, et le transfert direct de messages entre les différents suiveurs n'est pas possible. Les communications ont lieu en mode semi-duplex.

La fonction du maître ne peut pas être transférée vers un autre nœud (système à maître unique).

La couche physique est la RS-485, qui utilise le port RS-485 intégré au variateur de fréquence. Le protocole FC prend en charge différents formats de télégramme :

## 12.7 Structure des messages du protocole FC

### 12.7.1 Contenu d'un caractère (octet)

Chaque caractère transmis commence par un bit de départ. Ensuite, 8 bits de données, correspondant à un octet, sont transmis. Chaque caractère est sécurisé par un bit de parité. Ce bit est réglé sur « 1 » lorsqu'il atteint la parité. La parité est atteinte en présence d'un nombre égal de 1 s dans les 8 bits de données et le bit de parité au total. Le caractère se termine par un bit d'arrêt et se compose donc au total de 11 bits.

![](_img/p0181-10.png){width=307px}

**Illustration 12.5 Contenu d'un caractère**

   - Un format court de 8 octets pour les données de process.

   - Un format long de 16 octets qui comporte également un canal de paramètres.

   - Un format utilisé pour les textes.

- 12.6 Configuration du réseau

- 12.6.1 Configuration du variateur de fréquence

Définir les paramètres suivants pour activer le protocole FC du variateur de fréquence.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro du paramètre</strong></th><th><strong>Réglage</strong></th></tr>
<tr><td>8-30 Protocole</td><td>FC</td></tr>
<tr><td>8-31 Adresse</td><td>1-126</td></tr>
<tr><td>8-32 Vit. Trans. port FC</td><td>2400-115200</td></tr>
<tr><td>8-33 Parité/bits arrêt</td><td>Parité à nombre pair, 1 bit d'arrêt (défaut)</td></tr>
</table>
</div>

**Tableau 12.2 Paramètres du protocole FC**

### 12.7.2 Structure du télégramme

Chaque télégramme présente la structure suivante :

1. Caractère de départ (STX)=02 Hex

2. Un octet indiquant la longueur du télégramme (LGE)

3. Un octet indiquant l'adresse (ADR) du variateur de fréquence

Viennent ensuite plusieurs octets de données (nombre variable, dépend du type de télégramme).

Un octet de contrôle des données (BCC) termine le télégramme.

![](_img/p0181-27.png){width=305px}

**Illustration 12.6 Structure du télégramme**

<span id="page-182"></span>

### 12.7.3 Longueur du télégramme (LGE)

La longueur du télégramme comprend le nombre d'octets de données auquel s'ajoutent l'octet d'adresse ADR et l'octet de contrôle des données BCC.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>4 octets de données</td><td>LGE = 4 + 1 + 1 = 6 octets</td></tr>
<tr><td>12 octets de données</td><td>LGE = 12 + 1 + 1 = 14 octets</td></tr>
<tr><td>Télégrammes contenant des textes</td><td>10<sup>1)</sup> + n octets</td></tr>
</table>
</div>

**Tableau 12.3 Longueur des télégrammes**

1) 10 correspond aux caractères fixes tandis que « n » est variable

(dépend de la longueur du texte).

### 12.7.4 Adresse (ADR) du variateur de fréquence

Deux formats d'adresse différents sont utilisés. La plage d'adresse du variateur est soit de 1-31 soit de 1-126.

## 1. Format d'adresse 1-31 :

Bit 7 = 0 (format adresse 1-31 actif)

Bit 6 non utilisé

Bit 5 = 1 : diffusion, les bits d'adresse (0-4) ne sont pas utilisés

Bit 5 = 0 : pas de diffusion

Bit 0-4 = adresse du variateur de fréquence 1-31

2. Format d'adresse 1-126 :

Bit 7 = 1 (format d'adresse 1-126 actif)

Bit 0-6 = adresse du variateur de fréquence 1-126

Bit 0-6 = 0 diffusion

Le suiveur renvoie l'octet d'adresse sans modification dans le télégramme de réponse au maître.

### 12.7.5 Octet de contrôle des données (BCC)

La somme de contrôle est calculée comme une fonction XOR. Avant de recevoir le premier octet du télégramme, la somme de contrôle calculée est égale à 0.

<span id="page-183"></span>

### 12.7.6 Champ de données

La construction de blocs de données dépend du type de télégramme. Il existe trois types de télégrammes et le type est valable aussi bien pour le télégramme de contrôle (maître⇒suiveur) que pour le télégramme de réponse (suiveur⇒maître).

Voici les 3 types de télégramme :

#### Bloc de process (PCD)

Un PCD est composé d'un bloc de données de 4 octets (2 mots) et comprend :

- Mot de contrôle et valeur de référence (du maître à l'esclave)

- Mot d'état et fréquence de sortie actuelle (de l'esclave au maître)

|STX|LGE|ADR|PCD1|PCD2|BCC<br>130BA269.10|
|---|---|---|---|---|---|

**Illustration 12.7 Bloc de process**

#### Bloc de paramètres

Un bloc de paramètres est utilisé pour le transfert de paramètres entre le maître et le suiveur. Le bloc de données est composé de 12 octets (6 mots) et contient également le bloc de process.

![](_img/p0183-12.png){width=643px}

**Illustration 12.8 Bloc de paramètres**

#### Bloc de texte

Un bloc de texte est utilisé pour lire ou écrire des textes via le bloc de données.

|STX|LGE|ADR|PKE|IND|Ch1|Ch2|Chn|PCD1|PCD2|130BA270.10<br>BCC|
|---|---|---|---|---|---|---|---|---|---|---|

**12 12**

**Illustration 12.9 Bloc de texte**

<span id="page-184"></span>

### 12.7.7 Champ PKE

Le champ PKE contient deux sous-champs : ordre et réponse de paramètres AK et numéro de paramètres PNU :

![](_img/p0184-05.png){width=307px}

**Illustration 12.10 Champ PKE**

Les bits 12 à 15 sont utilisés pour le transfert d'ordres de paramètres du maître au suiveur ainsi que pour la réponse traitée par le suiveur et renvoyée au maître.

S'il est impossible d'exécuter l'ordre, le suiveur envoie cette réponse :

0111 Ordre impossible à exécuter

- et publie le message d'erreur suivant dans la valeur de paramètre (PWE) :

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>PWE bas (Hex)</strong></th><th><strong>Message d'erreur</strong></th></tr>
<tr><td>0</td><td>Le numéro de paramètre utilisé n'existe pas</td></tr>
<tr><td>1</td><td>Aucun accès en écriture au paramètre défini</td></tr>
<tr><td>2</td><td>La valeur des données dépasse les limites du paramètre</td></tr>
<tr><td>3</td><td>L'indice utilisé n'existe pas</td></tr>
<tr><td>4</td><td>Le paramètre n'est pas de type tableau</td></tr>
<tr><td>5</td><td>Le type de données ne correspond pas au paramètre défini</td></tr>
<tr><td>11</td><td>La modification des données dans le paramètre défini n'est pas possible dans l'état actuel du variateur de fréquence. Certains paramètres ne peuvent être modifiés qu'avec le moteur à l'arrêt.</td></tr>
<tr><td>82</td><td>Aucun accès du bus au paramètre défini</td></tr>
<tr><td>83</td><td>La modification des données est impossible car les réglages d'usine ont été sélectionnés</td></tr>
</table>
</div>

**Tableau 12.6 Rapports d'erreur des valeurs de paramètre**

### 12.7.8 Numéro de paramètre (PNU)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="4"><strong>Bit n°</strong></th><th><strong>Ordre de paramètre</strong></th></tr>
<tr><td>15</td><td>14</td><td>13</td><td>12</td><td></td></tr>
<tr><td>0</td><td>0</td><td>0</td><td>0</td><td>Pas d'ordre</td></tr>
<tr><td>0</td><td>0</td><td>0</td><td>1</td><td>Lire valeur du paramètre</td></tr>
<tr><td>0</td><td>0</td><td>1</td><td>0</td><td>Écrire valeur du paramètre en RAM (mot)</td></tr>
<tr><td>0</td><td>0</td><td>1</td><td>1</td><td>Écrire valeur du paramètre en RAM (mot double)</td></tr>
<tr><td>1</td><td>1</td><td>0</td><td>1</td><td>Écrire valeur du paramètre en RAM et EEPROM (mot double)</td></tr>
<tr><td>1</td><td>1</td><td>1</td><td>0</td><td>Écrire valeur du paramètre en RAM et EEPROM (mot)</td></tr>
<tr><td>1</td><td>1</td><td>1</td><td>1</td><td>Lire/écrire texte</td></tr>
</table>
</div>

Les bits n° 0 à 11 sont utilisés pour le transfert des numéros de paramètre. La fonction du paramètre concerné est définie dans la description des paramètres dans le Guide de programmation.

### 12.7.9 Indice (IND)

L'indice est utilisé avec le numéro de paramètre pour l'accès lecture/écriture aux paramètres dotés d'un indice, p. ex. le par. 15-30 Journal alarme : code. L'indice est composé de 2 octets, un octet de poids faible et un octet de poids fort.

**Tableau 12.4 Ordres de paramètres Maître** ⇒ **Suiveur**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="4"><strong>Bit n°</strong></th><th><strong>Réponse</strong></th></tr>
<tr><td>15</td><td>14</td><td>13</td><td>12</td><td></td></tr>
<tr><td>0</td><td>0</td><td>0</td><td>0</td><td>Pas de réponse</td></tr>
<tr><td>0</td><td>0</td><td>0</td><td>1</td><td>Valeur du paramètre transmise (mot)</td></tr>
<tr><td>0</td><td>0</td><td>1</td><td>0</td><td>Valeur du paramètre transmise (mot double)</td></tr>
<tr><td>0</td><td>1</td><td>1</td><td>1</td><td>Ordre impossible à exécuter</td></tr>
<tr><td>1</td><td>1</td><td>1</td><td>1</td><td>Texte transmis</td></tr>
</table>
</div>

Seul l'octet de poids faible est utilisé comme un indice.

**Tableau 12.5 Réponse Suiveur** ⇒ **Maître**

<span id="page-185"></span>

### 12.7.10 Valeur du paramètre (PWE)

Le bloc valeur du paramètre se compose de 2 mots (4 octets) et la valeur dépend de l'ordre donné (AK). Le maître exige une valeur de paramètre lorsque le bloc PWE ne contient aucune valeur. Pour modifier une valeur de paramètre (écriture), écrire la nouvelle valeur dans le bloc PWE et l'envoyer du maître au suiveur.

Lorsqu'un suiveur répond à une demande de paramètre (ordre de lecture), la valeur actuelle du paramètre du bloc PWE est transmise et renvoyée au maître. Si un paramètre ne contient pas de valeur numérique, mais plusieurs options de données, par exemple 0-01 Langue [0] Anglais et [4] Danois, choisir la valeur de données en saisissant la valeur dans le bloc PWE. Voir Exemple - Choix d'une valeur de donnée. La communication série est uniquement capable de lire les paramètres contenant des données de type 9 (chaîne de texte).

Les par. 15-40 Type. FC à 15-53 N° série carte puissance contiennent le type de données 9.

À titre d'exemple, le par. 15-40 Type. FC permet de lire l'unité et la plage de tension secteur. Lorsqu'une séquence de texte est transmise (lue), la longueur du télégramme est variable et les textes présentent des longueurs variables. La longueur du télégramme est indiquée dans le 2e octet du télégramme, LGE. Lors d'un transfert de texte, le caractère d'indice indique s'il s'agit d'un ordre de lecture ou d'écriture.

Afin de pouvoir lire un texte via le bloc PWE, régler l'ordre de paramètre (AK) sur « F » Hex. L'octet haut du caractère d'indice doit être « 4 ».

### 12.7.11 Types de données pris en charge

Non signé signifie que le télégramme ne comporte pas de signe.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Types de données</strong></th><th><strong>Description</strong></th></tr>
<tr><td>3</td><td>Nombre entier 16 bits</td></tr>
<tr><td>4</td><td>Nombre entier 32 bits</td></tr>
<tr><td>5</td><td>Non signé 8 bits</td></tr>
<tr><td>6</td><td>Non signé 16 bits</td></tr>
<tr><td>7</td><td>Non signé 32 bits</td></tr>
<tr><td>9</td><td>Séquence de texte</td></tr>
<tr><td>10</td><td>Chaîne d'octets</td></tr>
<tr><td>13</td><td>Différence de temps</td></tr>
<tr><td>33</td><td>Réservé</td></tr>
<tr><td>35</td><td>Séquence de bits</td></tr>
</table>
</div>

**Tableau 12.7 Types de données pris en charge**

### 12.7.12 Conversion

Le chapitre Réglage d'usine montre les caractéristiques de chaque paramètre. Les valeurs de paramètre ne sont transmises que sous la forme de nombres entiers. Les facteurs de conversion sont donc utilisés pour transmettre des nombres décimaux.

Le par. 4-12 Vitesse moteur limite basse [Hz] a un facteur de conversion de 0,1. Pour prérégler la fréquence minimale sur 10 Hz, transmettre la valeur 100. Un facteur de conversion de 0,1 signifie que la valeur transmise est multipliée par 0,1. La valeur 100 est donc lue sous la forme 10,0.

Certains paramètres contiennent du texte qui peut être écrit via le bus série. Pour écrire un texte via le bloc PWE, régler l'ordre de paramètre (AK) sur « F » Hex. L'octet haut du caractère d'indice doit être « 5 ».

![](_img/p0185-17.png){width=307px}

**Illustration 12.11 Texte via le bloc PWE**

<span id="page-186"></span>

#### Exemples :

## 12.8 Exemples

0 s ⇒ indice de conversion 0

0,00 s ⇒ indice de conversion -2 0 ms ⇒ indice de conversion -3 0,00 ms ⇒ indice de conversion -5

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Indice de conversion</strong></th><th><strong>Facteur de conversion</strong></th></tr>
<tr><td>100</td><td></td></tr>
<tr><td>75</td><td></td></tr>
<tr><td>74</td><td></td></tr>
<tr><td>67</td><td></td></tr>
<tr><td>6</td><td>1000000</td></tr>
<tr><td>5</td><td>100000</td></tr>
<tr><td>4</td><td>10000</td></tr>
<tr><td>3</td><td>1000</td></tr>
<tr><td>2</td><td>100</td></tr>
<tr><td>1</td><td>10</td></tr>
<tr><td>0</td><td>1</td></tr>
<tr><td>-1</td><td>0,1</td></tr>
<tr><td>-2</td><td>0,01</td></tr>
<tr><td>-3</td><td>0,001</td></tr>
<tr><td>-4</td><td>0,0001</td></tr>
<tr><td>-5</td><td>0,00001</td></tr>
<tr><td>-6</td><td>0,000001</td></tr>
<tr><td>-7</td><td>0,0000001</td></tr>
</table>
</div>

**Tableau 12.8 Tableau de conversion**

### 12.7.13 Mots de process (PCD)

Le bloc de mots de process est divisé en deux blocs, chacun de 16 bits, qui apparaissent toujours dans l'ordre indiqué.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>PCD 1</strong></th><th><strong>PCD 2</strong></th></tr>
<tr><td>Télégramme de contrôle (maître⇒mot de contrôle suiveur)</td><td>Référence-valeur</td></tr>
<tr><td>Télégramme de contrôle (suiveur⇒maître) mot d'état</td><td>Fréquence de sortie actuelle</td></tr>
</table>
</div>

**Tableau 12.9 Mots de process (PCD)**

### 12.8.1 Écriture d'une valeur de paramètre

Changer le par. 4-14 Vitesse moteur limite haute [Hz] sur 100 Hz.

Écrire les données en EEPROM.

PKE = E19E Hex - Écriture d'un mot unique au par. 4-14 Vitesse moteur limite haute [Hz] IND = 0000 Hex

PWEHAUT = 0000 Hex PWEBAS = 03E8 Hex - Valeur de données 1000 correspondant à 100 Hz, voir chapitre 12.7.12 Conversion.

Le télégramme présente l'apparence suivante :

![](_img/p0186-19.png){width=305px}

**Illustration 12.12 Écrire les données en EEPROM**

**AVIS!**

**4-14 Vitesse moteur limite haute [Hz] est un mot unique, et l'ordre de paramètre pour l'écriture dans l'EEPROM est « E ». Le numéro de paramètre 4-14 est 19E au format hexadécimal.**

La réponse du suiveur au maître est :

|119E<br>PKE|H<br>IND<br>0000                    H|PWEhigh<br> 0000                    H|PWElow<br> 03E8                    H|130BA093.10|
|---|---|---|---|---|
|**Illustration**|**12.13 Réponse du suiveur**||||

### 12.8.2 Lecture d'une valeur de paramètre

Lire la valeur au par. 3-41 Temps d'accél. rampe 1

PKE = 1155 Hex - Lire la valeur au par. 3-41 Temps d'accél. rampe 1 IND = 0000 Hex PWEHAUT = 0000 Hex PWELOW = 0000 Hex

![](_img/p0186-28.png){width=305px}

*Illustration 12.14 Valeur de paramètre*

<span id="page-187"></span>

Si la valeur au par. 3-41 Temps d'accél. rampe 1 est égale à 10 s, la réponse du suiveur au maître est :

![](_img/p0187-04.png){width=307px}

**Illustration 12.15 Réponse du suiveur**

3E8 Hex correspond à 1000 au format décimal. L'indice de conversion du par. 3-41 Temps d'accél. rampe 1 est -2, c.-àd. 0,01.

Le par. 3-41 Temps d'accél. rampe 1 est du type Non signé 32 bits.

## 12.9 Vue d'ensemble du Modbus RTU

### 12.9.1 Hypothèses de départ

Danfoss part du principe que le contrôleur installé prend en charge les interfaces mentionnées dans ce document et que toutes les exigences et restrictions concernant le contrôleur et le variateur de fréquence sont strictement respectées.

Si une réponse est nécessaire, le contrôleur élabore et envoie le message de réponse.

Les contrôleurs communiquent à l'aide d'une technique maître-suiveur dans lequel seul le maître peut initier des transactions (appelées requêtes). Les suiveurs répondent en fournissant au maître les données demandées ou en effectuant l'action demandée dans la requête.

Le maître peut s'adresser à un suiveur en particulier ou transmettre un message à diffusion générale à tous les suiveurs. Les suiveurs renvoient une réponse aux requêtes qui leur sont adressées individuellement. Aucune réponse n'est renvoyée aux requêtes à diffusion générale du maître. Le protocole Modbus RTU établit le format de la requête du maître en y indiquant l'adresse du dispositif (ou de diffusion générale), un code de fonction définissant l'action demandée, toute donnée à envoyer et un champ de contrôle d'erreur. Le message de réponse du suiveur est également construit en utilisant le protocole Modbus. Il contient des champs confirmant l'action entreprise, toute donnée à renvoyer et un champ de contrôle d'erreur. Si une erreur se produit lors de la réception du message ou si le suiveur est incapable d'effectuer l'action demandée, ce dernier élabore et renvoie un message d'erreur ou bien une temporisation se produit.

### 12.9.4 Variateur de fréquence avec Modbus RTU

### 12.9.2 Ce que l'utilisateur doit déjà savoir

Le Modbus RTU intégré (terminal distant) est conçu pour communiquer avec n'importe quel contrôleur prenant en charge les interfaces définies dans ce document. Il est entendu que l'utilisateur connaît parfaitement les capacités et les limites du contrôleur.

### 12.9.3 Vue d'ensemble du Modbus RTU

Le variateur de fréquence communique au format Modbus RTU sur l'interface intégrée RS-485. Le Modbus RTU offre l'accès au mot de contrôle et à la référence du bus du variateur de fréquence.

Le mot de contrôle permet au maître Modbus de contrôler plusieurs fonctions importantes du variateur de fréquence.

- Démarrage

L'aperçu sur le Modbus RTU décrit le procédé qu'utilise un contrôleur pour accéder à un autre dispositif, indépendamment du type de réseau de communication physique. Cela inclut la manière dont le Modbus RTU répond aux demandes d'un autre dispositif et comment les erreurs sont détectées et signalées. Il établit également un format commun pour la structure et le contenu des champs de message.

Pendant les communications sur un réseau Modbus RTU, le protocole :

   - Arrêt du variateur de fréquence de plusieurs façons :

      - Arrêt en roue libre

      - Arrêt rapide

      - Arrêt avec freinage CC

      - Arrêt normal (rampe)

   - Reset après une coupure

   - Fonctionnement à plusieurs vitesses prédéfinies

- détermine la façon dont chaque contrôleur apprend l'adresse de son dispositif

- détermine la façon dont il reconnaît un message qui lui est adressé

   - Fonctionnement en sens inverse

   - Changement du process actif

   - Contrôle du relais intégré du variateur de fréquence

- détermine les actions à entreprendre

- extrait les données et les informations contenues dans le message.

<span id="page-188"></span>

La référence du bus est généralement utilisée pour commander la vitesse. Il est également possible d'accéder aux paramètres, de lire leurs valeurs et le cas échéant, d'écrire leurs valeurs. Cela permet de disposer d'une gamme d'options de contrôle, comprenant le contrôle du point de consigne du variateur de fréquence lorsque le régulateur PI interne est utilisé.

## 12.10 Configuration du réseau

Pour activer le Modbus RTU sur le variateur de fréquence, régler les paramètres suivants :

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Paramètre</strong></th><th><strong>Réglage</strong></th></tr>
<tr><td>8-30 Protocole</td><td>Modbus RTU</td></tr>
<tr><td>8-31 Adresse</td><td>1-247</td></tr>
<tr><td>8-32 Vit. transmission</td><td>2400-115200</td></tr>
<tr><td>8-33 Parité/bits arrêt</td><td>Parité à nombre pair, 1 bit d'arrêt (défaut)</td></tr>
</table>
</div>

**Tableau 12.10 Paramètres du Modbus RTU**

- 12.11 Structure des messages du Modbus RTU

### 12.11.1 Variateur de fréquence avec Modbus RTU

Les contrôleurs sont configurés pour communiquer sur le réseau Modbus à l'aide du mode RTU (terminal distant) ; chaque octet d'un message contient 2 caractères de 4 bits hexadécimaux. Le format de chaque octet est indiqué dans le Tableau 12.11.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit de déma-rrage</strong></th><th colspan="8"><strong>Octet de données</strong></th><th><strong>Arrêt/parité</strong></th><th><strong>Arrêt</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
</table>
</div>

**Tableau 12.11 Format de chaque octet**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Système de codage</td><td>Binaire 8 bits, hexadécimal 0-9, A-F. Deux caractères hexadécimaux contenus dans chaque champ à 8 bits du message</td></tr>
<tr><td>Bits par octet</td><td>1 bit de démarrage<br>8 bits de données, bit de plus faible poids envoyé en premier<br>1 bit pour parité paire/impaire ; pas de bit en l'absence de parité<br>1 bit d'arrêt si la parité est utilisée ; 2 bits en l'absence de parité</td></tr>
<tr><td>Champ de contrôle d'erreur</td><td>Contrôle de redondance cyclique (CRC)</td></tr>
</table>
</div>

### 12.11.2 Structure des messages Modbus RTU

Le dispositif de transmission place un message Modbus RTU dans un cadre avec un début connu et un point final. Cela permet aux dispositifs de réception de commencer au début du message, de lire la portion d'adresse, de déterminer à quel dispositif il s'adresse (ou tous les dispositifs si le message est à diffusion générale) et de reconnaître la fin du message. Les messages partiaux sont détectés et des erreurs apparaissent. Les caractères pour la transmission doivent être au format hexadécimal 00 à FF dans chaque champ. Le variateur de fréquence surveille en permanence le bus du réseau, même pendant les intervalles silencieux. Lorsqu'un variateur de fréquence ou un dispositif reçoit le premier champ (le champ d'adresse), il le décode pour déterminer à quel dispositif le message s'adresse. Les messages du Modbus RTU adressés à zéro sont les messages à diffusion générale. Aucune réponse n'est permise pour les messages à diffusion générale. Une structure de message typique est présentée dans le Tableau 12.12.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Démar-rage</strong></th><th><strong>Adresse</strong></th><th><strong>Fonction</strong></th><th><strong>Données</strong></th><th><strong>Contrôle CRC</strong></th><th><strong>Fin</strong></th></tr>
<tr><td>T1-T2-T3-T4</td><td>8 bits</td><td>8 bits</td><td>N x 8 bits</td><td>16 bits</td><td>T1-T2-T3-T4</td></tr>
</table>
</div>

**Tableau 12.12 Structure typique des messages du Modbus RTU**

### 12.11.3 Champ démarrage/arrêt

Les messages commencent avec une période silencieuse d'au moins 3,5 intervalles de caractère. Ceci est effectué grâce à un multiple d'intervalles de caractère en fonction de la vitesse de transmission du réseau sélectionnée (indiqué comme démarrage T1-T2-T3-T4). Le premier champ transmis est l'adresse du dispositif. Après transfert du dernier caractère, une période similaire d'au moins 3,5 intervalles de caractère marque la fin du message. Un nouveau message peut commencer après cette période. La structure entière du message doit être transmise comme une suite ininterrompue. Si une période silencieuse de plus de 1,5 intervalle de caractère se produit avant achèvement de la structure, le dispositif de réception élimine le message incomplet et considère que le prochain octet est le champ d'adresse d'un nouveau message. De même, si un nouveau message commence avant 3,5 intervalles de caractère après un message, le dispositif de réception le considère comme la suite du message précédent. Cela entraîne une temporisation (pas de réponse du suiveur), puisque la valeur du champ CRC final n'est pas valide pour les messages combinés.

<span id="page-189"></span>

### 12.11.4 Champ d'adresse

Le champ d'adresse d'une structure de message contient 8 bits. Les adresses des dispositifs suiveurs valides sont comprises dans une plage de 0 à 247 décimal. Chaque dispositif suiveur dispose d'une adresse dans la plage de 1 à 247 (0 est réservé au mode de diffusion générale, que tous les suiveurs reconnaissent). Un maître s'adresse à un suiveur en plaçant l'adresse du suiveur dans le champ d'adresse du message. Lorsque le suiveur envoie sa réponse, il place sa propre adresse dans ce champ d'adresse pour faire savoir au maître quel suiveur est en train de répondre.

### 12.11.5 Champ de fonction

Le champ de fonction d'une structure de message contient 8 bits. Les codes valides figurent dans une plage comprise entre 1 et FF. Les champs de fonction sont utilisés pour le transfert de paramètres entre le maître et le suiveur. Lorsqu'un message est envoyé par un maître à un dispositif suiveur, le champ de code de fonction indique au suiveur le type d'action à effectuer. Lorsque le suiveur répond au maître, il utilise le champ de code de fonction pour indiquer soit une réponse normale (sans erreur) soit le type d'erreur survenue (appelée réponse d'exception). Pour une réponse normale, le suiveur renvoie simplement le code de fonction d'origine. Pour une réponse d'exception, le suiveur renvoie un code équivalent au code de fonction d'origine avec son bit de plus fort poids réglé sur « 1 » logique. De plus, le suiveur place un code unique dans le champ de données du message de réponse. Cela indique au maître le type d'erreur survenue ou la raison de l'exception. Se reporter également au chapitre 12.11.10 Codes de fonction pris en charge par le Modbus RTU et au chapitre 12.11.11 Codes d'exceptions Modbus.

### 12.11.6 Champ de données

### 12.11.7 Champ de contrôle CRC

Les messages comportent un champ de contrôle d'erreur, fonctionnant sur la base d'une méthode de contrôle de redondance cyclique (CRC). Le champ CRC vérifie le contenu du message entier. Il s'applique indépendamment de la méthode de contrôle de la parité utilisée pour chaque caractère du message. La valeur CRC est calculée par le dispositif de transmission, qui joint le CRC sous la forme du dernier champ du message. Le dispositif de réception recalcule un CRC lors de la réception du message et compare la valeur calculée à la valeur réelle reçue dans le champ CRC. Si les deux valeurs ne sont pas égales, une temporisation du temps du bus se produit. Le champ de contrôle d'erreur contient une valeur binaire de 16 bits mise en œuvre sous la forme de deux octets de 8 bits. Ensuite, l'octet de poids faible du champ est joint en premier, suivi de l'octet de poids fort. L'octet de poids fort du CRC est le dernier octet envoyé dans le message.

### 12.11.8 Adresse de registre des bobines

En Modbus, toutes les données sont organisées dans des registres de bobines et de maintien. Les bobines contiennent un seul bit, tandis que les registres de maintien contiennent un mot à 2 octets (c.-à-d. 16 bits). Toutes les adresses de données des messages du Modbus sont référencées sur zéro. La première occurrence d'un élément de données est adressée comme un élément zéro. Par exemple : la bobine connue comme bobine 1 dans un contrôleur programmable est adressée comme bobine 0000 dans le champ d'adresse de données d'un message du Modbus. La bobine 127 décimal est adressée comme bobine 007EHEX (126 décimal).

Le registre de maintien 40001 est adressé comme registre 0000 dans le champ d'adresse de données du message. Le champ de code de fonction spécifie déjà une exploitation « registre de maintien ». La référence 4XXXX est donc implicite. Le registre de maintien 40108 est adressé comme registre 006BHEX (107 décimal).

Le champ de données est construit en utilisant des ensembles de deux chiffres hexadécimaux, dans la plage de 00 à FF au format hexadécimal. Ceux-ci sont composés d'un caractère RTU. Le champ de données des messages envoyés par le maître au dispositif suiveur contient des informations complémentaires que le suiveur doit utiliser pour effectuer l'action définie par le code de fonction. Cela peut inclure des éléments tels que des adresses de bobines ou de registres, la quantité d'éléments à manier et le comptage des octets de données réels dans le champ.

<span id="page-190"></span>

#### Installation et configurati...

#### Manuel de configuration

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de bobine</strong></th><th colspan="2"><strong>Description</strong></th><th><strong>Sens du signal</strong></th></tr>
<tr><td>1-16</td><td colspan="2">Mot de contrôle du variateur de fréquence</td><td>Maître au suiveur</td></tr>
<tr><td>17-32</td><td colspan="2">Référence de vitesse ou de point de consigne du variateur Plage 0x0 - 0xFFFF (-200 % ... ~200 %)</td><td>Maître au suiveur</td></tr>
<tr><td>33-48</td><td colspan="2">Mot d'état du variateur de fréquence (voir le Tableau 12.15)</td><td>Du suiveur au maître</td></tr>
<tr><td>49-64</td><td colspan="2">Mode boucle ouverte : fréquence de sortie du variateur de fréquence Mode boucle fermée : signal de retour du variateur de fréquence</td><td>Du suiveur au maître</td></tr>
<tr><td rowspan="3">65</td><td colspan="2">Contrôle d'écriture du paramètre (du maître au suiveur)</td><td rowspan="3">Maître au suiveur</td></tr>
<tr><td>0 =</td><td>Les modifications de paramètres sont écrites dans la RAM du variateur de fréquence</td></tr>
<tr><td>1 =</td><td>Les modifications de paramètres sont écrites dans la RAM et l'EEPROM du variateur de fréquence</td></tr>
<tr><td>66-65536</td><td colspan="2">Réservé</td><td></td></tr>
</table>
</div>

**Tableau 12.13 Descriptions de la bobine**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bobine</strong></th><th><strong>0</strong></th><th><strong>1</strong></th></tr>
<tr><td>01</td><td colspan="2">Référence prédéfinie LSB</td></tr>
<tr><td>02</td><td colspan="2">Référence prédéfinie MSB</td></tr>
<tr><td>03</td><td>Freinage CC</td><td>Pas de freinage CC</td></tr>
<tr><td>04</td><td>Arrêt en roue libre</td><td>Pas d'arrêt en roue libre</td></tr>
<tr><td>05</td><td>Arrêt rapide</td><td>Pas d'arrêt rapide</td></tr>
<tr><td>06</td><td>Gel fréquence</td><td>Pas de gel fréquence</td></tr>
<tr><td>07</td><td>Arrêt rampe</td><td>Démarrage</td></tr>
<tr><td>08</td><td>Pas de reset</td><td>Reset</td></tr>
<tr><td>09</td><td>Pas de jogging</td><td>Jogging</td></tr>
<tr><td>10</td><td>Rampe 1</td><td>Rampe 2</td></tr>
<tr><td>11</td><td>Données non valides</td><td>Données valides</td></tr>
<tr><td>12</td><td>Relais 1 inactif</td><td>Relais 1 actif</td></tr>
<tr><td>13</td><td>Relais 2 inactif</td><td>Relais 2 actif</td></tr>
<tr><td>14</td><td colspan="2">Process LSB</td></tr>
<tr><td>15</td><td colspan="2">Process MSB</td></tr>
<tr><td>16</td><td>Pas d'inversion</td><td>Inversion</td></tr>
</table>
</div>

**Tableau 12.14 Mot de contrôle du variateur de fréquence (Profil FC)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bobine</strong></th><th><strong>0</strong></th><th><strong>1</strong></th></tr>
<tr><td>33</td><td>Commande non prête</td><td>Commande prête</td></tr>
<tr><td>34</td><td>Variateur de fréquence non prêt</td><td>Variateur de fréquence prêt</td></tr>
<tr><td>35</td><td>Arrêt en roue libre</td><td>Arrêt de sécurité</td></tr>
<tr><td>36</td><td>Pas d'alarme</td><td>Alarme</td></tr>
<tr><td>37</td><td>Non utilisé</td><td>Non utilisé</td></tr>
<tr><td>38</td><td>Non utilisé</td><td>Non utilisé</td></tr>
<tr><td>39</td><td>Non utilisé</td><td>Non utilisé</td></tr>
<tr><td>40</td><td>Absence d'avertissement</td><td>Avertissement</td></tr>
<tr><td>41</td><td>Pas à référence</td><td>À référence</td></tr>
<tr><td>42</td><td>Mode Hand</td><td>Mode automatique</td></tr>
<tr><td>43</td><td>Hors plage de fréq.</td><td>Dans plage de fréq.</td></tr>
<tr><td>44</td><td>Arrêté</td><td>Fonctionne</td></tr>
<tr><td>45</td><td>Non utilisé</td><td>Non utilisé</td></tr>
<tr><td>46</td><td>Pas d'avertis. de tension</td><td>Avertissement de tension</td></tr>
<tr><td>47</td><td>Pas dans limite de courant</td><td>Limite de courant</td></tr>
<tr><td>48</td><td>Sans avertis. thermique</td><td>Avertis. thermiq.</td></tr>
</table>
</div>

**Tableau 12.15 Mot d'état du variateur de fréquence (Profil FC)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de registre</strong></th><th><strong>Description</strong></th></tr>
<tr><td>00001-00006</td><td>Réservé</td></tr>
<tr><td>00007</td><td>Dernier code d'erreur depuis une interface d'objet de données FC</td></tr>
<tr><td>00008</td><td>Réservé</td></tr>
<tr><td>00009</td><td>Indice de paramètres*</td></tr>
<tr><td>00010-00990</td><td>Groupe de paramètres 000 (paramètres 001 à 099)</td></tr>
<tr><td>01000-01990</td><td>Groupe de paramètres 100 (paramètres 100 à 199)</td></tr>
<tr><td>02000-02990</td><td>Groupe de paramètres 200 (paramètres 200 à 299)</td></tr>
<tr><td>03000-03990</td><td>Groupe de paramètres 300 (paramètres 300 à 399)</td></tr>
<tr><td>04000-04990</td><td>Groupe de paramètres 400 (paramètres 400 à 499)</td></tr>
<tr><td>...</td><td>...</td></tr>
<tr><td>49000-49990</td><td>Groupe de paramètres 4900 (paramètres 4900 à 4999)</td></tr>
<tr><td>50000</td><td>Données d'entrée : registre du mot de contrôle du variateur de fréquence (CTW)</td></tr>
<tr><td>50010</td><td>Données d'entrée : registre de référence du bus (REF)</td></tr>
<tr><td>...</td><td>...</td></tr>
<tr><td>50200</td><td>Données de sortie : registre du mot d'état du variateur de fréquence (STW)</td></tr>
<tr><td>50210</td><td>Données de sortie : registre de la valeur réelle principale du variateur (MAV)</td></tr>
</table>
</div>

**Tableau 12.16 Registres de stockage**

* Sert à spécifier le numéro d'indice à utiliser lors de l'accès à un paramètre indexé.

<span id="page-191"></span>

### 12.11.9 Comment contrôler le variateur de fréquence

Ce chapitre décrit les codes pouvant être utilisés dans les champs de fonction et de données d'un message du Modbus RTU.

### 12.11.10 Codes de fonction pris en charge par le Modbus RTU

Le Modbus RTU prend en charge l'utilisation des codes de fonction suivants dans le champ de fonction d'un message.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Fonction</strong></th><th><strong>Code de fonction (hex)</strong></th></tr>
<tr><td>Lecture bobines</td><td>1</td></tr>
<tr><td>Lecture registres de maintien</td><td>3</td></tr>
<tr><td>Écriture bobine unique</td><td>5</td></tr>
<tr><td>Écriture registre unique</td><td>6</td></tr>
<tr><td>Écriture bobines multiples</td><td>F</td></tr>
<tr><td>Écriture registres multiples</td><td>10</td></tr>
<tr><td>Obtention compteur événement comm.</td><td>B</td></tr>
<tr><td>Rapporter l'ID suiveur</td><td>11</td></tr>
</table>
</div>

**Tableau 12.17 Codes de fonction**

![](_img/p0191-08.png){width=311px}

**Tableau 12.18 Codes de fonction**

### 12.11.11 Codes d'exceptions Modbus

Pour plus d'informations sur la structure d'une réponse d'exception, se reporter au chapitre 12.11.5 Champ de fonction.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Code</strong></th><th><strong>Nom</strong></th><th><strong>Signification</strong></th></tr>
<tr><td>1</td><td>Fonction non autorisée</td><td>Le code de fonction reçu dans la requête ne correspond pas une action autorisée pour le serveur (ou suiveur). Cela peut venir du fait que le code de fonction n'est applicable qu'à des dispositifs plus récents et n'a pas été implémenté dans l'unité sélectionnée. Cela peut également signifier que le serveur (ou suiveur) est dans un état incorrect pour traiter une demande de ce type, par exemple parce qu'il n'est pas configuré pour renvoyer les valeurs du registre.</td></tr>
<tr><td>2</td><td>Adresse de données illégale</td><td>L'adresse de données reçue dans la requête n'est pas une adresse autorisée pour le serveur (ou suiveur). Plus spécifi-quement, la combinaison du numéro de référence et de la longueur du transfert n'est pas valide. Pour un contrôleur avec 100 registres, une requête avec offset de 96 et longueur de 4 peut réussir, une requête avec offset de 96 et longueur de 5 génère l'exception 02.</td></tr>
<tr><td>3</td><td>Valeur de données illégale</td><td>Une valeur contenue dans le champ de données de la requête n'est pas autorisée pour le serveur (ou suiveur). Cela signale une erreur dans la structure du reste d'une requête complexe, p. ex. la longueur impliquée est incorrecte. Cela NE signifie PAS spécifiquement qu'un élément de données envoyé pour stockage dans un registre présente une valeur en dehors de l'attente du programme d'application, puisque le protocole Modbus n'a pas connaissance de la signification d'une valeur particulière dans un registre particulier.</td></tr>
<tr><td>4</td><td>Échec du dispositif suiveur</td><td>Une erreur irréparable s'est produite alors que le serveur (ou suiveur) tentait d'effectuer l'action demandée.</td></tr>
</table>
</div>

**Tableau 12.19 Codes d'exceptions Modbus**

<span id="page-192"></span>

## 12.12 Comment accéder aux paramètres

### 12.12.1 Gestion des paramètres

Le PNU (numéro de paramètre) est traduit depuis l'adresse du registre contenue dans le message lecture ou écriture Modbus. Le numéro du paramètre est traduit vers le Modbus en tant que DÉCIMAL (10 x numéro de paramètre). Exemple : Affichage par. 3-12 Rattrap/ralentiss (16 bits) : Le registre de maintien 3120 conserve la valeur des paramètres. Une valeur de 1352 (décimale) signifie que le paramètre est réglé sur 12,52 %.

Affichage par. 3-14 Réf.prédéf.relative (32 bits) : Les registres de maintien 3410 et 3411 conservent la valeur des paramètres. Une valeur de 11 300 (décimale) signifie que le paramètre est réglé sur 1 113,00.

Pour plus d'informations sur les paramètres, la taille et l'indice de conversion, consulter le guide de programmation correspondant.

### 12.12.2 Stockage des données

La bobine 65 décimal détermine si les données écrites sur le variateur de fréquence sont enregistrées sur l'EEPROM et sur la RAM (bobine 65 = 1) ou uniquement sur la RAM (bobine 65 = 0).

### 12.12.5 Facteur de conversion

Les caractéristiques de chaque paramètre sont indiquées dans le chapitre réglages d'usine. Une valeur de paramètre ne pouvant être transmise que sous la forme d'un nombre entier, il faut utiliser un facteur de conversion pour transmettre des chiffres à décimales.

### 12.12.6 Valeurs de paramètre

#### Types de données standard

Les types de données standard sont int16, int32, uint8, uint16 et uint32. Ils sont stockés comme 4x registres (40001-4FFFF). Les paramètres sont lus à l'aide de la fonction 03HEX Lecture registres de maintien. Ils sont écrits à l'aide de la fonction 6HEX Prédéfinir registre unique pour 1 registre (16 bits) et de la fonction 10HEX Prédéfinir registres multiples pour 2 registres (32 bits). Les tailles lisibles vont de 1 registre (16 bits) à 10 registres (20 caractères).

#### Types de données non standard

Les types de données non standard sont des chaînes de texte et sont stockés comme registres 4x (40001–4FFFF). Les paramètres sont lus à l'aide de la fonction 03HEX Lecture registres de maintien et sont écrits à l'aide de la fonction 10HEX Prédéfinir registres multiples. Les tailles lisibles vont de 1 registre (2 caractères) à 10 registres (20 caractères).

### 12.12.3 IND (Index)

Certains paramètres du variateur de fréquence sont des paramètres de tableau, par exemple 3-10 Réf.prédéfinie. Comme le Modbus ne prend pas en charge les tableaux dans les registres de maintien, le variateur de fréquence a réservé le registre de maintien 9 comme pointeur vers le tableau. Avant de lire ou d'écrire dans un paramètre de tableau, régler le registre de maintien 9. Le réglage du registre de maintien sur la valeur 2 entraîne le placement de la lecture/écriture suivante dans les paramètres de tableau de l'indice 2.

### 12.12.4 Blocs de texte

On accède aux paramètres stockés sous forme de chaînes de texte comme on le fait pour les autres paramètres. La taille maximum d'un bloc de texte est de 20 caractères. Si une demande de lecture d'un paramètre contient plus de caractères que n'en contient le paramètre, la réponse est tronquée. Si la demande de lecture d'un paramètre contient moins de caractères que n'en contient le paramètre, la réponse comporte des espaces.

<span id="page-193"></span>

## 12.13 Danfoss Profil de contrôle FC

- 12.13.1 Mot de contrôle conforme au Profil FC (8-10 Profil de ctrl = profil FC)

![](_img/p0193-05.png){width=8px}

![](_img/p0193-06.png){width=273px}

**Illustration 12.16 Mot contrôle**

**AVIS!**

**Faire une sélection au par. 8-56 Sélect. réf. par défaut afin d'établir la liaison entre les bits 00/01 et la fonction correspondante des entrées digitales.**

#### Bit 02, Freinage CC

Bit 02 = « 0 » entraîne le freinage par injection de courant continu et l'arrêt. Le courant de freinage et la durée sont définis aux par. 2-01 Courant frein CC et 2-02 Temps frein CC.

Bit 02 = « 1 » mène à la rampe.

#### Bit 03, Roue libre

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Valeur de bit = 0</strong></th><th><strong>Valeur de bit = 1</strong></th></tr>
<tr><td>00</td><td>Valeur de référence</td><td>Sélection externe lsb</td></tr>
<tr><td>01</td><td>Valeur de référence</td><td>Sélection externe msb</td></tr>
<tr><td>02</td><td>Freinage CC</td><td>Rampe</td></tr>
<tr><td>03</td><td>Roue libre</td><td>Pas de roue libre</td></tr>
<tr><td>04</td><td>Arrêt rapide</td><td>Rampe</td></tr>
<tr><td>05</td><td>Maintien fréquence de sortie</td><td>Utiliser rampe</td></tr>
<tr><td>06</td><td>Arrêt rampe</td><td>Démarrage</td></tr>
<tr><td>07</td><td>Pas de fonction</td><td>Reset</td></tr>
<tr><td>08</td><td>Pas de fonction</td><td>Jogging</td></tr>
<tr><td>09</td><td>Rampe 1</td><td>Rampe 2</td></tr>
<tr><td>10</td><td>Données non valides</td><td>Données valides</td></tr>
<tr><td>11</td><td>Pas de fonction</td><td>Relais 01 actif</td></tr>
<tr><td>12</td><td>Pas de fonction</td><td>Relais 02 actif</td></tr>
<tr><td>13</td><td>Configuration des paramètres</td><td>Sélection lsb</td></tr>
<tr><td>14</td><td>Configuration des paramètres</td><td>Sélection msb</td></tr>
<tr><td>15</td><td>Pas de fonction</td><td>Inverse</td></tr>
</table>
</div>

**Tableau 12.20 Bits du mot de contrôle**

#### Signification des bits de contrôle

Bit 03 = « 0 » : le variateur de fréquence « lâche » immédiatement le moteur (les transistors de sortie s'éteignent) et il s'arrête en roue libre. Bit 03 = « 1 » : le variateur de fréquence lance le moteur si les autres conditions de démarrage sont remplies.

Faire une sélection au par. 8-50 Sélect.roue libre afin d'établir la liaison entre le bit 03 et la fonction correspondante d'une entrée digitale.

#### Bit 04, Arrêt rapide

Bit 04 = « 0 » : entraîne la vitesse du moteur à suivre la rampe de décélération rapide jusqu'à l'arrêt (réglé au par. 3-81 Temps rampe arrêt rapide).

#### Bit 05, Maintien fréquence de sortie

Bit 05 = « 0 » : la fréquence de sortie actuelle (en Hz) est gelée. Modifier la fréquence de sortie gelée uniquement à l'aide des entrées digitales (5-10 E.digit.born.18 à 5-15 E.digit.born.33) programmées sur Accélération et Décélération.

**AVIS!**

**Si la fonction Gel sortie est active, le variateur de fréquence ne peut s'arrêter qu'en procédant comme suit :**

- **Bit 03, Arrêt en roue libre**

- **Bit 02, Freinage CC**

#### Bits 00/01

Utiliser les bits 00 et 01 pour choisir entre les quatre valeurs de référence préprogrammées au par. 3-10 Réf.prédéfinie selon le Tableau 12.21 :

- **Entrée digitale (5-10 E.digit.born.18 à 5-15 E.digit.born.33) programmée sur Freinage CC, Arrêt roue libre ou Reset et Arrêt roue libre.**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Valeur de réf. programmée</strong></th><th><strong>Paramètre</strong></th><th><strong>Bit 01</strong></th><th><strong>Bit 00</strong></th></tr>
<tr><td>1</td><td>3-10 Réf.prédéfinie [0]</td><td>0</td><td>0</td></tr>
<tr><td>2</td><td>3-10 Réf.prédéfinie [1]</td><td>0</td><td>1</td></tr>
<tr><td>3</td><td>3-10 Réf.prédéfinie [2]</td><td>1</td><td>0</td></tr>
<tr><td>4</td><td>3-10 Réf.prédéfinie [3]</td><td>1</td><td>1</td></tr>
</table>
</div>

**Tableau 12.21 Valeurs de référence**

<span id="page-194"></span>

#### Bit 06, Arrêt/marche rampe

Bit 06 = « 0 » : entraîne l'arrêt, la vitesse du moteur suit la rampe de décélération jusqu'à l'arrêt via le paramètre de rampe de décélération sélectionné. Bit 06 = « 1 » : permet au variateur de fréquence de lancer le moteur si les autres conditions de démarrage sont remplies.

Faire une sélection au par. 8-53 Sélect.dém. afin d'établir la liaison entre le bit 06 Arrêt/marche rampe et la fonction correspondante d'une entrée digitale.

#### Bit 07, Reset

Bit 07 = « 0 » : pas de reset. Bit 07 = « 1 » : remet à zéro un état de défaut. Le reset est activé au début du signal, c'est-à-dire au changement de « 0 » logique pour « 1 » logique.

#### Bit 08, Jogging

Bit 08 = « 1 » : la fréquence de sortie est déterminée par le par. 3-19 Fréq.Jog. [tr/min].

#### Bit 09, Choix de rampe 1/2

Bit 09 = « 0 » : la rampe 1 est active (3-41 Temps d'accél. rampe 1 à 3-42 Temps décél. rampe 1). Bit 09 = « 1 » : la rampe 2 (3-51 Temps d'accél. rampe 2 à 3-52 Temps décél. rampe 2) est active.

#### Bit 10, Données non valides/valides

Indique au variateur de fréquence dans quelle mesure le mot de contrôle doit être utilisé ou ignoré. Bit 10 = « 0 » : le mot de contrôle est ignoré. Bit 10 = « 1 » : le mot de contrôle est utilisé. Cette fonction est pertinente car le télégramme contient toujours le mot de contrôle, indépendamment du type de télégramme. Désactiver le mot de contrôle si l'on ne souhaite pas l'utiliser pour mettre des paramètres à jour ou les lire.

#### Bit 11, Relais 01

Bit 11 = « 0 » : le relais n'est pas activé. Bit 11 = « 1 » : le relais 01 est activé à condition d'avoir sélectionné Mot contrôle bit 11 au par. 5-40 Fonction relais.

#### Bit 12, Relais 04

Bit 12 = « 0 » : le relais 04 n'est pas activé. Bit 12 = « 1 » : le relais 04 est activé à condition d'avoir sélectionné Mot contrôle bit 12 au par. 5-40 Fonction relais.

#### Bits 13/14, Sélection de process

Utiliser les bits 13 et 14 pour choisir entre les quatre process selon le Tableau 12.22

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Process</strong></th><th><strong>Bit 14</strong></th><th><strong>Bit 13</strong></th></tr>
<tr><td>1</td><td>0</td><td>0</td></tr>
<tr><td>2</td><td>0</td><td>1</td></tr>
<tr><td>3</td><td>1</td><td>0</td></tr>
<tr><td>4</td><td>1</td><td>1</td></tr>
</table>
</div>

Faire une sélection au par. 8-55 Sélect.proc. afin d'établir la liaison entre les bits 13/14 et la fonction correspondante des entrées digitales.

#### Bit 15 Inverse

Bit 15 = « 0 » : pas d'inversion.

Bit 15 = « 1 » : inversion. Dans le réglage par défaut, l'inversion est réglée sur Entrée dig. au par. 8-54 Sélect.Invers.Le bit 15 n'implique une inversion qu'à condition d'avoir sélectionné Bus, Digital et bus ou Digital ou bus.

### 12.13.2 Mot d'état selon profil FC (STW) (8-10 Profil de ctrl = profil FC)

![](_img/p0194-27.png){width=284px}

*Illustration 12.17 Mot d'état*

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Bit = 0</strong></th><th><strong>Bit = 1</strong></th></tr>
<tr><td>00</td><td>Commande non prête</td><td>Commande prête</td></tr>
<tr><td>01</td><td>Var. pas prêt</td><td>Variateur prêt</td></tr>
<tr><td>02</td><td>Roue libre</td><td>Activé (démarrage possible)</td></tr>
<tr><td>03</td><td>Pas d'erreur</td><td>Alarme</td></tr>
<tr><td>04</td><td>Pas d'erreur</td><td>Erreur (pas de déclen-chement)</td></tr>
<tr><td>05</td><td>Réservé</td><td>-</td></tr>
<tr><td>06</td><td>Pas d'erreur</td><td>Alarme verrouillée</td></tr>
<tr><td>07</td><td>Absence d'avertissement</td><td>Avertissement</td></tr>
<tr><td>08</td><td>Vitesse ≠ référence</td><td>Vitesse = référence</td></tr>
<tr><td>09</td><td>Commande locale</td><td>Contrôle par bus</td></tr>
<tr><td>10</td><td>Hors limite fréquence</td><td>Limite de fréquence OK</td></tr>
<tr><td>11</td><td>Inactif</td><td>Fonctionne</td></tr>
<tr><td>12</td><td>Variateur OK</td><td>Arrêté, démarrage automatique</td></tr>
<tr><td>13</td><td>Tension OK</td><td>Tension dépassée</td></tr>
<tr><td>14</td><td>Couple OK</td><td>Couple dépassé</td></tr>
<tr><td>15</td><td>Temporisation OK</td><td>Temporisation dépassée</td></tr>
</table>
</div>

**Tableau 12.23 Bits de mot d'état**

**Tableau 12.22 4 process de menu**

Cette fonction n'est possible que lorsque Multi process est sélectionné au par. 0-10 Process actuel.

<span id="page-195"></span>

#### Explication des bits d'état

#### Bit 00, Commande non prête/prête

Bit 00 = « 0 » : le variateur de fréquence disjoncte. Bit 00 = « 1 » : le variateur de fréquence est prêt à fonctionner mais l'étage de puissance n'est pas forcément alimenté (en cas d'alimentation 24 V externe de la commande).

#### Bit 01, Variateur prêt

Bit 01 = « 1 » : le variateur de fréquence est prêt à fonctionner mais un ordre de roue libre est actif via les entrées digitales ou la communication série.

#### Bit 02, Arrêt roue libre

Bit 02 = « 0 » : le variateur de fréquence lâche le moteur. Bit 02 = « 1 » : le variateur de fréquence démarre le moteur à l'aide d'un ordre de démarrage.

#### Bit 03, Pas d'erreur/alarme

Bit 03 = « 0 » : le variateur de fréquence n'est pas en état de panne. Bit 03 = « 1 » : le variateur de fréquence disjoncte. Pour rétablir le fonctionnement, appuyer sur [Reset].

#### Bit 04, Pas d'erreur/erreur (pas de déclenchement)

Bit 04 = « 0 » : le variateur de fréquence n'est pas en état de panne. Bit 04 = « 1 » : le variateur de fréquence indique une erreur mais ne disjoncte pas.

#### Bit 05, Inutilisé

Le bit 05 du mot d'état n'est pas utilisé.

#### Bit 06, Pas d'erreur/alarme verrouillée

Bit 06 = « 0 » : le variateur de fréquence n'est pas en état de panne. Bit 06 = « 1 » : le variateur de fréquence a disjoncté et est verrouillé.

#### Bit 07, Absence d'avertissement/avertissement

Bit 07 = « 0 » : il n'y a pas d'avertissements. Bit 07 = « 1 » : un avertissement s'est produit.

#### Bit 10, Hors limite fréquence

Bit 10 = « 0 » : la fréquence de sortie a atteint la valeur réglée au par. 4-11 Vit. mot., limite infér. [tr/min] ou 4-13 Vit.mot., limite supér. [tr/min]. Bit 10 = « 1 » : la fréquence de sortie figure dans les limites mentionnées.

#### Bit 11, Pas d'exploitation/exploitation

Bit 11 = « 0 » : le moteur ne fonctionne pas. Bit 11 = « 1 » : le variateur de fréquence a reçu un signal de démarrage ou la fréquence de sortie est supérieure à 0 Hz.

#### Bit 12, Variateur OK/arrêté, démarrage auto

Bit 12 = « 0 » : l'onduleur n'est pas soumis à une surtempérature temporaire.

Bit 12 = « 1 » : l'onduleur est arrêté à cause d'une surtempérature mais l'unité n'a pas disjoncté et poursuit son fonctionnement dès que la surtempérature disparaît.

#### Bit 13, Tension OK/limite dépassée

Bit 13 = « 0 » : absence d'avertissement de tension. Bit 13 = « 1 » : la tension CC du circuit intermédiaire du variateur de fréquence est trop faible ou trop élevée.

#### Bit 14, Couple OK/limite dépassée

Bit 14 = « 0 » : le courant du moteur est inférieur à la limite de couple sélectionnée au par. 4-18 Limite courant. Bit 14 = « 1 » : la limite de couple du par. 4-18 Limite courant a été dépassée.

#### Bit 15, Temporisation OK/limite dépassée

Bit 15 = « 0 » : les temporisations de protection thermique du moteur et de protection thermique n'ont pas dépassé 100 %.

Bit 15 = « 1 » : l'une des temporisations a dépassé 100 %.

Tous les bits du STW sont réglés sur « 0 » si la connexion entre l'option Interbus et le variateur de fréquence est perdue ou si un problème de communication interne est survenu.

**12 12**

#### Bit 08, Vitesse ≠ référence/vitesse = référence

Bit 08 = « 0 » : le moteur tourne mais la vitesse actuelle est différente de la référence de vitesse réglée. Ceci peut par exemple être le cas au moment des accélérations et décélérations de rampe en cas d'arrêt/marche. Bit 08 = « 1 » : la vitesse du moteur est égale à la référence de vitesse réglée.

#### Bit 09, Commande locale/contrôle par bus

Bit 09 = « 0 » : [STOP/RESET] est activé sur l'unité de commande ou Commande locale est sélectionné au par. 3-13 Type référence. Le contrôle via la communication série est impossible.

Bit 09 = « 1 » : il est possible de commander le variateur de fréquence via le bus de terrain/la communication série.

<span id="page-196"></span>

### 12.13.3 Valeur de référence de vitesse du bus

La vitesse de référence est transmise au variateur de fréquence par une valeur relative en %. La valeur est transmise sous forme d'un mot de 16 bits ; en nombres entiers (0-32767), la valeur 16384 (4000 hexadécimal) correspond à 100 %. Les nombres négatifs sont exprimés en complément de 2. La fréquence de sortie réelle (MAV) est mise à l'échelle de la même façon que la référence du bus.

![](_img/p0196-04.png){width=305px}

**Illustration 12.18 Fréquence de sortie réelle (MAV)**

La référence et la MAV sont toujours mises à l'échelle de la façon suivante :

![](_img/p0196-07.png){width=380px}

*Illustration 12.19 Référence et MAV*

### 12.13.4 Mot de contrôle selon le Profil PROFIdrive (CTW)

Le mot de contrôle est utilisé pour envoyer des commandes à un suiveur à partir d'un maître (p. ex. un PC).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Bit = 0</strong></th><th><strong>Bit = 1</strong></th></tr>
<tr><td>00</td><td>OFF 1</td><td>ON 1</td></tr>
<tr><td>01</td><td>OFF 2</td><td>ON 2</td></tr>
<tr><td>02</td><td>OFF 3</td><td>ON 3</td></tr>
<tr><td>03</td><td>Roue libre</td><td>Pas de roue libre</td></tr>
<tr><td>04</td><td>Arrêt rapide</td><td>Ramp</td></tr>
<tr><td>05</td><td>Maintien fréquence de sortie</td><td>Utiliser la rampe</td></tr>
<tr><td>06</td><td>Arrêt rampe</td><td>Démarrage</td></tr>
<tr><td>07</td><td>Pas de fonction</td><td>Reset</td></tr>
<tr><td>08</td><td>Jog 1 OFF</td><td>Jog 1 ON</td></tr>
<tr><td>09</td><td>Jog 2 OFF</td><td>Jogging 2 ON</td></tr>
<tr><td>10</td><td>Données non valides</td><td>Données valides</td></tr>
<tr><td>11</td><td>Pas de fonction</td><td>Ralentis.</td></tr>
<tr><td>12</td><td>Pas de fonction</td><td>Rattrapage</td></tr>
<tr><td>13</td><td>Configuration des paramètres</td><td>Sélection lsb</td></tr>
<tr><td>14</td><td>Configuration des paramètres</td><td>Sélection msb</td></tr>
<tr><td>15</td><td>Pas de fonction</td><td>Inverse</td></tr>
</table>
</div>

**Tableau 12.24 Bits du mot de contrôle**

#### Signification des bits de contrôle

#### Bit 00, OFF 1/ON 1

La rampe normale s'arrête via les temps de la rampe en cours de sélection.

Bit 00 = « 0 » implique l'arrêt et l'activation du relais de sortie 1 ou 2 si la fréquence de sortie est de 0 Hz et si [Relais 123] est sélectionné au par. 5-40 Fonction relais. Bit 00 = « 1 » signifie que le variateur de fréquence est en Etat 1 : « Commutation sur inhibée ».

#### Bit 01, OFF 2/ON 2

Arrêt en roue libre

Bit 01 = « 0 » : arrêt en roue libre et activation du relais de sortie 1 ou 2 si la fréquence de sortie est de 0 Hz et si [Relais 123] a été sélectionné au par. 5-40 Fonction relais.

#### Bit 02, OFF 3/ON 3

Arrêt rapide utilisant le temps de rampe du 3-81 Temps rampe arrêt rapide. Bit 02 = « 0 » : arrêt rapide et activation du relais de sortie 1 ou 2 si la fréquence de sortie est de 0 Hz et si [Relais 123] a été sélectionné au par. 5-40 Fonction relais.

Bit 02 = « 1 » signifie que le variateur de fréquence est en Etat 1 : « Commutation sur inhibée ».

<span id="page-197"></span>

#### Bit 03, Roue libre/pas de roue libre

Arrêt roue libre Bit 03=« 0 » entraîne l'arrêt. Lorsque le bit 03 = « 1 », le variateur de fréquence peut démarrer si les autres conditions de démarrage sont remplies.

**AVIS!**

**La sélection dans le par. 8-50 Sélect.roue libre détermine comment le bit 03 est lié à la fonction correspondante des entrées digitales.**

#### Bit 04, Arrêt rapide/Rampe

Arrêt rapide utilisant le temps de rampe du 3-81 Temps rampe arrêt rapide. Bit 04 = « 0 » : un arrêt rapide se produit. Lorsque le bit 04 = « 1 », le variateur de fréquence peut démarrer si les autres conditions de démarrage sont remplies.

**AVIS!**

**La sélection au par. 8-51 Sélect. arrêt rapide détermine comment le bit 04 est relié à la fonction correspondante des entrées digitales.**

#### Bit 05, Maintien fréquence sortie/utiliser rampe

Bit 05 = « 0 » : la fréquence de sortie actuelle peut être maintenue même si la référence est modifiée. Lorsque le bit 05 = « 1 », le variateur de fréquence peut assurer à nouveau sa fonction de réglage ; le fonctionnement s'effectue selon la référence respective.

#### Bit 06, Arrêt/Marche rampe

L'arrêt normal de rampe utilise les temps de la rampe effective sélectionnée. En outre, activation du relais de sortie 01 ou 04 si la fréquence de sortie est de 0 Hz et si Relais 123 est sélectionné au par. 5-40 Fonction relais. Bit 06 = « 0 » entraîne l'arrêt. Lorsque le bit 06 = « 1 », le variateur de fréquence peut démarrer si les autres conditions de démarrage sont remplies.

**AVIS!**

**La sélection au par. 8-53 Sélect.dém. détermine comment le bit 06 est relié à la fonction correspondante des entrées digitales.**

#### Bit 07, Pas de fonction/réinitialisation

Réinitialisation après déconnexion. Accuse réception de l'événement dans le tampon des pannes.

Quand bit 07=« 0 », aucun reset n'a lieu. En cas de changement de pente du bit 07 à « 1 », une réinitialisation a lieu après la mise hors tension.

#### Bit 08, Jog 1 OFF/ON

Activation de la vitesse prédéfinie au 8-90 Vitesse Bus Jog 1. JOG 1 est possible seulement si bit 04 = « 0 » et bit 00-03 = « 1 ».

#### Bit 09, Jog 2 OFF/ON

Activation de la vitesse prédéfinie au par. 8-91 Vitesse Bus Jog 2. JOG 2 est possible seulement si bit 04 = « 0 » et bit 00-03 = « 1 ».

#### Bit 10, Données non valides/valides

S'utilise pour indiquer au variateur de fréquence dans quelle mesure le mot de contrôle doit être utilisé ou ignoré.

Bit 10 = « 0 » implique que le mot de contrôle est ignoré. Bit 10 = « 1 » implique que le mot de contrôle est utilisé. Cette fonction est pertinente du fait que le mot de contrôle est toujours contenu dans le message quel que soit le type de télégramme utilisé, c'est-à-dire qu'il est possible de déconnecter le mot de contrôle si l'on ne souhaite pas l'utiliser pour mettre à jour ou lire des paramètres.

#### Bit 11, Pas de fonction/ralentissement

Sert à diminuer la référence de vitesse d’un montant égal à la valeur figurant au par. 3-12 Rattrap/ralentiss. Lorsque le bit 11 = « 0 », la référence n'est pas modifiée. Bit 11 = « 1 » : la référence est diminuée.

#### Bit 12, Pas de fonction/rattrapage

Sert à augmenter la référence de vitesse d’un montant égal à la valeur figurant au par. 3-12 Rattrap/ralentiss. Lorsque le bit 12 = « 0 », la référence n'est pas modifiée. Bit 12 = « 1 » : la référence est augmentée. Si les fonctions de ralentissement et d'accélération sont activées (bits 11 et 12 = « 1 »), le ralentissement a la priorité, c'est-à-dire que la valeur de référence de la vitesse sera diminuée.

#### Bits 13/14, Sélection de process

Les bits 13 et 14 sont utilisés pour choisir entre les quatre configurations de paramètres selon le Tableau 12.25 :

Cette fonction n'est possible que lorsque [9] Multi process est sélectionné au par. 0-10 Process actuel. La sélection au par. 8-55 Sélect.proc. détermine comment les bits 13 et 14 sont reliés à la fonction correspondante des entrées digitales. Il est seulement possible de changer le process en cours si les process ont été reliés au par. 0-12 Ce réglage lié à.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Process</strong></th><th><strong>Bit 13</strong></th><th><strong>Bit 14</strong></th></tr>
<tr><td>1</td><td>0</td><td>0</td></tr>
<tr><td>2</td><td>1</td><td>0</td></tr>
<tr><td>3</td><td>0</td><td>1</td></tr>
<tr><td>4</td><td>1</td><td>1</td></tr>
</table>
</div>

**Tableau 12.25 Sélection de process**

#### Bit 15, Pas de fonction/inverse

Bit 15=« 0 » implique une absence d'inversion. Bit 15 = « 1 » implique une inversion. Remarque : dans le réglage d'usine, l'inversion est réglée sur Entrée dig. au par. 8-54 Sélect.Invers.

<span id="page-198"></span>

**AVIS!**

**Le bit 15 n'implique une inversion qu'à condition d'avoir sélectionné Communication série, Logique ou Logique et.**

### 12.13.5 Mot d'état selon le Profil PROFIdrive (STW)

Le mot d'état sert à communiquer l'état d'un suiveur à un maître (par exemple un PC).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Bit = 0</strong></th><th><strong>Bit = 1</strong></th></tr>
<tr><td>00</td><td>Commande non prête</td><td>Commande prête</td></tr>
<tr><td>01</td><td>Var. pas prêt</td><td>Variateur prêt</td></tr>
<tr><td>02</td><td>Roue libre</td><td>Activé (démarrage possible)</td></tr>
<tr><td>03</td><td>Pas d'erreur</td><td>Alarme</td></tr>
<tr><td>04</td><td>OFF 2</td><td>ON 2</td></tr>
<tr><td>05</td><td>OFF 3</td><td>ON 3</td></tr>
<tr><td>06</td><td>Démarrage possible</td><td>Démarrage impossible</td></tr>
<tr><td>07</td><td>Absence d'avertis-sement</td><td>Avertissement</td></tr>
<tr><td>08</td><td>Vitesse ≠ référence</td><td>Vitesse = référence</td></tr>
<tr><td>09</td><td>Commande locale</td><td>Contrôle par bus</td></tr>
<tr><td>10</td><td>Hors limite fréquence</td><td>Limite de fréquence OK</td></tr>
<tr><td>11</td><td>Inactif</td><td>Fonctionne</td></tr>
<tr><td>12</td><td>Variateur OK</td><td>Arrêté, démarrage automatique</td></tr>
<tr><td>13</td><td>Tension OK</td><td>Tension dépassée</td></tr>
<tr><td>14</td><td>Couple OK</td><td>Couple dépassé</td></tr>
<tr><td>15</td><td>Temporisation OK</td><td>Temporisation dépassée</td></tr>
</table>
</div>

**Tableau 12.26 Bits de mot d'état**

#### Explication des bits d'état

#### Bit 00, Commande non prête/prête

Lorsque le bit 00 = « 0 », le bit 00, 01 ou 02 du mot de contrôle est sur « 0 » (OFF 1, OFF 2 ou OFF 3) - ou le variateur de fréquence est déconnecté (arrêt). Lorsque le bit 00 = « 1 », la commande du variateur de fréquence est prête, mais on ne dispose pas obligatoirement d'une alimentation vers le bloc présent (dans le cas d'une alimentation externe de 24 V du système de contrôle).

#### Bit 01, VLT non prêt/prêt

Même signification que le bit 00 ; toutefois, on dispose ici d'une alimentation vers le bloc de puissance. Le variateur de fréquence est prêt lorsqu'il reçoit les signaux de démarrage requis.

#### Bit 02, Roue libre/activer

Lorsque le bit 02 = « 0 », le bit 00, 01 ou 02 du mot de contrôle est sur « 0 » (OFF 1, OFF 2 ou OFF 3 ou roue libre) - ou le variateur de fréquence est déconnecté (arrêt/mise en défaut).

Lorsque le bit 02 = « 1 », le bit 00, 01 ou 02 du mot de contrôle est sur « 1 » ; le variateur de fréquence ne s'est pas arrêté.

#### Bit 03, Pas d'erreur/alarme

Lorsque le bit 03 = « 0 », le variateur de fréquence n'est pas en état d'erreur.

Lorsque le bit 03 = « 1 », le variateur de fréquence s'est arrêté et requiert un signal de réinitialisation pour pouvoir redémarrer.

#### Bit 04, ON 2/OFF 2

Bit 04 = « 0 » : le bit 01 du mot de contrôle est sur « 0 ». Bit 04 = « 1 » : le bit 01 du mot de contrôle est sur « 1 ».

#### Bit 05, ON 3/OFF 3

Bit 05 = « 0 » : le bit 02 du mot de contrôle est sur « 0 ». Bit 05 = « 0 » : le bit 02 du mot de contrôle est sur « 1 ».

#### Bit 06, Démarrage possible/impossible

Si PROFIdrive a été sélectionné au par. 8-10 Profil mot contrôle, le bit 06 est sur « 1 » après un acquittement de déconnexion, après l’activation de OFF2 ou de OFF3 et après l’enclenchement de la tension secteur. Démarrage impossible est réinitialisé, avec le bit 00 du mot de contrôle sur « 0 », et les bits 01, 02 et 10 sur « 1 ».

#### Bit 07, Absence d'avertissement/avertissement

Bit 07=« 0 » signifie qu'il n'y a pas d'avertissements. Bit 07 = « 1 » signifie l'apparition d'un avertissement.

#### Bit 08, Vitesse ≠ référence/vitesse = référence

Bit 08 = « 0 » signifie que la vitesse effective du moteur dévie de la référence de vitesse définie. Cela peut être par exemple le cas si la vitesse a été modifiée au démarrage/à l'arrêt par la rampe d'accélération/de décélération. Bit 08 = « 1 » signifie que la vitesse effective du moteur correspond à la référence de vitesse définie.

#### Bit 09, Exploitation locale/contrôle du bus

Bit 09 = « 0 » indique que le variateur de fréquence a été arrêté au moyen de la touche [Stop] du LCP ou que [Mode hand/auto] ou [Local] a été sélectionné au par. 3-13 Type référence.

Bit 09 = « 1 » indique que le variateur de fréquence est commandé par l'interface série.

#### Bit 10, Hors limite fréquence/limite de fréquence OK

Lorsque le bit 10 = « 0 », cela indique que la fréquence de sortie se trouve en dehors des limites définies aux par. 4-52 Avertis. vitesse basse et 4-53 Avertis. vitesse haute. Bit 10 = « 1 » indique que la fréquence de sortie se trouve dans les limites mentionnées.

<span id="page-199"></span>

#### Bit 11, Pas d'exploitation/exploitation

Bit 11 = « 0 » indique que le moteur ne tourne pas. Bit 11 = « 1 » indique que le variateur de fréquence dispose d'un signal de démarrage, ou que la fréquence de sortie est supérieure à 0 Hz.

#### Bit 12, Variateur OK/arrêté, démarrage auto

Bit 12 = « 0 », l'onduleur n'est soumis à aucune surcharge temporaire.

Bit 12 = « 1 » indique que l'onduleur s'est arrêté en raison d'une surcharge. Toutefois, le variateur de fréquence ne s'est pas déconnecté (avec mise en défaut) et redémarre dès la disparition de la surcharge.

#### Bit 13, Tension OK/tension dépassée

Bit 13 = « 0 » indique que les limites de tension du variateur de fréquence ne sont pas dépassées. Bit 13 = « 1 » indique que la tension continue dans le circuit intermédiaire du variateur de fréquence est trop faible ou trop élevée.

#### Bit 14, Couple OK/couple dépassé

Bit 14 = « 0 » signifie que le couple du moteur est inférieur à la limite sélectionnée aux par. 4-16 Mode moteur limite couple et 4-17 Mode générateur limite couple. Bit 14 = « 1 » : la limite du couple sélectionnée aux par. 4-16 Mode moteur limite couple et 4-17 Mode générateur limite couple est dépassée.

#### Bit 15, Temporisation OK/temporisation dépassée

Bit 15 = « 0 » indique que les temporisations de la protection thermique du moteur et de la protection thermique du variateur de fréquence n'ont pas dépassé 100 %.

Bit 15 = « 1 » indique que l'une des temporisations a dépassé 100 %.

<span id="page-200"></span>

#### Indice

### Indice

### A

|Abréviations.............................................................................................. 8|
|---|
|Absence sûre du couple......................................................... 146, 165|
|Alimentation secteur........................................ 10, 57, 68, 69, 70, 74|
|AMA avec borne 27 connectée..................................................... 145|
|AMA sans borne 27 connectée..................................................... 145|
|Applications de couple constant (mode CT).............................. 49|
|Applications de couple variable (quadratique) (VT)................ 49|
|Arrêt de sécurité 1.............................................................................. 165|

### B

|Blindé/armé.......................................................................................... 133|
|---|
|Borne X30/11, 12................................................................................ 154|
|Borne X30/1-4..................................................................................... 154|
|Borne X30/6, 7..................................................................................... 154|
|Borne X30/8......................................................................................... 154|
|Bruit acoustique............................................................................. 50, 88|

### C

|Câblage de commande............................................................. 19, 114|
|---|
|Câblage de la résistance de freinage............................................. 62|
|Câble : spécifications........................................................................... 75|
|Câble blindé........................................................................................... 19|
|Câble blindé/armé............................................................................. 133|
|Câble moteur.................................................................... 114, 133, 141|
|Câble, longueurs et sections de câble.......................................... 75|
|Câble, moteur...................................................................................... 141|
|Câbles moteur....................................................................................... 19|
|Capteur......................................................................................... 164, 166|
|Capteur de température.................................................................. 164|
|Caractéristiques de contrôle............................................................ 78|
|Caractéristiques de couple............................................................... 74|
|Caractéristiques de sortie (U, V, W)................................................ 74|
|Carte de commande..................................................................... 77, 78|
|Chocs......................................................................................................... 50|
|Circuit intermédiaire................................................ 15, 20, 38, 59, 85|
|Circulation d'air..................................................................................... 51|
|Code de fonction................................................................................ 189|
|Code d'exception Modbus............................................................. 189|
|Codeur HTL........................................................................................... 166|
|Codeur TTL........................................................................................... 166|
|Commande de couple........................................................................ 19|
|Commander à partir du code type................................................. 89|
|Communication série.......................................................................... 78|

|Communication série RS 485........................................................... 78|
|---|
|Communication série USB................................................................. 78|
|Commutation sur la sortie................................................................. 39|
|Condensation........................................................................................ 48|
|Conditions ambiantes......................................................................... 75|
|Conditions de refroidissement...................................................... 112|
|Conditions d'émission........................................................................ 55|
|Conditions d'exploitation extrêmes.............................................. 38|
|Conditions d'immunité...................................................................... 55|
|Conventions.............................................................................................. 8|
|Couple de serrage du couvercle avant............................. 110, 111|
|Courant de fuite................................................................. 14, 114, 136|
|Courant du capteur.............................................................................. 15|
|Court-circuit (phase moteur-phase).............................................. 38|
|Ctrl frein mécanique......................................................................... 149|

### D

|Débouchures....................................................................................... 116|
|---|
|Déclassement automatique............................................................. 39|
|Déclassement pour basse pression atmosphérique................ 49|
|Déclassement pour un fonctionnement à faible vitesse....... 49|
|Déclassement, manuel....................................................................... 49|
|Définitions................................................................................................. 9|
|Démarrage imprévu............................................................................ 13|
|Démarrage par impulsion/arrêt.................................................... 146|
|DeviceNet................................................................................................ 93|
|Directive basse tension...................................................................... 11|
|Directive CEM......................................................................................... 11|
|Directive sur les machines................................................................. 11|
|Disjoncteur.................................................................................. 120, 124|

### É

|Émission par rayonnement............................................................... 54|
|---|
|Émission transmise.............................................................................. 54|
|Émissions CEM....................................................................................... 52|

### E

|Encombrement......................................................................... 109, 110|
|---|
|Entrées analogiques................................................................... 76, 154|
|Entrées codeur/impulsions............................................................... 77|
|Entrées digitales.......................................................................... 75, 154|
|Environnement...................................................................................... 75|

### É

|Équipement optionnel.......................................................................... 8|
|---|
|Équipotentialité.................................................................................. 114|

<span id="page-201"></span>

## Indice

## E

|Essai de haute tension...................................................................... 144|
|---|
|Exemples d'applications.................................................................. 145|
|Exigences de sécurité....................................................................... 109|

## F

|Fil de terre............................................................................................. 114|
|---|
|Filtre........................................................................................................... 51|
|Filtre RFI............................................................................................ 50, 88|
|Filtre sinus................................................................... 15, 105, 133, 171|
|Filtres......................................................................................................... 51|
|Filtres harmoniques.......................................................................... 103|
|Flux..................................................................................................... 22, 23|
|Fonction de freinage........................................................................... 62|
|Fonctionnement en moulinet.......................................................... 14|
|Frein électromécanique................................................................... 150|
|Frein IGBT................................................................................................ 15|
|Frein mécanique................................................................................... 43|
|Freinage CC.......................................................................................... 191|
|Fusible.................................................................................................... 124|

## G

|Gel référence.......................................................................................... 32|
|---|

|Logiciel de calcul des harmoniques (HCS)................................ 140|
|---|
|Logique de commande...................................................................... 15|
|Longueur du télégramme (LGE)................................................... 180|

## M

|Maintenance.......................................................................................... 51|
|---|
|Marche/arrêt impulsions................................................................. 146|
|Marquage CE.......................................................................................... 11|
|MCT 10................................................................................................... 140|
|MCT 31................................................................................................... 140|
|Mise à l'échelle....................................................................................... 33|
|Modbus RTU......................................................................................... 185|
|Modulation d'impulsions en durée................................................ 15|
|Moment d'inertie.................................................................................. 38|
|Montage côte à côte......................................................................... 112|
|Montage mécanique........................................................................ 112|
|Mot d’état.................................................................................... 192, 196|
|Mot de contrôle......................................................................... 191, 194|

## N

|Niveau de tension................................................................................ 75|
|---|
|Numéros de code.......................................................................... 89, 94|
|Numéros de commande.................................................................. 107|
|Numéros de commande : modules de filtre sinus................. 105|
|Numéros de commande, filtres harmoniques......................... 103|

## H

|Haute tension......................................................................................... 13|
|---|
|HCS.......................................................................................................... 140|
|Humidité.................................................................................................. 48|

## O

|Onduleur.................................................................................................. 15|
|---|
|Options et accessoires........................................................................ 94|
|Ordre de démarrage/arrêt.............................................................. 146|

## I

|Installation et configuration de l'interface RS-485................. 177|
|---|
|Instruction de mise au rebut............................................................ 12|
|Interférences CEM................................................................................ 19|
|Interférences électriques................................................................. 114|
|Inversion................................................................................................ 147|
|Isolation galvanique.......................................................................... 164|

## J

|Jog........................................................................................................... 192|
|---|

## K

|Kit de protection IP21/Type 1........................................................ 172|
|---|

## L

|LCP.................................................................................................... 29, 174|
|---|
|Limites de référence............................................................................ 32|

## P

|Panne de secteur.................................................................................. 42|
|---|
|PELV........................................................................................................ 145|
|Performance........................................................................................... 78|
|Personnel qualifié................................................................................. 13|
|Phases moteur....................................................................................... 38|
|PID...................................................................................... 19, 21, 24, 164|
|PID vitesse................................................................................. 19, 21, 24|
|Plaque de découplage..................................................................... 133|
|Point de couplage commun............................................................. 58|
|Potentiomètre..................................................................................... 147|
|Poussière.................................................................................................. 51|
|Précautions CEM................................................................................ 178|
|Précautions générales........................................................................ 12|
|Profibus.................................................................................................... 93|

<span id="page-202"></span>

## Indice

|Programmation de la limite de couple et d'arrêt................... 150|
|---|
|Protection................................................................................................ 59|
|Protection du circuit de dérivation.............................................. 124|
|Protection thermique......................................................................... 11|
|Protection thermique du moteur................................................. 193|
|Puissance de freinage..................................................................... 9, 62|
|Puissance d'entrée...................................................................... 19, 114|
|Puissance du moteur........................................................................... 74|
|PUISSANCE MOTEUR......................................................................... 114|

## R

|Raccordement de relais................................................................... 137|
|---|
|Raccordement du bus CC................................................................ 139|
|Raccordement du moteur............................................................... 133|
|Raccordement du réseau................................................................ 178|
|Rapport de court-circuit..................................................................... 58|
|Rattrapage/ralentissement............................................................... 32|
|Redresseur............................................................................................... 15|
|Référence.............................................................................................. 145|
|Référence de vitesse................................................................ 145, 147|
|Référence de vitesse analogique................................................. 146|
|Refroidissement............................................................................. 49, 51|
|Régulateur PID de process................................................................ 27|
|Réinitialisation d'alarme externe.................................................. 147|
|Rendement............................................................................................. 87|
|Répartition de la charge..................................................................... 16|
|Résistance de freinage....................................................... 15, 60, 171|
|Résistance de l'armoire....................................................................... 48|
|Résultats des essais CEM.................................................................... 54|
|Retour moteur....................................................................................... 23|
|Roue libre................................................................................ 9, 191, 193|
|RS-485........................................................................................... 148, 177|

## T

|Température........................................................................................... 48|
|---|
|Température ambiante...................................................................... 48|
|Température maximale...................................................................... 48|
|Temps de décharge............................................................................. 14|
|Temps de freinage............................................................................... 61|
|Temps de montée................................................................................ 85|
|Tension moteur..................................................................................... 85|
|Thermistance................................................................................ 10, 145|
|Thermistance moteur....................................................................... 148|

## U

|U/f........................................................................................................ 20, 87|
|---|
|V<br>Versions du logiciel.............................................................................. 94|
|Vibrations................................................................................................ 50|
|Vitesses prédéfinies........................................................................... 147|
|Vue d'ensemble du Modbus RTU................................................. 185|
|Vue d'ensemble du protocole....................................................... 179|
|VVCplus......................................................................................... 9, 15, 21|

## Z

|Zone morte............................................................................................. 34|
|---|

## S

|Sacs d'accessoires................................................................................. 94|
|---|
|Schéma de câblage.............................................................................. 17|
|Sectionneur secteur.......................................................................... 138|
|Signal............................................................................................ 165, 166|
|Sonde thermique.................................................................................. 15|
|Sortie 10 V CC......................................................................................... 77|
|Sortie 24 V CC......................................................................................... 77|
|Sortie analogique........................................................................ 77, 154|
|Sortie digitale............................................................................... 77, 154|
|Sorties relais............................................................................................ 78|
|Surtension générée par le moteur................................................. 38|
|Système de contrôle de la sécurité.............................................. 166|

<span id="page-203"></span>

<span id="page-204"></span>

![](_img/p0204-00.png){width=140px}

![](_img/p0204-01.png){width=209px}

## www.danfoss.com/drives

Danfoss décline toute responsabilité quant aux erreurs qui se seraient glissées dans les catalogues, brochures ou autres documentations écrites. Dans un souci constant d'amélioration, Danfoss se réserve le droit d'apporter sans préavis toutes modifications à ses produits, y compris ceux se trouvant déjà en commande, sous réserve, toutefois, que ces modifications n'affectent pas les caractéristiques déjà arrêtées en accord avec le client. Toutes les marques de fabrique de cette documentation sont la propriété des sociétés correspondantes. Danfoss et le logotype Danfoss sont des marques de fabrique de Danfoss A/S. Tous droits réservés.

Danfoss A/S Ulsnaes 1 DK-6300 Graasten www.danfoss.com/drives

130R0301

MG33BF04

*MG33BF04*
