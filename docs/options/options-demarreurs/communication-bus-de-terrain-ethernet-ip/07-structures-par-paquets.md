# 7 Structures par paquets

## 7.1 Garantir une commande sûre et réussie

Les données écrites vers le module Ethernet/IP reste dans son registre jusqu'à ce que les données soient écrasées ou que le module soit réinitialisé. Le module Ethernet/IP ne transfère pas d'ordres doubles consécutifs au démarreur progressif.

- Si le démarreur progressif est lancé par communication par bus de terrain mais arrêté par le LCP ou une entrée distante, un ordre de démarrage identique ne peut pas être utilisé pour redémarrer le démarreur progressif.

- Si le démarreur progressif est contrôlé par l'intermédiaire du LCP ou des entrées distantes (et par les communications de bus de terrain), un ordre de commande doit être immédiatement suivi d'une demande de statut pour confirmer que l'ordre a été traité.

**AVIS!**

**Fonctions disponibles uniquement dans le VLT**<sup>®</sup> **Soft Starter MCD 500 :**

- **Groupe des paramètres**

- **Commande de moteur double**

- **Entrées digitales**

- **Jogging**

- **Mesure du courant en ampères**

- **Informations sur la puissance**

### 7.2.1 Composants d'assemblage

Le module Ethernet/IP prend en charge les composants d'assemblage répertoriés dans le Tableau 7.1.

|**Instances d'assemblage **|**Description**|**Taille maximale **|**Type**|
|---|---|---|---|
|104|Origine⇒cible|2 (4) octets|Entier|
|154|Cible⇒origine|6 (12) octets|Entier|

**Tableau 7.1 Composants d'assemblage**

### 7.2.2 Ordres de commande

#### 7.2.2.1 Réception de données de commande du contrôleur

Le module Ethernet/IP utilise l'instance d'assemblage de sortie 104d dans la classe d'assemblage 0x04 pour recevoir des données de commande du contrôleur. Il s'agit de la seule instance d'assemblage valide.

|**Octet **|**Fonction**<sup>**1)**</sup>|**Détails**|
|---|---|---|
|0|Mot de contrôle|Voir lechapitre 7.2.2.2 Mot de contrôle|
|1||(écriture seule)pour des précisions.|
|2|Réservé|Doit être 0.|
|3|||

**Tableau 7.2 Instance d'assemblage valide**

1) Tous les champs sont au format little-endian.

#### 7.2.2.2 Mot de contrôle (écriture seule)

- **Avertissements**

**AVIS!**

**Les démarreurs progressifs à boucle ouverte VLT**<sup>®</sup> **Compact Starter MCD 201 ne prennent pas en charge les informations de courant et de température du moteur.**

## 7.2 Fonctionnement cyclique

Cette section répertorie les exigences liées aux services cycliques pour le module Ethernet/IP. Le module Ethernet/IP utilise des messages implicites (E/S) et explicites, avec un déclenchement cyclique (intervalle cyclique minimum = 1 ms).

Utiliser la structure dans le Tableau 7.3 pour envoyer un ordre de commande au démarreur progressif.

|**Octet **|**Bit**|**Fonction**||
|---|---|---|---|
||0–5|Réservé|Doit être 0.|
||6|Fonctionne|0 = ordre d'arrêt|
|0|||1 = ordre de démarrage|
||7|Reset|Passer ce bit de 0 à 1 pour<br>réinitialiser une alarme.|
||0–4|Réservé|Doit être 0.|
|1|5|Sélection des<br>réglages du<br>moteur|0 = Utiliser un réglage de moteur<br>primaire au démarrage<sup>1)</sup><br>1 = Utiliser un réglage de moteur|
||||secondaire au démarrage<sup>1)</sup>|
||6–7|Réservé|Doit être 0.|

**Tableau 7.3 Structure du mot de contrôle**

1) S'assurer que l'entrée programmable n'est pas réglée sur Sélection des réglages du moteur avant d'utiliser cette fonction.

<span id="page-16"></span>

#### 7.2.2.3 Exemples d'ordre

|**Octet**|**Valeur**|**Description**|
|---|---|---|
|**Ordre**|**: démarrer un démarreur**|**progressif**|
|0|**•** <sup>0b11000000 (0XC0)</sup><br>ou<br>**•** <sup>0b01000000 (0X40)</sup>|0bX1000000, où X représente 0 ou 1 dans le champ Reset|
|**Ordre**|**: sélectionner les réglage**|**s primaires ou secondaires du moteur**|
|1|**•** <sup>0b00000000 (0X0)</sup><br>ou<br>**•** <sup>0b00100000 (0X20)</sup>|Sélectionner les réglages primaires du moteur.<br>Sélectionner les réglages secondaires du moteur.|
|**Ordre**|**: réinitialiser un démarre**|**ur progressif**|
|0|**•** <sup>0b11000000 (0XC0)</sup><br>ou<br>**•** <sup>0b10000000 (0X80)</sup>|La réinitialisation n'a lieu que lorsque le bit de reset précédent est 0, sinon la valeur 1 est ignorée.|
|**Ordre**|**: arrêter un démarreur p**|**rogressif**|
|0|0bX0000000||

**Tableau 7.4 Ordres de commande**

### 7.2.3 Informations d'état

#### 7.2.3.1 Lecture des informations d'état du démarreur progressif

Le module Ethernet/IP utilise l'instance d'assemblage d'entrée 154d dans la classe d'assemblage 0x04 pour envoyer des informations d'état au contrôleur. Il s'agit de la seule instance d'assemblage valide.

|**Octet**|**Fonction**|**Détails**|
|---|---|---|
|0<br>1|Mot d'état|Voir lechapitre 7.2.3.2 Mot d'état (lecture seule)pour des précisions.|
|2<br>3|Réservé|Doit être 0.|
|4||Le courant mesuré est représenté sous forme d'une valeur de 32 bits à 2 décimales :|
|5|Ct t|0000001 hex = 0,01 A|
|6|ouran moeur|0000064 hex = 1,00 A|
|7||0010D47 hex = 689,35 A|
|8<br>9|Code d'arrêt|Voir lechapitre 7.2.3.3 Code d'arrêt.|
|10<br>11|Réservé|Doit être 0.|

**Tableau 7.5 Informations d'état**

<span id="page-17"></span>

#### 7.2.3.2 Mot d'état (lecture seule)

Utiliser la structure du Tableau 7.6 pour demander l'état du démarreur progressif.

|**B**|**it Fonction**|**Détails**|**MCD 201 MCD 202 MCD 500**|
|---|---|---|---|
|0|Prêt|0= ordre de démarrage ou d'arrêt non acceptable<br>1= ordre de démarrage ou d'arrêt acceptable|✓<br>✓<br>✓|
|1|Contrôle par réseau|0 = mode programme<br>1 = contrôle par réseau|✓|
|2|Roue libre|0 = roue libre<br>1 = activé|✓<br>✓<br>✓|
|3|Arrêt|0 = non arrêté<br>1 = arrêté|✓<br>✓<br>✓|
|4|Réservé|Doit être 0||
|5|Réservé|Doit être 0||
|6|Réservé|Doit être 0||
|7|Avertissement|0 = pas d'avertissement<br>1 = avertissement|✓|
|8|Rampe|0 = pas à pleine tension (sans bipasse)<br>1 = en marche (pleine tension au moteur)|✓<br>✓<br>✓|
|9|Local/à distance|0 = commande locale<br>1 = commande à distance|✓|
|1|0 Réservé|Doit être 0||
|1|1 Allumé|0 = inconnu, pas prêt, prêt à démarrer ou arrêté<br>1 = démarrage, fonctionnement, arrêt ou jogging|✓<br>✓<br>✓|
|1|2 Réservé|Doit être 0||
|1|3 Réservé|Doit être 0||
|1|4 Réservé|Doit être 0||
|1|5 Limite de<br>température|0 = fonctionnement du moteur en dessous de la température de fonction-<br>nement normale<br>1 = fonctionnement du moteur au-dessus de la température de fonction-<br>nement normale|✓<br>✓<br>✓|

**Tableau 7.6 Ordres d'état**

#### 7.2.3.3 Code d'arrêt

Le code d'arrêt est indiqué dans les octets 2-3 et 17 du mot d'état.

|**Code d'arrêt**|**Description**|**MCD 201**|**MCD 202**|**MCD 500**|
|---|---|---|---|---|
|0|Pas d'arrêt|✓|✓|✓|
|11|Déclenchement de l'entrée A|||✓|
|20|Surcharge moteur||✓|✓|
|21|Surtempérature du radiateur|||✓|
|23|Perte de phase L1|||✓|
|24|Perte de phase L2|||✓|
|25|Perte de phase L3|||✓|
|26|Déséquilibre du courant||✓|✓|
|28|Surcourant instantané|||✓|
|29|Sous-courant|||✓|
|50|Perte de puissance|✓|✓|✓|
|54|Séquence de phase||✓|✓|
|55|Fréquence|✓|✓|✓|
|60|Option non acceptée (fonction non disponible en triangle intérieur)|||✓|
|61|FLC trop élevé|||✓|

<span id="page-18"></span>

|**Code d'arrêt**|**Description**|**MCD 201**|**MCD 202**|**MCD 500**|
|---|---|---|---|---|
|62|Paramètre hors gamme|||✓|
|70|Divers, y compris :<br>Erreur lecture courant Lx<br>ATTENTION ! Couper l'alimentation secteur<br>Raccordement du moteur Tx<br>Échec d'allumage Px<br>Échec VZC Px<br>Tension de commande faible|||✓|
|75|Thermistance moteur||✓|✓|
|101|Temps de démarrage excessif||✓|✓|
|102|Raccordement du moteur|||✓|
|103|Thyristor en court-circuit|||✓|
|113|Communication démarreur (entre le module et le démarreur progressif)|✓|✓|✓|
|114|Communication réseau (entre le module et le réseau)|✓|✓|✓|
|115|L1-T1 en court-circuit|||✓|
|116|L2-T2 en court-circuit|||✓|
|117|L3-T3 en court-circuit|||✓|
|118|Surcharge moteur|||✓|
|119<sup>1)</sup>|Temps - surcourant (surcharge bipasse)||✓|✓|
|121|Batterie/horloge|||✓|
|122|Circuit de thermistance|||✓|

**Tableau 7.7 Code d'arrêt**

1) Pour le VLT<sup>®</sup> Soft Starter MCD 500, la protection temps - surcourant n'est disponible que sur les modèles à bipasse interne.

### 7.3.2 Objets spécifiques au fournisseur

## 7.3 Fonctionnement acyclique

Ce chapitre fournit des informations sur les composants, les instances et les attributs pour un fonctionnement acyclique. Il répertorie aussi les exigences liées aux services acycliques pour le module Ethernet/IP.

Le module Ethernet/IP prend en charge les objets de classe spécifiques au fournisseur 100, 101, 103 et 104.

#### 7.3.2.1 Objets de classe 100 (lecture/ écriture)

### 7.3.1 Classe 0x01 Objet Identité

||||**Nom de l'objet**|**Classe **|**Instance **|**Attribut**|
|---|---|---|---|---|---|---|
|e mod<br>|ule Ethernet/IP pren<br>'|d en charge les attributs des<br>|Courant de pleine charge du moteur|100|101|100|
|ompos|ants dassemblage r|épertoriés dans leTableau 7.8.|Temps de rotor bloqué|100|102|100|
||||Mode de démarrage|100|103|100|
|**Attribut **|**Fonction**|**Description**|Limite de courant|100|104|100|
|1|Fournisseur|Pris en charge|Courant initial|100|105|100|
|2|Type de dispositif|La valeur de l'attribut est 12d|Temps de rampe de démarrage|100|106|100|
|3|Code produit|Pris en charge|Niveau de démarrage|100|107|100|
|4|Révision : majeure,<br>|Valeur de révision définie dans le<br>i|Temps de démarrage|100|108|100|
||mineure<br>|fichier EDS<br>|Temps de démarrage excessif|100|109|100|
|5|État|État du module netIC|Mode d'arrêt|100|110|100|
|6|Numéro de série|Numéro de série du module<br>|Temps d'arrêt|100|111|100|
|||netIC<br>|Gain de régulation adaptative|100|112|100|
|7|Nom du produit|Pris en charge|Profil de démarrage adaptatif|100|113|100|
|**Tableau**|**7.8 Attributs de l'ob**|**jet Identité**|Profil d'arrêt adaptatif|100|114|100|
||||Couple de freinage|100|115|100|
||||Temps de freinage|100|116|100|
||||Séquence de phase|100|117|100|
||||Déséquilibre du courant|100|118|100|

Le module Ethernet/IP prend en charge les attributs des composants d'assemblage répertoriés dans le Tableau 7.8.

<span id="page-19"></span>

|**Nom de l'objet**<br>|**Classe**<br>|**Instanc**<br>|**e Attribut**<br>|
|---|---|---|---|
|Temporisation de déséquilibre du<br>courant|100|119|100|
|Sous-courant|100|120|100|
|Temporisation de sous-courant|100|121|100|
|<br>Surcourant instantané|100|122|100|
|Temporisation de surcourant|100|123|100|
|instantané||||
|Contrôle de fréquence|100|124|100|
|Variation de fréquence|100|125|100|
|Temporisation de fréquence|100|126|100|
|<br>Temporisation de redémarrage|100|127|100|
|Contrôle de la température du moteur|100|128|100|
|Local/à distance|100|129|100|
|Comm. à distance|100|130|100|
|Fonction de l'entrée A|100|131|100|
|Nom de l'entrée A|100|132|100|
|Déclenchement de l'entrée A|100|133|100|
|Temporisation de déclenchement de<br>l'entrée A|100|134|100|
|Temporisation initiale de l'entrée A|100|135|100|
|Logique de reset à distance|100|136|100|
|Fonction du relais A|100|137|100|
|Temporisation du relais A activé|100|138|100|
|Temporisation du relais A désactivé|100|139|100|
|Fonction du relais B|100|140|100|
|Temporisation du relais B activé|100|141|100|
|Temporisation du relais B désactivé|100|142|100|
|Fonction du relais C|100|143|100|
|Temporisation du relais C activé|100|144|100|
|Temporisation du relais C désactivé|100|145|100|
|Détection de courant faible|100|146|100|
|Détection de courant fort|100|147|100|
|Détection de température du moteur|100|148|100|
|Sortie analogique A|100|149|100|
|Échelle de la sortie analogique A|100|150|100|
|Réglage maximal de la sortie|100|151|100|
|analogique A||||
|Réglage minimal de la sortie|100|152|100|
|analogique A||||
|Type de démarrage automatique|100|153|100|
|Temps de démarrage automatique|100|154|100|
|Type d'arrêt automatique|100|155|100|
|Temps d'arrêt automatique|100|156|100|
|Action de reset automatique|100|157|100|
|Resets maximum|100|158|100|
|Temporisation reset groupes A et B|100|159|100|
|<br>Temporisation reset groupe C|100|160|100|
|FLC moteur 2|100|161|100|
|Temps de rotor bloqué 2|100|162|100|
|Mode de démarrage 2|100|163|100|
|Limite de courant 2|100|164|100|
|Courant initial 2|100|165|100|
|Rampe de démarrage 2|100|166|100|

|**Nom de l'objet**|**Classe **|**Instance **|**Attribut**|
|---|---|---|---|
|Niveau de démarrage 2|100|167|100|
|Temps de démarrage 2|100|168|100|
|Temps de démarrage excessif 2|100|169|100|
|Mode d'arrêt 2|100|170|100|
|Temps d'arrêt 2|100|171|100|
|Gain de régulation adaptative 2|100|172|100|
|Profil de démarrage adaptatif 2|100|173|100|
|Profil d'arrêt adaptatif 2|100|174|100|
|Couple de freinage 2|100|175|100|
|Temps de freinage 2|100|176|100|
|Langue|100|177|100|
|Écran utilisateur - supérieur gauche|100|178|100|
|Écran utilisateur - supérieur droit|100|179|100|
|Écran utilisateur - inférieur gauche|100|180|100|
|Écran utilisateur - inférieur droit|100|181|100|
|Base de temps graphique|100|182|100|
|Réglage maximum du graphique|100|183|100|
|Réglage minimum du graphique|100|184|100|
|Tension de référence secteur|100|185|100|
|Code d'accès|100|186|100|
|Verrouillage des réglages|100|187|100|
|Fonctionnement d'urgence|100|188|100|
|Étalonnage du courant|100|189|100|
|Temps de contacteur principal|100|190|100|
|Temps de contacteur de bipasse|100|191|100|
|Raccordement du moteur|100|192|100|
|Couple de jogging|100|193|100|
|Surcharge moteur|100|194|100|
|Déséquilibre du courant|100|195|100|
|Sous-courant|100|196|100|
|Surcourant instantané|100|197|100|
|Fréquence|100|198|100|
|Surtempérature du radiateur|100|199|100|

**Tableau 7.9 Objets de classe 100**

#### 7.3.2.2 Objets de classe 101 (lecture/ écriture)

|**Nom de l'objet**|**Classe**|**Instance**|**Attribut**|
|---|---|---|---|
|Temps de démarrage excessif|101|100|100|
|Déclenchement de l'entrée A|101|101|100|
|Thermistance moteur|101|102|100|
|Communication démarreur|101|103|100|
|Communication en réseau|101|104|100|
|Batterie/horloge|101|105|100|
|Tension de commande faible|101|106|100|
|Temporisation comm.|101|107|100|
|Gain de traînée|101|108|100|
|Gain de traînée 2|101|109|100|
|Détection de fréquence|101|110|100|
|Protection bipasse|101|111|100|

<span id="page-20"></span>

|**Nom de l'objet**|**Classe**|**Instance**|**Attribut**|
|---|---|---|---|
|Détection de socle|101|112|100|

**Tableau 7.10 Objets de classe 101**

#### 7.3.2.3 Objets de classe 103 (lecture seule)

|**Nom de l'objet**|**Classe **|**Instance **|**Attribut**|
|---|---|---|---|
|Version du protocole binaire|103|100|100|
|Code type de produit|103|101|100|
|Version logicielle mineure|103|102|100|
|Version logicielle majeure|103|103|100|
|Modèle de démarreur progressif|103|104|100|
|Paramètre modifié|103|105|100|
|Paramètre num.|103|106|100|
|Valeur du paramètre|103|107|100|
|Type d'accès|103|108|100|
|État du démarreur|103|109|100|
|Avertissement|103|110|100|
|Initialisé|103|111|100|
|Réservé|103|112|100|
|Les paramètres ont changé|103|113|100|
|Séquence de phase|103|114|100|
|Code d'arrêt/avertissement|103|115|100|
|Courant|103|116|100|
|Courant % de FLC|103|117|100|
|Température du moteur 1|103|118|100|
|Température du moteur 2|103|119|100|
|Puissance (W)|103|120|100|
|Échelle de puissance|103|121|100|
|Facteur de puissance %|103|122|100|
|Tension (fait référence à la tension<br>secteur de référence)|103|123|100|
|Courant de phase 1|103|124|100|
|Courant de phase 2|103|125|100|
|Courant de phase 3|103|126|100|
|Tension de phase 1 (fait référence à la<br>tension secteur de référence)|103|127|100|
|Tension de phase 2 (fait référence à la<br>tension secteur de référence)|103|128|100|
|Tension de phase 3 (fait référence à la<br>tension secteur de référence)|103|129|100|
|Révision mineure|103|130|100|
|Révision majeure|103|131|100|

**Tableau 7.11 Objets de classe 103**

#### 7.3.2.4 Objets de classe 104 (lecture seule)

|**Nom de l'objet**|**Classe**|**Instance**|**Attribut**|
|---|---|---|---|
|Version logicielle majeure|104|101|100|
|Version logicielle mineure|104|102|100|
|Version logicielle majeure|104|103|100|
|Version logicielle mineure|104|104|100|
|Version logicielle majeure|104|105|100|
|Version logicielle mineure|104|106|100|
|Version logicielle majeure|104|107|100|
|Version logicielle mineure|104|108|100|
|Modèle|104|109|100|
|Variante de commande|104|110|100|
|Variante de fond de panier|104|111|100|
|Courant moteur effectif|104|112|100|
|Variante d'octet de poids fort|104|113|100|
|Client|104|114|100|

**Tableau 7.12 Objets de classe 104**

### 7.3.3 Services pris en charge pour les objets spécifiques au fournisseur

Ce chapitre décrit les instructions d'utilisation pour réaliser des services acycliques sur les objets de classe 100, 101, 103 et 104.

Le module Ethernet/IP prend en charge les services pour les objets spécifiques au fournisseur dans le Tableau 7.13.

|**Code de**<br>**service**|**Fonction**|**Description**|
|---|---|---|
|0x01|Obtenir tous les<br>attributs|Uniquement pris en charge<br>pour l'objet Identité de<br>classe 0x01|
|0x10|Définir un seul<br>attribut|Pris en charge|
|0x0E|Obtenir un seul<br>attribut|Pris en charge|

**Tableau 7.13 Services pris en charge**

#### 7.3.3.1 Définir un seul attribut

Pour définir un attribut, utiliser le code de service 0x10 (définir un seul attribut). Pour obtenir des détails sur les codes d'état renvoyés, voir le chapitre 7.3.3.3 Codes d'état pour les services acycliques. L'Illustration 7.1 indique l'écriture réussie du paramètre 1-01 Motor Full Load Current (courant de pleine charge du moteur) (classe 100, instance 101).

<span id="page-21"></span>

**AVIS!**

**La classe et le code de service sont écrits en valeurs hexadécimales, alors que l'instance est en valeurs décimales.**

![](_img/p0021-05.png){width=286px}

![](_img/p0021-06.png){width=7px}

![](_img/p0021-07.png){width=287px}

**Illustration 7.1 Exemple : définition de la valeur de la classe 0x64 instance 101 - réussie**

L'écriture dans un paramètre qui n'existe pas (ou en lecture seule) entraîne un erreur.

L'Illustration 7.2 représente l'exemple d'une tentative d'écriture dans un paramètre non existant (classe 101, instance 113).

![](_img/p0021-11.png){width=286px}

![](_img/p0021-12.png){width=9px}

#### 7.3.3.2 Obtenir un seul attribut

Pour obtenir un attribut, utiliser le code de service 0x0E (obtenir un seul attribut). Pour obtenir des détails sur les codes d'état renvoyés, voir le chapitre 7.3.3.3 Codes d'état pour les services acycliques. L'Illustration 7.3 représente la lecture réussie du paramètre 1-09 Excess Start Time (temps de démarrage excessif) (classe 100, instance 109).

**AVIS!**

**La classe et le code de service sont écrits en valeurs hexadécimales, alors que l'instance est en valeurs décimales.**

![](_img/p0021-17.png){width=286px}

![](_img/p0021-18.png){width=9px}

![](_img/p0021-19.png){width=287px}

**Illustration 7.3 Exemple : récupération de la valeur de la classe 0x64 instance 109 - réussie**

La lecture d'un paramètre qui n'existe pas entraîne une erreur. L'Illustration 7.4 représente l'exemple d'une tentative de lecture d'un paramètre non existant (classe 101, instance 113).

**Illustration 7.2 Exemple : définition de la valeur de la classe 0x65 instance 113 - erreur**

<span id="page-22"></span>

![](_img/p0022-02.png){width=286px}

![](_img/p0022-03.png){width=8px}

![](_img/p0022-04.png){width=299px}

*Illustration 7.4 Exemple : récupération de la valeur de la classe*

#### 7.3.3.3 Codes d'état pour les services acycliques

|**Code**|**Nom d'état**|**Commentaires**|
|---|---|---|
|**d'état**|||
|0x00|Réussite|Ce code est renvoyé une fois le service exécuté avec succès, c'est-à-dire :<br>**•** <sup>lorsque le registre appliqué pour le service Obtenir un seul attribut est lu avec succès ;</sup><br>**•** <sup>lorsque le registre appliqué pour le service Définir un seul attribut est défini avec succès.</sup>|
|0x03|Valeur de paramètre non<br>valide|–|
|0x05|Chemin de destination<br>inconnu|Le registre appliqué n'existe pas.|
|0x08|Service non pris en charge|Le service demandé n'est pas disponible pour cette classe/instance d'objet.|
|0x09|Valeur d'attribut invalide|Ce code ne s'applique qu'au service Définir un seul attribut. Il est renvoyé si la valeur est hors<br>gamme pour le registre appliqué.|
|0x0E|Attribut non définissable|Ce code ne s'applique qu'au service Définir un seul attribut. Il est renvoyé si le registre<br>appliqué est en lecture seule.|
|0x14|Attribut non pris en charge|L'attribut spécifié dans la requête n'est pas pris en charge.|
|0x16|L'objet n'existe pas|L'objet spécifié n'existe pas dans le dispositif.|

**Tableau 7.14 Codes d'état, obtenir/définir un seul attribut**

<span id="page-23"></span>
