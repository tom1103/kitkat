# 3 Sélection

## 3.1 Options et accessoires

Danfoss propose une vaste gamme d'options et d'accessoires pour les variateurs de fréquence.

### 3.1.1 Installation des modules d'option à l'emplacement B

Couper l'alimentation du variateur de fréquence.

Pour les protections de types A2 et A3 :

1. Retirer le LCP, la protection borniers et le châssis du LCP du variateur de fréquence.

2. Installer la carte de l'option MCB 1xx dans l'emplacement B.

3. Brancher les câbles de commande et les placer sur les étriers fournis. Enlever la débouchure sur le châssis étendu du LCP livré dans le kit de l'option, de manière à monter l'option sous le châssis étendu du LCP.

4. Remonter le châssis du LCP et la protection borniers.

5. Remonter le LCP ou le couvercle aveugle du châssis du LCP.

6. Remettre le variateur de fréquence sous tension.

7. Régler les fonctions d'entrée/sortie dans les paramètres correspondants, comme indiqué dans le paragraphe chapitre 9.2 Spécifications générales.

Pour les protections de types B1, B2, C1 et C2 :

![](_img/p0061-17.png){width=271px}

**Illustration 3.1 Protections de types A2, A3 et B3.**

![](_img/p0061-19.png){width=307px}

**Illustration 3.2 Protections de types A5, B1, B2, B4, C1, C2, C3 et C4**

1. Retirer le LCP et son support.

2. Installer la carte de l'option MCB 1xx dans l'emplacement B.

3. Brancher les câbles de commande et les placer sur les étriers fournis.

- 3.1.2 Module d'E/S à usage général MCB 101

Le MCB 101 sert d'extension du nombre d'entrées et sorties digitales et analogiques du variateur de fréquence.

4. Remonter le support.

5. Remonter le LCP.

Le MCB 101 doit être monté à l'emplacement B du variateur de fréquence. Contenu :

- Module d'option MCB 101

- Châssis du LCP étendu

- Protection borniers

<span id="page-62"></span>

![](_img/p0062-03.png){width=225px}

**Illustration 3.3**

#### Isolation galvanique dans le MCB 101

Les entrées digitales et analogiques sont isolées galvaniquement des autres entrées et sorties du MCB 101 et de la carte de commande du variateur de fréquence. Les sorties digitales et analogiques du MCB 101 sont isolées galvaniquement des autres entrées et sorties du MCB 101, mais pas de celles de la carte de commande du variateur de fréquence.

Si les entrées digitales 7, 8 ou 9 doivent être activées à l'aide d'une alimentation interne de 24 V (borne 9), la connexion entre les bornes 1 et 5, représentée sur l'Illustration 3.4, doit être effectuée.

![](_img/p0062-08.png){width=268px}

**Illustration 3.4 Schéma de principe**

<span id="page-63"></span>

### 3.1.3 Entrées digitales - borne X30/1-4

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Nombre d'entrées digitales</td><td>Niveau de tension</td><td>Niveaux de tension</td><td>Tolérance</td><td>Impédance d'entrée max.</td></tr>
<tr><td>3</td><td>0-24 V CC</td><td>Type PNP :<br>Commun = 0 V<br>Niveau logique 0 : entrée &lt; 5 V CC Niveau logique 0 : entrée &gt; 10 V CC<br>Type NPN :<br>Commun = 24 V<br>Niveau logique 0 : entrée &gt; 19 V CC Niveau logique 0 : entrée &lt; 14 V CC</td><td>±28 V continu<br>±37 V en 10 s minimum</td><td>Environ 5 kΩ</td></tr>
</table>
</div>

**Tableau 3.1 Paramètres de configuration : 5-16, 5-17 et 5-18**

### 3.1.4 Entrées de tension analogiques - borne X30/10-12

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Nombre d'entrées de tension analogiques</td><td>Signal d'entrée standardisé</td><td>Tolérance</td><td>Résolution</td><td>Impédance d'entrée max.</td></tr>
<tr><td>2</td><td>0-10 V CC</td><td>±20 V continu</td><td>10 bits</td><td>Environ 5 kΩ</td></tr>
</table>
</div>

**Tableau 3.2 Paramètres de configuration : 6-3*, 6-4* et 16-76**

### 3.1.5 Sorties digitales - borne X30/5-7

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Nombre de sorties digitales</td><td>Niveau de sortie</td><td>Tolérance</td><td>Impédance max.</td></tr>
<tr><td>2</td><td>0 ou 2 V CC</td><td>± 4 V</td><td>≥ 600 Ω</td></tr>
</table>
</div>

**Tableau 3.3 Paramètres de configuration : 5-32 et 5-33**

### 3.1.6 Sorties analogiques - borne X30/5+8

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Nombre de sorties analogiques</td><td>Niveau du signal de sortie</td><td>Tolérance</td><td>Impédance max.</td></tr>
<tr><td>1</td><td>0/4-20 mA</td><td>±0,1 mA</td><td>&lt; 500 Ω</td></tr>
</table>
</div>

**Tableau 3.4 Paramètres de configuration : 6-6* et 16-77**

### 3.1.7 Option de relais MCB 105

L'option MCB 105 comprend 3 contacts d'interrupteur unipolaire bidirectionnel et doit être installée dans l'emplacement de l'option B.

|Données électriques :||
|---|---|
|Charge max. sur les bornes(CA-1)<sup>1)</sup> (charge résistive)|240 V CA 2 A|
|Charge max. sur les bornes(CA-15)<sup>1)</sup> (charge inductive à cosφ0,4)|240 V CA 0,2 A|
|Charge max. sur les bornes(CC-1)<sup>1)</sup> (charge résistive)|24 V CC 1 A|
|Charge max. sur les bornes(CC-13)<sup>1)</sup> (charge inductive)|24 V CC 0,1 A|
|Charge min. sur les bornes(CC)|5 V 10 mA|
|Vitesse de commutation max. à charge nominale/min.|6 min<sup>-1</sup>/20 s<sup>-1</sup>|

1) CEI 947 parties 4 et 5

<span id="page-64"></span>

Lorsque le kit d'option relais est commandé séparément, il comprend :

- Module de relais MCB 105

- Châssis du LCP étendu et protection borniers plus grande

- Étiquette permettant de recouvrir l'accès aux commutateurs S201, S202 et S801

- Étriers de fixation des câbles au module relais

![](_img/p0064-08.png){width=265px}

![](_img/p0064-09.png){width=194px}

*Illustration 3.5 Option de relais MCB 105*

![](_img/p0064-10.png){width=241px}

- **ATTENTION 1) IMPORTANT ! L'étiquette DOIT être placée sur le châssis du LCP, comme illustré (approbation UL).**

**Tableau 3.5 Légende de l'Illustration 3.5 et de l'Illustration 3.6**

![](_img/p0064-13.png){width=100px}

![](_img/p0064-14.png){width=364px}

![](_img/p0064-15.png){width=175px}

*Illustration 3.6  Kit d'option de relais*

<span id="page-65"></span>

**AVERTISSEMENT**

#### Avertissement alimentation double

Ajout de l'option MCB 105 :

- Voir les instructions de montage au début du chapitre Options et accessoires.

- Couper l'alimentation des connexions sous tension sur les bornes de relais.

- Ne pas mélanger éléments sous tension et signaux de commande (PELV).

- Sélectionner les fonctions de relais aux par. 5-40 Fonction relais [6-8], 5-41 Relais, retard ON [6-8] et 5-42 Relais, retard OFF [6-8].

**AVIS!**

**L'indice [6] est le relais 7, l'indice [7] est le relais 8 et l'indice [8] est le relais 9.**

![](_img/p0065-12.png){width=184px}

**Illustration 3.7 Relais 7, Relais 8 et Relais 9**

![](_img/p0065-14.png){width=308px}

*Illustration 3.9 Connexion*

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>1</td><td>NF</td></tr>
<tr><td>2</td><td>Pièce sous tension</td></tr>
<tr><td>3</td><td>PELV</td></tr>
</table>
</div>

**Tableau 3.6 Légende de l'Illustration 3.9**

![](_img/p0065-17.png){width=135px}

*Illustration 3.8 Installation*

![](_img/p0065-18.png){width=109px}

![](_img/p0065-19.png){width=6px}

**AVERTISSEMENT**

**Ne pas mélanger éléments basse tension et systèmes PELV. Au moindre défaut, il peut s'avérer dangereux de toucher le système entier, au point de causer des blessures graves, voire le décès.**

### 3.1.8 Option de secours 24 V MCB 107 (option D)

Alimentation 24 V CC externe

Une alimentation 24 V CC externe peut être installée pour servir d'alimentation basse tension pour la carte de commande et toute carte d'option installée. Cela permet au LCP (y compris réglages des paramètres) et aux réseaux de terrain de fonctionner pleinement sans raccordement au secteur.

<span id="page-66"></span>

#### Sélection

#### Manuel de configuration

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Plage de tension d'entrée</td><td>24 V CC ±15 % (max. 37 V en 10 s)</td></tr>
<tr><td>Courant d'entrée max.</td><td>2,2 A</td></tr>
<tr><td>Courant d'entrée moyen pour le variateur de fréquence</td><td>0,9 A</td></tr>
<tr><td>Longueur max. du câble</td><td>75 m</td></tr>
<tr><td>Charge capacitive d'entrée</td><td>&lt; 10 uF</td></tr>
<tr><td>Retard mise sous tension</td><td>&lt; 0,6 s</td></tr>
</table>
</div>

**Tableau 3.7 Spécification de l'alimentation 24 V CC externe**

Les entrées sont protégées.

Numéros des bornes :

- Borne 35 : - alimentation 24 V CC externe.

- Borne 36 : + alimentation 24 V CC externe

Procéder comme suit :

1. Retirer le LCP ou le couvercle aveugle.

2. Retirer la protection borniers.

3. Retirer la plaque de connexion à la terre et le couvercle plastique en dessous.

4. Insérer l'option d'alimentation de secours 24 V CC externe dans l'emplacement prévu à cet effet.

![](_img/p0066-14.png){width=305px}

![](_img/p0066-15.png){width=284px}

5. Monter la plaque de connexion à la terre.

6. Fixer la protection borniers et le LCP ou le couvercle aveugle.

Quand l'option de secours 24 V MCB 107 alimente le circuit de commande, l'alimentation interne 24 V est automatiquement déconnectée.

![](_img/p0066-19.png){width=308px}

### 3.1.9 Option d'E/S analogiques MCB 109

La carte d'E/S analogique doit être utilisée, entre autres, pour :

- Fournir une batterie de secours de la fonction d'horloge de la carte de commande.

- Servir d'extension générale d'une sélection d'E/S analogiques disponibles sur la carte de commande, p. ex. pour le contrôle de pression multi-zone avec 3 transmetteurs de pression

- Transformer le variateur de fréquence en bloc d'E/S décentralisé prenant en charge les systèmes de gestion des immeubles avec des entrées pour les capteurs et des sorties pour contrôler les actionneurs de clapets et vannes

- Prendre en charge les régulateurs PID étendus avec des E/S pour les entrées de consigne, des entrées de transmetteurs/capteurs et des sorties pour les actionneurs.

<span id="page-67"></span>

![](_img/p0067-03.png){width=266px}

**Illustration 3.12 Schéma de principe des E/S analogiques montées sur le variateur de fréquence.**

#### Configuration des E/S analogiques

3 entrées analogiques, capables de gérer ce qui suit :

- 0-10 V CC

#### Ou

- 0-20 mA (entrée de tension 0-10 V) en montant une résistance de 510 Ω entre les bornes (voir **AVIS** )

- 4-20 mA (entrée de tension 2-10 V) en montant une résistance de 510 Ω entre les bornes (voir **AVIS** )

- Capteur de température Ni1000 de 1 000 Ω à 0 °C. Spécifications selon DIN 43760

- Capteur de température Pt1000 de 1 000 Ω à 0 °C. Spécifications selon CEI 60751

3 sorties analogiques fournissant 0-10 V CC.

**AVIS!**

**Noter les valeurs disponibles au sein des différents groupes standard de résistances :**

**E12 : la valeur standard la plus proche est 470** Ω **, ce qui crée une entrée de 449,9** Ω **et 8,997 V. E24 : la valeur standard la plus proche est 510** Ω **, ce qui crée une entrée de 486,4** Ω **et 9,728 V. E48 : la valeur standard la plus proche est 511** Ω **, ce qui crée une entrée de 487,3** Ω **et 9,746 V. E96 : la valeur standard la plus proche est 523** Ω **, ce qui crée une entrée de 498,2** Ω **et 9,964 V.**

**Entrées analogiques - borne X42/1-6** Groupe de paramètres : 18-3*. Voir aussi le Guide de programmation du VLT<sup>®</sup> HVAC Drive.

Groupes de paramètres pour la configuration : 26-0*, 26-1*, 26-2* et 26-3*. Voir aussi le Guide de programmation du VLT<sup>®</sup> HVAC Drive.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>3 entrées analogiques</strong></td><td>Utilisées comme entrée de capteur de température</td><td>Utilisées comme entrées de tension</td></tr>
<tr><td><strong>Plage de fonctionnement</strong></td><td>-50 à +150 °C</td><td>0-10 V CC</td></tr>
<tr><td><strong>Résolution</strong></td><td>11 bits</td><td>10 bits</td></tr>
<tr><td><strong>Précision</strong></td><td>-50 °C<br>±1 Kelvin<br>+150 °C<br>±2 Kelvin</td><td>0,2 % de l'échelle totale à la température cal.</td></tr>
<tr><td><strong>Échantillonnage</strong></td><td>3 Hz</td><td>2,4 Hz</td></tr>
<tr><td><strong>Charge max.</strong></td><td>-</td><td>±20 V continu</td></tr>
<tr><td><strong>Impédance</strong></td><td>-</td><td>Environ 5 kΩ</td></tr>
</table>
</div>

**Tableau 3.8 Entrées analogiques - borne X42/1-6**

Lorsqu'elles sont utilisées pour la tension, les entrées analogiques peuvent être mises à l'échelle via les paramètres de chaque entrée.

Lorsque les entrées analogiques sont utilisées comme capteur de température, leur mise à l'échelle est préréglée au niveau de signal nécessaire pour une plage de température spécifiée.

Lorsque les entrées analogiques sont utilisées comme capteurs de température, il est possible de lire la valeur du signal de retour en °C et °F.

En cas de fonctionnement avec des capteurs de température, la longueur de câble maximale pour raccorder les capteurs est de 80 m de fils non blindés/non torsadés.

#### Sorties analogiques - borne X42/7-12

Groupe de paramètres : 18-3*. Voir aussi le Guide de programmation du VLT<sup>®</sup> HVAC Drive. Groupes de paramètres pour la configuration : 26-4*, 26-5* et 26-6*. Voir aussi le Guide de programmation du VLT<sup>®</sup> HVAC Drive.

<span id="page-68"></span>

![](_img/p0068-03.png){width=311px}

**Tableau 3.9 Sorties analogiques - borne X42/7-12**

Les sorties analogiques peuvent être mises à l'échelle via les paramètres de chaque sortie.

La fonction attribuée est sélectionnée via un paramètre et offre les mêmes options que les sorties analogiques de la carte de commande.

Pour une description plus détaillée des paramètres, se reporter au Guide de programmation du VLT<sup>®</sup> HVAC Drive.

#### Horloge en temps réel (RTC) avec alimentation de secours

Le format de date de la RTC comporte année, mois, date, heure, minutes et jour de la semaine.

La précision de l'horloge est supérieure à ±20 ppm à 25 °C.

La batterie de secours intégrée au lithium dure en moyenne 10 ans minimum, lorsque le variateur de fréquence fonctionne à une température ambiante de 40 °C. Si la batterie de secours tombe en panne, l'option d'E/S analogiques doit être échangée.

X44/1 et X44/2 sont les entrées de thermistance. X44/12 active l'absence sûre du couple du variateur de fréquence (borne 37) si les valeurs de thermistance le rendent nécessaires et X44/10 informe le variateur de fréquence que la demande d'absence sûre du couple provient du MCB 112 afin d'assurer une gestion adaptée des alarmes. Un des paramètres des entrées digitales (ou l'entrée digitale d'une option montée) doit être réglé sur [80] Carte PTC 1 afin d'utiliser l'information provenant de X44/10. Configurer le par. 5-19 Arrêt de sécurité borne 37 sur la fonctionnalité Absence sûre du couple souhaitée (alarme d'arrêt de sécurité par défaut).

![](_img/p0068-13.png){width=276px}

![](_img/p0068-14.png){width=8px}

**Illustration 3.13 Installation de MCB 112**

### 3.1.10 Carte thermistance PTC MCB 112

L'option MCB 112 permet la surveillance de la température d'un moteur électrique via une entrée thermistance PTC isolée galvaniquement. C'est une option B pour le variateur de fréquence avec absence sûre du couple.

Pour obtenir des informations sur le montage et l'installation de l'option, se reporter au chapitre chapitre 3.1.1 Installation des modules d'option à l'emplacement B. Voir également le chapitre chapitre 7 Exemples d'applications pour connaître les différentes possibilités.

#### Certification ATEX avec FC 102

Le MCB 112 a été certifié ATEX, ce qui signifie que le variateur de fréquence avec MCB 112 peut être utilisé avec des moteurs dans des atmosphères potentiellement explosives. Voir le Manuel d'utilisation du MCB 112 pour plus d'informations.

![](_img/p0068-21.png){width=156px}

**Illustration 3.14 ATmosphère EXplosive (ATEX)**

<span id="page-69"></span>

#### Données électriques

|Connexion de résistance||
|---|---|
|PTC conforme à DIN 44081 et DIN 44082||
|Chiffre|1 à 6 résistances en série|
|Valeur de fermeture|3,3Ω.... 3,65Ω... 3,85Ω|
|Valeur de reset|1,7Ω.... 1,8Ω... 1,95Ω|
|Tolérance de déclenchement|±6°C|
|Résistance collective de la boucle du capteur|< 1,65Ω|
|Tension de la borne|≤2,5 Vpour R≤3,65Ω, ≤9 Vpour R =∞|
|Courant du capteur|≤1 mA|
|Court-circuit|20Ω ≤R≤40Ω|
|Puissance consommée|60 mA|
|Conditions de test||
|EN 60 947-8||
|Mesure de résistance aux surtensions|6 000 V|
|Catégorie de surtension|III|
|Degré depollution|2|
|Mesure d'isolation de tension Vbis|690 V|
|Isolationgalvanique fiablejusqu'à Vi|500 V|
|Température ambianteperm.|-20°C ... +60°C|
||EN 60068-2-1 Chaleur sèche|
|Humidité|5-95 %, pas de condensation autorisée|
|Résistance CEM|EN61000-6-2|
|Émissions CEM|EN61000-6-4|
|Résistance aux vibrations|10 ... 1 000 Hz 1,14g|
|Résistance aux chocs|50g|
|Valeurs du système de sécurité||
|EN 61508pour Tu = 75°C continu||
|SIL|2pour cycle de maintenance de 2 ans|
||1pour cycle de maintenance de 3 ans|
|HFT|0|
|PFD(pour test fonctionnel annuel)|4,10 *10<sup>-3</sup>|
|SFF|78%|
|λs+λDD|8494 FIT|
|λDU|934 FIT|
|Référence 130B1137||

### 3.1.11 Option d'entrée du capteur MCB 114

La carte d'option d'entrée du capteur MCB 114 peut être utilisée pour :

- Servir d'entrée de capteur pour les transmetteurs thermiques PT100 et PT1000 afin de surveiller les températures des paliers.

- Servir d'extension générale de sorties analogiques avec une entrée supplémentaire pour le contrôle de zones multiples ou les mesures de pression différentielle.

- Prendre en charge les régulateurs PID étendus avec des E/S pour les entrées de points de consigne, de transmetteurs/capteurs.

<span id="page-70"></span>

Les moteurs typiques, conçus avec des capteurs de température pour la protection des paliers contre la surcharge, sont équipés de trois capteurs de température PT100/PT1000 : un à l'avant, un dans le palier à l'arrière et un dans les bobines du moteur. L'option d'entrée du capteur MCB 114 prend en charge des capteurs à 2 ou 3 fils avec des températures limites individuelles pour les sous/sur-températures. Le type de capteur (PT100 ou PT1000) est détecté automatiquement lors de la mise sous tension.

L'option peut générer une alarme si la température mesurée est en dessous de la limite inférieure ou au-dessus de la limite supérieure spécifiées par l'utilisateur. La température individuelle mesurée à chaque entrée de capteur peut s'afficher sur l'écran ou dans les paramètres d'affichage. En présence d'une alarme, les relais ou les sorties digitales peuvent être programmés pour être actifs au niveau haut en sélectionnant [21] Avertis.thermiq. dans le groupe de paramètres 5-**.

Une condition de panne est associée à un numéro commun d'avertissement/alarme. Il s'agit ici de l'alarme/avertissement 20, Erreur entrée temp. Toute sortie disponible peut être programmée pour être active en cas d'avertissement ou d'alarme.

#### 3.1.11.1 Numéros de code de commande et pièces livrées

N° de code version standard : 130B1172. N° de code version tropicalisée : 130B1272.

#### 3.1.11.2 Spécifications électriques et mécaniques

|Entrée analogique||
|---|---|
|Nombre d'entrées analogiques|1|
|Format|0-20 mA ou 4-20 mA|
|Fils|2|
|Impédance d'entrée|< 200Ω|
|Fréquence d'échantillonnage|1 kHz|
|Filtre d'ordre 3|100 Hz à 3 dB|
|L'option peut alimenter le capteur analogique en 24 V CC||
|(borne 1).||
|Entrée de capteur de température||
|Nombre d'entrées analogiquesprenant en charge PT100/1000|3|
|Type de signal|PT100/1000|
|Connexion|PT 100 2 ou 3 fils/PT1000 2 ou 3 fils|
|Fréquence d'entrée des PT100 et PT1000|1 Hzpour chaque canal|
|Résolution|10 bits|
||-50-204°C|
|Plage de température|-58-399°F|
|Isolationgalvanique||
|Les capteurs devant être connectés sont censés être isolés galvaniquement<br>secteur.|du niveau de tension<br>CEI 61800-5-1 et UL 508C|
|Câblage||
|Longueur max. de câble de signal|500 m|

<span id="page-71"></span>

![](_img/p0071-03.png){width=641px}

*Illustration 3.15 Câblage électrique Illustration 3.16 Kit LCP comprenant LCP graphique, fixations,*

**Illustration 3.16 Kit LCP comprenant LCP graphique, fixations, câble de 3 m et joint Numéros de code 130B1113**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Borne</strong></th><th><strong>Nom</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td>1</td><td>VDD</td><td>Alimentation 24 V CC du capteur 4-20 mA</td></tr>
<tr><td>2</td><td>I in</td><td>Entrée 4-20 mA</td></tr>
<tr><td>3</td><td>GND</td><td>Entrée analogique GND</td></tr>
<tr><td>4, 7, 10</td><td>Temp 1, 2, 3</td><td>Entrée température</td></tr>
<tr><td>5, 8, 11</td><td>Fil 1, 2, 3</td><td>Entrée du 3<sup>ème</sup> fil si des capteurs à 3 fils sont utilisés</td></tr>
<tr><td>6, 9, 12</td><td>GND</td><td>Entrée temp. GND</td></tr>
</table>
</div>

![](_img/p0071-06.png){width=305px}

*Illustration 3.17 Kit LCP comprenant LCP numérique, fixations*

**Tableau 3.10 Bornes**

### 3.1.12 Kit de montage externe pour LCP

Le LCP peut être déplacé vers l'avant d'une armoire à l'aide du kit de montage externe. La protection est IP66. Les vis de fixation doivent être serrées à un couple max. d'1 Nm.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Protection</strong></th><th><strong>avant, IP66</strong></th></tr>
<tr><td>Longueur de câble max. entre et unité</td><td>3 m</td></tr>
<tr><td>Norme de communication</td><td>RS-485</td></tr>
</table>
</div>

**Tableau 3.11 Caractéristiques techniques**

<span id="page-72"></span>

![](_img/p0072-03.png){width=307px}

**Illustration 3.18 Encombrement**

### 3.1.13 Kit de protection IP21/IP41/TYPE 1

IP21/IP41 top/TYPE 1 est une protection optionnelle disponible pour les appareils compacts IP20, avec les protections de tailles A2-A3, B3+B4 et C3+C4. En cas d'utilisation du kit de protection, l'unité IP20 est améliorée de manière à respecter la protection IP21/41 top/TYPE 1.

La protection IP41 top peut s'appliquer à toutes les variantes VLT<sup>®</sup> HVAC Drive IP20 standard.

### 3.1.14 Kit de protection IP21/Type 1

![](_img/p0072-09.png){width=305px}

**Illustration 3.19 Protection de type A2**

<span id="page-73"></span>

![](_img/p0073-03.png){width=305px}

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Type de protection</strong></th><th><strong>Hauteur A [mm]</strong></th><th><strong>Largeur B [mm]</strong></th><th><strong>Profondeur C* [mm]</strong></th></tr>
<tr><td>A2</td><td>372</td><td>90</td><td>205</td></tr>
<tr><td>A3</td><td>372</td><td>130</td><td>205</td></tr>
<tr><td>B3</td><td>475</td><td>165</td><td>249</td></tr>
<tr><td>B4</td><td>670</td><td>255</td><td>246</td></tr>
<tr><td>C3</td><td>755</td><td>329</td><td>337</td></tr>
<tr><td>C4</td><td>950</td><td>391</td><td>337</td></tr>
</table>
</div>

**Tableau 3.13 Encombrement**

* Si l'option A/B est utilisée, la profondeur augmente (voir section chapitre 5.1.2 Encombrement pour plus de détails).

||E|D|C|B|A|||130BT620.12|
|---|---|---|---|---|---|---|---|---|
|**Illustration 3.20 Protection de type A3**||||||C|||
|A|Couvercle supérieur||||||||
|B|Bord||||||||
|C|Base||||||||
|D|Couvercle inférieur||||||||
|E|Vis|||D|||||
|**Tableau 3.12 Légende de l' Illustration 3.19 et de l' Illustration 3.20**|||||||F||

Placer le couvercle supérieur comme illustré. Si une option A ou B est utilisée, le bord doit recouvrir l'entrée supérieure. Placer la base C au bas du variateur de fréquence et utiliser les brides présentes dans le sac d'accessoires pour attacher correctement les câbles. Orifices pour presse-étoupe : Taille A2 : 2 x M25 et 3 x M32 Taille A3 : 3 x M25 et 3 x M32

||||||E|||||
|---|---|---|---|---|---|---|---|---|---|

![](_img/p0073-09.png){width=183px}

*Illustration 3.21 Protection de type B3*

<span id="page-74"></span>

![](_img/p0074-03.png){width=282px}

![](_img/p0074-04.png){width=285px}

**Illustration 3.22 Protections de types B4, C3, C4**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>A</td><td>Couvercle supérieur</td></tr>
<tr><td>B</td><td>Bord</td></tr>
<tr><td>C</td><td>Base</td></tr>
<tr><td>D</td><td>Couvercle inférieur</td></tr>
<tr><td>E</td><td>Vis</td></tr>
<tr><td>F</td><td>Protection du ventilateur</td></tr>
<tr><td>G</td><td>Fixation supérieure</td></tr>
</table>
</div>

Lorsqu'un module d'option A et/ou B est utilisé, le bord (B) doit être fixé sur le couvercle supérieur (A).

**AVIS!**

**Le montage côte à côte n'est pas possible lorsque l'on utilise le Kit de protection IP21/IP4X/TYPE 1.**

### 3.1.15 Filtres de sortie

La commutation à haute vitesse du variateur de fréquence produit des effets secondaires qui influencent le moteur et l'environnement fermé. Ces effets secondaires peuvent être supprimés grâce à deux types de filtres différents : les filtres dU/dt et sinus.

#### Filtres dU/dt

Les contraintes d'isolation du moteur sont souvent liées à l'augmentation rapide de la tension et du courant. Des changements rapides d'énergie peuvent également se répercuter sur le circuit CC de l'onduleur et provoquer un arrêt. Le filtre dU/dt est conçu pour réduire les temps de montée de tension/changements rapides d'énergie du moteur et ainsi éviter le vieillissement prématuré et le contournement de l'isolation du moteur. Les filtres dU/dt ont une influence positive sur le rayonnement du bruit magnétique dans le câble qui raccorde le variateur de fréquence au moteur. L'onde de tension est toujours en forme d'impulsion, mais le rapport dU/dt est réduit par rapport à l'installation sans filtre.

#### Filtres sinus

Les filtres sinus sont conçus pour laisser passer uniquement les basses fréquences. Les hautes fréquences sont donc dérivées, ce qui donne une forme d'ondes de tension entre phases sinusoïdale et d'ondes de courant sinusoïdales.

Avec des formes d'ondes sinusoïdales, l'utilisation de moteurs de variateur de fréquence spéciaux avec isolation renforcée n'est plus nécessaire. Le bruit acoustique du moteur est également atténué en raison de la forme d'ondes.

Outre les caractéristiques du filtre dU/dt, le filtre sinus réduit également la contrainte d'isolation et les courants du palier du moteur, prolongeant ainsi la durée de vie du moteur et allongeant les intervalles entre les entretiens. Les filtres sinus permettent d'utiliser des câbles de moteur plus longs dans des applications où le moteur est installé loin du variateur de fréquence. La longueur est toutefois limitée car le filtre ne réduit pas les courants de fuite dans les câbles.

**Tableau 3.14 Légende de l'Illustration 3.21 et de l'Illustration 3.21**

<span id="page-75"></span>
