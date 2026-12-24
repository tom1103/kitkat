# 6 Annexe

## 6.1 Abréviations et symboles

**Tableau 28: Abréviations et symboles**

|°C|Degrés Celsius|
|---|---|
|°F|Degrés Fahrenheit|
|A|Ampère|
|CA|Courant alternatif|
|AWG|American Wire Gauge (calibre américain des fils)|
|AMA|Adaptation automatique au moteur|
|CC|Courant continu|
|D-TYPE|Dépend du variateur|
|CEM|Compatibilité électromagnétique|
|ETR|Relais thermique électronique|
|fM,N|Fréquence nominale du moteur|
|g|Gramme|
|Hz|Hertz|
|hp|Puissance (cv)|
|ILIM|Limite de courant|
|IINV|Courant de sortie nominal onduleur|
|IM,N|Courant nominal du moteur|
|IVLT,MAX|Courant de sortie maximal|
|IVLT,N|Courant nominal de sortie fourni par le variateur|
|kg|Kilogramme|
|kHz|Kilohertz|
|LCP|Panneau de commande local|
|m|Mètre|
|mH|Inductance en millihenry|
|mA|Milliampère|
|ms|Milliseconde|
|min|Minute|
|MCT|Outil de contrôle du mouvement|
|nF|Nanofarad|
|Nm|Newton-mètre|
|ns|Vitesse synchrone du moteur|
|PM,N|Puissance nominale du moteur|
|PELV|Très basse tension de protection|
|PCB|Carte électronique|
|Moteur PM|Moteur à magnétisation permanente|

<span id="page-224"></span>

**Tableau 28: Abréviations et symboles - (suite)**

|Régén.|Bornes régénératives|
|---|---|
|RPM|Tours par minute|
|s|Seconde|
|TLIM|Limite de couple|
|UM,N|Tension nominale du moteur|
|V|Volts|

## 6.2 Définitions

### 6.2.1 Variateur de fréquence

###### Coast

L’arbre moteur se trouve en fonctionnement libre. Pas de couple sur le moteur.

###### IVLT, MAX

Courant de sortie maximal.

###### IVLT, N

Courant nominal de sortie fourni par le variateur.

###### UVLT, MAX

Tension de sortie maximale.

### 6.2.2 Entrée

###### Ordres de commande

Démarrer et arrêter le moteur raccordé à l’aide du LCP et des entrées digitales.

Les fonctions sont réparties en deux groupes. Les fonctions du groupe 1 ont une priorité supérieure aux fonctions du groupe 2.

**Tableau 29: Groupes de fonctions**

|Groupe 1|Reset, coast stop, reset and coast stop, quick stop, DC brake, stop, et [Off].|
|---|---|
|Groupe 2|Start, pulse start, reversing, start reversing, jog, et freeze output.|

### 6.2.3 Moteur

###### Moteur tourne

Couple généré sur l’arbre de sortie et vitesse de 0 tr/min à la vitesse max. du moteur.

###### fJOG

Fréquence du moteur lorsque la fonction jogging est activée (via les bornes digitales ou le bus).

###### fM

Fréquence du moteur.

###### fMAX

Fréquence moteur maximale.

<span id="page-225"></span>

###### fMIN

Fréquence moteur minimale.

###### fM, N

Fréquence nominale moteur (données de la plaque signalétique).

###### IM

Courant du moteur (réel).

###### IM, N

Courant nominal du moteur (données de la plaque signalétique).

###### nM, N

Vitesse nominale du moteur (données de la plaque signalétique).

###### ns

Vitesse moteur synchrone.

###### nslip

Glissement du moteur.

###### PM, N

Puissance nominale du moteur (données de la plaque signalétique en kW ou en HP).

###### TM, N

Couple nominal (moteur).

###### UM

Tension instantanée du moteur.

###### UM, N

Tension nominale du moteur (données de la plaque signalétique).

###### Couple de décrochage

![](_img/p0225-24.png){width=684px}

**Illustration 22: Couple de décrochage**

###### ηVLT

<span id="page-226"></span>

Le rendement du variateur est défini comme le rapport entre la puissance dégagée et la puissance absorbée.

### Commande de démarrage désactivé

Commande de démarrage désactivé faisant partie du groupe 1 d’ordres de commande. Voir le tableau du _chapitre Entrée_ pour plus de détails.

### Commande d’arrêt

Commande d’arrêt faisant partie du groupe 1 d’ordres de commande. Voir le tableau du _chapitre Entrée_ pour plus de détails.

### 6.2.4 Références

### Référence analogique

Un signal transmis vers les entrées analogiques 53 ou 54 peut prendre la forme de tension ou de courant.

- Entrée de courant : 0-20 mA et 4-20 mA

- Entrée de tension : 0-10 V CC

### Référence bus

Signal appliqué au port de communication série (port FC).

### Référence binaire

Signal appliqué via le port de communication série.

### Référence prédéfinie

Référence prédéfinie réglable entre -100 % et +100 % de la plage de référence. Huit références prédéfinies peuvent être sélectionnées par l’intermédiaire des bornes digitales. Quatre références prédéfinies peuvent être sélectionnées par l’intermédiaire du bus.

### RefMAX

Détermine la relation entre l’entrée de référence à 100 % de la valeur de pleine échelle (généralement 10 V, 20 mA) et la référence résultante. La valeur de référence maximale est définie au paramètre 3-03 Maximum Reference.

### RefMIN

Détermine la relation entre l’entrée de référence à la valeur 0 % (généralement 0 V, 0 mA, 4 mA) et la référence résultante. La valeur de référence minimale est définie au paramètre 3-02 Minimum Reference.

### 6.2.5 Divers

### Entrées analogiques

Les entrées analogiques permettent de commander diverses fonctions du variateur.

Il en existe deux types :

- Entrée de courant : 0–20 mA et 4–20 mA.

- Entrée de tension : 0–10 V CC.

### Sorties analogiques

Les sorties analogiques peuvent fournir un signal de 0–20 mA, 4–20 mA ou un signal numérique.

### Adaptation automatique au moteur, AMA

L’algorithme d’AMA détermine, à l’arrêt, les paramètres électriques du moteur raccordé et compense la résistance en fonction de la longueur du câble moteur.

### Entrées digitales

<span id="page-227"></span>

Les entrées digitales permettent de commander diverses fonctions du variateur.

### Sorties digitales

Le variateur est doté de deux sorties à semi-conducteurs qui peuvent fournir un signal 24 V CC (max. 40 mA).

### DSP

Processeur de signal numérique.

### Sorties relais

Le variateur comporte deux sorties relais programmables.

### ETR

Le relais thermique électronique constitue un calcul de charge thermique basé sur une charge et un temps instantanés. Il permet d’estimer la température du moteur et d’empêcher le moteur de surchauffer.

### Initialisation

Si une initialisation est effectuée (paramètre 14-22 Operation Mode, le variateur revient à son réglage par défaut. Le paramètre 14-22 Operation Mode n’initialise pas les paramètres de communication, la mémoire des défauts ou le journal du mode incendie.

### Cycle d’utilisation intermittent

Une utilisation intermittente fait référence à une séquence de cycles d’utilisation. Chaque cycle est composé d’une période en charge et d’une période à vide. Le fonctionnement peut être périodique ou non périodique.

### LCP

Le panneau de commande local constitue une interface complète d’utilisation et de programmation du variateur. Le LCP est amovible. Grâce à l’option du kit d’installation, le LCP peut être installé à une distance maximale de 3 m (9,8 pi) du variateur sur un panneau frontal.

### GLCP

Le panneau de commande local graphique constitue une interface de commande et de programmation du variateur. L’affichage est graphique et le panneau sert à afficher les valeurs de process. Le GLCP a des fonctions d’enregistrement et de copie.

### NLCP

Le panneau de commande local numérique constitue une interface de commande et de programmation du variateur. L’affichage est numérique et le panneau sert à afficher les valeurs de process. Le NLCP n’a pas de fonction d’enregistrement ni de copie.

### lsb

Bit de plus faible poids.

### msb

Bit de plus fort poids.

### MCM

Abréviation de Mille Circular Mil, unité de mesure américaine de la section de câble. 1 MCM = 0,5067 mm<sup>2</sup> .

### Paramètres en ligne/hors ligne

Les modifications apportées aux paramètres en ligne sont activées directement après modification de la valeur de données. Pour activer les modifications apportées aux paramètres hors ligne, appuyer sur [ _OK_ ].

### Régulateur PI

Le régulateur PI maintient la vitesse, la pression, la température, etc. souhaitées en adaptant la fréquence de sortie à la variation de charge.

<span id="page-228"></span>

### Process PID

Le régulateur PID maintient la vitesse, la pression et la température en adaptant la fréquence de sortie à la variation de charge.

### PCD

Données de contrôle de process.

### CFP

Correction du facteur de puissance.

### Cycle de puissance

Couper le réseau jusqu’à ce que l’affichage (LCP) devienne sombre, puis mettre à nouveau sous tension.

### Facteur de puissance

Le facteur de puissance correspond au rapport entre I1 et IRMS, où I1 est le courant fondamental et où IRMS est le courant RMS total, y compris les harmoniques de courant.

Pour ce variateur, , donc :

Le facteur de puissance indique dans quelle mesure le variateur impose une charge à l’alimentation réseau.

Plus le facteur de puissance est bas, plus l’IRMS est élevé pour la même performance en kW.

En outre, un facteur de puissance élevé indique que les différentes harmoniques de courant sont faibles.

Les bobines CC intégrées génèrent un facteur de puissance élevé, ce qui minimise la charge imposée à l’alimentation réseau.

### Entrée impulsions/codeur incrémental

Générateur externe d’impulsions digitales utilisé pour fournir un retour sur la vitesse du moteur. Le codeur est utilisé dans des applications qui nécessitent une grande précision de la commande de vitesse.

### RCD

Relais de protection différentielle.

### Process

Enregistrer les réglages des paramètres dans deux configurations. Basculer entre les deux configurations des paramètres et modifier une configuration pendant que l’autre est active.

### SFAVM

Sigle correspondant au type de modulation appelé Stator Flux oriented Asynchronous Vector Modulation, c’est-à-dire modulation vectorielle asynchrone à flux statorique orienté.

### Compensation du glissement

Le variateur compense le glissement du moteur en augmentant la fréquence en fonction de la charge du moteur mesurée, la vitesse du moteur restant ainsi quasiment constante.

### Contrôle logique avancé (SLC)

Le SLC est une séquence d’actions définies par l’utilisateur exécutées lorsque les événements associés définis par l’utilisateur sont évalués comme étant TRUE (vrai) par le SLC. (groupe de paramètres 13-** Smart Logic).

### STW

<span id="page-229"></span>

Mot d’état.

### THD

La distorsion harmonique totale indique la contribution totale des harmoniques.

### Thermistance

Résistance dépendant de la température placée à l’endroit où l’on souhaite surveiller la température (variateur ou moteur).

### Arrêt

État résultant de situations de panne, p. ex. en cas de surtension du variateur ou lorsque celui-ci protège le moteur, le process ou le mécanisme. Le redémarrage est impossible tant que l’origine de la panne n’a pas été résolue ; l’état d’arrêt est annulé par un reset ou, dans certains cas, grâce à un reset programmé automatiquement. Ne pas utiliser l’alarme à des fins de sécurité des personnes.

### Alarme verr.

L’alarme verrouillée est un état résultant de situations de panne lorsque le variateur assure sa propre protection et nécessite une intervention physique. Par exemple, une alarme verrouillée peut être causée par un court-circuit du variateur sur la sortie. Une alarme verrouillée peut être annulée uniquement par coupure du réseau, résolution de l’origine du défaut et reconnexion du variateur. Le redémarrage est impossible tant que l’état d’arrêt n’a pas été annulé par un reset ou, dans certains cas, grâce à un reset programmé automatiquement. Ne pas utiliser l’alarme verrouillée à des fins de sécurité des personnes.

### Caractéristiques de couple variable

Caractéristiques de couple variable pour les pompes et les ventilateurs.

### VVC+

Si on le compare au contrôle standard de proportion tension/fréquence, le contrôle vectoriel de tension (VVC+) améliore la dynamique et la stabilité, à la fois lorsque la référence de vitesse est modifiée et lorsqu’elle est associée au couple résistant.

### 60° AVM

Fait référence au type de modulation appelé 60° Asynchronous Vector Modulation, c’est-à-dire modulation vectorielle asynchrone.

## 6.3 Conventions

- Les listes numérotées indiquent les procédures et la description des illustrations.

- Les listes à puces fournissent d’autres informations.

- Les textes en italique indiquent :

   - ¢ Références croisées

   - ¢ Liens

   - ¢ Nom du paramètre

   - ¢ Nom du groupe de paramètres

   - ¢ Option de paramètre

   - ¢ Notes de bas de page

- Sur les schémas, toutes les dimensions sont en [mm] (po).

- L’astérisque (*) indique un réglage par défaut d’un paramètre.

<span id="page-230"></span>

<span id="page-231"></span>

<span id="page-232"></span>

![](_img/p0232-00.png){width=681px}

**Danfoss A/S** Ulsnaes 1 DK-6300 Graasten drives.danfoss.com

Toutes les informations, incluant sans s’y limiter, les informations sur la sélection du produit, son application ou son utilisation, son design, son poids, ses dimensions, sa capacité ou toute autre donnée technique mentionnée dans les manuels du produit, les catalogues, les descriptions, les publicités, etc., qu’elles soient diffusées par écrit, oralement, électroniquement, sur internet ou par téléchargement, sont considérées comme purement indicatives et ne sont contraignantes que si et dans la mesure où elles font explicitement référence à un devis ou une confirmation de commande. Danfoss n’assume aucune responsabilité quant aux erreurs qui se seraient glissées dans les catalogues, brochures, vidéos et autres documentations. Danfoss se réserve le droit d’apporter sans préavis toutes modifications à ses produits. Cela s’applique également aux produits commandés mais non livrés, si ces modifications n’affectent pas la forme, l'adéquation ou le fonctionnement du produit. Toutes les marques commerciales citées dans ce document sont la propriété de Danfoss A/S ou des sociétés du groupe Danfoss. Danfoss et le logo Danfoss sont des marques déposées de Danfoss A/S. Tous droits réservés.

|M00141|
|---|
