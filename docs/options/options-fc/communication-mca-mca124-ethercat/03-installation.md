# 3 Installation

### 3.1.1 Installation de l'option dans le variateur de fréquence

Éléments nécessaires pour installer une option bus dans le variateur de fréquence :

- Option bus

- Châssis adaptateur de l'option bus pour FC 300. Ce châssis est plus profond que le châssis standard afin qu'il reste de la place en dessous pour l'option bus.

- Serre-câble (uniquement pour les protections A1 et A2)

![](_img/p0007-09.png){width=276px}

![](_img/p0007-10.png){width=276px}

Illustration 3.2

Instructions:

1. Retirer le panneau LCP du FC 300.

2. Retirer le châssis situé en dessous et le mettre de côté.

3. Mettre l'option en place. Les connecteurs Ethernet doivent être tournés vers le haut.

4. Retirer les deux débouchures sur le châssis adaptateur de l'option bus.

5. Mettre en place le châssis adaptateur de l'option bus pour FC 300.

6. Remettre le LCP en place et attacher le câble.

**REMARQUE!**

Ne pas dénuder le câble Ethernet et le mettre à la terre via la plaque de serre-câble ! La mise à la terre du câble Ethernet blindé s'effectue via le connecteur RJ-45 sur l'option.

Illustration 3.1

**REMARQUE!**

Après l'installation de l'option EtherCAT MCA 124, régler les par. 8-01 Type contrôle et 8-02 Source mot de contrôle comme suit :

- 8-01 Type contrôle: [2] Mot contr. seulement ou [0] Digital. et mot ctrl.

- 8-02 Source mot de contrôle : [3] Option A

### 3.1.2 Réseau

Il est d'importance capitale que les supports choisis pour la transmission de données Ethernet soient adaptés. Généralement, des câbles Cat 5e et 6 sont recommandés pour les applications industrielles. Les deux types sont disponibles en tant que paire torsadée non blindée et paire torsadée blindée. Habituellement, les câbles blindés sont

<span id="page-8"></span>

recommandés pour l'utilisation dans des environnements industriels et avec des variateurs de fréquence.

Une longueur de câble maximale de 100 m est autorisée entre les commutateurs.

### 3.1.3 Câbles EtherCAT

|Type de câble|Spécifications||EtherCAT In|Port|EtherCAT Out Port<br>.10|||
|---|---|---|---|---|---|---|---|
|Ethernet standard|Ethernet standard (conforme à la<br>norme IEEE 802.3), 100Base-TX<br>(FastEthernet)||||||130BC176|
|Type de câbleS/FTP (paire torsadée blindée et||||||||
||écrantée, ISO (CEI 11801 ou EN 50173)),<br>CAT 5e|||||||
|Amortissement|23,2 dB (à 100 MHz et 100 m chacun)|||N<br>I||T<br>U<br>O||
|Amortissement<br>diaphonique|24 dB (à 100 MHz et 100 m chacun)|Status LED<br>Link/Activity<br>||STATUS<br>Link/Act IN|MCA124<br>EtherCAT|Option A<br>130B5546||
|Affaiblissement de|10 dB (100 m chacun)|LEDs||Link/Act OUT|MAC 00-1B-|08-00-00-00||
|réflexion||||SW. ver.  xx.xx|(TM ver. X.xx)|||
|Impédance caracté-|100Ω|||||||
|ristique||||||||

Illustration 3.3 Vue d'ensemble de l'option

Tableau 3.1 Spécifications de câbles EtherCAT

### 3.1.4 Comportement des voyants

L'option dispose de trois voyants bicolores qui permettent un diagnostic rapide et détaillé. Les trois LED sont chacune reliée à une partie unique de l'option EtherCAT :

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Nom du voyant</td><td>Description</td></tr>
<tr><td>Status</td><td>Module Status, l'état du module, reflète l'activité sur l'esclave EtherCAT</td></tr>
<tr><td>Link/Act In</td><td>Link/status In, liaison/état d'entrée, reflète l'activité sur le port d'entrée</td></tr>
<tr><td>Link/Act Out</td><td>Link/status In, liaison/état d'entrée, reflète l'activité sur le port de sortie</td></tr>
</table>
</div>

Tableau 3.2

|Hors tension ou état initial|
|---|
|État avant fct|
|État fct sécurité|
|État fct|
|État initial err.|
|Abs. de liaison au port d'entrée|

Tableau 3.3 Indication de la LED d'état

<span id="page-9"></span>

|Hors tension ou abs. de liaison|
|---|
|Lien|
|Liaison active|

Tableau 3.4 Led de liaison/act.

![](_img/p0009-04.png){width=18px}

![](_img/p0009-05.png){width=6px}

Illustration 3.4

Vert

Rouge

<span id="page-10"></span>

### 3.1.5 Topologie

Le module EtherCAT comporte un contrôleur esclave EtherCAT intégré et dispose donc de deux connecteurs RJ-45 Ethernet. Ce module permet de raccorder plusieurs options EtherCAT dans une topologie en ligne.

Les deux ports ne sont pas identiques, il est donc important de raccorder le port gauche supérieur au port d'entrée de l'appareil. Prendre les mêmes précautions pour

![](_img/p0010-06.png){width=216px}

raccorder le port droit (port de sortie) au port d'entrée de l'appareil suivant.

**REMARQUE!**

Ne connecter aucun appareil qui n'est pas de type EtherCAT au dernier port car cela pourrait causer le dysfonctionnement de l'ensemble du réseau EtherCAT.

Illustration 3.6 Topologie en ligne

**REMARQUE!**

Dans une topologie en ligne, tous les variateurs de fréquence doivent être alimentés, soit sur le secteur, soit par leurs cartes d'option 24 V CC, pour que le contrôleur esclave EtherCAT intégré fonctionne.

Le montage de variateurs de fréquence de différentes puissances dans une topologie en ligne peut entraîner un comportement de mise hors tension indésirable lors de l'utilisation d'une temporisation du mot de contrôle (par. 8-02 Source mot de contrôle à8-06 Reset dépas. temps). Monter en premier les variateurs de fréquence avec le temps de décharge le plus long dans la topologie en ligne.

### 3.1.6 Précautions CEM

Les précautions CEM suivantes sont recommandées pour assurer un fonctionnement sans interférence de l'Ethernet. Des informations complémentaires relatives à la CEM sont disponibles dans le Manuel de configuration de la gamme VLT AutomationDrive, MG33BXYY.

<span id="page-11"></span>

**REMARQUE!**

Il est essentiel de manipuler correctement le blindage du câble du moteur pour garantir la performance globale du système. En cas de non-respect de ces règles, cela pourrait entraîner la perte du contrôle et le dysfonctionnement du système.

**REMARQUE!**

Toujours observer les réglementations nationales et locales en vigueur, par exemple à l'égard de la protection par mise à la terre.

Le câble de communication Ethernet doit être maintenu à l'écart des câbles de moteur et de résistance de freinage afin d'éviter une nuisance réciproque des bruits liés aux hautes fréquences. Normalement, une distance de 200 mm (8 pouces) est suffisante, mais il est recommandé de maintenir la plus grande distance possible, notamment en cas d'installation de câbles en parallèle sur de grandes distances. Si le câble Ethernet doit croiser un câble de moteur et de résistance de freinage, il doit le faire suivant un angle de 90°.

![](_img/p0011-08.png){width=283px}

<span id="page-12"></span>
