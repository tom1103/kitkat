# 6.1 Installation et configuration de l’interface RS-485

## 6.1.1 Présentation

RS-485 est une interface de bus à deux fils compatible avec une topologie de réseau multipoints. Les nœuds peuvent être connectés en tant que bus ou via des câbles de dérivation depuis un tronçon de ligne commun. Un total de 32 nœuds peuvent être connectés à 1 segment de réseau. Les répéteurs divisent les segments de réseaux (voir l’Illustration 51).

![](../_img/p0073-05.png){width=681px}

**Illustration 51: Interface bus RS-485**

**REMARQUE**

Chaque répéteur fonctionne comme un nœud au sein du segment sur lequel il est installé. Chaque nœud connecté au sein d’un réseau donné doit disposer d’une adresse de nœud unique pour tous les segments.

Terminer chaque segment aux deux extrémités, à l’aide soit du commutateur de terminaison (S801) du variateur, soit d’un réseau de résistances de terminaison polarisé. Toujours utiliser un câble blindé à paire torsadée (STP) pour le câblage du bus et suivre les règles habituelles en matière d’installation.

Il est important de disposer d’une mise à la terre de faible impédance du blindage à chaque nœud, y compris à hautes fréquences. Relier alors une grande surface du blindage à la terre, par exemple à l’aide d’un étrier de serrage ou d’un presse-étoupe conducteur. Il est parfois nécessaire d’appliquer des câbles d’égalisation de potentiel pour maintenir le même potentiel de terre dans tout le réseau, en particulier dans les installations comportant des câbles longs.

Pour éviter toute disparité d’impédance, utiliser le même type de câble dans l’ensemble du réseau. Lors du raccordement d’un moteur au variateur, toujours utiliser un câble de moteur blindé.

<span id="page-74"></span>

**Tableau 21: Spécifications des câbles**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Câble</strong></th><th><strong>Paire torsadée blindée (STP)</strong></th></tr>
<tr><td>Impédance [Ω]</td><td>120</td></tr>
<tr><td>Longueur de câble [m (pi)]</td><td>1 200 (3 937) max. (y compris les câbles de dérivation).<br>500 (1 640) max. de poste à poste.</td></tr>
</table>
</div>

## 6.1.2 Raccordement du variateur au réseau RS-485

1. Raccorder les fils de signal à la borne 68 (P+) et à la borne 69 (N-) sur la carte de commande principale du variateur.

![](../_img/p0074-05.png){width=638px}

**Illustration 52: Raccordement du réseau**

2. Raccorder le blindage de câble aux étriers de serrage.

**REMARQUE**

Pour réduire le bruit entre les conducteurs, utiliser des câbles blindés à paires torsadées.

## 6.1.3 Configuration matérielle

Utiliser le commutateur de terminaison sur la carte de commande principale du variateur pour terminer le bus RS-485. Le réglage d’usine du commutateur est OFF.

![](../_img/p0074-12.png){width=682px}

**Illustration 53: Réglage d’usine du commutateur de terminaison**

- 1 Commutateur de terminaison RS-485 (ON=RS-485 2 Bornes RS-485 terminé, OFF=Ouvert)

## 6.1.4 Réglages des paramètres de communication RS-485

Deux protocoles de communication sont intégrés au variateur de fréquence.

- Danfoss FC

- Modbus RTU

<span id="page-75"></span>

Les fonctions peuvent être programmées à distance à l’aide du logiciel de protocole et de la connexion RS-485 ou dans le groupe de paramètres 10.

**Tableau 22: Réglages des paramètres de communication RS-485**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Paramètre</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td>P 10.1.1 Protocole</td><td>Sélectionner le protocole d’application fonctionnant sur l’interface RS-485.</td></tr>
<tr><td>P 10.1.2 Adresse</td><td>Définir l’adresse de nœud.<br><strong>REMARQUE</strong><br>La plage d’adresse dépend du protocole sélectionné au P 10.1.1 Protocole.</td></tr>
<tr><td>P 10.1.3 Vitesse de transmission</td><td>Définir la vitesse de transmission.<br><strong>REMARQUE</strong><br>La vitesse de transmission par défaut dépend du protocole sélectionné au P 10.1.1 Protocole.</td></tr>
<tr><td>P 10.1.4 Parité/bits d’arrêt</td><td>Définir la parité et le nombre de bits d’arrêt.<br><strong>REMARQUE</strong><br>La sélection par défaut dépend du protocole sélectionné au P 10.1.1 Protocole.</td></tr>
<tr><td>P 10.1.6 Retard réponse min.</td><td>Spécifier une temporisation minimum entre la réception d’une demande et l’envoi d’une réponse. Cette fonction permet de surmonter les délais d’exécution du modem.</td></tr>
<tr><td>P 10.1.5 Retard réponse max.</td><td>Spécifier une temporisation maximum entre l’envoi d’une demande et la réception d’une réponse.</td></tr>
</table>
</div>

## 6.1.5 Précautions CEM

Danfoss recommande les précautions CEM suivantes pour assurer une exploitation sans interférence du réseau RS-485.

**REMARQUE**

Respecter les réglementations nationales et locales en vigueur, par exemple à l’égard de la protection par mise à la terre. Le fait de ne pas mettre les câbles à la terre correctement peut entraîner une dégradation de la communication et endommager l’équipement. Pour éviter une nuisance réciproque des bruits liés aux hautes fréquences, maintenir le câble de communication RS-485 à l’écart des câbles de moteur et de résistance de freinage. Normalement, une distance de 200 mm (8 po) est suffisante. Garder la plus grande distance possible entre les câbles, notamment en cas d’installation de câbles en parallèle sur de grandes distances. Si le câble RS-485 doit croiser un câble de moteur et de résistance de freinage, il doit le croiser suivant un angle de 90 °.

<span id="page-76"></span>

![](../_img/p0076-01.png){width=682px}

**Illustration 54: Distance minimale entre les câbles de puissance et de communication**

![](../_img/p0076-03.png){width=696px}

## 6.1.6 Protocole FC

### 6.1.6.1 Vue d’ensemble du protocole FC

Le protocole FC, également appelé bus FC ou bus standard, est le bus de terrain standard de Danfoss. Il définit une technique d’accès selon le principe maître/suiveur pour les communications via un bus de terrain.

Un maître et un maximum de 126 suiveurs peuvent être raccordés au bus. Le maître sélectionne chaque suiveur grâce à un caractère d’adresse dans le télégramme. Un suiveur ne peut jamais émettre sans y avoir été autorisé au préalable, et le transfert direct de télégrammes entre les différents suiveurs n’est pas possible. Les communications ont lieu en mode semi-duplex.

La fonction du maître ne peut pas être transférée vers un autre nœud (un système à maître unique).

La couche physique est le RS-485, utilisant donc le port RS-485 intégré au variateur. Le protocole FC prend en charge différents formats de télégramme :

- Un format court de 8 octets pour les données de traitement.

- Un format long de 16 octets qui comporte également un canal de paramètres.

- Un format utilisé pour les textes.

Le protocole FC offre l’accès au mot de contrôle et à la référence du bus du variateur.

Le mot de contrôle permet au maître de contrôler plusieurs fonctions importantes du variateur :

- Démarrage.

- Arrêt du variateur de plusieurs façons :

   - ¢ Arrêt en roue libre.

   - ¢ Arrêt rapide.

   - ¢ Arrêt avec freinage CC.

   - ¢ Arrêt normal (rampe).

<span id="page-77"></span>

- Reset après un arrêt causé par une panne.

- Fonctionnement à plusieurs vitesses prédéfinies.

- Fonctionnement en sens inverse.

- Changement du process actif.

- Contrôle des deux relais intégrés au variateur.

La référence du bus est généralement utilisée pour commander la vitesse. Il est également possible d’accéder aux paramètres, de lire leurs valeurs et, le cas échéant, d’écrire leurs valeurs. Les paramètres permettent d’accéder à une diversité d’options de commande, dont le contrôle de la consigne du variateur lorsque son régulateur PI interne est utilisé.

### 6.1.6.2 Structure des messages du protocole FC

#### 6.1.6.2.1 Contenu d’un caractère (octet)

Chaque caractère transmis commence par un bit de départ. Ensuite, 8 bits de données, correspondant à un octet, sont transmis. Chaque caractère est sécurisé par un bit de parité. Ce bit est réglé sur 1 lorsqu’il atteint la parité. La parité est atteinte en présence d’un nombre égal de 1 s dans les 8 bits de données et le bit de parité au total. Le caractère se termine par un bit d’arrêt et se compose au total de 11 bits.

![](../_img/p0077-10.png){width=682px}

**Illustration 55: Contenu d’un caractère**

#### 6.1.6.2.2 Structure du télégramme

Chaque télégramme présente la structure suivante :

- Caractère de départ (STX) = 02 Hex.

- Un octet indiquant la longueur du télégramme (LGE).

- Un octet indiquant l’adresse du variateur (ADR).

Viennent ensuite plusieurs octets de données (nombre variable, en fonction du type de télégramme).

Un octet de contrôle des données (BCC) termine le télégramme.

![](../_img/p0077-19.png){width=682px}

**Illustration 56: Structure du télégramme**

#### 6.1.6.2.3 Longueur du télégramme (LGE)

La longueur du télégramme comprend le nombre d’octets de données auquel s’ajoutent l’octet d’adresse ADR et l’octet de contrôle des données BCC.

**Tableau 23: Longueur des télégrammes**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>4 octets de données</td><td>LGE = 4 + 1 + 1 = 6 octets</td></tr>
<tr><td>12 octets de données</td><td>LGE = 12 + 1 + 1 = 14 octets</td></tr>
<tr><td>Télégrammes contenant des textes</td><td>10<sup>(1)</sup>+n octets</td></tr>
</table>
</div>

_1) 10 correspond aux caractères fixes tandis que n est variable (dépend de la longueur du texte)._

<span id="page-78"></span>

#### 6.1.6.2.4 Adresse du variateur (ADR)

Format d’adresse 1-126 :

- Bit 7 = 1 (format d’adresse 1-126 actif).

- Bit 0-6 = adresse du variateur 1-126.

- Bit 0-6 = 0 diffusion.

Le suiveur renvoie l’octet d’adresse sans modification dans le télégramme de réponse au maître.

#### 6.1.6.2.5 Octet de contrôle des données (BCC)

La somme de contrôle est calculée comme une fonction XOR. Avant de recevoir le 1er octet du télégramme, la somme de contrôle calculée est égale à 0.

#### 6.1.6.2.6 Champ de données

La construction de blocs de données dépend du type de télégramme. Il existe trois types de télégramme dont chacun s’applique aussi bien aux télégrammes de commande (maître ->suiveur) qu’aux télégrammes de réponse (suiveur->maître).

Voici les trois types de télégramme :

- Bloc de process (PCD).

- Bloc de paramètres.

- Bloc de texte.

### Bloc de process (PCD)

Un PCD est composé d’un bloc de données de 4 octets (2 mots) et comprend :

- Mot de contrôle et valeur de référence (du maître au suiveur).

- Mot d’état et fréquence de sortie actuelle (du suiveur au maître).

|STX|LGE<br>ADR|PCD1|PCD2|BCC<br>e30ba269.10|
|---|---|---|---|---|

**Illustration 57: Bloc de process**

### Bloc de paramètres

Un bloc de paramètres est utilisé pour le transfert de paramètres entre le maître et le suiveur. Le bloc de données est composé de 12 octets (6 mots) et contient également le bloc de process.

|STX|LGE|ADR|PKE|IND|PWEhaut|PWE|bas|PCD1|PCD2|BCC|e30ba271.10|
|---|---|---|---|---|---|---|---|---|---|---|---|

**Illustration 58: Bloc de paramètres**

### Bloc de texte

Un bloc de texte est utilisé pour lire ou écrire des textes via le bloc de données.

|STX|LGE|ADR|PKE|IND|Ch1|Ch2|Chn|PCD1|PCD2|BCC|e30ba270.10|
|---|---|---|---|---|---|---|---|---|---|---|---|

**Illustration 59: Bloc de texte**

<span id="page-79"></span>

#### 6.1.6.2.7 Champ PKE

Le champ PKE contient deux sous-champs :

- Ordre et réponse de paramètres (AK)

- Numéro de paramètre (PNU)

![](../_img/p0079-05.png){width=682px}

**Illustration 60: Champ PKE**

Les bits 12 à 15 sont utilisés pour le transfert d’ordres de paramètres du maître au suiveur et pour le renvoi de la réponse traitée par le suiveur au maître.

**Tableau 24: Ordres de paramètres**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="5"><strong>Ordres de paramètres maître-&gt;suiveur</strong></th></tr>
<tr><td colspan="4"><strong>Numéro de bit</strong></td><td><strong>Ordre de paramètre</strong></td></tr>
<tr><td>15</td><td>14</td><td>13</td><td>12</td><td></td></tr>
<tr><td>0</td><td>0</td><td>0</td><td>0</td><td>Pas d’ordre.</td></tr>
<tr><td>0</td><td>0</td><td>0</td><td>1</td><td>Lire la valeur du paramètre.</td></tr>
<tr><td>0</td><td>0</td><td>1</td><td>0</td><td>Écrire la valeur du paramètre en RAM (mot).</td></tr>
<tr><td>0</td><td>0</td><td>1</td><td>1</td><td>Écrire la valeur du paramètre en RAM (mot double).</td></tr>
<tr><td>1</td><td>1</td><td>0</td><td>1</td><td>Écrire la valeur du paramètre en RAM et EEPROM (mot double).</td></tr>
<tr><td>1</td><td>1</td><td>1</td><td>0</td><td>Écrire la valeur du paramètre en RAM et EEPROM (mot).</td></tr>
<tr><td>1</td><td>1</td><td>1</td><td>1</td><td>Lire texte.</td></tr>
</table>
</div>

**Tableau 25: Réponse**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="5"><strong>Réponse suiveur-&gt;maître</strong></th></tr>
<tr><td colspan="4"><strong>Numéro de bit</strong></td><td><strong>Réponse</strong></td></tr>
<tr><td>15</td><td>14</td><td>13</td><td>12</td><td></td></tr>
<tr><td>0</td><td>0</td><td>0</td><td>0</td><td>Pas de réponse.</td></tr>
<tr><td>0</td><td>0</td><td>0</td><td>1</td><td>Valeur du paramètre transmise (mot).</td></tr>
<tr><td>0</td><td>0</td><td>1</td><td>0</td><td>Valeur du paramètre transmise (mot double).</td></tr>
<tr><td>0</td><td>1</td><td>1</td><td>1</td><td>Ordre impossible à exécuter.</td></tr>
<tr><td>1</td><td>1</td><td>1</td><td>1</td><td>Texte transmis.</td></tr>
</table>
</div>

<span id="page-80"></span>

S’il est impossible d’exécuter l’ordre, le suiveur envoie la réponse _0111 Ordre impossible à exécuter_ et publie les rapports de défaut suivants indiqués dans le <u>Tableau 26.</u>

**Tableau 26: Rapport suiveur**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Code de défaut</strong></th><th><strong>Spécification FC</strong></th></tr>
<tr><td>0</td><td>Numéro de paramètre illégal.</td></tr>
<tr><td>1</td><td>Impossible de modifier le paramètre.</td></tr>
<tr><td>2</td><td>Limite supérieure ou inférieure dépassée.</td></tr>
<tr><td>3</td><td>Sous-indice corrompu.</td></tr>
<tr><td>4</td><td>Pas de zone.</td></tr>
<tr><td>5</td><td>Type de données erroné.</td></tr>
<tr><td>6</td><td>Inutilisé.</td></tr>
<tr><td>7</td><td>Inutilisé.</td></tr>
<tr><td>9</td><td>Élément de description non disponible.</td></tr>
<tr><td>11</td><td>Aucun accès en écriture au paramètre.</td></tr>
<tr><td>15</td><td>Aucun texte disponible.</td></tr>
<tr><td>17</td><td>Non applicable en fonction.</td></tr>
<tr><td>18</td><td>Autres erreurs.</td></tr>
<tr><td>100</td><td>–</td></tr>
<tr><td>&gt;100</td><td>–</td></tr>
<tr><td>130</td><td>Pas d’accès du bus pour ce paramètre.</td></tr>
<tr><td>131</td><td>Écriture du process usine impossible.</td></tr>
<tr><td>132</td><td>Pas d’accès au panneau de commande.</td></tr>
<tr><td>252</td><td>Visionneuse inconnue.</td></tr>
<tr><td>253</td><td>Requête non prise en charge.</td></tr>
<tr><td>254</td><td>Attribut inconnu.</td></tr>
<tr><td>255</td><td>Pas d’erreur.</td></tr>
</table>
</div>

#### 6.1.6.2.8 Numéro de paramètre (PNU)

Les bits 0 à 11 sont utilisés pour le transfert des numéros de paramètre. Le numéro de paramètre est l’identifiant unique d’un paramètre pour les registres modbus. À titre d’exemple, dans le cadre de l’écriture dans P 5.4.2 Mod. exploitation, le registre est 999. Le registre est le numéro de paramètre * 10-1. Dans P 5.4.2 Mod. exploitation, le numéro de paramètre est 100. Pour plus d’informations sur le numéro de paramètre, voir <u>7.1 Lecture du tableau des paramètres.</u>

#### 6.1.6.2.9 Indice (IND)

L’indice est utilisé avec le numéro de paramètre pour l’accès en lecture/écriture aux paramètres dotés d’un indice, p. ex. P 6.1.1 N° dernier défaut. L’indice est composé de 2 octets, un octet de poids faible et un octet de poids fort. Seul l’octet de poids faible est utilisé comme un indice.

#### 6.1.6.2.10 Valeur du paramètre (PWE)

Le bloc valeur du paramètre se compose de deux mots (4 octets) et la valeur dépend de l’ordre donné (AK). Le maître exige une valeur de paramètre lorsque le bloc PWE ne contient aucune valeur. Pour modifier une valeur de paramètre (écriture), écrire la nouvelle valeur dans le bloc PWE et l’envoyer du maître au suiveur.

<span id="page-81"></span>

Lorsqu’un suiveur répond à une demande de paramètre (ordre de lecture), la valeur actuelle du paramètre du bloc PWE est transmise et renvoyée au maître. Si un paramètre contient plusieurs options de données, sélectionner la valeur de données en saisissant la valeur dans le bloc PWE. La communication série permet de lire uniquement les paramètres de type de données 9 (séquence de texte).

Les paramètres P 6.7.1 Type FC à P 6.7.9 N° série carte puissance contiennent le type de données 9. À titre d’exemple, _P 6.7.1 Type FC_ permet de lire la taille de l’unité et la plage de tension réseau. Lorsqu’une séquence de texte est transmise (lue), la longueur du télégramme est variable et les textes présentent des longueurs variables. La longueur du télégramme est indiquée dans le 2e octet du télégramme (LGE). Lors d’un transfert de texte, le caractère d’indice indique s’il s’agit d’un ordre de lecture ou d’écriture.

Afin de pouvoir lire un texte via le bloc PWE, régler l’ordre de paramètre (AK) sur F Hex. L’octet haut du caractère d’indice doit être 4.

#### 6.1.6.2.11 Types de données pris en charge par le variateur

**Tableau 27: Types de données**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Types de données</strong></th><th><strong>Description</strong></th></tr>
<tr><td>3</td><td>Nombre entier 16</td></tr>
<tr><td>4</td><td>Nombre entier 32</td></tr>
<tr><td>5</td><td>Non signé 8<sup>(1)(1)</sup></td></tr>
<tr><td>6</td><td>Non signé 16<sup>(1)</sup></td></tr>
<tr><td>7</td><td>Non signé 32<sup>(1)</sup></td></tr>
<tr><td>9</td><td>Séquence de texte</td></tr>
<tr><td>10</td><td>Chaîne d’octets</td></tr>
<tr><td>13</td><td>Différence de temps</td></tr>
<tr><td>33</td><td>Réservé</td></tr>
<tr><td>35</td><td>Séquence de bits</td></tr>
</table>
</div>

_1) Non signé signifie que le télégramme ne comporte pas de signe._

#### 6.1.6.2.12 Conversion

Le guide d’application comporte une description des attributs de chaque paramètre. Les valeurs de paramètre ne sont transmises que sous la forme de nombres entiers. Les facteurs de conversion sont utilisés pour transmettre des nombres décimaux.

P 5.8.3 Vitesse moteur limite basse [Hz] a un facteur de conversion de 0,1. Pour prérégler la fréquence minimale sur 10 Hz, transmettre la valeur 100. Un facteur de conversion de 0,1 signifie que la valeur transmise est multipliée par 0,1. La valeur 100 est donc interprétée comme 10,0.

**Tableau 28: Conversion**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Indice de conversion</strong></th><th><strong>Facteur de conversion</strong></th></tr>
<tr><td>74</td><td>3600</td></tr>
<tr><td>2</td><td>100</td></tr>
<tr><td>1</td><td>10</td></tr>
<tr><td>0</td><td>1</td></tr>
<tr><td>-1</td><td>0,1</td></tr>
<tr><td>-2</td><td>0,01</td></tr>
<tr><td>-3</td><td>0,001</td></tr>
<tr><td>-4</td><td>0,0001</td></tr>
<tr><td>-5</td><td>0,00001</td></tr>
</table>
</div>

<span id="page-82"></span>

#### 6.1.6.2.13 Mots de process (PCD)

Le bloc de mots de process est divisé en deux blocs, chacun de 16 bits, qui apparaissent toujours dans l’ordre indiqué.

**Tableau 29: Mots de process (PCD)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>PCD 1</strong></th><th><strong>PCD 2</strong></th></tr>
<tr><td>Télégramme de contrôle (mot de contrôle maître-&gt;suiveur)</td><td>Valeur de référence</td></tr>
<tr><td>Mot d’état de télégramme de contrôle (suiveur-&gt;maître)</td><td>Fréquence de sortie actuelle</td></tr>
</table>
</div>

### 6.1.6.3 Exemples

#### 6.1.6.3.1 Vue d’ensemble des exemples

Les bits 0 à 11 sont utilisés pour le transfert des numéros de paramètre. Pour plus d’informations sur le numéro de paramètre, voir 7.1 <u>Lecture du tableau des paramètres. À titre d’exemple, pour P 5.4.2 Mod. exploitation, le numéro de paramètre est 100.</u>

#### 6.1.6.3.2 Écriture d’une valeur de paramètre

Régler P 5.8.2 Vitesse moteur limite haute [Hz] sur 100 Hz.

Écrire les données en EEPROM.

PKE = E19E Hex – Écrire un seul mot au P 5.8.2 Vitesse moteur limite haute [Hz]. Le numéro de paramètre est 414.

- IND = 0000 Hex.

- PWEHAUT = 0000 Hex.

- PWEBAS = 03E8 Hex.

Valeur de donnée 1000 correspondant à 100 Hz, voir 6.1.6.2.12 <u>Conversion.</u>

Le télégramme se présente comme à la Illustration 61.

|E19E<br>PKE|H|0000<br>H<br>IND|0000<br>H<br>PWEhaut|03E8<br>H<br>PWE<br>bas|e30ba092.10|
|---|---|---|---|---|---|

**Illustration 61: Télégramme**

**REMARQUE**

Le P 5.8.2 Vitesse moteur limite haute [Hz] est un mot unique, et l’ordre de paramètres d’écriture dans l’EEPROM est E. Le P 5.8.2 Vitesse moteur limite haute [Hz] est 19E en Hexadécimal. Le numéro de paramètre est 414.

La réponse du suiveur au maître est indiquée sur la <u>Illustration 62.</u>

|119E<br>PKE|H|0000<br>H<br>IND|0000<br>H<br>PWEhaut|03E8<br>H<br>PWE<br>bas|e30ba093.10|
|---|---|---|---|---|---|

**Illustration 62: Réponse du maître**

#### 6.1.6.3.3 Lecture d’une valeur de paramètre

Lire la valeur du P 5.5.4.2 Temps d’accél. rampe 1.

PKE = 1 155 Hex – Lire la valeur du P 5.5.4.2 Temps d’accél. rampe 1. Le numéro de paramètre est 341.

- IND = 0000 Hex.

<span id="page-83"></span>

- PWEHAUT = 0000 Hex.

- PWEBAS = 0000 Hex.

![](../_img/p0083-03.png){width=682px}

**Illustration 63: Télégramme**

Si la valeur du P 5.5.4.2 Temps d’accél. rampe 1 est de 10 s, la réponse du suiveur au maître est indiquée sur la Illustration 64.

![](../_img/p0083-06.png){width=682px}

**Illustration 64: Réponse**

3E8 Hex correspond à 1000 au format décimal. L’indice de conversion du P 5.5.4.2 Temps d’accél. rampe 1 est -2, c.-à-d. 0,01.

Le P 5.5.4.2 Temps d’accél. rampe 1 est de type Non signé 32 bits. Le numéro de paramètre est 341.

## 6.1.7 Modbus RTU

### 6.1.7.1 Présentation du Modbus RTU

## Connaissances préalables

Danfoss part du principe que le contrôleur installé prend en charge les interfaces mentionnées dans ce manuel, et que toutes les exigences et restrictions concernant le contrôleur et le variateur sont strictement respectées. Le Modbus RTU (terminal distant) intégré est conçu pour communiquer avec n’importe quel contrôleur prenant en charge les interfaces définies dans ce guide. Il est entendu que l’utilisateur connaît parfaitement les capacités et les limites du contrôleur.

## Vue d’ensemble du Modbus RTU

Cette section décrit le procédé qu’utilise un contrôleur pour accéder à un autre dispositif, indépendamment du type de réseau de communication physique. Cela inclut la manière dont le Modbus RTU répond aux demandes d’un autre dispositif et comment les erreurs sont détectées et signalées. Il établit également un format commun pour la structure et le contenu des champs de télégramme.

Pendant les communications sur un réseau Modbus RTU, le protocole :

- détermine la façon dont chaque contrôleur apprend l’adresse de son dispositif.

- reconnaît un télégramme qui lui est adressé.

- détermine les actions à entreprendre.

- extrait les données et les informations contenues dans le télégramme.

Si une réponse est nécessaire, le contrôleur élabore et envoie le télégramme de réponse. Les contrôleurs communiquent à l’aide d’une technique maître/suiveur dans laquelle seul le maître peut initier des transactions (appelées requêtes). Les suiveurs répondent en fournissant au maître les données demandées ou en effectuant l’action demandée dans la requête. Le maître peut s’adresser à un suiveur en particulier ou transmettre un télégramme à diffusion générale à tous les suiveurs. Les suiveurs renvoient une réponse aux requêtes qui leur sont adressées individuellement. Aucune réponse n’est renvoyée aux requêtes à diffusion générale du maître.

Le protocole Modbus RTU établit le format de la requête du maître en indiquant les informations suivantes :

- L’adresse du dispositif (ou diffusion).

- Un code de fonction définissant l’action requise.

- Toutes les données à envoyer.

- Un champ de contrôle d’erreur.

<span id="page-84"></span>

Le télégramme de réponse du dispositif suiveur est également construit en utilisant le protocole Modbus. Il contient des champs confirmant l’action entreprise, toute donnée à renvoyer et un champ de contrôle d’erreur. Si une erreur se produit lors de la réception du télégramme ou si le suiveur est incapable d’effectuer l’action demandée, ce dernier élabore et envoie un message d’erreur. Sinon, une temporisation se produit.

### 6.1.7.2 Variateur avec Modbus RTU

Le variateur communique au format Modbus RTU sur l’interface intégrée RS-485. Le Modbus RTU offre l’accès au mot de contrôle et à la référence du bus du variateur.

Le mot de contrôle permet au maître Modbus de contrôler plusieurs fonctions importantes du variateur :

- Démarrage.

- Divers arrêts :

   - ¢ Arrêt en roue libre.

   - ¢ Arrêt rapide.

   - ¢ Arrêt avec freinage CC.

   - ¢ Arrêt normal (rampe).

- Reset après un arrêt causé par une panne.

- Fonctionnement à plusieurs vitesses prédéfinies.

- Fonctionnement en sens inverse.

- Changement du process actif.

- Contrôle du relais intégré du variateur.

La référence du bus est généralement utilisée pour commander la vitesse. Il est également possible d’accéder aux paramètres, de lire leurs valeurs et, le cas échéant, d’écrire leurs valeurs. Les paramètres permettent d’accéder à une diversité d’options de commande, dont le contrôle de la consigne du variateur lorsque son régulateur PI interne est utilisé.

### 6.1.7.3 Configuration du réseau

Définir les paramètres suivants pour activer le protocole FC du variateur.

**Tableau 30: Paramètres d’activation du protocole**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Paramètre</strong></th><th><strong>Réglage</strong></th></tr>
<tr><td>P 10.1.1 Protocole</td><td>Modbus</td></tr>
<tr><td>P 10.1.2 Adresse</td><td>1-247</td></tr>
<tr><td>P 10.1.3 Vitesse de transmission</td><td>2400-115200</td></tr>
<tr><td>P 10.1.4 Parité/bits d’arrêt</td><td>Parité paire, 1 bit d’arrêt (défaut)</td></tr>
</table>
</div>

### 6.1.7.4 Structure des messages du Modbus RTU

#### 6.1.7.4.1 Format d’octet de message Modbus RTU

Les contrôleurs sont configurés pour communiquer sur le réseau Modbus à l’aide du mode RTU (terminal distant) ; chaque octet d’un télégramme contient 2 caractères de 4 bits hexadécimaux. Le format de chaque octet est indiqué dans les tableaux suivants.

**Tableau 31: Format de chaque octet**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit de démar-rage</strong></th><th colspan="8"><strong>Octet de données</strong></th><th><strong>Arrêt/parité</strong></th><th><strong>Arrêt</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
</table>
</div>

<span id="page-85"></span>

**Tableau 32: Détails des octets**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Système de codage</td><td>Binaire 8 bits, hexadécimal 0-9, A-F.<br>2 caractères hexadécimaux contenus dans chaque champ à 8 bits du télégramme.</td></tr>
<tr><td>Bits par octet</td><td>• 1 bit de démarrage.<br>• 8 bits de données, bit de plus faible poids envoyé en premier.<br>• 1 bit pour parité paire/impaire ; pas de bit en l’absence de parité.<br>• 1 bit d’arrêt si la parité est utilisée ; 2 bits en l’absence de parité.</td></tr>
<tr><td>Champ de contrôle d’erreur</td><td>Contrôle de redondance cyclique (CRC).</td></tr>
</table>
</div>

#### 6.1.7.4.2 Structure du télégramme Modbus RTU

Le dispositif de transmission place un télégramme Modbus RTU dans un cadre avec un début connu et un point final. Cela permet aux dispositifs de réception de commencer au début du télégramme, de lire la portion d’adresse, de déterminer à quel dispositif il s’adresse (ou tous les dispositifs si le télégramme est à diffusion générale) et de reconnaître la fin du télégramme. Les télégrammes partiaux sont détectés et des erreurs apparaissent. Les caractères pour la transmission doivent être au format hexadécimal 00 à FF dans chaque champ. Le variateur surveille en permanence le bus du réseau, même pendant les intervalles silencieux. Lorsqu’un variateur ou un dispositif reçoit le 1er champ (le champ d’adresse), il le décode pour déterminer à quel dispositif le message s’adresse. Les télégrammes du Modbus RTU adressés à zéro sont les télégrammes à diffusion générale. Aucune réponse n’est permise pour les télégrammes à diffusion générale. Une structure de télégramme typique est présentée dans le tableau suivant.

**Tableau 33: Structure des télégrammes Modbus RTU**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Start (Démarrage)</strong></th><th><strong>Adresse</strong></th><th><strong>Fonction</strong></th><th><strong>Données</strong></th><th><strong>Contrôle CRC</strong></th><th><strong>Fin</strong></th></tr>
<tr><td>T1-T2-T3- T4</td><td>8 bits</td><td>8 bits</td><td>N x 8 bits</td><td>16 bits</td><td>T1-T2-T3- T4</td></tr>
</table>
</div>

#### 6.1.7.4.3 Champ démarrage/arrêt

Les télégrammes commencent avec une période silencieuse d’au moins 3,5 intervalles de caractère mise en œuvre sous la forme d’un multiple d’intervalles à la vitesse de transmission du réseau sélectionnée (indiqué comme démarrage T1-T2-T3-T4). Le 1er champ transmis est l’adresse du dispositif. Après transfert du dernier caractère, une période similaire d’au moins 3,5 intervalles de caractère marque la fin du télégramme. Un nouveau télégramme peut commencer après cette période.

Transmettre la structure entière du télégramme comme une suite ininterrompue. Si une période silencieuse de plus de 1,5 intervalle de caractère se produit avant achèvement de la structure, le dispositif de réception élimine le télégramme incomplet et considère que le prochain octet est le champ d’adresse d’un nouveau télégramme. De même, si un nouveau télégramme commence avant 3,5 intervalles de caractère après un télégramme, le dispositif de réception le considère comme la suite du télégramme précédent. Cela entraîne une temporisation (pas de réponse du suiveur), puisque la valeur du champ CRC final n’est pas valide pour les télégrammes combinés.

#### 6.1.7.4.4 Champ d’adresse

Le champ d’adresse d’une structure de télégramme contient 8 bits. Les adresses des dispositifs suiveurs valides sont comprises dans une plage de 0 à 247 décimal. Chaque dispositif suiveur dispose d’une adresse dans la plage de 1 à 247. 0 est réservé au mode de diffusion générale, que tous les suiveurs reconnaissent. Un maître s’adresse à un suiveur en plaçant l’adresse du suiveur dans le champ d’adresse du télégramme. Lorsque le suiveur envoie sa réponse, il place sa propre adresse dans ce champ d’adresse pour faire savoir au maître quel suiveur est en train de répondre.

<span id="page-86"></span>

#### 6.1.7.4.5 Champ de fonction

Le champ de fonction d’une structure de télégramme contient 8 bits. Les codes valides figurent dans une plage comprise entre 1 et FF. Les champs de fonction sont utilisés pour le transfert de télégrammes entre le maître et le suiveur. Lorsqu’un télégramme est envoyé par un maître à un dispositif suiveur, le champ de code de fonction indique au suiveur le type d’action à effectuer. Lorsque le suiveur répond au maître, il utilise le champ de code de fonction pour indiquer soit une réponse normale (sans erreur) soit le type d’erreur survenue (appelée réponse d’exception).

Pour une réponse normale, le suiveur renvoie simplement le code de fonction d’origine. Pour une réponse d’exception, le suiveur renvoie un code équivalent au code de fonction d’origine avec son bit de plus fort poids réglé sur « 1 » logique. De plus, le suiveur place un code unique dans le champ de données du télégramme de réponse. Ce code indique au maître le type d’erreur survenue ou la raison de l’exception. Se reporter également aux points <u>6.2.2 Codes de fonction pris en charge par le Modbus RTU</u> et 6.2.3 <u>Codes d’exceptions Modbus.</u>

#### 6.1.7.4.6 Champ de données

Le champ de données est construit en utilisant des ensembles de deux chiffres hexadécimaux, dans la plage de 00 à FF au format hexadécimal. Ces chiffres sont composés d’un caractère RTU. Le champ de données des télégrammes envoyés par un maître à un dispositif suiveur contient des informations complémentaires que le suiveur doit utiliser pour effectuer l’action conséquente.

Les informations peuvent inclure des éléments tels que :

- Adresses de registre ou de Coil

- Quantité d’éléments devant être gérés

- Compte des octets de données réelles dans le champ

#### 6.1.7.4.7 Champ de contrôle CRC

Les télégrammes comportent un champ de contrôle d’erreur, fonctionnant sur la base d’une méthode de contrôle de redondance cyclique (CRC). Le champ CRC vérifie le contenu du télégramme entier. Il s’applique indépendamment de la méthode de contrôle de la parité utilisée pour chaque caractère du télégramme. Le dispositif de transmission calcule la valeur CRC, puis joint le CRC comme étant le dernier champ du télégramme. Le dispositif de réception recalcule un CRC lors de la réception du télégramme et compare la valeur calculée à la valeur réelle reçue dans le champ CRC. Si les 2 valeurs ne sont pas égales, une temporisation du temps du bus se produit. Le champ de contrôle d’erreur contient une valeur binaire de 16 bits mise en œuvre sous la forme de deux octets de 8 bits. Après la mise en œuvre, l’octet de poids faible du champ est joint en premier, suivi de l’octet de poids fort. L’octet de poids fort du CRC est le dernier octet envoyé dans le télégramme.

#### 6.1.7.4.8 Adresse de registre des Coils

## Présentation

En Modbus, toutes les données sont organisées dans des registres de Coils et de maintien. Les Coils contiennent un seul bit, tandis que les registres de maintien contiennent un mot à 2 octets (c.-à-d. 16 bits). Toutes les adresses de données des télégrammes du Modbus sont référencées sur zéro. La première occurrence d’un élément de données est adressée comme un élément 0. Par exemple : Le Coil connu comme Coil 1 dans un contrôleur programmable est adressé comme Coil 0000 dans le champ d’adresse de données d’un télégramme du Modbus. Le Coil 127 décimal est adressé comme Coil 007Ehex (126 décimal).

Le registre de maintien 40001 est adressé comme registre 0000 dans le champ d’adresse de données du télégramme. Le champ de code de fonction spécifie déjà une exploitation « registre de maintien ». La référence 4XXXX est donc implicite. Le registre de maintien 40108 est adressé comme registre 006Bhex (107 décimal).

<span id="page-87"></span>

## Registre des Coils

**Tableau 34: Registre des Coils**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de Coil</strong></th><th><strong>Description</strong></th><th><strong>Sens du signal</strong></th></tr>
<tr><td>1 à 16</td><td>Mot de contrôle du variateur.</td><td>Maître au suiveur</td></tr>
<tr><td>17 à 32</td><td>Plage de référence de vitesse ou de consigne du variateur 0x0-0xFFFF (-200 % ... ~200 %).</td><td>Maître au suiveur</td></tr>
<tr><td>33 à 48</td><td>Mot d’état du variateur.</td><td>Suiveur au maître</td></tr>
<tr><td>49 à 64</td><td>Mode boucle ouverte : fréquence de sortie du variateur.<br>Mode boucle fermée : signal de retour du variateur.</td><td>Suiveur au maître</td></tr>
<tr><td rowspan="3">65</td><td>Contrôle d’écriture du paramètre (maître au suiveur).</td><td rowspan="3">Maître au suiveur</td></tr>
<tr><td>0 = Les modifications de paramètres sont écrites dans la RAM du variateur.</td></tr>
<tr><td>1 = Les modifications de paramètres sont écrites dans la RAM et l’EEPROM du variateur.</td></tr>
<tr><td>66 à 65536</td><td>Réservées.</td><td>–</td></tr>
</table>
</div>

Mot de contrôle du variateur (profil FC)

**Tableau 35: Mot de contrôle du variateur (profil FC)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Coil</strong></th><th><strong>0</strong></th><th><strong>1</strong></th></tr>
<tr><td>01</td><td colspan="2">Référence prédéfinie lsb</td></tr>
<tr><td>02</td><td colspan="2">Référence prédéfinie msb</td></tr>
<tr><td>03</td><td>Freinage CC</td><td>Pas de freinage CC</td></tr>
<tr><td>04</td><td>Arrêt en roue libre</td><td>Pas d’arrêt en roue libre</td></tr>
<tr><td>05</td><td>Arrêt rapide</td><td>Pas d’arrêt rapide</td></tr>
<tr><td>06</td><td>Gel fréquence</td><td>Pas de gel fréquence</td></tr>
<tr><td>07</td><td>Arrêt rampe</td><td>Démarrage</td></tr>
<tr><td>08</td><td>Pas de reset</td><td>Reset</td></tr>
<tr><td>09</td><td>Pas de jogging</td><td>Jogging</td></tr>
<tr><td>10</td><td>Rampe 1</td><td>Rampe 2</td></tr>
<tr><td>11</td><td>Données non valides</td><td>Données valides</td></tr>
<tr><td>12</td><td>Relais 1 inactif</td><td>Relais 1 actif</td></tr>
<tr><td>13</td><td colspan="2">Réservé</td></tr>
<tr><td>14</td><td colspan="2">Process LSB</td></tr>
<tr><td>15</td><td colspan="2">Réservé</td></tr>
<tr><td>16</td><td>Pas d’inversion</td><td>Inversion</td></tr>
</table>
</div>

Mot d’état du variateur (profil FC)

**Tableau 36: Mot d’état du variateur (profil FC)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Coil</strong></th><th><strong>0</strong></th><th><strong>1</strong></th></tr>
<tr><td>33</td><td>Commande non prête</td><td>Comm.prete</td></tr>
<tr><td>34</td><td>Variateur pas prêt</td><td>Variateur prêt</td></tr>
<tr><td>35</td><td>Arrêt en roue libre</td><td>Arrêt de sécurité</td></tr>
</table>
</div>

<span id="page-88"></span>

**Tableau 36: Mot d’état du variateur (profil FC) -** (suite)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Coil</strong></th><th><strong>0</strong></th><th><strong>1</strong></th></tr>
<tr><td>36</td><td>Pas de panne</td><td>Défaut</td></tr>
<tr><td>37</td><td>Inutilisé</td><td>Inutilisé</td></tr>
<tr><td>38</td><td>Inutilisé</td><td>Inutilisé</td></tr>
<tr><td>39</td><td>Inutilisé</td><td>Inutilisée</td></tr>
<tr><td>40</td><td>Absence d’avertissement</td><td>Avertissement</td></tr>
<tr><td>41</td><td>Pas à référence</td><td>À référence</td></tr>
<tr><td>42</td><td>Mode local</td><td>Mode distant</td></tr>
<tr><td>43</td><td>Hors plage de fréquences</td><td>Dans plage de fréq.</td></tr>
<tr><td>44</td><td>Arrêté</td><td>Fonctionnement</td></tr>
<tr><td>45</td><td>Inutilisée</td><td>Inutilisée</td></tr>
<tr><td>46</td><td>Pas d’avertissement de tension</td><td>Avertissement de tension</td></tr>
<tr><td>47</td><td>Pas dans limite de courant</td><td>Limite de courant</td></tr>
<tr><td>48</td><td>Sans avertissement thermique</td><td>Avertis.thermiq.</td></tr>
</table>
</div>

## Adresse/registres

**Tableau 37: Adresse/registres**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Adresse du bus</strong></th><th><strong>Registre du bus</strong></th><th><strong>Registre PLC</strong></th><th><strong>Contenu</strong></th><th><strong>Access</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>1</td><td>40001</td><td>Réservé</td><td>–</td><td>Réservé aux varia-teurs existants</td></tr>
<tr><td>1</td><td>2</td><td>40002</td><td>Réservé</td><td>–</td><td>Réservé aux varia-teurs existants</td></tr>
<tr><td>2</td><td>3</td><td>40003</td><td>Réservé</td><td>–</td><td>Réservé aux varia-teurs existants</td></tr>
<tr><td>3</td><td>4</td><td>40004</td><td>Libre</td><td>–</td><td>–</td></tr>
<tr><td>4</td><td>5</td><td>40005</td><td>Libre</td><td>–</td><td>–</td></tr>
<tr><td>5</td><td>6</td><td>40006</td><td>Configuration Mod-bus</td><td>Lecture/écriture</td><td>TCP uniquement. Réservé pour Mod-bus TCP</td></tr>
<tr><td>6</td><td>7</td><td>40007</td><td>Dernier code de dé-faut</td><td>Lecture seule</td><td>Code de défaut pro-venant de la base de données de para-mètres</td></tr>
<tr><td>7</td><td>8</td><td>40008</td><td>Dernier registre d’erreur</td><td>Lecture seule</td><td>Adresse du registre avec lequel la der-nière erreur est sur-venue.</td></tr>
<tr><td>8</td><td>9</td><td>40009</td><td>Pointeur d’indice</td><td>Lecture/écriture</td><td>Sous-indice de para-mètre disponible.</td></tr>
</table>
</div>

<span id="page-89"></span>

**Tableau 37: Adresse/registres -** (suite)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Adresse du bus</strong></th><th><strong>Registre du bus</strong></th><th><strong>Registre PLC</strong></th><th><strong>Contenu</strong></th><th><strong>Access</strong></th><th><strong>Description</strong></th></tr>
<tr><td>9</td><td>10</td><td>40010</td><td></td><td>Accès dépendant du paramètre</td><td>Espace de 20 oc-tets réservé par pa-ramètre dans Map Modbus</td></tr>
<tr><td>29</td><td>30</td><td>40030</td><td></td><td>Accès dépendant du paramètre</td><td>Espace de 20 oc-tets réservé par pa-ramètre dans Map Modbus</td></tr>
</table>
</div>

_1) La valeur écrite dans le télégramme Modbus RTU doit être égale à 1 ou inférieure au numéro du registre. Exemple : lire le registre du Modbus 1 en écrivant la valeur 0 dans le télégramme._

### 6.1.7.5 Comment accéder aux paramètres

#### 6.1.7.5.1 Gestion des paramètres

Le PNU (numéro de paramètre) est traduit depuis l’adresse du registre contenue dans le télégramme lecture ou écriture Modbus. Le numéro de paramètre est traduit vers le Modbus en tant que décimal (10 * numéro de paramètre-1).

### Exemples

Lecture de P 5.5.3.13 Gel delta progressif haut/bas (16 bits) : Le numéro de paramètre est 312 et l’adresse du registre est 3119, ce qui conserve la valeur des paramètres. Une valeur de 1252 (décimale) signifie que le paramètre est réglé sur 12,52 %.

Lecture de P 5.5.3.11 Réf.prédéf.relative (32 bits) : Le numéro de paramètre est 341, et les registres de maintien sont 3409 et 3410, ce qui conserve les valeurs des paramètres. Une valeur de 11300 (décimale) signifie que le paramètre est réglé sur 113,00.

#### 6.1.7.5.2 Stockage des données

Le Coil 65 décimal détermine si les données écrites sur le variateur sont enregistrées dans l’EEPROM et dans la RAM (Coil 65 = 1) ou uniquement dans la RAM (Coil 65 = 0).

#### 6.1.7.5.3 IND (Indice)

Certains paramètre du variateur sont des paramètres de tableau, p. ex. P 5.5.3.10 Référence prédéfinie. Comme le Modbus ne prend pas en charge les tableaux dans les registres de maintien, le variateur a réservé le registre de maintien 9 comme pointeur vers le tableau. Avant de lire ou d’écrire dans un paramètre de tableau, régler le registre de maintien 9. Le réglage du registre de maintien sur la valeur 2 entraîne le placement de la lecture/écriture suivante dans les paramètres de tableau de l’indice 2.

#### 6.1.7.5.4 Blocs de texte

On accède aux paramètres stockés sous forme de chaînes de texte comme on le fait pour les autres paramètres. La taille maximum d’un bloc de texte est de 20 caractères. Si une demande de lecture d’un paramètre contient plus de caractères que n’en contient le paramètre, la réponse est tronquée. Si la demande de lecture d’un paramètre contient moins de caractères que n’en contient le paramètre, la réponse comporte des espaces.

#### 6.1.7.5.5 Facteur de conversion

Une valeur de paramètre ne peut être transmise que sous la forme d’un nombre entier. Utiliser un facteur de conversion pour transférer les décimales.

#### 6.1.7.5.6 Valeurs de paramètre

Types de données standards

<span id="page-90"></span>

Les types de données standards sont int16, int32, uint8, uint16 et uint32. Ils sont stockés comme 4x registres (40001-4FFFF). Les paramètres sont lus à l’aide de la fonction 03 Hex Lecture registres de maintien. Ils sont écrits à l’aide de la fonction 6 Hex Prédéfinir registre unique pour un registre (16 bits) et de la fonction 10 Hex Prédéfinir registres multiples pour deux registres (32 bits). Les tailles lisibles vont d’un registre (16 bits) à 10 registres (20 caractères).

### Types de données non standards

Les types de données non standards sont des chaînes de texte et sont stockés comme registres 4x (40001-4FFFF). Les paramètres sont lus à l’aide de la fonction 03 Hex Lecture registres de maintien et sont écrits à l’aide de la fonction 10 Hex Prédéfinir registres multiples. Les tailles lisibles vont de 1 registre (2 caractères) à 10 registres (20 caractères).

### 6.1.7.6 Exemples

#### 6.1.7.6.1 Lecture état Coils (01 Hex)

### Description

Cette fonction lit l’état ON/OFF des sorties discrètes (Coils) du variateur. La diffusion générale n’est jamais prise en charge pour les lectures.

### Requête

Le télégramme de requête spécifie le Coil de démarrage et la quantité de Coils à lire. Les adresses des Coils partent de 0, c.-à-d. que le Coil 33 est adressé comme étant le 32. Exemple de requête de lecture des Coils 33-48 (mot d’état) provenant du dispositif suiveur 01.

**Tableau 38: Requête**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Nom du champ</strong></th><th><strong>Exemple (Hex)</strong></th></tr>
<tr><td>Adresse suiveur</td><td>01 (adresse du variateur)</td></tr>
<tr><td>Fonction</td><td>01 (lecture Coils)</td></tr>
<tr><td>Adresse démarrage niveau haut</td><td>00</td></tr>
<tr><td>Adresse démarrage niveau bas</td><td>20 (32 décimaux) Coil 33</td></tr>
<tr><td>Nb de points niveau haut</td><td>00</td></tr>
<tr><td>Nb de points niveau bas</td><td>10 (16 décimaux)</td></tr>
<tr><td>Contrôle d’erreur (CRC)</td><td>–</td></tr>
</table>
</div>

### Réponse

Dans le télégramme de réponse, l’état des Coils est compressé sous forme d’un Coil par bit du champ de données. L’état est indiqué par : 1 = ON ; 0 = OFF. Le lsb du 1er octet de données contient le Coil à qui s’adresse la requête. Les autres Coils se suivent vers le caractère de poids fort de cet octet et de poids faible à poids fort dans les octets suivants.

Si la quantité de Coil renvoyée n’est pas un multiple de 8, les bits restants de l’octet de données final sont remplacés par des 0 (vers le caractère de poids fort de l’octet). Le champ de comptage des octets spécifie le nombre d’octets de données complets.

**Tableau 39: Réponse**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Nom du champ</strong></th><th><strong>Exemple (Hex)</strong></th></tr>
<tr><td>Adresse suiveur</td><td>01 (adresse du variateur)</td></tr>
<tr><td>Fonction</td><td>01 (lecture Coils)</td></tr>
<tr><td>Comptage d’octets</td><td>02 (2 octets de données)</td></tr>
<tr><td>Données (Coils 40-33)</td><td>07</td></tr>
<tr><td>Données (Coils 48-41)</td><td>06 (STW = 0607hex)</td></tr>
<tr><td>Contrôle d’erreur (CRC)</td><td>–</td></tr>
</table>
</div>

<span id="page-91"></span>

**REMARQUE**

Les Coils et registres sont adressés explicitement avec un décalage de -1 dans Modbus. Le Coil 33 est adressé comme Coil 32, par exemple.

#### 6.1.7.6.2 Lecture registres de maintien (03 Hex)

### Description

Cette fonction lit le contenu des registres de maintien dans le suiveur.

### Requête

Le télégramme de requête spécifie le registre de démarrage et la quantité de registres à lire. Les adresses des registres partent de 0, c.-àd. que les registres 1-4 sont adressés comme étant les registres 0-3.

exemple : Lire P 5.5.3.3 Référence maximale, registre 3029. Le numéro de paramètre est 303.

**Tableau 40: Requête**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Nom du champ</strong></th><th><strong>Exemple (Hex)</strong></th></tr>
<tr><td>Adresse suiveur</td><td>01</td></tr>
<tr><td>Fonction</td><td>03 (Lecture registres de maintien)</td></tr>
<tr><td>Adresse démarrage niveau haut</td><td>0B (adresse du registre 3029)</td></tr>
<tr><td>Adresse démarrage niveau bas</td><td>D5 (adresse du registre 3029)</td></tr>
<tr><td>Nb de points niveau haut</td><td>00</td></tr>
<tr><td>Nb de points niveau bas</td><td>02 – (P 5.5.3.3 Référence maximale fait 32 bits de long, soit 2 re-gistres)</td></tr>
<tr><td>Contrôle d’erreur (CRC)</td><td>–</td></tr>
</table>
</div>

### Réponse

Les données de registre du télégramme de réponse sont compressées en deux octets par registre, avec le contenu binaire justifié à droite dans chaque octet. Le premier octet de chaque registre contient les bits de poids fort et le second les bits de poids faible.

Exemple : Hex 000088B8 = 35,000 = 35 Hz.

**Tableau 41: Réponse**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Nom du champ</strong></th><th><strong>Exemple (Hex)</strong></th></tr>
<tr><td>Adresse suiveur</td><td>01</td></tr>
<tr><td>Fonction</td><td>03</td></tr>
<tr><td>Comptage d’octets</td><td>04</td></tr>
<tr><td>Données niveau haut (registre 3030)</td><td>00</td></tr>
<tr><td>Données niveau bas (registre 3030)</td><td>00</td></tr>
<tr><td>Données niveau haut (registre 3031)</td><td>88</td></tr>
<tr><td>Données niveau bas (registre 3031)</td><td>B8</td></tr>
<tr><td>Contrôle d’erreur (CRC)</td><td>–</td></tr>
</table>
</div>

#### 6.1.7.6.3 Forcer/écrire Coil unique (05 Hex)

Description

<span id="page-92"></span>

Cette fonction force le Coil sur ON ou sur OFF. Lors d’une diffusion générale, la fonction force les mêmes références de Coils dans tous les suiveurs liés.

### Requête

Le télégramme de requête spécifie de forcer le Coil 65 (contrôle d’écriture de paramètre). Les adresses des Coils partent de 0, c.-à-d. que le Coil 65 est adressé comme étant le 64. Forcer données = 00 00 Hex (OFF) ou FF 00 Hex (ON).

**Tableau 42: Requête**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Nom du champ</strong></th><th><strong>Exemple (Hex)</strong></th></tr>
<tr><td>Adresse suiveur</td><td>01 (adresse du variateur)</td></tr>
<tr><td>Fonction</td><td>05 (écriture Coil unique)</td></tr>
<tr><td>Adresse Coil niveau haut</td><td>00</td></tr>
<tr><td>Adresse Coil niveau bas</td><td>40 (64 au format décimal) Coil 65</td></tr>
<tr><td>Forcer données niveau haut</td><td>FF</td></tr>
<tr><td>Forcer données niveau bas</td><td>00 (FF 00 = ON)</td></tr>
<tr><td>Contrôle d’erreur (CRC)</td><td>–</td></tr>
</table>
</div>

### Réponse

La réponse normale est un écho de la requête envoyé après que l’état du Coil a été forcé.

**Tableau 43: Réponse**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Nom du champ</strong></th><th><strong>Exemple (Hex)</strong></th></tr>
<tr><td>Adresse suiveur</td><td>01</td></tr>
<tr><td>Fonction</td><td>05</td></tr>
<tr><td>Forcer données niveau haut</td><td>FF</td></tr>
<tr><td>Forcer données niveau bas</td><td>00</td></tr>
<tr><td>Quantité Coils niveau haut</td><td>00</td></tr>
<tr><td>Quantité Coils niveau bas</td><td>01</td></tr>
<tr><td>Contrôle d’erreur (CRC)</td><td>–</td></tr>
</table>
</div>

#### 6.1.7.6.4 Prédéfinir registre unique (06 Hex)

### Description

Cette fonction prédéfinit une valeur dans un registre de maintien unique.

### Requête

Le télégramme de requête spécifie la référence du registre à prédéfinir. Les adresses des registres partent de 0, c.-à-d. que le registre 1 est adressé comme 0.

Par exemple, écrire dans P 5.4.2 Mod. exploitation, registre 999. Le registre 999 est le numéro de paramètre * 10-1, car le numéro de paramètre est 100 pour P 5.4.2 Mod. exploitation.

**Tableau 44: Requête**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Nom du champ</strong></th><th><strong>Exemple (Hex)</strong></th></tr>
<tr><td>Adresse suiveur</td><td>01</td></tr>
<tr><td>Fonction</td><td>06</td></tr>
<tr><td>Adresse démarrage niveau haut</td><td>03 (adresse du registre 999)</td></tr>
</table>
</div>

<span id="page-93"></span>

**Tableau 44: Requête -** (suite)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Nom du champ</strong></th><th><strong>Exemple (Hex)</strong></th></tr>
<tr><td>Adresse démarrage niveau bas</td><td>E7 (adresse du registre 999)</td></tr>
<tr><td>Prédéfinir données niveau haut</td><td>00</td></tr>
<tr><td>Prédéfinir données niveau bas</td><td>01</td></tr>
<tr><td>Contrôle d’erreur (CRC)</td><td>–</td></tr>
</table>
</div>

### Réponse

La réponse normale est un écho de la requête, renvoyé après que le contenu du registre a été accepté.

**Tableau 45: Réponse**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Nom du champ</strong></th><th><strong>Exemple (Hex)</strong></th></tr>
<tr><td>Adresse suiveur</td><td>01</td></tr>
<tr><td>Fonction</td><td>06</td></tr>
<tr><td>Adresse registres niveau haut</td><td>03</td></tr>
<tr><td>Adresse registres niveau bas</td><td>E7</td></tr>
<tr><td>Prédéfinir données niveau haut</td><td>00</td></tr>
<tr><td>Prédéfinir données niveau bas</td><td>01</td></tr>
<tr><td>Contrôle d’erreur (CRC)</td><td>–</td></tr>
</table>
</div>

#### 6.1.7.6.5 Prédéfinir registres multiples (10 Hex)

### Description

Cette fonction prédéfinit des valeurs dans une séquence de registres de maintien.

### Requête

Le télégramme de requête spécifie les références du registre à prédéfinir. Les adresses des registres partent de 0, c.-à-d. que le registre 1 est adressé comme 0. Exemple de requête pour prédéfinir deux registres (définir P 4.2.2.3 Courant nominal sur 738 (7,38 A). Le numéro de paramètre est 124.

**Tableau 46: Requête**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Nom du champ</strong></th><th><strong>Exemple (Hex)</strong></th></tr>
<tr><td>Adresse suiveur</td><td>01</td></tr>
<tr><td>Fonction</td><td>10</td></tr>
<tr><td>Adresse démarrage niveau haut</td><td>04</td></tr>
<tr><td>Adresse démarrage niveau bas</td><td>D7</td></tr>
<tr><td>Nb de registres niveau haut</td><td>00</td></tr>
<tr><td>Nb de registres niveau bas</td><td>02</td></tr>
<tr><td>Comptage d’octets</td><td>04</td></tr>
<tr><td>Écriture données niveau haut (registre 4 : 1049)</td><td>00</td></tr>
<tr><td>Écriture données niveau bas (registre 4 : 1049)</td><td>00</td></tr>
<tr><td>Écriture données niveau haut (registre 4 : 1050)</td><td>02</td></tr>
</table>
</div>

<span id="page-94"></span>

**Tableau 46: Requête -** (suite)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Nom du champ</strong></th><th><strong>Exemple (Hex)</strong></th></tr>
<tr><td>Écriture données niveau bas (registre 4 : 1050)</td><td>E2</td></tr>
<tr><td>Contrôle d’erreur (CRC)</td><td>–</td></tr>
</table>
</div>

### Réponse

La réponse normale renvoie l’adresse du suiveur, le code de fonction, l’adresse de démarrage et la quantité de registres prédéfinis.

**Tableau 47: Réponse**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Nom du champ</strong></th><th><strong>Exemple (Hex)</strong></th></tr>
<tr><td>Adresse suiveur</td><td>01</td></tr>
<tr><td>Fonction</td><td>10</td></tr>
<tr><td>Adresse démarrage niveau haut</td><td>04</td></tr>
<tr><td>Adresse démarrage niveau bas</td><td>19</td></tr>
<tr><td>Nb de registres niveau haut</td><td>00</td></tr>
<tr><td>Nb de registres niveau bas</td><td>02</td></tr>
<tr><td>Contrôle d’erreur (CRC)</td><td>–</td></tr>
</table>
</div>

#### 6.1.7.6.6 Forcer/écrire Coils multiples (0F Hex)

### Description

Cette fonction force chaque Coil d’une séquence de Coil sur ON ou sur OFF. Lors d’une diffusion générale, la fonction force les mêmes références de Coil dans tous les suiveurs liés.

### Requête

Le télégramme de requête spécifie de forcer les Coils 17 à 32 (consigne de vitesse).

**REMARQUE**

Les adresses des Coils partent de 0, c.-à-d. que le Coil 17 est adressé comme étant le 16.

**Tableau 48: Requête**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Nom du champ</strong></th><th><strong>Exemple (Hex)</strong></th></tr>
<tr><td>Adresse suiveur</td><td>01 (adresse du variateur)</td></tr>
<tr><td>Fonction</td><td>0F (écriture Coils multiples)</td></tr>
<tr><td>Adresse Coil niveau haut</td><td>00</td></tr>
<tr><td>Adresse Coil niveau bas</td><td>10 (adresse Coil 17)</td></tr>
<tr><td>Quantité Coils niveau haut</td><td>00</td></tr>
<tr><td>Quantité Coils niveau bas</td><td>10 (16 Coils)</td></tr>
<tr><td>Comptage d’octets</td><td>02</td></tr>
<tr><td>Forcer données niveau haut (Coils 8-1)</td><td>20</td></tr>
<tr><td>Forcer données niveau bas (Coils 16-9)</td><td>00 (référence = 2000 Hex)</td></tr>
<tr><td>Contrôle d’erreur (CRC)</td><td>–</td></tr>
</table>
</div>

Réponse

<span id="page-95"></span>

La réponse normale renvoie l’adresse du suiveur, le code de fonction, l’adresse de démarrage et la quantité de Coils forcés.

**Tableau 49: Réponse**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Nom du champ</strong></th><th><strong>Exemple (Hex)</strong></th></tr>
<tr><td>Adresse suiveur</td><td>01 (adresse du variateur)</td></tr>
<tr><td>Fonction</td><td>0F (écriture Coils multiples)</td></tr>
<tr><td>Adresse Coil niveau haut</td><td>00</td></tr>
<tr><td>Adresse Coil niveau bas</td><td>10 (adresse Coil 17)</td></tr>
<tr><td>Quantité Coils niveau haut</td><td>00</td></tr>
<tr><td>Quantité Coils niveau bas</td><td>10 (16 Coils)</td></tr>
<tr><td>Contrôle d’erreur (CRC)</td><td>–</td></tr>
</table>
</div>

## 6.1.8 Profil de contrôle FC Danfoss

### 6.1.8.1 Mot de contrôle selon le profil FC

Les numéros de registre de maintien Modbus pour les données d’entrée – CTW et REF – et les données de sortie – STW et MAV – sont définis dans le <u>Tableau 50 :</u>

**Tableau 50: Numéros de registre de maintien Modbus pour les données d’entrée et de sortie**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>50000 données d’entrée</td><td>Registre du mot de contrôle du variateur de fréquence (CTW)</td></tr>
<tr><td>50010 données d’entrée</td><td>Registre de référence du bus (REF)</td></tr>
<tr><td>50200 données de sortie</td><td>Registre du mot d’état du variateur de fréquence (STW)</td></tr>
<tr><td>50210 données de sortie</td><td>Registre de la valeur principale du variateur de fréquence (MAV)</td></tr>
</table>
</div>

Les données d’entrée/de sortie sont également disponibles dans une zone de registre de maintien inférieure :

**Tableau 51: Numéros de registres inférieurs pour les données d’entrée et de sortie**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>02810 données d’entrée</td><td>Registre du mot de contrôle du variateur de fréquence (CTW)</td></tr>
<tr><td>02811 données d’entrée</td><td>Registre de référence du bus (REF)</td></tr>
<tr><td>02910 données de sortie</td><td>Registre du mot d’état du variateur de fréquence (STW)</td></tr>
<tr><td>02911 données de sortie</td><td>Registre de la valeur principale du variateur de fréquence (MAV)</td></tr>
</table>
</div>

![](../_img/p0095-12.png){width=682px}

**Illustration 65: Mot de contrôle selon le profil FC**

**Tableau 52: Mot de contrôle selon le profil FC**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Valeur de bit = 0</strong></th><th><strong>Valeur de bit = 1</strong></th></tr>
<tr><td>00</td><td>Valeur de référence</td><td>Sélection externe lsb</td></tr>
<tr><td>01</td><td>Valeur de référence</td><td>Sélection externe msb</td></tr>
<tr><td>02</td><td>Freinage CC</td><td>Rampe</td></tr>
</table>
</div>

<span id="page-96"></span>

**Tableau 52: Mot de contrôle selon le profil FC -** (suite)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Valeur de bit = 0</strong></th><th><strong>Valeur de bit = 1</strong></th></tr>
<tr><td>03</td><td>Roue libre</td><td>Pas de roue libre</td></tr>
<tr><td>04</td><td>Arrêt rapide</td><td>Rampe</td></tr>
<tr><td>05</td><td>Maintien fréquence de sortie</td><td>Utiliser rampe</td></tr>
<tr><td>06</td><td>Arrêt rampe</td><td>Démarrage</td></tr>
<tr><td>07</td><td>Pas de fonction</td><td>Reset</td></tr>
<tr><td>08</td><td>Pas de fonction</td><td>Jogging</td></tr>
<tr><td>09</td><td>Rampe 1</td><td>Rampe 2</td></tr>
<tr><td>10</td><td>Données non valides</td><td>Données valides</td></tr>
<tr><td>11</td><td>Relais 01 ouvert</td><td>Relais 01 actif</td></tr>
<tr><td>12</td><td>Réservé</td><td>Réservé</td></tr>
<tr><td>13</td><td>Configuration des paramètres</td><td>Sélection lsb</td></tr>
<tr><td>14</td><td>Réservé</td><td>Réservé</td></tr>
<tr><td>15</td><td>Pas de fonction</td><td>Sens arrière</td></tr>
</table>
</div>

### 6.1.8.2 Explication du bit de mot de contrôle

## Bits 00/01

Les bits 00 et 01 sont utilisés pour choisir entre les quatre valeurs de référence préprogrammées au P 5.5.3.10 Référence prédéfinie selon le tableau suivant.

**Tableau 53: Bits de contrôle**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Valeur de référence program-mée</strong></th><th><strong>Paramètre</strong></th><th><strong>Bit 01</strong></th><th><strong>Bit 00</strong></th></tr>
<tr><td>1</td><td>P 5.5.3.10 Référence prédéfinie [0]</td><td>0</td><td>0</td></tr>
<tr><td>2</td><td>P 5.5.3.10 Référence prédéfinie [1]</td><td>0</td><td>1</td></tr>
<tr><td>3</td><td>P 5.5.3.10 Référence prédéfinie [2]</td><td>1</td><td>0</td></tr>
<tr><td>4</td><td>P 5.5.3.10 Référence prédéfinie [3]</td><td>1</td><td>1</td></tr>
</table>
</div>

**REMARQUE**

Dans P 5.5.2.7 Sélect. réf. prédéfinie, définir la liaison entre les bits 00/01 et la fonction correspondante des entrées digitales.

## Bit 02, Freinage CC

Bit 02 = 0 : entraîne le freinage CC et l’arrêt. Définir le courant et la durée de freinage dans P 5.7.4 Courant frein CC % et P 5.7.3 Temps de freinage CC.

Bit 02 = 1 : mène à la rampe.

## Bit 03, Roue libre

Bit 03 = 0 : le variateur lâche immédiatement le moteur (les transistors de sortie s’éteignent) et il s’arrête en roue libre.

<span id="page-97"></span>

Bit 03 = 1 : si les autres conditions de démarrage sont remplies, le variateur lance le moteur.

Dans P 5.5.2.1 Sélect.roue libre, définir la liaison entre le bit 03 et la fonction correspondante de l’entrée digitale.

## Bit 04, Arrêt rapide

Bit 04 = 0 : entraîne la vitesse du moteur suivant la rampe de décélération jusqu’à l’arrêt (réglé au P 5.7.7 Temps rampe arrêt rapide).

## Bit 05, Maintien fréquence de sortie

Bit 05 = 0 : la fréquence de sortie actuelle (en Hz) est gelée. Modifier la fréquence de sortie gelée uniquement à l’aide des entrées digitales programmées sur [21] Accélération et [22] Décélération (P 9.4.1.2 Entrée DIG T13 à P 9.4.1.5 Entrée DIG T17).

**REMARQUE**

Si la fonction de sortie gelée est active, le variateur ne peut s’arrêter qu’en procédant de l’une des manières suivantes :

- Bit 03, arrêt en roue libre.

- Bit 02, freinage CC.

- Entrée digitale programmée sur [5] Frein NF CC, [2] Lâchage ou [3] Roue libre NF (P 9.4.1.2 Entrée DIG T13 à P 9.4.1.5 Entrée DIG T17).

## Bit 06, Arrêt/marche rampe

Bit 06 = 0 : entraîne l’arrêt, la vitesse du moteur suit la rampe de décélération jusqu’à l’arrêt via le paramètre de rampe de décélération sélectionné.

Bit 06 = 1 : permet au variateur de lancer le moteur si les autres conditions de démarrage sont remplies.

Dans P 5.5.2.4 Sélect.dém., définir la liaison entre le bit 06 Arrêt/marche rampe et la fonction correspondante de l’entrée digitale.

## Bit 07, Reset

Bit 07 = 0 : Pas de reset.

Bit 07 = 1 : Remet à zéro un état de défaut. Le reset est activé sur front montant du signal, c’est-à-dire au passage du niveau logique 0 à 1.

## Bit 08, Jogging

Bit 08 = 1 : P 5.9.2 Vit.Jog. [Hz] définit la fréquence de sortie.

## Bit 09, Choix de rampe 1/2

Bit 09 = 0 : la rampe 1 est active (P 5.5.4.2 Temps d’accél. rampe 1 à P 5.5.4.3 Temps de décél. rampe 1).

Bit 09 = 1 : la rampe 2 est active (P 5.5.4.2 Temps d’accél. rampe 2 à P 5.5.4.3 Temps de décél. rampe 2).

## Bit 10, Données non valides/valides

Indique au variateur dans quelle mesure le mot de contrôle doit être utilisé ou ignoré.

Bit 10 = 0 : Le mot de contrôle est ignoré.

Bit 10 = 1 : Le mot de contrôle est utilisé. Cette fonction est pertinente car le télégramme contient toujours le mot de contrôle, indépendamment du type de télégramme. Désactiver le mot de contrôle s’il ne doit pas être utilisé pour mettre à jour ou lire des paramètres.

## Bit 11, Relais 01

Bit 11 = 0 : le relais 01 n’est pas activé.

Bit 11 = 1 : Le relais 01 est activé si [36] Mot contrôle bit 11 est sélectionné au P 9.4.3.1 Fonction relais.

## Bit 13, Sélection de process

Utiliser le bit 13 pour choisir entre les deux process selon le tableau suivant.

Cette fonction n’est possible que lorsque [[9] Multi process est sélectionné au P 6.6.1 Process actif.

<span id="page-98"></span>

**Tableau 54: Sélection du process**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Configuration</strong></th><th><strong>Bit 13</strong></th></tr>
<tr><td>1</td><td>0</td></tr>
<tr><td>2</td><td>1</td></tr>
</table>
</div>

**REMARQUE**

Utiliser le P 5.5.2.6 Sélect.proc. pour définir la liaison entre le bit 13 et la fonction correspondante des entrées digitales.

Bit 14, Couple OK/limite dépassée

Bit 14 = 0 : Le courant du moteur est inférieur à la limite de courant sélectionnée au P 2.7.1 Limite de courant de sortie %.

Bit 14 = 1 : La limite de courant du P 2.7.1 Limite de courant de sortie % est dépassée.

Bit 15, Inverse

Bit 15 = 0 : pas d’inversion.

Bit 15 = 1 : inversion. Dans le réglage par défaut, l’inversion est réglée sur [0] Entrée dig. au P 5.5.2.5 Sélect.Invers. Le bit 15 n’implique une inversion qu’à condition d’avoir sélectionné [1] Bus, [2] Digital et bus ou [3] Digital ou bus.

### 6.1.8.3 Mot d’état selon le profil FC (STW)

Régler P 10.1.1 Protocole sur [0] FC.

![](../_img/p0098-13.png){width=682px}

**Illustration 66: Mot d’état**

**Tableau 55: Mot d’état conformément au profil FC**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Bit = 0</strong></th><th><strong>Bit = 1</strong></th></tr>
<tr><td>00</td><td>Commande non prête</td><td>Comm.prête</td></tr>
<tr><td>01</td><td>Variateur pas prêt</td><td>Variateur prêt</td></tr>
<tr><td>02</td><td>Roue libre</td><td>Activer</td></tr>
<tr><td>03</td><td>Pas d’erreur</td><td>Alarme</td></tr>
<tr><td>04</td><td>Pas d’erreur</td><td>Erreur (pas de déclenchement)</td></tr>
<tr><td>05</td><td>Réservé</td><td>–</td></tr>
<tr><td>06</td><td>Pas d’erreur</td><td>Alarme verrouillée</td></tr>
<tr><td>07</td><td>Absence d’avertissement</td><td>Avertissement</td></tr>
<tr><td>08</td><td>Vitesse ≠ référence</td><td>Vitesse = référence</td></tr>
<tr><td>09</td><td>Commande locale</td><td>Ctrl par bus</td></tr>
<tr><td>10</td><td>Hors limite fréquence</td><td>Limite de fréquence OK</td></tr>
<tr><td>11</td><td>Inactif</td><td>En fonctionnement</td></tr>
<tr><td>12</td><td>Variateur OK</td><td>Arrêté, démarrage automatique</td></tr>
<tr><td>13</td><td>Tension OK</td><td>Tension dépassée</td></tr>
</table>
</div>

<span id="page-99"></span>

**Tableau 55: Mot d’état conformément au profil FC -** (suite)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Bit = 0</strong></th><th><strong>Bit = 1</strong></th></tr>
<tr><td>14</td><td>Couple OK</td><td>Couple dépassé</td></tr>
<tr><td>15</td><td>Temporisation OK</td><td>Temporisation dépassée</td></tr>
</table>
</div>

### 6.1.8.4 Explication du bit de mot d’état

## Bit 00, Commande non prête/prête

Bit 00 = 0 : Le variateur disjoncte.

Bit 00 = 1 : Les commandes du variateur sont prêtes mais la partie puissance n’est pas forcément alimenté (en cas d’alimentation externe 24 V des commandes).

## Bit 01, Variateur prêt

Bit 01 = 0 : Le variateur n’est pas prêt.

Bit 01 = 1 : Le variateur est prêt à fonctionner, mais un ordre de roue libre est actif via les entrées digitales ou la communication série.

## Bit 02, Arrêt roue libre

Bit 02 = 0 : Le variateur libère le moteur.

Bit 02 = 1 : Le variateur démarre le moteur à l’aide d’un ordre de démarrage.

Bit 03, Pas d’erreur/alarme

Bit 03 = 0 : Le variateur n’est pas en défaut.

Bit 03 = 1 : Le variateur disjoncte. Pour rétablir le fonctionnement, appuyer sur _[Reset]_ .

Bit 04, Pas d’erreur/erreur (pas de déclenchement)

Bit 04 = 0 : Le variateur n’est pas en défaut.

Bit 04 = 1 : Le variateur indique une erreur mais ne disjoncte pas.

Bit 05, Inutilisé

Le bit 05 du mot d’état n’est pas utilisé.

Bit 06, Pas d’erreur/alarme verrouillée

Bit 06 = 0 : Le variateur n’est pas en défaut.

Bit 06 = 1 : Le variateur a disjoncté et est verrouillé.

Bit 07, Absence d’avertissement/avertissement

Bit 07 = 0 : Il n’y a pas d’avertissements.

Bit 07 = 1 : Un avertissement est apparu.

## Bit 08, Vitesse ≠ référence/vitesse = référence

Bit 08 = 0 : Le moteur tourne mais la vitesse actuelle est différente de la référence de vitesse prédéfinie. Ceci peut par exemple être le cas au moment des accélérations et décélérations de rampe en cas d’arrêt/marche.

Bit 08 = 1 : La vitesse du moteur est égale à la référence de vitesse réglée.

## Bit 09, Commande locale/contrôle par bus

Bit 09 = 0 : [ _Arrêt/Reset_ ] est activé sur l’unité de commande ou [2] Local est sélectionné au P 5.5.3.6 Emplacement de la référence. Il n’est pas possible de commander le variateur via la communication série.

Bit 09 = 1 : il est possible de commander le variateur via le bus de terrain/la communication série.

Bit 10, Hors limite fréquence

<span id="page-100"></span>

Bit 10 = 0 : La fréquence de sortie est égale à la valeur du P 5.8.3 Vitesse moteur limite basse [Hz] ou du P 5.8.2 Vitesse moteur limite haute [Hz].

Bit 10 = 1 : la fréquence de sortie figure dans les limites mentionnées.

## Bit 11, Inactif/en fonctionnement

Bit 11 = 0 : Le moteur ne fonctionne pas.

Bit 11 = 1 : Le variateur a reçu un signal de démarrage ou la fréquence de sortie est supérieure à 0 Hz.

Bit 12, Variateur OK/arrêté, démarrage automatique

Bit 12 = 0 : Le variateur n’est pas soumis à une surtempérature temporaire.

Bit 12 = 1 : Le variateur s’arrête à cause d’une surtempérature mais l’unité ne s’arrête pas et poursuit son fonctionnement dès que la surtempérature revient à la normale.

Bit 13, Tension OK/limite dépassée

Bit 13 = 0 : Absence d’avertissement lié à la tension.

Bit 13 = 1 : La tension CC dans le bus CC du variateur est trop basse ou trop élevée.

## Bit 14, Couple OK/limite dépassée

Bit 14 = 0 : Le courant du moteur est inférieur à la limite de courant sélectionnée au P 2.7.1 Limite de courant de sortie %.

Bit 14 = 1 : La limite de courant du P 2.7.1 Limite de courant de sortie % est dépassée.

Bit 15, Temporisation OK/limite dépassée

Bit 15 = 0 : Les temporisations de protection thermique du moteur et de protection thermique n’ont pas dépassé 100 %.

Bit 15 = 1 : L’une des temporisations dépasse 100 %.

### 6.1.8.5 Valeur de référence de vitesse du bus

La vitesse de référence est transmise au variateur par une valeur relative en %. La valeur est transmise sous forme d’un mot de 16 bits. La valeur entière 16384 (4000 Hex) correspond à 100 %. Les nombres négatifs sont exprimés en complément de 2. La fréquence de sortie réelle (MAV) est mise à l’échelle de la même façon que la référence du bus.

![](../_img/p0100-20.png){width=682px}

**Illustration 67: Fréquence de sortie réelle (MAV)**

La référence et la MAV sont toujours mises à l’échelle de la façon suivante :

<span id="page-101"></span>

![](../_img/p0101-01.png){width=682px}

**Illustration 68: Référence et MAV**
