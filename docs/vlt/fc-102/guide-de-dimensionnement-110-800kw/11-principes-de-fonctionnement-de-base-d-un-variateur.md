# 11 Principes de fonctionnement de base d'un variateur

Ce chapitre propose une vue d'ensemble des principaux assemblages et circuits d'un variateur Danfoss. Il vise à décrire les fonctions électriques internes et de traitement des signaux. Une description de la structure interne de contrôle est également incluse.

## 11.1 Description du fonctionnement

Un variateur est un contrôleur électronique qui fournit une quantité régulée d'alimentation CA à un moteur à induction triphasé. En fournissant tension et fréquence variables au moteur, le variateur fait varier la vitesse du moteur ou maintient une vitesse constante lorsque la charge sur le moteur varie. Le variateur peut aussi arrêter et démarrer un moteur sans contrainte mécanique associée à un démarrage sur le secteur.

Dans sa forme basique, le variateur est composé de quatre sections principales :

##### Redresseur

Le redresseur se compose de SCR ou diodes qui convertissent une tension CA triphasée en tension CC pulsée.

##### Circuit intermédiaire (bus CC)

Le circuit intermédiaire se compose d'inducteurs et de batteries de condensateur qui stabilisent la tension CC pulsée.

##### Onduleur

L'onduleur utilise des hacheurs de freinage (IGBT) pour convertir la tension CC en CA de tension variable et de fréquence variable.

##### Contrôle

La partie commande se compose d'un logiciel amenant le matériel à produire la tension variable qui commande et régule le moteur CA.

![](_img/p0193-16.png){width=313px}

## 11.2 Contrôles d’entraînement

Les process suivants servent à contrôler et réguler le

moteur :

- référence/entrée utilisateur .

- traitement du retour .

- structure de contrôle définie par l'utilisateur :

   - mode boucle ouverte/boucle fermée .

   - commande de moteur (vitesse, couple ou process) .

- algorithmes de contrôle (VVC<sup>+</sup> , flux sans capteur, flux avec signal de retour du moteur et contrôle de courant interne VVC<sup>+</sup> ).

### 11.2.1 Références/entrées utilisateur

Le variateur utilise une source d'entrée (appelée aussi référence) pour contrôler et réguler le moteur. Le variateur reçoit cette entrée :

- manuellement via le LCP. Cette méthode est définie comme locale (Hand On) .

- à distance via des entrées analogiques/digitales et diverses interfaces série (RS485, USB ou un bus de terrain en option). Cette méthode est définie comme distante (Auto On) et est le réglage d'entrée par défaut.

##### Référence active

Le terme « référence active » fait référence à la source d'entrée active. La référence active est configurée au paramétre 3-13 Reference Site. Voir l'Illustration 11.2 et le Tableau 11.1.

Pour plus d'informations, se reporter au guide de programmation.

**Illustration 11.1 Traitement interne**

<span id="page-194"></span>

![](_img/p0194-03.png){width=308px}

*Illustration 11.2 Sélectionner la référence active*

|**Touches du LCP**|**Paramétre 3-13 Reference**<br>**Site**|**Actif**<br>**Référence**|
|---|---|---|
|[Hand On]|Mode hand/auto|Local|
|[Hand On]⇒(Off)|Mode hand/auto|Local|
|[Auto On]|Mode hand/auto|À distance|
|[Auto On]⇒(Off)|Mode hand/auto|À distance|
|Toutes les touches|Local|Local|
|Toutes les touches|À distance|À distance|

**Tableau 11.1 Configurations des références locale et distante**

### 11.2.2 Utilisation à distance des références

L'utilisation à distance des références s'applique au fonctionnement en boucle ouverte et en boucle fermée. Voir l'Illustration 11.3.

Le variateur permet de programmer jusqu'à 8 références prédéfinies. La référence prédéfinie interne active peut être sélectionnée en externe à l'aide des entrées de commande digitales ou du bus de communication série.

Des consignes externes peuvent également être fournies au variateur, le plus souvent via une entrée de commande analogique. Toutes les sources de référence et la référence du bus sont ajoutées pour produire la consigne externe totale.

La référence active peut être sélectionnée parmi les éléments suivants :

- Consigne externe

- Référence prédéfinie

- Consigne

- Somme de la consigne externe, de la référence prédéfinie et de la consigne

La référence active peut être mise à l'échelle. La référence externe est calculée comme suit :

   - _Y_

- _Ré f érence_ = _X_ + _X_ × 100

où X est la consigne externe, la référence prédéfinie ou la somme de ces références et Y est le paramétre 3-14 Preset Relative Reference en [%].

Lorsque Y, soit le paramétre 3-14 Preset Relative Reference, est réglé sur 0 %, la mise à l'échelle n'affecte pas la référence.

<span id="page-195"></span>

![](_img/p0195-01.png){width=643px}

**11 11**

![](_img/p0195-03.png){width=236px}

*Illustration 11.3 Gestion des références à distance*

<span id="page-196"></span>

### 11.2.3 Traitement du retour

Le traitement du signal de retour peut être configuré pour fonctionner avec des applications nécessitant un contrôle avancé, comme des consignes et des types de signaux de retour multiples. Voir l'Illustration 11.4. Trois types de contrôle sont fréquents :

##### Zone unique (un seul point de consigne)

Ce type de contrôle est une configuration de base du retour. Le point de consigne 1 est ajouté à toute autre référence (le cas échéant) et un signal de retour est sélectionné.

##### Multizone (un seul point de consigne)

Ce type de commande utilise deux ou trois capteurs de retour mais un seul point de consigne. Le retour peut être ajouté, enlevé ou réparti. De plus, la valeur maximale ou minimale peut être utilisée. Le point de consigne 1 est utilisé exclusivement dans cette configuration.

##### Multizone (point de consigne/retour)

La paire point de consigne/retour avec la plus grande différence contrôle la vitesse du variateur. La valeur maximum tente de maintenir toutes les zones à leur point de consigne respectif ou en dessous, tandis que la valeur minimum tente de maintenir toutes les zones à leur point de consigne ou au-dessus.

##### Exemple

Une application à 2 zones et 2 points de consigne. Le point de consigne de la zone 1 est 15 bars et le retour est 5,5 bars. Le point de consigne de la zone 2 est 4,4 bars et le retour est 4,6 bars. Si maximum est sélectionné, la consigne et le signal de retour de la zone 2 sont envoyés au régulateur PID, puisque la différence est la plus petite (le signal de retour est supérieur à la consigne, ce qui donne une différence négative). Si minimum est sélectionné, la consigne et le signal de retour de la zone 1 sont envoyés au régulateur PID, puisque la différence est plus importante (le signal de retour est inférieur à la consigne, ce qui donne une différence positive).

![](_img/p0196-13.png){width=639px}

**Illustration 11.4 Schéma fonctionnel du traitement du signal de retour**

<span id="page-197"></span>

##### Conversion du signal de retour

Dans certaines applications, la conversion du signal de retour est utile. Par exemple, on peut utiliser un signal de pression pour fournir un signal de retour de débit. Puisque la racine carrée de la pression est proportionnelle au débit, la racine carrée du signal de pression donne une valeur proportionnelle au débit (voir l'Illustration 11.5).

![](_img/p0197-06.png){width=474px}

**Illustration 11.5 Conversion du signal de retour**

### 11.2.4 Vue d'ensemble de la structure de contrôle

La structure de contrôle est un process logiciel contrôlant le moteur en fonction de références définies par l'utilisateur (p. ex. tr/min) et de l'utilisation ou non d'un signal de retour (boucle fermée/boucle ouverte). L'opérateur définit le contrôle dans le paramétre 1-00 Configuration Mode.

Les structures de contrôle sont comme suit :

##### Structure de contrôle en boucle ouverte

- Vitesse moteur (tr/min)

- Couple (Nm)

##### Structure de contrôle en boucle fermée

- Vitesse moteur (tr/min)

- Couple (Nm)

- Process (unités définies par l'utilisateur, p. ex. pied, l/min, psi, %, bar)

<span id="page-198"></span>

### 11.2.5 Structure de contrôle en boucle ouverte

En mode boucle ouverte, le variateur utilise 1 ou plusieurs références (locales ou distantes) pour contrôler la vitesse ou le couple du moteur. Il existe 2 types de contrôle en boucle ouverte :

- Commande de vitesse. Aucun signal de retour du moteur.

- Commande de couple. Utilisée en mode VVC<sup>+</sup> . Cette fonction est utilisée dans des applications mécaniques robustes mais la précision est limitée. La fonction de couple en boucle ouverte fonctionne uniquement dans un sens de vitesse. Le couple est calculé en fonction de la mesure de courant du variateur. Voir le chapitre 12 Exemples d’applications.

Dans la configuration présentée sur l'Illustration 11.6, le variateur fonctionne en mode boucle ouverte. Il reçoit une entrée du LCP (mode Hand-On) ou via un signal distant (mode Auto-On). Le signal (référence de vitesse) est reçu et conditionné par :

- les limites de vitesse minimum et maximum programmées du moteur (en tr/min et Hz) .

- les temps d'accélération et de décélération .

- le sens de rotation du moteur.

La référence est ensuite transmise pour contrôler le moteur.

![](_img/p0198-12.png){width=641px}

*Illustration 11.6 Schéma fonctionnel d'une structure de contrôle en boucle ouverte*

### 11.2.6 Structure de contrôle en boucle fermée

En mode boucle fermée, le variateur utilise 1 ou plusieurs références (locales ou distantes) et des capteurs de signal de retour pour contrôler le moteur. Le variateur reçoit un signal de retour d'un capteur du système. Il compare ensuite ce signal de retour à une valeur de référence du point de consigne et détermine l'écart éventuel entre ces deux signaux. Le variateur ajuste alors la vitesse du moteur pour corriger cet écart.

Prenons par exemple une application de pompe dans laquelle la vitesse de la pompe est régulée de façon à ce que la pression statique dans la conduite soit constante (voir l'Illustration 11.7). Le variateur reçoit un signal de retour d'un capteur du système. Il compare ce signal de retour à une valeur de référence du point de consigne et détermine l'écart éventuel entre ces deux signaux. Il ajuste alors la vitesse du moteur pour compenser cet écart.

La consigne de la pression statique souhaitée est fournie au variateur comme signal de référence. Un capteur mesure la pression statique réelle dans la conduite et la communique au variateur par un signal de retour. Si le signal de retour est supérieur à la référence du point de consigne, le variateur décélère pour réduire la pression. De la même façon, si la pression de la conduite est inférieure à la référence du point de consigne, le variateur accélère pour augmenter la pression de la pompe.

<span id="page-199"></span>

Il existe trois types de contrôle en boucle fermée :

- Commande de vitesse. Ce type de contrôle nécessite un signal de retour PID de vitesse pour une entrée. Une commande de la vitesse en boucle fermée correctement optimisée est plus précise qu'une commande en boucle ouverte. La commande de vitesse n'est utilisée qu'avec le VLT<sup>®</sup> AutomationDrive FC 302.

- Commande de couple. Utilisée en mode flux avec retour codeur, ce contrôle offre de meilleures performances dans les quatre quadrants et à toutes les vitesses du moteur. La commande de couple n'est utilisée qu'avec le VLT<sup>®</sup> AutomationDrive FC 302.

La fonction de commande de couple est utilisée dans les applications où le couple sur l'arbre de sortie du moteur contrôle l'application, telle que contrôle de la tension. Le réglage du couple s'effectue en définissant une référence analogique, digitale ou contrôlée par bus. En cas d'utilisation de la commande de couple, il est recommandé de réaliser une procédure d'AMA complète car les données correctes du moteur sont cruciales pour une performance optimale.

- Contrôle de process. Utilisé pour contrôler les paramètres de l'application qui sont mesurés par divers capteurs (pression, température et débit) et affectés par le moteur raccordé par l'intermédiaire d'une pompe ou d'un ventilateur.

![](_img/p0199-08.png){width=643px}

**Illustration 11.7 Schéma fonctionnel du contrôleur en boucle fermée**

##### Fonctions programmables

Alors que les valeurs par défaut du variateur en boucle fermée offrent souvent des performances satisfaisantes, le contrôle du système peut souvent être optimisé en ajustant les paramètres PID. Le réglage automatique est fourni pour cette optimisation.

- Régulation inverse – La vitesse du moteur augmente lorsqu'un signal de retour est élevé.

- Fréquence de démarrage – Permet au système d'atteindre rapidement un état d'exploitation avant que le contrôleur du PID reprenne.

- Filtre passe-bas intégré – Réduit le bruit du signal de retour.

### 11.2.7 Traitement de contrôle

Consulter les Paramètres actifs/inactifs dans différents modes de contrôle d'entraînement du guide de programmation pour obtenir un aperçu de la configuration de contrôle disponible pour votre application, selon le choix d'un moteur CA ou d'un moteur PM non saillant.

<span id="page-200"></span>

#### 11.2.7.1 Structure de contrôle en mode VVC<sup>+</sup>

![](_img/p0200-04.png){width=643px}

**Illustration 11.8 Structure de contrôle en configurations boucles ouverte et fermée VVC**<sup>**+**</sup>

Dans l'Illustration 11.8, la référence résultant du système de gestion des références est reçue et soumise à la limite de rampe et de vitesse avant d'être transmise au contrôle du moteur. La sortie du contrôle est alors limitée par la limite de fréquence maximale.

Le Paramétre 1-01 Motor Control Principle est réglé sur [1] VVC<sup>+</sup> et le paramétre 1-00 Configuration Mode sur [0] Boucle ouverte vit. Si le paramétre 1-00 Configuration Mode est réglé sur [1] Boucle fermée vit., la référence résultante passe de la limite de rampe et de vitesse à un régulateur PID de vitesse. Les paramètres du régulateur PID de vitesse se trouvent dans le groupe de paramètres 7-0* PID vit.régul. La référence résultant du régulateur PID de vitesse est transmise au contrôle du moteur soumis à la limite de fréquence.

Sélectionner [3] Process au paramétre 1-00 Configuration Mode afin d'utiliser le régulateur PID de process pour le contrôle en boucle fermée, de la vitesse ou de la pression par exemple, dans l'application contrôlée. Les paramètres du process PID se trouvent dans les groupes de paramètres 7-2* PIDproc/ ctrl retour et 7-3* PID proc./Régul.

<span id="page-201"></span>

#### 11.2.7.2 Structure de contrôle dans flux sans capteur

![](_img/p0201-04.png){width=643px}

**Illustration 11.9 Structure de contrôle en configurations boucles ouverte et fermée flux sans capteur**

Dans l'Illustration 11.9, la référence résultant du système de gestion des références est soumise aux limites de rampe et de vitesse telles que déterminées par les réglages des paramètres indiqués.

Le Paramétre 1-01 Motor Control Principle est réglé sur [2] Flux ss retour et le paramétre 1-00 Configuration Mode sur [0] Boucle ouverte vit. Un signal de retour de la vitesse estimée est généré à destination du PID de vitesse afin de contrôler la fréquence de sortie. Le PID de vitesse doit être défini avec ses paramètres P, I et D (groupe de paramètres 7-0* PID vit.régul.).

Sélectionner [3] Process au paramétre 1-00 Configuration Mode afin d'utiliser le régulateur PID de process pour le contrôle en boucle fermée de l'application contrôlée. Les paramètres du process PID se trouvent dans les groupes de paramètres 7-2* PID proc./ ctrl retour et 7-3* PID proc./Régul.

<span id="page-202"></span>

#### 11.2.7.3 Structure de contrôle en flux avec signal de retour du moteur

![](_img/p0202-03.png){width=643px}

**Illustration 11.10 Structure de contrôle dans la configuration Flux avec signal de retour du moteur**

Dans l'Illustration 11.10, le contrôle du moteur dans cette configuration repose sur un signal de retour d'un codeur ou un résolveur monté directement sur le moteur (défini au paramétre 1-02 Flux Motor Feedback Source). La référence résultante peut être utilisée comme entrée du régulateur PID de vitesse, ou directement comme référence de couple.

Le Paramétre 1-01 Motor Control Principle est réglé sur [3] Flux retour codeur et le paramétre 1-00 Configuration Mode sur [1] Boucle fermée vit. Les paramètres du régulateur PID de vitesse se trouvent dans le groupe de paramètres 7-0* PID vit.régul.

La commande de couple ne peut être sélectionnée que dans la configuration Flux retour codeur (paramétre 1-01 Motor Control Principle). Lorsque ce mode est sélectionné, l'unité de référence est le Nm. Il ne nécessite aucun retour concernant le couple réel puisque celui-ci est calculé sur la base de la mesure de courant du variateur.

Le régulateur PID de process peut être utilisé pour le contrôle en boucle fermée de la vitesse ou de la pression dans l'appli- **1 11** cation contrôlée. Les paramètres du process PID se trouvent dans les groupes de paramètres 7-2* PIDproc/ ctrl retour et 7-3* PID proc./Régul.

#### 11.2.7.4 Contrôle de courant interne en mode VVC<sup>+</sup>

Lorsque le couple du moteur dépasse les limites de couple définies au paramétre 4-16 Torque Limit Motor Mode, au paramétre 4-17 Torque Limit Generator Mode et au paramétre 4-18 Current Limit, le contrôleur de limite de courant intégral est activé.

Si le variateur est en limite de courant en mode moteur ou en mode régénérateur, il tente de descendre le plus rapidement possible en dessous des limites de couple prédéfinies sans perdre le contrôle du moteur.

<span id="page-203"></span>
