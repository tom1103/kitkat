# 5 Installation et configuration de l'interface RS485

## 5.1 Introduction

### 5.1.1 Vue d'ensemble

RS485 est une interface de bus à deux fils compatible avec une topologie de réseau multipoints. Les nœuds peuvent être connectés en tant que bus ou via des câbles de dérivation depuis un tronçon de ligne commun. Un total de 32 nœuds peuvent être connectés à 1 segment de réseau.

Les répéteurs divisent les segments de réseaux (voir l'Illustration 5.1).

![](_img/p0057-08.png){width=643px}

**Illustration 5.1 Interface bus RS485**

**AVIS!**

**Chaque répéteur fonctionne comme un nœud au sein du segment sur lequel il est installé. Chaque nœud connecté au sein d'un réseau donné doit disposer d'une adresse de nœud unique pour tous les segments.**

Terminer chaque segment aux deux extrémités, à l'aide du commutateur de terminaison (S801) du variateur de fréquence ou d'un réseau de résistances de terminaison polarisé. Toujours utiliser un câble blindé à paire torsadée (STP) pour le câblage du bus et suivre les règles habituelles en matière d'installation.

Il est important de disposer d'une mise à la terre de faible impédance du blindage à chaque nœud, y compris à hautes fréquences. Relier alors une grande surface du blindage à la terre, par exemple à l'aide d'un étrier de serrage ou d'un presse-étoupe conducteur. Il est parfois

nécessaire d'appliquer des câbles d'égalisation de potentiel pour maintenir le même potentiel de terre dans tout le réseau, en particulier dans les installations comportant des câbles longs.

Pour éviter toute disparité d'impédance, utiliser le même type de câble dans l'ensemble du réseau. Lors du raccordement d'un moteur au variateur de fréquence, toujours utiliser un câble de moteur blindé.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Câble</strong></th><th><strong>Paire torsadée blindée (STP)</strong></th></tr>
<tr><td>Impédance [Ω]</td><td>120</td></tr>
<tr><td>Longueur de câble [m (pi)]</td><td>1200 (3937) max. (y compris les câbles de dérivation)<br>500 (1640) max. de poste à poste</td></tr>
</table>
</div>

**Tableau 5.1 Spécifications du câble**

<span id="page-58"></span>

### 5.1.2 Raccordement du réseau

Connecter le variateur de fréquence au réseau RS485 comme suit (voir également l'Illustration 5.2) :

1. Connecter les fils de signal à la borne 68 (P+) et à la borne 69 (N-) sur la carte de commande principale du variateur de fréquence.

2. Connecter le blindage de câble aux étriers de serrage.

**AVIS!**

**Pour réduire le bruit entre les conducteurs, utiliser des câbles blindés à paires torsadées.**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Paramètre</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td>Paramétre 8-35 Ret ard réponse min.</td><td>Spéciﬁer une temporisation minimum entre la réception d'une demande et la transmission d'une réponse. Cette fonction permet de surmonter les délais d'exécution du modem.</td></tr>
<tr><td>Paramétre 8-36 Ret ard réponse max</td><td>Spéciﬁer une temporisation maximum entre la transmission d'une demande et l'attente d'une réponse.</td></tr>
</table>
</div>

**Tableau 5.2 Réglages des paramètres de communication Modbus**

### 5.1.5 Précautions CEM

![](_img/p0058-12.png){width=73px}

**Illustration 5.2 Raccordement du réseau**

### 5.1.3 Configuration de l'équipement

Utiliser le commutateur de terminaison sur la carte de commande principale du variateur de fréquence pour terminer le bus RS485.

Le réglage d'usine du commutateur est OFF.

### 5.1.4 Réglage des paramètres pour communication Modbus

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Paramètre</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td>Paramétre 8-30 Prot ocole</td><td>Sélectionner le protocole d'application fonctionnant sur l'interface RS485.</td></tr>
<tr><td>Paramétre 8-31 Adr esse</td><td>Déﬁnir l'adresse de nœud.<br><strong>AVIS!</strong><br><strong>La plage d'adresse dépend du protocole sélectionné au</strong><br><strong>paramétre 8-30 Protocole.</strong></td></tr>
<tr><td>Paramétre 8-32 Vit. transmission</td><td>Déﬁnir la vitesse de transmission.<br><strong>AVIS!</strong><br><strong>La vitesse de transmission par défaut dépend du protocole sélectionné au paramétre 8-30 Protocole.</strong></td></tr>
<tr><td>Paramétre 8-33 Pari té/bits arrêt</td><td>Déﬁnir la parité et le nombre de bits d'arrêt. <strong>AVIS!</strong><br><strong>La sélection par défaut dépend du protocole sélectionné au</strong><br><strong>paramétre 8-30 Protocole.</strong></td></tr>
</table>
</div>

Pour assurer une exploitation sans interférence du réseau RS485, Danfoss recommande les précautions CEM suivantes.

**AVIS!**

**Respecter les réglementations nationales et locales en vigueur, par exemple à l'égard de la protection par mise à la terre. Pour éviter une nuisance réciproque des bruits liés aux hautes fréquences, maintenir le câble de communication RS485 à l'écart des câbles de moteur et de résistance de freinage. Normalement, une distance de 200 mm (8 po) est suffisante. Garder la plus grande distance possible entre les câbles, notamment en cas d'installation de câbles en parallèle sur de grandes distances. Si le câble RS485 doit croiser un câble de moteur et de résistance de freinage, il doit le croiser suivant un angle de 90** ° **.**

## 5.2 Protocole FC

### 5.2.1 Vue d'ensemble

Le protocole FC, également appelé bus FC ou bus standard, est le bus de terrain standard de Danfoss. Il définit une technique d'accès selon le principe maîtreesclave pour les communications via le bus série. Un maître et un maximum de 126 esclaves peuvent être raccordés au bus. Le maître sélectionne chaque esclave grâce à un caractère d'adresse dans le télégramme. Un esclave ne peut jamais émettre sans y avoir été autorisé au préalable, et le transfert direct de télégrammes entre les différents esclaves n'est pas possible. Les communications ont lieu en mode semi-duplex.

La fonction du maître ne peut pas être transférée vers un autre nœud (système à maître unique).

<span id="page-59"></span>

La couche physique est le RS485, utilisant donc le port RS485 intégré au variateur de fréquence. Le protocole FC prend en charge différents formats de télégramme :

- un format court de 8 octets pour les données de process ;

- un format long de 16 octets qui comporte également un canal de paramètres ;

- un format utilisé pour les textes.

### 5.2.2 FC avec Modbus RTU

Le protocole FC offre l'accès au mot de contrôle et à la référence du bus du variateur de fréquence.

Le mot de contrôle permet au maître Modbus de contrôler plusieurs fonctions importantes du variateur de fréquence :

## 5.4 Structure des messages du protocole FC

### 5.4.1 Contenu d'un caractère (octet)

Chaque caractère transmis commence par un bit de départ. Ensuite, 8 bits de données, correspondant à un octet, sont transmis. Chaque caractère est sécurisé par un bit de parité. Ce bit est réglé sur 1 lorsqu'il atteint la parité. La parité est atteinte en présence d'un nombre égal de 1 s dans les 8 bits de données et le bit de parité au total. Le caractère se termine par un bit d'arrêt et se compose au total de 11 bits.

![](_img/p0059-13.png){width=299px}

**Illustration 5.3 Contenu d'un caractère**

- Démarrage

- Arrêt du variateur de fréquence de plusieurs façons :

   - Arrêt en roue libre

   - Arrêt rapide

   - Arrêt avec freinage par injection de courant continu

   - Arrêt normal (rampe)

- Reset après un arrêt causé par une panne

- Fonctionnement à plusieurs vitesses prédéfinies

### 5.4.2 Structure du télégramme

Chaque télégramme présente la structure suivante :

- Caractère de départ (STX) = 02 Hex.

- Un octet indiquant la longueur du télégramme (LGE).

- Un octet indiquant l'adresse (ADR) du variateur de fréquence.

Viennent ensuite plusieurs octets de données (nombre variable, en fonction du type de télégramme).

- Fonctionnement en sens inverse

- Changement du process actif

- Contrôle des 2 relais intégrés au variateur de fréquence

La référence du bus est généralement utilisée pour commander la vitesse. Il est également possible d'accéder aux paramètres, de lire leurs valeurs et le cas échéant, d'écrire leurs valeurs. Les paramètres permettent d'accéder à une diversité d'options de commande, dont le contrôle de la consigne du variateur de fréquence lorsque son régulateur PI interne est utilisé.

## 5.3 Configuration du réseau

Pour activer le protocole FC du variateur de fréquence, définir les paramètres suivants :

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Paramètre</strong></th><th><strong>Réglage</strong></th></tr>
<tr><td>Paramétre 8-30 Protocole</td><td>FC</td></tr>
<tr><td>Paramétre 8-31 Adresse</td><td>1–126</td></tr>
<tr><td>Paramétre 8-32 Vit. transmission</td><td>2400–115200</td></tr>
<tr><td>Paramétre 8-33 Parité/bits arrêt</td><td>Parité à nombre pair, 1 bit d'arrêt (défaut)</td></tr>
</table>
</div>

Un octet de contrôle des données (BCC) termine le télégramme.

![](_img/p0059-37.png){width=305px}

**Illustration 5.4 Structure du télégramme**

### 5.4.3 Longueur du télégramme (LGE)

La longueur du télégramme comprend le nombre d'octets de données auquel s'ajoutent l'octet d'adresse ADR et l'octet de contrôle des données BCC.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>4 octets de données</td><td>LGE = 4 + 1 + 1 = 6 octets</td></tr>
<tr><td>12 octets de données</td><td>LGE = 12 + 1 + 1 = 14 octets</td></tr>
<tr><td>Télégrammes contenant des textes</td><td>10<sup>1)</sup> + n octets</td></tr>
</table>
</div>

**Tableau 5.4 Longueur des télégrammes**

1) 10 correspond aux caractères fixes tandis que n est variable (dépend de la longueur du texte).

**Tableau 5.3 Paramètres d'activation du protocole**

<span id="page-60"></span>

### 5.4.4 Adresse (ADR) du variateur de fréquence

#### Format d'adresse 1–126

- Bit 7 = 1 (format d'adresse 1–126 actif).

- Bit 0-6 = adresse du variateur de fréquence 1-126.

#### Bloc de texte

Un bloc de texte est utilisé pour lire ou écrire des textes via le bloc de données.

![](_img/p0060-09.png){width=294px}

**Illustration 5.7 Bloc de texte**

- Bit 0-6 = 0 diffusion.

L'esclave renvoie l'octet d'adresse sans modification dans le télégramme de réponse au maître.

### 5.4.7 Champ PKE

Le champ PKE contient deux sous-champs :

### 5.4.5 Octet de contrôle des données (BCC)

La somme de contrôle est calculée comme une fonction XOR. Avant de recevoir le premier octet du télégramme, la somme de contrôle calculée est égale à 0.

### 5.4.6 Champ de données

La construction de blocs de données dépend du type de télégramme. Il existe trois types de télégrammes et le type de télégramme est valable aussi bien pour les télégrammes de commande (maître⇒esclave) que pour les télégrammes de réponse (esclave⇒maître).

Voici les 3 types de télégramme :

#### Bloc de process (PCD)

- Ordre et réponse de paramètres (AK)

- Numéro de paramètre (PNU)

![](_img/p0060-24.png){width=305px}

*Illustration 5.8 Champ PKE*

Un PCD est composé d'un bloc de données de 4 octets (2 mots) et comprend :

- Mot de contrôle et valeur de référence (du maître à l'esclave)

- Mot d'état et fréquence de sortie actuelle (de l'esclave au maître)

![](_img/p0060-28.png){width=306px}

**Illustration 5.5 Bloc de process**

#### Bloc de paramètres

Un bloc de paramètres est utilisé pour le transfert de paramètres entre le maître et l'esclave. Le bloc de données est composé de 12 octets (6 mots) et contient également le bloc de process.

**Illustration 5.6 Bloc de paramètres**

Les bits 12 à 15 sont utilisés pour le transfert d'ordres de paramètres du maître à l'esclave ainsi que pour la réponse traitée par l'esclave et renvoyée au maître.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="5"><strong>Ordres de paramètres maître</strong> ⇒ <strong>esclave</strong></th></tr>
<tr><td colspan="4"><strong>Numéro bit</strong></td><td><strong>Ordre de paramètre</strong></td></tr>
<tr><td>15</td><td>14</td><td>13</td><td>12</td><td></td></tr>
<tr><td>0</td><td>0</td><td>0</td><td>0</td><td>Pas d'ordre.</td></tr>
<tr><td>0</td><td>0</td><td>0</td><td>1</td><td>Lire la valeur du paramètre.</td></tr>
<tr><td>0</td><td>0</td><td>1</td><td>0</td><td>Écrire la valeur du paramètre en RAM (mot).</td></tr>
<tr><td>0</td><td>0</td><td>1</td><td>1</td><td>Écrire la valeur du paramètre en RAM (mot double).</td></tr>
<tr><td>1</td><td>1</td><td>0</td><td>1</td><td>Écrire la valeur du paramètre en RAM et EEPROM (mot double).</td></tr>
<tr><td>1</td><td>1</td><td>1</td><td>0</td><td>Écrire la valeur du paramètre en RAM et EEPROM (mot).</td></tr>
<tr><td>1</td><td>1</td><td>1</td><td>1</td><td>Lire texte</td></tr>
</table>
</div>

**Tableau 5.5 Ordres de paramètres**

<span id="page-61"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="5"><strong>Réponse esclave</strong> ⇒ <strong>maître</strong></th></tr>
<tr><td colspan="4"><strong>Numéro bit</strong></td><td><strong>Réponse</strong></td></tr>
<tr><td>15</td><td>14</td><td>13</td><td>12</td><td></td></tr>
<tr><td>0</td><td>0</td><td>0</td><td>0</td><td>Pas de réponse.</td></tr>
<tr><td>0</td><td>0</td><td>0</td><td>1</td><td>Valeur du paramètre transmise (mot).</td></tr>
<tr><td>0</td><td>0</td><td>1</td><td>0</td><td>Valeur du paramètre transmise (mot double).</td></tr>
<tr><td>0</td><td>1</td><td>1</td><td>1</td><td>Ordre impossible à exécuter.</td></tr>
<tr><td>1</td><td>1</td><td>1</td><td>1</td><td>Texte transmis</td></tr>
</table>
</div>

**Tableau 5.6 Réponse**

S'il est impossible d'exécuter l'ordre, l'esclave envoie la réponse 0111 Exécution commande impossible et publie les messages d'erreur suivants indiqués dans le Tableau 5.7.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Code de défaut</strong></th><th><strong>Spéciﬁcation FC</strong></th></tr>
<tr><td>0</td><td>Numéro de paramètre illégal.</td></tr>
<tr><td>1</td><td>Impossible de modiﬁer le paramètre.</td></tr>
<tr><td>2</td><td>Limite supérieure ou inférieure dépassée</td></tr>
<tr><td>3</td><td>Sous-index corrompu</td></tr>
<tr><td>4</td><td>Pas de zone</td></tr>
<tr><td>5</td><td>Type de données erroné</td></tr>
<tr><td>6</td><td>Inutilisé.</td></tr>
<tr><td>7</td><td>Inutilisé.</td></tr>
<tr><td>9</td><td>Élément de description non disponible</td></tr>
<tr><td>11</td><td>Aucun accès en écriture au paramètre</td></tr>
<tr><td>15</td><td>Aucun texte disponible</td></tr>
<tr><td>17</td><td>Non applicable en fonction</td></tr>
<tr><td>18</td><td>Autres erreurs</td></tr>
<tr><td>100</td><td>–</td></tr>
<tr><td>&gt;100</td><td>–</td></tr>
<tr><td>130</td><td>Pas d'accès du bus pour ce paramètre</td></tr>
<tr><td>131</td><td>Écriture du process usine impossible</td></tr>
<tr><td>132</td><td>Pas d'accès LCP</td></tr>
<tr><td>252</td><td>Visionneuse inconnue</td></tr>
<tr><td>253</td><td>Requête non prise en charge</td></tr>
<tr><td>254</td><td>Attribut inconnu</td></tr>
<tr><td>255</td><td>Pas d'erreur</td></tr>
</table>
</div>

composé de 2 octets, un octet de poids faible et un octet de poids fort.

Seul l'octet de poids faible est utilisé comme un indice.

### 5.4.10 Valeur du paramètre (PWE)

Le bloc valeur du paramètre se compose de 2 mots (4 octets) et la valeur dépend de l'ordre donné (AK). Le maître exige une valeur de paramètre lorsque le bloc PWE ne contient aucune valeur. Pour modifier une valeur de paramètre (écriture), écrire la nouvelle valeur dans le bloc **5 5** PWE et l'envoyer du maître à l'esclave.

Lorsqu'un esclave répond à une demande de paramètre (ordre de lecture), la valeur actuelle du paramètre du bloc PWE est transmise et renvoyée au maître. Si un paramètre contient plusieurs options de données, p. ex. paramétre 0-01 Langue, choisir la valeur de données en saisissant la valeur dans le bloc PWE. La communication série permet de lire uniquement les paramètres de type de données 9 (séquence de texte).

Les Paramétre 15-40 Type. FC à paramétre 15-53 N° série carte puissance contiennent le type de données 9. À titre d'exemple, le paramétre 15-40 Type. FC permet de lire l'unité et la plage de tension secteur. Lorsqu'une séquence de texte est transmise (lue), la longueur du télégramme est variable et les textes présentent des longueurs variables. La longueur du télégramme est indiquée dans le 2<sup>e</sup> octet du télégramme (LGE). Lors d'un transfert de texte, le caractère d'indice indique s'il s'agit d'un ordre de lecture ou d'écriture.

Afin de pouvoir lire un texte via le bloc PWE, régler l'ordre de paramètre (AK) sur F Hex. L'octet haut du caractère d'indice doit être 4.

### 5.4.11 Types de données pris en charge par le variateur de fréquence

**Tableau 5.7 Rapport esclave**

### 5.4.8 Numéro de paramètre (PNU)

Les bits 0 à 11 sont utilisés pour le transfert des numéros de paramètre. La fonction du paramètre concerné est définie dans la description des paramètres dans le Guide de programmation du VLT<sup>®</sup> Midi Drive FC 280.

### 5.4.9 Indice (IND)

L'indice est utilisé avec le numéro de paramètre pour l'accès lecture/écriture aux paramètres dotés d'un indice, p. ex. le paramétre 15-30 Journal alarme : code. L'indice est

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
</table>
</div>

**Tableau 5.8 Types de données**

<span id="page-62"></span>

### 5.4.12 Conversion

Le Guide de programmation comporte une description des attributs de chaque paramètre. Les valeurs de paramètre ne sont transmises que sous la forme de nombres entiers. Les facteurs de conversion sont utilisés pour transmettre des nombres décimaux.

Le Paramétre 4-12 Vitesse moteur limite basse [Hz] a un facteur de conversion de 0,1. Pour prérégler la fréquence minimale sur 10 Hz, transmettre la valeur 100. Un facteur de conversion de 0,1 signifie que la valeur transmise est multipliée par 0,1. La valeur 100 est donc interprétée comme 10,0.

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

Valeur de données 1000 correspondant à 100 Hz, voir le chapitre 5.4.12 Conversion.

Le télégramme est tel que présenté à l'Illustration 5.9.

![](_img/p0062-09.png){width=305px}

**AVIS!**

**Le Paramétre 4-14 Vitesse moteur limite haute [Hz] est un mot unique, et l'ordre de paramètre pour l'écriture dans l'EEPROM est E. Le Paramétre 4-14 Vitesse moteur limite haute [Hz] correspond à 19E en hexadécimal.**

La réponse de l'esclave au maître est indiquée à l'Illustration 5.10.

![](_img/p0062-13.png){width=305px}

*Illustration 5.10 Réponse du maître*

**Tableau 5.9 Conversion**

### 5.4.13 Mots de process (PCD)

Le bloc de mots de process est divisé en deux blocs, chacun de 16 bits, qui apparaissent toujours dans l'ordre indiqué.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>PCD 1</strong></th><th><strong>PCD 2</strong></th></tr>
<tr><td>Télégramme de contrôle (mot de contrôle maître⇒esclave)</td><td>Valeur de référence</td></tr>
<tr><td>Télégramme de contrôle (esclave⇒maître) Mot d'état</td><td>Fréquence de sortie actuelle</td></tr>
</table>
</div>

**Tableau 5.10 Mots de process (PCD)**

## 5.5 Exemples

### 5.5.2 Lecture d'une valeur de paramètre

Lire la valeur au paramétre 3-41 Temps d'accél. rampe 1.

PKE = 1155 Hex – Lire la valeur au paramétre 3-41 Temps d'accél. rampe 1 :

![](_img/p0062-23.png){width=305px}

### 5.5.1 Écriture d'une valeur de paramètre

Changer le paramétre 4-14 Vitesse moteur limite haute [Hz] sur 100 Hz.

Si la valeur au paramétre 3-41 Temps d'accél. rampe 1 est égale à 10 s, la réponse de l'esclave au maître est telle qu'affiché à l'Illustration 5.12.

Écrire les données en EEPROM.

PKE = E19E Hex – Écriture d'un mot unique au paramétre 4-14 Vitesse moteur limite haute [Hz] :

- IND = 0000 Hex

![](_img/p0062-30.png){width=296px}

- PWEHAUT = 0000 Hex

- PWEBAS = 03E8 Hex

<span id="page-63"></span>

3E8 Hex correspond à 1000 au format décimal. L'indice de conversion du paramétre 3-41 Temps d'accél. rampe 1 est -2, c.-à-d. 0,01.

Le Paramétre 3-41 Temps d'accél. rampe 1 est du type Non signé 32 bits.

## 5.6 Modbus RTU

Le protocole Modbus RTU établit le format de la requête du maître en indiquant les informations suivantes :

- l'adresse du dispositif (ou diffusion) ;

- un code de fonction définissant l'action requise ;

- toutes les données à envoyer ;

- un champ de contrôle d'erreur.

### 5.6.1 Connaissances préalables

Danfoss part du principe que le contrôleur installé prend en charge les interfaces mentionnées dans ce manuel et que toutes les exigences et restrictions concernant le contrôleur et le variateur de fréquence sont strictement respectées.

Le Modbus RTU intégré (terminal distant) est conçu pour communiquer avec n'importe quel contrôleur prenant en charge les interfaces définies dans ce document. Il est entendu que l'utilisateur connaît parfaitement les capacités et les limites du contrôleur.

### 5.6.2 Vue d'ensemble

Cette section décrit le procédé qu'utilise un contrôleur pour accéder à un autre dispositif, indépendamment du type de réseau de communication physique. Cela inclut la manière dont le Modbus RTU répond aux demandes d'un autre dispositif et comment les erreurs sont détectées et signalées. Il établit également un format commun pour la structure et le contenu des champs de télégramme.

Le télégramme de réponse de l'esclave est également construit en utilisant le protocole Modbus. Il contient des champs confirmant l'action entreprise, toute donnée à renvoyer et un champ de contrôle d'erreur. Si une erreur se produit lors de la réception du télégramme ou si l'esclave est incapable d'effectuer l'action demandée, ce dernier élabore et envoie un message d'erreur. Sinon, une temporisation se produit.

### 5.6.3 Variateur de fréquence avec Modbus RTU

Le variateur de fréquence communique au format Modbus RTU sur l'interface intégrée RS485. Le Modbus RTU offre l'accès au mot de contrôle et à la référence du bus du variateur de fréquence.

- Le mot de contrôle permet au maître Modbus de contrôler plusieurs fonctions importantes du variateur de fréquence : **•** Démarrage

   - Divers arrêts :

      - Arrêt en roue libre

      - Arrêt rapide

Pendant les communications sur un réseau Modbus RTU, le protocole :

- détermine la façon dont chaque contrôleur apprend l'adresse de son dispositif ;

- dont il reconnaît un télégramme qui lui est adressé ;

- détermine les actions à entreprendre ;

- extrait les données et les informations contenues dans le télégramme.

Si une réponse est nécessaire, le contrôleur élabore et envoie le télégramme de réponse. Les contrôleurs communiquent à l'aide d'une technique maître-esclave dans lequel le maître peut initier des transactions (appelées requêtes). Les esclaves répondent en fournissant au maître les données demandées ou en effectuant l'action demandée dans la requête. Le maître peut s'adresser à un esclave en particulier ou transmettre un télégramme à diffusion générale à tous les esclaves. Les esclaves renvoient une réponse aux requêtes qui leur sont adressées individuellement. Aucune réponse n'est renvoyée aux requêtes à diffusion générale du maître.

   - Arrêt avec freinage par injection de courant continu

   - Arrêt normal (rampe)

- Reset après un arrêt causé par une panne

- Fonctionnement à plusieurs vitesses prédéfinies

- Fonctionnement en sens inverse

- Changement du process actif

- Contrôle du relais intégré du variateur de fréquence

La référence du bus est généralement utilisée pour commander la vitesse. Il est également possible d'accéder aux paramètres, de lire leurs valeurs et le cas échéant, d'écrire leurs valeurs. Les paramètres permettent d'accéder à une diversité d'options de commande, dont le contrôle de la consigne du variateur de fréquence lorsque son régulateur PI interne est utilisé.

<span id="page-64"></span>

## 5.7 Configuration du réseau

Pour activer le Modbus RTU sur le variateur de fréquence, régler les paramètres suivants :

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Paramètre</strong></th><th><strong>Réglage</strong></th></tr>
<tr><td>Paramétre 8-30 Protocole</td><td>Modbus RTU</td></tr>
<tr><td>Paramétre 8-31 Adresse</td><td>1–247</td></tr>
<tr><td>Paramétre 8-32 Vit. transmission</td><td>2400–115200</td></tr>
<tr><td>Paramétre 8-33 Parité/bits arrêt</td><td>Parité à nombre pair, 1 bit d'arrêt (défaut)</td></tr>
</table>
</div>

**Tableau 5.11 Configuration du réseau**

## 5.8 Structure des messages du Modbus RTU

### 5.8.1 Introduction

Les contrôleurs sont configurés pour communiquer sur le réseau Modbus à l'aide du mode RTU (terminal distant) ; chaque octet d'un télégramme contient 2 caractères de 4 bits hexadécimaux. Le format de chaque octet est indiqué dans le Tableau 5.12.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit de démar rage</strong></th><th colspan="8"><strong>Octet de données</strong></th><th><strong>Arrêt/parité</strong></th><th><strong>Arrêt</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
</table>
</div>

**Tableau 5.12 Format de chaque octet**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Système de codage</td><td>Binaire 8 bits, hexadécimal 0-9, A-F.<br>2 caractères hexadécimaux contenus dans chaque champ à 8 bits du télégramme.</td></tr>
<tr><td>Bits par octet</td><td><strong>•</strong> <sup>1 bit de démarrage.</sup><br><strong>•</strong> <sup>8 bits de données, bit de plus faible</sup> poids envoyé en premier.<br><strong>•</strong> <sup>1 bit pour parité paire/impaire ; pas de</sup> bit en l'absence de parité.<br><strong>•</strong> <sup>1 bit d'arrêt si la parité est utilisée ;</sup><br>2 bits en l'absence de parité.</td></tr>
<tr><td>Champ de contrôle d'erreur</td><td>Contrôle de redondance cyclique (CRC).</td></tr>
</table>
</div>

reconnaître la fin du télégramme. Les télégrammes partiaux sont détectés et des erreurs apparaissent. Les caractères pour la transmission doivent être au format hexadécimal 00 à FF dans chaque champ. Le variateur de fréquence surveille en permanence le bus du réseau, même pendant les intervalles silencieux. Lorsqu'un variateur de fréquence ou un dispositif reçoit le premier champ (le champ d'adresse), il le décode pour déterminer à quel dispositif le message s'adresse. Les télégrammes du Modbus RTU adressés à zéro sont les télégrammes à diffusion générale. Aucune réponse n'est permise pour les télégrammes à diffusion générale. Une structure de télégramme typique est présentée dans le Tableau 5.14.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Démarra ge</strong></th><th><strong>Adresse</strong></th><th><strong>Fonction</strong></th><th><strong>Données</strong></th><th><strong>Contrôle CRC</strong></th><th><strong>Fin</strong></th></tr>
<tr><td>T1-T2-T3-T4</td><td>8 bits</td><td>8 bits</td><td>N x 8 bits</td><td>16 bits</td><td>T1-T2-T3-T4</td></tr>
</table>
</div>

**Tableau 5.14 Structure de télégramme Modbus RTU typique**

### 5.8.3 Champ démarrage/arrêt

Les télégrammes commencent avec une période silencieuse d'au moins 3,5 intervalles de caractère mise en œuvre sous la forme d'un multiple d'intervalles à la vitesse de transmission du réseau sélectionnée (indiqué comme démarrage T1-T2-T3-T4). Le premier champ transmis est l'adresse du dispositif. Après transfert du dernier caractère, une période similaire d'au moins 3,5 intervalles de caractère marque la fin du télégramme. Un nouveau télégramme peut commencer après cette période.

Transmettre la structure entière du télégramme comme une suite ininterrompue. Si une période silencieuse de plus de 1,5 intervalle de caractère se produit avant achèvement de la structure, le dispositif de réception élimine le télégramme incomplet et considère que le prochain octet est le champ d'adresse d'un nouveau télégramme. De même, si un nouveau télégramme commence avant 3,5 intervalles de caractère après un télégramme, le dispositif de réception le considère comme la suite du télégramme précédent. Cela entraîne une temporisation (pas de réponse de l'esclave), puisque la valeur du champ CRC final n'est pas valide pour les télégrammes combinés.

**Tableau 5.13 Détails des octets**

### 5.8.2 Structure des télégrammes Modbus RTU

Le dispositif de transmission place un télégramme Modbus RTU dans un cadre avec un début connu et un point final. Cela permet aux dispositifs de réception de commencer au début du télégramme, de lire la portion d'adresse, de déterminer à quel dispositif il s'adresse (ou tous les dispositifs si le télégramme est à diffusion générale) et de

### 5.8.4 Champ d'adresse

Le champ d'adresse d'une structure de télégramme contient 8 bits. Les adresses des dispositifs esclaves valides sont comprises dans une plage de 0 à 247 décimal. Chaque dispositif esclave dispose d'une adresse dans la plage de 1 à 247 (0 est réservé au mode de diffusion générale que tous les esclaves reconnaissent). Un maître s'adresse à un esclave en plaçant l'adresse de l'esclave dans le champ d'adresse du télégramme. Lorsque l'esclave envoie sa réponse, il place sa propre adresse dans ce

<span id="page-65"></span>

champ d'adresse pour faire savoir au maître quel esclave est en train de répondre.

### 5.8.5 Champ de fonction

Le champ de fonction d'une structure de télégramme contient 8 bits. Les codes valides figurent dans une plage comprise entre 1 et FF. Les champs de fonction sont utilisés pour le transfert de télégrammes entre le maître et l'esclave. Lorsqu'un télégramme est envoyé par un maître à un dispositif esclave, le champ de code de fonction indique à l'esclave le type d'action à effectuer. Lorsque l'esclave répond au maître, il utilise le champ de code de fonction pour indiquer soit une réponse normale (sans erreur) soit le type d'erreur survenue (appelée réponse d'exception).

Pour une réponse normale, l'esclave renvoie simplement le code de fonction d'origine. Pour une réponse d'exception, l'esclave renvoie un code équivalent au code de fonction d'origine avec son bit de plus fort poids réglé sur "1" logique. De plus, l'esclave place un code unique dans le champ de données du télégramme de réponse. Ce code indique au maître le type d'erreur survenue ou la raison de l'exception. Se reporter également au chapitre 5.8.10 Codes de fonction pris en charge par le Modbus RTU et au chapitre 5.8.11 Codes d'exceptions Modbus.

### 5.8.6 Champ de données

Le champ de données est construit en utilisant des ensembles de 2 chiffres hexadécimaux, dans la plage de 00 à FF au format hexadécimal. Ces chiffres sont composés d'un caractère RTU. Le champ de données des télégrammes envoyés par le maître à un dispositif esclave contient des informations complémentaires que l'esclave doit utiliser pour effectuer l'action conséquente.

Les informations peuvent inclure des éléments tels que :

- Adresses de registre ou de bobine

- Quantité d'éléments devant être gérés

- Compte des octets de données réelles dans le champ

### 5.8.7 Champ de contrôle CRC

Les télégrammes comportent un champ de contrôle d'erreur, fonctionnant sur la base d'une méthode de contrôle de redondance cyclique (CRC). Le champ CRC vérifie le contenu du télégramme entier. Il s'applique indépendamment de la méthode de contrôle de la parité utilisée pour chaque caractère du télégramme. Le dispositif de transmission calcule la valeur CRC, puis joint le CRC comme étant le dernier champ du télégramme. Le dispositif de réception recalcule un CRC lors de la réception du télégramme et compare la valeur calculée à

la valeur réelle reçue dans le champ CRC. Si les 2 valeurs ne sont pas égales, une temporisation du temps du bus se produit. Le champ de contrôle d'erreur contient une valeur binaire de 16 bits mise en œuvre sous la forme de deux octets de 8 bits. Après la mise en œuvre, l'octet de poids faible du champ est joint en premier, suivi de l'octet de poids fort. L'octet de poids fort du CRC est le dernier octet envoyé dans le télégramme.

### 5.8.8 Adresse de registre des bobines

En Modbus, toutes les données sont organisées dans des registres de bobines et de maintien. Les bobines contiennent un seul bit, tandis que les registres de maintien contiennent un mot à 2 octets (c.-à-d. 16 bits). Toutes les adresses de données des télégrammes du Modbus sont référencées sur zéro. La première occurrence d'un élément de données est adressée comme un élément 0. Par exemple : la bobine connue comme bobine 1 dans un contrôleur programmable est adressée comme bobine 0000 dans le champ d'adresse de données d'un télégramme du Modbus. La bobine 127 décimal est adressée comme bobine 007EHEX (126 décimal). Le registre de maintien 40001 est adressé comme registre 0000 dans le champ d'adresse de données du télégramme. Le champ de code de fonction spécifie déjà une exploitation « registre de maintien ». La référence 4XXXX est donc implicite. Le registre de maintien 40108 est adressé comme registre 006BHEX (107 décimal).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de bobine</strong></th><th><strong>Description</strong></th><th><strong>Sens du signal</strong></th></tr>
<tr><td>1–16</td><td>Mot de contrôle du variateur de fréquence (voir le Tableau 5.16).</td><td>Maître vers esclave</td></tr>
<tr><td>17–32</td><td>Plage de référence de vitesse ou de consigne du variateur de fréquence 0x0-0xFFFF (-200 %... ~200 %).</td><td>Maître vers esclave</td></tr>
<tr><td>33–48</td><td>Mot d'état du variateur de fréquence (voir le Tableau 5.17).</td><td>Esclave vers maître</td></tr>
<tr><td>49–64</td><td>Mode boucle ouverte : fréquence de sortie du variateur de fréquence. Mode boucle fermée : signal de retour du variateur de fréquence.</td><td>Esclave vers maître</td></tr>
<tr><td rowspan="3">65</td><td>Contrôle d'écriture du paramètre (maître vers esclave).</td><td rowspan="3">Maître vers esclave</td></tr>
<tr><td>0 = les modiﬁcations de paramètres sont écrits dans la RAM du variateur.</td></tr>
<tr><td>1 = les modiﬁcations de paramètres sont écrites dans la RAM et l'EEPROM du variateur de fréquence.</td></tr>
<tr><td>66–65536</td><td>Réservé.</td><td>–</td></tr>
</table>
</div>

**Tableau 5.15 Registre des bobines**

<span id="page-66"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bobine</strong></th><th><strong>0</strong></th><th><strong>1</strong></th></tr>
<tr><td>01</td><td colspan="2">Référence prédéﬁnie lsb</td></tr>
<tr><td>02</td><td colspan="2">Référence prédéﬁnie msb</td></tr>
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
<tr><td>14</td><td colspan="2">Process lsb</td></tr>
<tr><td>15</td><td colspan="2">–</td></tr>
<tr><td>16</td><td>Pas d'inversion</td><td>Inversion</td></tr>
</table>
</div>

**Tableau 5.16 Mot de contrôle du variateur de fréquence (profil FC)**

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
<tr><td>42</td><td>Mode Hand</td><td>Mode Auto</td></tr>
<tr><td>43</td><td>Hors de la plage de fréquences</td><td>Dans plage de fréq.</td></tr>
<tr><td>44</td><td>Arrêté</td><td>Fonctionne</td></tr>
<tr><td>45</td><td>Non utilisé</td><td>Non utilisé</td></tr>
<tr><td>46</td><td>Pas d'avertis. de tension</td><td>Avertissement de tension</td></tr>
<tr><td>47</td><td>Pas dans limite de courant</td><td>Limite de courant</td></tr>
<tr><td>48</td><td>Sans avertis. thermique</td><td>Avertis.thermiq.</td></tr>
</table>
</div>

**Tableau 5.17 Mot d'état du variateur de fréquence (profil FC)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Adresse bus</strong></th><th><strong>Registre du bus<sup>1)</sup></strong></th><th><strong>Registre PLC</strong></th><th><strong>Contenu</strong></th><th><strong>Accès</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>1</td><td>40001</td><td>Réservé</td><td>–</td><td>Réservé aux variateurs de fréquence existants VLT<sup>®</sup> 5000 et VLT<sup>®</sup> 2800</td></tr>
<tr><td>1</td><td>2</td><td>40002</td><td>Réservé</td><td>–</td><td>Réservé aux variateurs de fréquence existants VLT<sup>®</sup> 5000 et VLT<sup>®</sup> 2800</td></tr>
<tr><td>2</td><td>3</td><td>40003</td><td>Réservé</td><td>–</td><td>Réservé aux variateurs de fréquence existants VLT<sup>®</sup> 5000 et VLT<sup>®</sup> 2800</td></tr>
<tr><td>3</td><td>4</td><td>40004</td><td>Libre</td><td>–</td><td>–</td></tr>
<tr><td>4</td><td>5</td><td>40005</td><td>Libre</td><td>–</td><td>–</td></tr>
<tr><td>5</td><td>6</td><td>40006</td><td>Communication Modbus</td><td>Lecture/écriture</td><td>TCP uniquement. Réservé au Modbus TCP<br>(paramétre 12-28 Stock.val.données et<br>paramétre 12-29 Toujours stocker – Enregistrement dans l'EEPROM p. ex.)</td></tr>
<tr><td>6</td><td>7</td><td>40007</td><td>Dernier code de défaut</td><td>Lecture seule</td><td>Code de défaut reçu de la base de données paramètre ; se reporter à WHAT 38295 pour plus de détails.</td></tr>
<tr><td>7</td><td>8</td><td>40008</td><td>Dernier registre d'erreur</td><td>Lecture seule</td><td>Adresse du registre avec lequel la dernière erreur est survenue. Se reporter à WHAT 38296 pour plus de détails.</td></tr>
<tr><td>8</td><td>9</td><td>40009</td><td>Pointeur d'index</td><td>Lecture/écriture</td><td>Sous-indice de paramètre disponible. Se reporter à WHAT 38297 pour plus de détails</td></tr>
<tr><td>9</td><td>10</td><td>40010</td><td>Paramétre 0-01 Langue</td><td>Accès dépendant du paramètre</td><td>Paramétre 0-01 Langue (registre Modbus = numéro de paramètre 10)<br>Espace de 20 octets réservé par paramètre dans Map Modbus</td></tr>
<tr><td>19</td><td>20</td><td>40020</td><td>Paramétre 0-02 Unité vit. mot.</td><td>Accès dépendant du paramètre</td><td>Paramétre 0-02 Unité vit. mot.<br>Espace de 20 octets réservé par paramètre dans Map Modbus</td></tr>
<tr><td>29</td><td>30</td><td>40030</td><td>Paramétre 0-03 Réglages régionaux</td><td>Accès dépendant du paramètre</td><td>Paramétre 0-03 Réglages régionaux<br>Espace de 20 octets réservé par paramètre dans Map Modbus</td></tr>
</table>
</div>

**Tableau 5.18 Adresse/registres**

1) La valeur écrite dans le télégramme Modbus RTU doit être égale à 1 ou inférieure au numéro du registre. Exemple : lire le registre du Modbus 1 en écrivant la valeur 0 dans le télégramme.

<span id="page-67"></span>

### 5.8.9 Comment contrôler le variateur de fréquence

Ce chapitre décrit les codes pouvant être utilisés dans les champs de fonction et de données d'un télégramme du Modbus RTU.

### 5.8.10 Codes de fonction pris en charge par le Modbus RTU

Le Modbus RTU prend en charge l'utilisation des codes de fonction suivants dans le champ de fonction d'un télégramme :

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
<tr><td>Rapport ID esclave</td><td>11</td></tr>
</table>
</div>

**Tableau 5.19 Codes de fonction**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Fonction</strong></th><th><strong>Code de fonction</strong></th><th><strong>Code de sous-fonction</strong></th><th><strong>Sous-fonction</strong></th></tr>
<tr><td rowspan="7">Diagnostics</td><td rowspan="7">8</td><td>1</td><td>Redémarrer communi-cation</td></tr>
<tr><td>2</td><td>Renvoyer registre de diagnostic</td></tr>
<tr><td>10</td><td>Nettoyer compteurs et registre de diagnostic</td></tr>
<tr><td>11</td><td>Renvoyer comptage message bus</td></tr>
<tr><td>12</td><td>Renvoyer comptage erreur communication bus</td></tr>
<tr><td>13</td><td>Renvoyer comptage erreurs esclave</td></tr>
<tr><td>14</td><td>Renvoyer comptage message esclave</td></tr>
</table>
</div>

### 5.8.11 Codes d'exceptions Modbus

Pour plus d'informations sur la structure d'une réponse d'exception, se reporter au chapitre 5.8.5 Champ de fonction.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Code</strong></th><th><strong>Nom</strong></th><th><strong>Signiﬁcation</strong></th></tr>
<tr><td>1</td><td>Fonction non autorisée</td><td>Le code de fonction reçu dans la requête ne correspond pas une action autorisée pour le serveur (ou esclave). Cela peut venir du fait que le code de fonction n'est applicable qu'à des dispositifs plus récents et n'a pas été implémenté dans l'unité sélectionnée. Cela peut également signiﬁer que le serveur (ou esclave) est dans un état incorrect pour traiter une demande de ce type, par exemple parce qu'il n'est pas conﬁguré pour renvoyer les valeurs du registre.</td></tr>
<tr><td>2</td><td>Adresse de données illégale</td><td>L'adresse de données reçue dans la requête n'est pas une adresse autorisée pour le serveur (ou esclave). Plus spéciﬁ-quement, la combinaison du numéro de référence et de la longueur du transfert n'est pas valide. Pour un contrôleur avec 100 registres, une requête avec oﬀset de 96 et longueur de 4 réussit, tandis qu'une requête avec oﬀset de 96 et longueur de 5 génère l'exception 02.</td></tr>
<tr><td>3</td><td>Valeur de données illégale</td><td>Une valeur contenue dans le champ de données de la requête n'est pas autorisée pour le serveur (esclave). Cela signale une erreur dans la structure du reste d'une requête complexe, p. ex. la longueur impliquée est incorrecte. Cela NE signiﬁe PAS qu'un élément de données envoyé pour stockage dans un registre présente une valeur en dehors de l'attente du programme d'application, puisque le protocole Modbus n'a pas connaissance de la signiﬁcation d'une valeur particulière dans un registre particulier.</td></tr>
<tr><td>4</td><td>Échec du dispositif esclave</td><td>Une erreur irréparable s'est produite alors que le serveur (ou esclave) tentait d'eﬀectuer l'action demandée.</td></tr>
</table>
</div>

**Tableau 5.21 Codes d'exceptions Modbus**

**Tableau 5.20 Codes de fonction**

<span id="page-68"></span>

## 5.9 Comment accéder aux paramètres

### 5.9.1 Gestion des paramètres

Le PNU (numéro de paramètre) est traduit depuis l'adresse du registre contenue dans le télégramme lecture ou écriture Modbus. Le numéro du paramètre est traduit vers le Modbus en tant que décimal (10 x numéro de paramètre).

#### Exemples

Affichage du paramétre 3-12 Rattrap/ralentiss (16 bits) : le registre de maintien 3120 conserve la valeur des paramètres. Une valeur de 1352 (décimale) signifie que le paramètre est réglé sur 12,52 %.

Affichage du paramétre 3-14 Réf.prédéf.relative (32 bits) : les registres de maintien 3410 et 3411 conservent la valeur des paramètres. Une valeur de 11300 (décimale) signifie que le paramètre est réglé sur 1113,00.

Pour plus d'informations sur les paramètres, la taille et l'indice de conversion, consulter le Guide de programmation du VLT<sup>®</sup> Midi Drive FC 280.

### 5.9.2 Stockage des données

La bobine 65 décimal détermine si les données écrites sur le variateur de fréquence sont enregistrées dans l'EEPROM et dans la RAM (bobine 65 = 1) ou uniquement dans la RAM (bobine 65 = 0).

### 5.9.3 IND (Index)

Certains paramètres du variateur de fréquence sont des paramètres de tableau, par exemple le paramétre 3-10 Réf.prédéfinie. Comme le Modbus ne prend pas en charge les tableaux dans les registres de maintien, le variateur de fréquence a réservé le registre de maintien 9 comme pointeur vers le tableau. Avant de lire ou d'écrire dans un paramètre de tableau, régler le registre de maintien 9. Le réglage du registre de maintien sur la valeur 2 entraîne le placement de la lecture/écriture suivante dans les paramètres de tableau de l'indice 2.

### 5.9.4 Blocs de texte

### 5.9.5 Facteur de conversion

Une valeur de paramètre ne peut être transmise que sous la forme d'un nombre entier. Utiliser un facteur de conversion pour transférer les décimales.

### 5.9.6 Valeurs de paramètre

#### Types de données standard

Les types de données standard sont int16, int32, uint8, uint16 et uint32. Ils sont stockés comme 4x registres (40001-4FFFF). Les paramètres sont lus à l'aide de la fonction 03 Hex Lecture registres de maintien. Ils sont écrits à l'aide de la fonction 6 HEX Prédéfinir registre unique pour 1 registre (16 bits) et de la fonction 10 HEX Prédéfinir registres multiples pour 2 registres (32 bits). Les tailles lisibles vont de 1 registre (16 bits) à 10 registres (20 caractères).

#### Types de données non standard

Les types de données non standard sont des chaînes de texte et sont stockés comme registres 4x (40001-4FFFF). Les paramètres sont lus à l'aide de la fonction 3 HEX Lecture registres de maintien et sont écrits à l'aide de la fonction 10 HEX Prédéfinir registres multiples. Les tailles lisibles vont de 1 registre (2 caractères) à 10 registres (20 caractères).

## 5.10 Exemples

Les exemples suivants illustrent divers ordres du Modbus RTU.

### 5.10.1 Lecture état bobines (01 HEX)

#### Description

Cette fonction lit l'état ON/OFF des sorties discrètes (bobines) du variateur de fréquence. La diffusion générale n'est jamais prise en charge pour les lectures.

#### Requête

Le télégramme de requête spécifie la bobine de démarrage et la quantité de bobines à lire. Les adresses des bobines partent de zéro, c.-à-d. que la bobine 33 est adressée comme étant la 32.

Exemple de requête de lecture des bobines 33-48 (mot d'état) depuis le dispositif esclave 01.

On accède aux paramètres stockés sous forme de chaînes de texte comme on le fait pour les autres paramètres. La taille maximum d'un bloc de texte est de 20 caractères. Si une demande de lecture d'un paramètre contient plus de caractères que n'en contient le paramètre, la réponse est tronquée. Si la demande de lecture d'un paramètre contient moins de caractères que n'en contient le paramètre, la réponse comporte des espaces.

<span id="page-69"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Nom du champ</strong></th><th><strong>Exemple (HEX)</strong></th></tr>
<tr><td>Adresse esclave</td><td>01 (adresse du variateur de fréquence)</td></tr>
<tr><td>Fonction</td><td>01 (lecture bobines)</td></tr>
<tr><td>Adresse démarrage niveau haut</td><td>00</td></tr>
<tr><td>Adresse démarrage niveau bas</td><td>20 (32 décimaux) Bobine 33</td></tr>
<tr><td>Nb de points niveau haut</td><td>00</td></tr>
<tr><td>Nb de points niveau bas</td><td>10 (16 décimaux)</td></tr>
<tr><td>Contrôle d'erreur (CRC)</td><td>–</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Nom du champ</strong></th><th><strong>Exemple (HEX)</strong></th></tr>
<tr><td>Adresse esclave</td><td>01 (adresse du variateur de fréquence)</td></tr>
<tr><td>Fonction</td><td>05 (écriture bobine unique)</td></tr>
<tr><td>Adresse bobine niveau haut</td><td>00</td></tr>
<tr><td>Adresse bobine niveau bas</td><td>40 (64 au format décimal) Bobine 65</td></tr>
<tr><td>Forcer données niveau haut</td><td>FF</td></tr>
<tr><td>Forcer données niveau bas</td><td>00 (FF 00 = ON)</td></tr>
<tr><td>Contrôle d'erreur (CRC)</td><td>–</td></tr>
</table>
</div>

**Tableau 5.24 Requête**

**Tableau 5.22 Requête**

#### Réponse

#### Réponse

Dans le télégramme de réponse, l'état des bobines est compressé sous forme d'une bobine par bit du champ de données. L'état est indiqué par : 1 = ON ; 0 = OFF. Le lsb du premier octet de données contient la bobine à qui s'adresse la requête. Les autres bobines se suivent vers le caractère de poids fort de cet octet et de poids faible à poids fort dans les octets suivants.

Si la quantité de bobine renvoyée n'est pas un multiple de huit, les bits restants de l'octet de données final sont remplacés par des zéros (vers le caractère de poids fort de l'octet). Le champ de comptage des octets spécifie le nombre d'octets de données complets.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Nom du champ</strong></th><th><strong>Exemple (HEX)</strong></th></tr>
<tr><td>Adresse esclave</td><td>01 (adresse du variateur de fréquence)</td></tr>
<tr><td>Fonction</td><td>01 (lecture bobines)</td></tr>
<tr><td>Comptage d'octets</td><td>02 (2 octets de données)</td></tr>
<tr><td>Données (bobines 40-33)</td><td>07</td></tr>
<tr><td>Données (bobines 48-41)</td><td>06 (STW = 0607hex)</td></tr>
<tr><td>Contrôle d'erreur (CRC)</td><td>–</td></tr>
</table>
</div>

**Tableau 5.23 Réponse**

**AVIS!**

La réponse normale est un écho de la requête envoyé après que l'état de la bobine a été forcé.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Nom du champ</strong></th><th><strong>Exemple (HEX)</strong></th></tr>
<tr><td>Adresse esclave</td><td>01</td></tr>
<tr><td>Fonction</td><td>05</td></tr>
<tr><td>Forcer données niveau haut</td><td>FF</td></tr>
<tr><td>Forcer données niveau bas</td><td>00</td></tr>
<tr><td>Quantité bobines niveau haut</td><td>00</td></tr>
<tr><td>Quantité bobines niveau bas</td><td>01</td></tr>
<tr><td>Contrôle d'erreur (CRC)</td><td>–</td></tr>
</table>
</div>

**Tableau 5.25 Réponse**

### 5.10.3 Forcer/écrire bobines multiples (0F HEX)

#### Description

Cette fonction force chaque bobine d'une séquence de bobine sur ON ou sur OFF. Lors d'une diffusion générale, la fonction force les mêmes références de bobines dans tous les esclaves liés.

#### Requête

Le télégramme de requête spécifie de forcer les bobines 17 à 32 (consigne de vitesse).

**Les bobines et registres sont adressés explicitement avec un décalage de -1 dans Modbus. La bobine 33 est adressée comme bobine 32, par exemple.**

### 5.10.2 Forcer/écrire bobine unique (05 HEX)

#### Description

Cette fonction force la bobine sur ON ou sur OFF. Lors d'une diffusion générale, la fonction force les mêmes références de bobines dans tous les esclaves liés.

#### Requête

Le télégramme de requête spécifie de forcer la bobine 65 (contrôle d'écriture de paramètre). Les adresses des bobines partent de zéro, c.-à-d. que la bobine 65 est adressée comme étant la 64. Forcer données = 00 00HEX (OFF) ou FF 00HEX (ON).

<span id="page-70"></span>

**AVIS!**

**Les adresses des bobines partent de zéro, c.-à-d. que la bobine 17 est adressée comme étant la 16.**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Nom du champ</strong></th><th><strong>Exemple (HEX)</strong></th></tr>
<tr><td>Adresse esclave</td><td>01 (adresse du variateur de fréquence)</td></tr>
<tr><td>Fonction</td><td>0F (écriture bobines multiples)</td></tr>
<tr><td>Adresse bobine niveau haut</td><td>00</td></tr>
<tr><td>Adresse bobine niveau bas</td><td>10 (adresse bobine 17)</td></tr>
<tr><td>Quantité bobines niveau haut</td><td>00</td></tr>
<tr><td>Quantité bobines niveau bas</td><td>10 (16 bobines)</td></tr>
<tr><td>Comptage d'octets</td><td>02</td></tr>
<tr><td>Forcer données niveau haut (bobines 8–1)</td><td>20</td></tr>
<tr><td>Forcer données niveau bas (bobines 16–9)</td><td>00 (référence=2000 HEX)</td></tr>
<tr><td>Contrôle d'erreur (CRC)</td><td>–</td></tr>
</table>
</div>

**Tableau 5.26 Requête**

#### Réponse

La réponse normale renvoie l'adresse de l'esclave, le code de fonction, l'adresse de démarrage et la quantité de bobines forcées.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Nom du champ</strong></th><th><strong>Exemple (HEX)</strong></th></tr>
<tr><td>Adresse esclave</td><td>01 (adresse du variateur de fréquence)</td></tr>
<tr><td>Fonction</td><td>0F (écriture bobines multiples)</td></tr>
<tr><td>Adresse bobine niveau haut</td><td>00</td></tr>
<tr><td>Adresse bobine niveau bas</td><td>10 (adresse bobine 17)</td></tr>
<tr><td>Quantité bobines niveau haut</td><td>00</td></tr>
<tr><td>Quantité bobines niveau bas</td><td>10 (16 bobines)</td></tr>
<tr><td>Contrôle d'erreur (CRC)</td><td>–</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Nom du champ</strong></th><th><strong>Exemple (HEX)</strong></th></tr>
<tr><td>Adresse esclave</td><td>01</td></tr>
<tr><td>Fonction</td><td>03 (Lecture registres de maintien)</td></tr>
<tr><td>Adresse démarrage niveau haut</td><td>0B (adresse du registre 3029)</td></tr>
<tr><td>Adresse démarrage niveau bas</td><td>D5 (adresse du registre 3029)</td></tr>
<tr><td>Nb de points niveau haut</td><td>00</td></tr>
<tr><td>Nb de points niveau bas</td><td>02 - (le paramétre 3-03 Réf. max. comporte 32 bits, soit 2 registres)</td></tr>
<tr><td>Contrôle d'erreur (CRC)</td><td>–</td></tr>
</table>
</div>

**Tableau 5.28 Requête**

#### Réponse

Les données de registre du télégramme de réponse sont compressées en deux octets par registre, avec le contenu binaire justifié à droite dans chaque octet. Le premier octet de chaque registre contient les bits de poids fort et le second les bits de poids faible.

Exemple : Hex 000088B8 = 35,000 = 35 Hz.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Nom du champ</strong></th><th><strong>Exemple (HEX)</strong></th></tr>
<tr><td>Adresse esclave</td><td>01</td></tr>
<tr><td>Fonction</td><td>03</td></tr>
<tr><td>Comptage d'octets</td><td>04</td></tr>
<tr><td>Données niveau haut (registre 3030)</td><td>00</td></tr>
<tr><td>Données niveau bas (registre 3030)</td><td>16</td></tr>
<tr><td>Données niveau haut (registre 3031)</td><td>E3</td></tr>
<tr><td>Données niveau bas (registre 3031)</td><td>60</td></tr>
<tr><td>Contrôle d'erreur (CRC)</td><td>–</td></tr>
</table>
</div>

**Tableau 5.29 Réponse**

### 5.10.5 Prédéfinir registre unique (06 HEX)

**Tableau 5.27 Réponse**

#### Description

### 5.10.4 Lecture registres de maintien (03 HEX)

Cette fonction prédéfinit une valeur dans un registre de maintien unique.

#### Requête

#### Description

Cette fonction lit le contenu des registres de maintien dans l'esclave.

#### Requête

Le télégramme de requête spécifie le registre de démarrage et la quantité de registres à lire. Les adresses des registres partent de zéro, c.-à-d. que les registres 1–4 sont adressés comme étant les registres 0–3.

Le télégramme de requête spécifie la référence du registre à prédéfinir. Les adresses des registres partent de zéro, c.-àd. que le registre 1 est adressé comme 0.

Exemple : Écrire au paramétre 1-00 Mode Config., registre 1000

Exemple : lecture du paramétre 3-03 Réf. max., registre 03030.

<span id="page-71"></span>

|**Nom du champ**|**Exemple (HEX)**|
|---|---|
|Adresse esclave|01|
|Fonction|06|
|Adresse registres niveau haut|03 (adresse du registre 999)|
|Adresse registres niveau bas|E7 (adresse du registre 999)|
|Prédéfinir données niveau|00|
|haut||
|Prédéfinir données niveau bas|01|
|Contrôle d'erreur (CRC)|–|

**Tableau 5.30 Requête**

#### Réponse

La réponse normale est un écho de la requête, renvoyé après que le contenu du registre a été accepté.

|**Nom du champ**||**Exemple (HEX)**|
|---|---|---|
|Adresse esclave|01||
|Fonction|06||
|Adresse registres niveau haut|03||
|Adresse registres niveau bas|E7||
|Prédéfinir données niveau|00||
|haut|||
|Prédéfinir données niveau bas|01||
|Contrôle d'erreur (CRC)|–||

**Tableau 5.31 Réponse**

### 5.10.6 Prédéfinir registres multiples (10 HEX)

#### Description

Cette fonction prédéfinit des valeurs dans une séquence de registres de maintien.

#### Requête

Le télégramme de requête spécifie les références du registre à prédéfinir. Les adresses des registres partent de zéro, c.-à-d. que le registre 1 est adressé comme 0. Exemple de requête pour prédéfinir deux registres (paramétre 1-24 Courant moteur = 738 (7,38 A)) :

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Nom du champ</strong></th><th><strong>Exemple (HEX)</strong></th></tr>
<tr><td>Adresse esclave</td><td>01</td></tr>
<tr><td>Fonction</td><td>10</td></tr>
<tr><td>Adresse démarrage niveau haut</td><td>04</td></tr>
<tr><td>Adresse démarrage niveau bas</td><td>07</td></tr>
<tr><td>Nb de registres niveau haut</td><td>00</td></tr>
<tr><td>Nb de registres niveau bas</td><td>02</td></tr>
<tr><td>Comptage d'octets</td><td>04</td></tr>
<tr><td>Écriture données niveau haut (registre 4 : 1049)</td><td>00</td></tr>
<tr><td>Écriture données niveau bas (registre 4 : 1049)</td><td>00</td></tr>
<tr><td>Écriture données niveau haut (registre 4 : 1050)</td><td>02</td></tr>
<tr><td>Écriture données niveau bas (registre 4 : 1050)</td><td>E2</td></tr>
<tr><td>Contrôle d'erreur (CRC)</td><td>–</td></tr>
</table>
</div>

**Tableau 5.32 Requête**

#### Réponse

La réponse normale renvoie l'adresse de l'esclave, le code de fonction, l'adresse de démarrage et la quantité de registres prédéfinis.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Nom du champ</strong></th><th><strong>Exemple (HEX)</strong></th></tr>
<tr><td>Adresse esclave</td><td>01</td></tr>
<tr><td>Fonction</td><td>10</td></tr>
<tr><td>Adresse démarrage niveau haut</td><td>04</td></tr>
<tr><td>Adresse démarrage niveau bas</td><td>19</td></tr>
<tr><td>Nb de registres niveau haut</td><td>00</td></tr>
<tr><td>Nb de registres niveau bas</td><td>02</td></tr>
<tr><td>Contrôle d'erreur (CRC)</td><td>–</td></tr>
</table>
</div>

**Tableau 5.33 Réponse**

- 5.11 Profil de contrôle FC Danfoss

- 5.11.1 Mot de contrôle selon le profil FC (8-10 Protocole = Profil FC)

![](_img/p0071-22.png){width=302px}

*Illustration 5.13 Mot de contrôle selon le profil FC*

<span id="page-72"></span>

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
<tr><td>11</td><td>Relais 01 ouvert</td><td>Relais 01 actif</td></tr>
<tr><td>12</td><td>Relais 02 ouvert</td><td>Relais 02 actif</td></tr>
<tr><td>13</td><td>Conﬁguration des paramètres</td><td>Sélection lsb</td></tr>
<tr><td>15</td><td>Pas de fonction</td><td>Sens arrière</td></tr>
</table>
</div>

**Tableau 5.34 Mot de contrôle selon le profil FC**

#### Signification des bits de contrôle Bits 00/01

Utiliser les bits 00 et 01 pour choisir entre les quatre valeurs de référence préprogrammées au paramétre 3-10 Réf.prédéfinie selon le Tableau 5.35.

|**Valeur de**<br>**référence**<br>**programmée**|**Paramètre**|**Bit**<br>**01**|**Bit**<br>**00**|
|---|---|---|---|
|1|Paramétre 3-10 Réf.prédéfinie[0]|0|0|
|2|Paramétre 3-10 Réf.prédéfinie[1]|0|1|
|3|Paramétre 3-10 Réf.prédéfinie[2]|1|0|
|4|Paramétre 3-10 Réf.prédéfinie[3]|1|1|

**Tableau 5.35 Bits de contrôle**

**AVIS!**

**Dans le paramétre 8-56 Sélect. réf. par défaut, définir la liaison entre les bits 00/01 et la fonction correspondante des entrées digitales.**

#### Bit 02, Freinage CC

Bit 02 = 0 : entraîne le freinage CC et l'arrêt. Le courant de freinage et la durée sont définis aux

paramétre 2-01 Courant frein CC et paramétre 2-02 Temps frein CC.

Bit 02 = 1 : mène à la rampe.

#### Bit 03, Roue libre

Bit 03 = 0 : le variateur de fréquence lâche immédiatement le moteur (les transistors de sortie s'éteignent) et il s'arrête en roue libre.

Bit 03 = 1 : le variateur de fréquence lance le moteur si les autres conditions de démarrage sont remplies.

Dans le paramétre 8-50 Sélect.roue libre, définir la liaison entre le bit 03 et la fonction correspondante de l'entrée digitale.

#### Bit 04, Arrêt rapide

Bit 04 = 0 : entraîne la vitesse du moteur à suivre la rampe de décélération rapide jusqu'à l'arrêt (réglé au paramétre 3-81 Temps rampe arrêt rapide).

#### Bit 05, Maintien fréquence de sortie

Bit 05 = 0 : la fréquence de sortie actuelle (en Hz) est gelée. Modifier la fréquence de sortie gelée uniquement à l'aide des entrées digitales programmées sur [21] Accélération et [22] Décélération (paramétre 5-10 E.digit.born.18 à paramétre 5-13 E.digit.born.29).

**AVIS!**

**Si la fonction Gel sortie est active, le variateur de fréquence ne peut s'arrêter qu'en procédant de l'une des manières suivantes :**

- **Bit 03, arrêt en roue libre.**

- **Bit 02, freinage CC.**

- **Entrée digitale réglée sur [5] Frein NF-CC, [2] Lâchage ou [3] Roue libre NF (paramétre 5-10 E.digit.born.18 à paramétre 5-13 E.digit.born.29).**

#### Bit 06, Arrêt/marche rampe

Bit 06 = 0 : entraîne l'arrêt, la vitesse du moteur suit la rampe de décélération jusqu'à l'arrêt via le paramètre de rampe de décélération sélectionné.

Bit 06 = 1 : permet au variateur de fréquence de lancer le moteur si les autres conditions de démarrage sont remplies.

Dans le paramétre 8-53 Sélect.dém., définir la liaison entre le bit 06 Arrêt/marche et la fonction correspondante de l'entrée digitale.

#### Bit 07, Reset

Bit 07 = 0 : pas de reset.

Bit 07 = 1 : remet à zéro un état de défaut. Le reset est activé au début du signal, c'est-à-dire au passage de 0 logique à 1 logique.

#### Bit 08, Jogging

Bit 08 = 1 : le Paramétre 3-11 Fréq.Jog. [Hz] détermine la fréquence de sortie.

#### Bit 09, Choix de rampe 1/2

Bit 09 = 0 : la rampe 1 est active (paramétre 3-41 Temps d'accél. rampe 1 à paramétre 3-42 Temps décél. rampe 1). Bit 09 = 1 : la rampe 2 (paramétre 3-51 Temps d'accél. rampe 2 à paramétre 3-52 Temps décél. rampe 2) est active.

#### Bit 10, Données non valides/valides

Indique au variateur de fréquence dans quelle mesure le mot de contrôle doit être utilisé ou ignoré. Bit 10 = 0 : le mot de contrôle est ignoré.

Bit 10 = 1 : le mot de contrôle est utilisé. Cette fonction est pertinente car le télégramme contient toujours le mot de contrôle, indépendamment du type de télégramme.

<span id="page-73"></span>

Désactiver le mot de contrôle s'il ne doit pas être utilisé pour mettre à jour ou lire des paramètres.

#### Bit 11, Relais 01

Bit 11 = 0 : le relais n'est pas activé. Bit 11 = 1 : le relais 01 est activé si [36] Mot contrôle bit 11 est sélectionné au paramétre 5-40 Fonction relais.

#### Bit 12, Relais 02

Bit 12 = 0 : le relais 02 n'est pas activé. Bit 12 = 1 : le relais 02 est activé si [37] Mot contrôle bit 12 est sélectionné au paramétre 5-40 Fonction relais.

#### Bit 13, Sélection de process

Utiliser le bit 13 pour choisir entre les deux process selon le Tableau 5.36.

|**Configuration**<br>1|**Bit 13**<br>0|
|---|---|
|2|1|

**Tableau 5.36 Process de menu**

Cette fonction n'est possible que lorsque [9] Multi process est sélectionné au paramétre 0-10 Process actuel.

Utiliser le paramétre 8-55 Sélect.proc. pour définir la liaison entre le bit 13 et la fonction correspondante des entrées digitales.

#### Bit 15 Inverse

Bit 15 = 0 : pas d'inversion.

Bit 15 = 1 : Inversion. Dans le réglage par défaut, l'inversion est réglée sur Entrée dig. au paramétre 8-54 Sélect.Invers.. Le bit 15 n'implique une inversion qu'à condition d'avoir sélectionné [2] Digital et bus ou [3] Digital ou bus pour la communication série.

### 5.11.2 Mot d'état selon le profil FC (STW)

Régler le paramétre 8-30 Protocole sur [0] FC.

![](_img/p0073-19.png){width=306px}

*Illustration 5.14 Mot d'état*

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Bit = 0</strong></th><th><strong>Bit = 1</strong></th></tr>
<tr><td>00</td><td>Commande non prête</td><td>Commande prête</td></tr>
<tr><td>01</td><td>Variateur de fréquence non prêt</td><td>Variateur de fréquence prêt</td></tr>
<tr><td>02</td><td>Roue libre</td><td>Actif</td></tr>
<tr><td>03</td><td>Pas d'erreur</td><td>Arrêt</td></tr>
<tr><td>04</td><td>Pas d'erreur</td><td>Erreur (pas de déclen-chement)</td></tr>
<tr><td>05</td><td>Réservé</td><td>–</td></tr>
<tr><td>06</td><td>Pas d'erreur</td><td>Alarme verrouillée</td></tr>
<tr><td>07</td><td>Absence d'avertissement</td><td>Avertissement</td></tr>
<tr><td>08</td><td>Vitesse ≠ référence</td><td>Vitesse = référence</td></tr>
<tr><td>09</td><td>Commande locale</td><td>Contrôle par bus</td></tr>
<tr><td>10</td><td>Hors limite fréquence</td><td>Limite de fréquence OK</td></tr>
<tr><td>11</td><td>Inactif</td><td>Fonctionne</td></tr>
<tr><td>12</td><td>Variateur de fréquence OK</td><td>Arrêté, démarrage automatique</td></tr>
<tr><td>13</td><td>Tension OK</td><td>Tension dépassée</td></tr>
<tr><td>14</td><td>Couple OK</td><td>Couple dépassé</td></tr>
<tr><td>15</td><td>Temporisation OK</td><td>Temporisation dépassée</td></tr>
</table>
</div>

**Tableau 5.37 Mot d'état selon le profil FC**

#### Explication des bits d'état

#### Bit 00, Commande non prête/prête

Bit 00 = 0 : le variateur de fréquence disjoncte. Bit 00 = 1 : les commandes du variateur de fréquence sont prêtes mais le composant de puissance n'est pas forcément alimenté (en cas d'alimentation externe 24 V des commandes).

#### Bit 01, variateur de fréquence prêt

Bit 01 = 0 : le variateur de fréquence n'est pas prêt.

Bit 01 = 1 : le variateur de fréquence est prêt à fonctionner.

#### Bit 02, Arrêt roue libre

Bit 02 = 0 : le variateur de fréquence lâche le moteur. Bit 02 = 1 : le variateur de fréquence démarre le moteur à l'aide d'un ordre de démarrage.

#### Bit 03, Pas d'erreur/alarme

Bit 03 = 0 : le variateur de fréquence n'est pas en état de panne.

Bit 03 = 1 : le variateur de fréquence disjoncte. Pour rétablir le fonctionnement, appuyer sur [Reset].

#### Bit 04, Pas d'erreur/erreur (pas de déclenchement)

Bit 04 = 0 : le variateur de fréquence n'est pas en état de panne.

Bit 04 = 1 : le variateur de fréquence indique une erreur mais ne disjoncte pas.

#### Bit 05, Inutilisé

Le bit 05 du mot d'état n'est pas utilisé.

#### Bit 06, Pas d'erreur/alarme verrouillée

Bit 06 = 0 : le variateur de fréquence n'est pas en état de panne.

<span id="page-74"></span>

Bit 06 = 1 : le variateur de fréquence a disjoncté et est verrouillé.

#### Bit 07, Absence d'avertissement/avertissement

Bit 07 = 0 : Il n'y a pas d'avertissements. Bit 07 = 1 : un avertissement s'est produit.

#### Bit 08, référence/vitesse = référence

Bit 08 = 0 : le moteur tourne mais la vitesse actuelle est différente de la référence de vitesse réglée. Ceci peut par exemple être le cas au moment des accélérations et décélérations de rampe en cas d'arrêt/marche. Bit 08 = 1 : la vitesse du moteur est égale à la référence de vitesse réglée.

#### Bit 09, Commande locale/contrôle par bus

Bit 09 = 0 : [Off/Reset] est activé sur l'unité de commande ou [2] Local est sélectionné au paramétre 3-13 Type référence. Il n'est pas possible de commander le variateur de fréquence via la communication série. Bit 09 = 1 : il est possible de commander le variateur de fréquence via le bus de terrain/la communication série.

#### Bit 10, Hors limite fréquence

Bit 10 = 0 : la fréquence de sortie a atteint la valeur réglée au paramétre 4-12 Vitesse moteur limite basse [Hz] ou paramétre 4-14 Vitesse moteur limite haute [Hz]. Bit 10 = 1 : la fréquence de sortie figure dans les limites mentionnées.

#### Bit 11, Pas d'exploitation/exploitation

Bit 11 = 0 : le moteur ne fonctionne pas. Bit 11 = 1 : Le variateur de fréquence a un signal de démarrage sans roue libre.

#### Bit 12, Variateur de fréquence OK/arrêté, démarrage automatique

Bit 12 = 0 : le variateur de fréquence n'est pas soumis à une surtempérature temporaire.

Bit 12 = 1 : le variateur de fréquence s'arrête à cause d'une surtempérature mais l'unité ne disjoncte pas et poursuit son fonctionnement dès que la surtempérature revient à la normale.

#### Bit 13, Tension OK/limite dépassée

Bit 13 = 0 : absence d'avertissement de tension. Bit 13 = 1 : La tension CC dans le circuit intermédiaire du variateur de fréquence est trop basse ou trop élevée.

#### Bit 14, Couple OK/limite dépassée

Bit 14 = 0 : le courant du moteur est inférieur à la limite de courant sélectionnée au paramétre 4-18 Current Limit. Bit 14 = 1 : la limite de courant définie au paramétre 4-18 Current Limit est dépassée.

#### Bit 15, Temporisation OK/limite dépassée

Bit 15 = 0 : les temporisations de protection thermique du moteur et de protection thermique n'ont pas dépassé 100 %. Bit 15 = 1 : l'une des temporisations dépasse 100 %.

<span id="page-75"></span>

### 5.11.3 Valeur de référence de vitesse du bus

La vitesse de référence est transmise au variateur de fréquence par une valeur relative en %. La valeur est transmise sous forme d'un mot de 16 bits ; la valeur entière 16384 (4000 hexadécimal) correspond à 100 %. Les nombres négatifs sont exprimés en complément de 2. La fréquence de sortie réelle (MAV) est mise à l'échelle de la même façon que la référence du bus.

![](_img/p0075-05.png){width=305px}

**Illustration 5.15 Fréquence de sortie réelle (MAV)**

La référence et la MAV sont toujours mises à l'échelle de la façon suivante :

![](_img/p0075-08.png){width=638px}

*Illustration 5.16 Référence et MAV*

<span id="page-76"></span>
