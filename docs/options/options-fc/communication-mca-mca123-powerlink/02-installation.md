# 2 Installation

- 2.1 Installation

- 2.1.1 Installation de l'option dans le variateur de fréquence

Avant d'installer l'option, s'assurer que la révision du micrologiciel installé prend en charge l'option POWERLINK. Il faut au moins les versions suivantes du micrologiciel du variateur de fréquence :

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Version du micrologiciel de l'option POWERLINK</td><td>Version minimale du micrologiciel du variateur de fréquence</td></tr>
<tr><td rowspan="2">1.01</td><td>FC 301 6.72</td></tr>
<tr><td>FC 302 6.72</td></tr>
<tr><td rowspan="3">1.12</td><td>FC 301 6.81</td></tr>
<tr><td>FC 302 6.81</td></tr>
<tr><td>FCD 302 6.81</td></tr>
</table>
</div>

Tableau 2.1 Versions minimales du micrologiciel

Éléments nécessaires pour installer l'option bus dans le variateur de fréquence

![](_img/p0009-10.png){width=278px}

Illustration 2.1 Châssis adaptateur de l'option bus

- Options bus de terrain

- Châssis adaptateur de l'option bus pour la série FC. Ce châssis est plus profond que le châssis standard afin qu'il reste de la place en dessous pour l'option bus.

- Serre-câble (uniquement pour les protections A1 et A2)

![](_img/p0009-15.png){width=276px}

Illustration 2.2 Serre-câble pour protections A1 et A2

#### Instructions

1. Retirer le panneau LCP de la série FC.

2. Retirer le châssis situé en dessous et le mettre de côté.

3. Mettre l'option en place. Les connecteurs Ethernet doivent être tournés vers le haut.

4. Retirer la débouchure sur le châssis adaptateur de l'option bus.

<span id="page-10"></span>

5. Mettre en place le châssis adaptateur de l'option bus pour la série FC.

6. Remettre le LCP en place et attacher le câble.

**AVIS!**

Ne pas dénuder le câble Ethernet et le mettre à la terre via la plaque de serre-câble ! La mise à la terre du câble Ethernet blindé s'effectue via le connecteur RJ-45 sur l'option.

**AVIS!**

Après l'installation de l'option POWERLINK MCA 123, régler le par. 8-01 Type contrôle sur : [2] Mot Contr. seulement ou [0] Digital. et mot ctrl.

### 2.1.4 Comportement des voyants

L'option dispose de trois voyants bicolores qui permettent un diagnostic rapide et détaillé. Chacune des trois LED est reliée à une partie unique de l'option POWERLINK :

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Étiquette du voyant</td><td>Description</td></tr>
<tr><td>État/Erreur</td><td>L'état du module reflète l'activité sur l'esclave POWERLINK.</td></tr>
<tr><td>Port 1 Liaison/Collision</td><td>Le port 1 Liaison/Collision reflète l'activité sur le port 1 POWERLINK.</td></tr>
<tr><td>Port 2 Liaison/Collision</td><td>Le port 2 Liaison/Collision reflète l'activité sur le port 2 POWERLINK.</td></tr>
</table>
</div>

8-02 Source mot de contrôle sur : [3] Option A

Tableau 2.3 Voyants

### 2.1.2 Réseau

Il est important que les médias sélectionnés pour la transmission de données Ethernet soient conformes aux propriétés requises. Généralement, des câbles Cat 5e et 6 sont recommandés pour les applications industrielles. Les deux types sont disponibles en tant que paire torsadée non blindée et paire torsadée blindée. Habituellement, les câbles blindés sont recommandés pour l'utilisation dans des environnements industriels et avec des variateurs de fréquence.

Une longueur de câble maximale de 100 m est autorisée entre les périphériques du réseau.

![](_img/p0010-17.png){width=218px}

Illustration 2.3 Aperçu de l'option

### 2.1.3 Câbles POWERLINK

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Type de câble</td><td>Spécifications</td></tr>
<tr><td>Norme Ethernet</td><td>Norme Ethernet (conforme à la norme IEEE 802.3), 100Base-TX (FastEthernet)</td></tr>
<tr><td>Type de câble</td><td>S/FTP (paire torsadée blindée et écrantée, ISO (CEI 11801 ou EN 50173)), CAT 5e</td></tr>
<tr><td>Amortissement</td><td>23,2 dB (à 100 MHz et 100 m chacun)</td></tr>
<tr><td>Amortissement diaphonique</td><td>24 dB (à 100 MHz et 100 m chacun)</td></tr>
<tr><td>Affaiblissement de réflexion</td><td>10 dB (100 m chacun)</td></tr>
<tr><td>Impédance caracté-ristique</td><td>100 Ω</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Élémen t #</td><td>Description</td></tr>
<tr><td>1</td><td>Port 1 POWERLINK</td></tr>
<tr><td>2</td><td>Port 2 POWERLINK</td></tr>
<tr><td>3</td><td>État/Erreur</td></tr>
<tr><td>4</td><td>Port 1 Liaison/Collision</td></tr>
<tr><td>5</td><td>Port 2 Liaison/Collision</td></tr>
<tr><td>6</td><td>Commutateurs DIP pour l'identifiant du nœud</td></tr>
</table>
</div>

Tableau 2.4 Légende de l'Illustration 2.3

Tableau 2.2 Spécifications de câbles POWERLINK

<span id="page-11"></span>

#### LED S/E

![](_img/p0011-04.png){width=292px}

*Illustration 2.4 État LED S/E - Hors tension ou état*

*Illustration 2.5 État LED S/E - Clignotement vert (A)/rouge (B)*

*Illustration 2.6 État LED S/E - Scintillement vert*

*Illustration 2.7 État LED S/E - Vert continu*

*Illustration 2.8 État LED S/E - Rouge clignotant*

*Illustration 2.10 État LED S/E - Clignotement rouge (B)/vert (A)*

|Type de<br>cligno-|État de l'option POWERLINK|Description|
|---|---|---|
|tement de<br>la LED|||
|Hors|NMT_GS,|Pas de puissance|
|tension ou<br>état|NMT_GS_INITIALISATION,<br>NMT_CS_NOT_ACTIVE|fournie au<br>variateur ou initia-<br>lisation|
|Scintil-|Mode Ethernet de base|L'interface|
|lement vert||POWERLINK est en<br>mode Ethernet de<br>base|
|Vert continu||L'interface<br>POWERLINK est en<br>état opérationnel|
|Cligno-<br>tement vert|NMT_CS_Stopped|Le PLC est arrêté<br>le réseau|
|Cligno-|NMT_CS_PRE_OPERATIONAL_1|L'interface|
|tement vert<br>par groupes||POWERLINK est en<br>état 1 du mode|
|de un||préopérationnel|
|Cligno-<br>tement|NMT_CS_PRE_OPERATIONAL_1|Communication<br>avec le PLC|
|rouge/vert||perdue|
|Cligno-|NMT_CS_PRE_OPERATIONAL_2|L'interface|
|tement vert<br>par groupes||POWERLINK est en<br>état 2 du mode|
|de deux||préopérationnel|
|Cligno-|NMT_CS_READY_TO_OPERATE|L'interface|
|tement vert||POWERLINK est|
|par groupes|||
|de trois|||
|Cligno-|Commandement clignotante|Identification du|
|tement||nœud activée|
|jaune||depuis le MCT10|

Tableau 2.5 Éclairage de la LED S/E

Illustration 2.11 État LED S/E - Clignotement vert par groupes de deux Illustration 2.12 État LED S/E - Clignotement vert par groupes de trois

Illustration 2.13 État LED S/E - Clignotement jaune

<span id="page-12"></span>

#### LED L/C

![](_img/p0012-04.png){width=292px}

*Illustration 2.14 État de la LED L/C - Hors tension ou abs. de*

*Illustration 2.15 État de la LED L/C - Liaison*

*Illustration 2.16 État de la LED L/C - Mise sous tension Vert (A)/*

*Illustration 2.17 État de la LED L/C - Collision Rouge (B)/vert (A)*

![](_img/p0012-05.png){width=259px}

*Illustration 2.18 État de la LED L/C - Clignotement jaune*

![](_img/p0012-06.png){width=311px}

Tableau 2.6 Éclairage de la LED L/C

<span id="page-13"></span>

### 2.1.5 Topologie

Le module POWERLINK présente un nœud contrôlé par POWERLINK intégré et un concentrateur à deux ports. Ce module permet de raccorder plusieurs options POWERLINK dans une topologie en ligne. Si plus de huit variateurs de fréquence sont montés en ligne, il faut prêter particulièrement attention au minutage dans le réseau.

Dans un système POWERLINK, il est important que la connexion soit effectuée correctement.

Illustration 2.19 Topologie en ligne

Veiller à suivre les règles de conception suivantes :

1. Ne connecter aucun dispositif non POWERLINK (p. ex. un ordinateur) à un port libre afin d'éviter tout dysfonctionnement de l'ensemble du réseau POWERLINK.

2. Dans une topologie en ligne, alimenter tous les variateurs de fréquence soit sur le secteur, soit par une carte d'option 24 V CC, pour que le contrôleur esclave POWERLINK intégré fonctionne.

3. Les précautions CEM suivantes sont recommandées pour assurer un fonctionnement sans interférence de l'Ethernet. Il est essentiel de manipuler correctement le blindage du câble du moteur pour garantir la performance globale du système. En cas de non-respect de ces règles, cela

entraîne la perte du contrôle et le dysfonctionnement du système. Le câble de communication Ethernet doit être maintenu à l'écart des câbles de moteur et de résistance de freinage afin d'éviter une nuisance réciproque des bruits liés aux hautes fréquences. Normalement, une distance minimale de 200 mm (8 pouces) est suffisante, mais il est recommandé de maintenir la plus grande distance possible entre les câbles, notamment en cas d'installation de câbles en parallèle sur de grandes distances, ou si des variateurs de fréquence de plus grande puissance sont installés. Pour plus d'informations, consulter la norme CEI 61000-5-2:1997.

4. Si le câble Ethernet doit croiser un câble de moteur et de résistance de freinage, il doit le faire suivant un angle de 90°.

<span id="page-14"></span>

5. Toujours observer les réglementations nationales et locales en vigueur, par exemple à l'égard de la protection par mise à la terre.

### 2.1.6 Précautions CEM

Les précautions CEM suivantes sont recommandées pour assurer un fonctionnement sans interférence de l'Ethernet. Des informations complémentaires relatives à la CEM sont disponibles dans le Manuel de configuration du Variateur VLT<sup>®</sup> AutomationDrive.

**AVIS!**

Il est essentiel de manipuler correctement le blindage du câble du moteur pour garantir la performance globale du système. En cas de non-respect de ces règles,cela pourrait entraîner la perte du contrôle et le dysfonctionnement du système.

![](_img/p0014-08.png){width=283px}

Illustration 2.20 Croisement correct du câble Ethernet

<span id="page-15"></span>
