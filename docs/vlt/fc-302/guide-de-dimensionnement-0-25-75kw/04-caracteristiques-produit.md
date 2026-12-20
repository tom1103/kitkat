# 4 Caractéristiques produit

## 4.1 Caractéristiques opérationnelles automatisées

### 4.1.2 Protection contre les surcharges

#### Surtension générée par le moteur

Ces caractéristiques sont actives dès que le variateur de fréquence est en fonctionnement. Elles ne nécessitent aucune programmation ni configuration. Le fait de savoir que ces caractéristiques sont présentes permet d'optimiser la conception d'un système et sans doute d'éviter l'introduction de composants ou fonctionnalités redondants.

Le variateur de fréquence comporte un large éventail de fonctions de protection intégrées afin de le protéger et de protéger également le moteur qu'il fait fonctionner.

### 4.1.1 Protection contre les courts-circuits

#### Moteur (phase-phase)

Une mesure de courant effectuée sur chacune des trois phases moteur ou sur le circuit intermédiaire protège le variateur de fréquence contre les courts-circuits. Un courtcircuit entre 2 phases de sortie se traduit par un surcourant dans l'onduleur. L'onduleur est désactivé si le courant de court-circuit dépasse la valeur limite (alarme 16 Arrêt verrouillé).

#### Côté secteur

Un variateur de fréquence fonctionnant correctement limite le courant qu'il tire de l'alimentation. Il est recommandé d'utiliser des fusibles et/ou des disjoncteurs du côté de l'alimentation comme protection en cas de panne d'un composant interne au variateur de fréquence (première panne). Voir l'chapitre 9.3 Mise sous tension pour plus d'informations.

**AVIS!**

**Ceci est obligatoire pour assurer la conformité à la norme CEI 60364 pour la conformité CE et au NEC 2009 pour la conformité UL.**

#### Résistance de freinage

Le variateur de fréquence est protégé contre les courtscircuits dans la résistance de freinage.

#### Répartition de la charge

Pour protéger le bus CC contre les courts-circuits et les variateurs de fréquence contre les surcharges, installer des fusibles CC en série avec les bornes de répartition de la charge de toutes les unités connectées. Voir l'chapitre 9.6.3 Répartition de la charge pour plus d'informations.

La tension du circuit intermédiaire augmente lorsque le moteur agit comme un alternateur. Ceci se produit dans deux cas :

- La charge entraîne le moteur (à une fréquence de sortie constante générée par le variateur de fréquence) : l'énergie est fournie par la charge.

- Lors de la décélération (rampe descendante), si le moment d'inertie est élevé, le frottement est faible et le temps de rampe de décélération est trop court pour que l'énergie se dissipe sous forme de perte du variateur de fréquence, du moteur et de l'installation.

- Un réglage incorrect de la compensation du glissement risque d'entraîner une tension élevée du circuit intermédiaire.

- Force contre-électromotrice FCEM issue du fonctionnement du moteur PM. Si le moteur PM est en roue libre à un régime élevé, la FCEM peut éventuellement dépasser la tolérance de tension maximum du variateur de fréquence et provoquer des dommages. Pour empêcher cela, la valeur du par. 4-19 Frq.sort.lim.hte est automatiquement limitée sur la base d'un calcul interne reposant sur la valeur des par. 1-40 FCEM à 1000 tr/min., 1-25 Vit.nom.moteur et 1-39 Pôles moteur.

**AVIS!**

**Pour éviter que le moteur dépasse la vitesse limite (en raison d'effets de moulinet excessifs, par ex.), il est alors recommandé de l'équiper d'une résistance de freinage.**

La surtension peut être gérée en utilisant une fonction de freinage (2-10 Fonction Frein et Surtension) et/ou un contrôle de surtension (2-17 Contrôle Surtension).

#### Fonctions de freinage

Raccorder une résistance de freinage pour la dissipation de l'énergie excédentaire. Le raccordement d'une résistance de freinage permet une tension bus CC plus élevée lors du freinage.

Le frein CA permet d'optimiser le freinage sans utiliser de résistance de freinage. Cette fonction contrôle une surmagnétisation du moteur en fonctionnant avec une charge génératorique. Cette fonction peut améliorer l'OVC. L'augmentation des pertes électriques dans le moteur permet aux fonctions OVC d'augmenter le couple de freinage sans dépasser la limite de surtension.

<span id="page-41"></span>

**AVIS!**

**Le frein CA n'est pas aussi efficace que le freinage dynamique par résistance.**

#### Contrôle des surtensions (OVC)

L'OVC réduit le risque d'arrêt du variateur de fréquence en raison d'une surtension sur le circuit intermédiaire. Ceci est géré par l'extension automatique du temps de rampe.

**AVIS!**

**L'OVC peut être activé pour le moteur PM avec tout le cœur de contrôle, les PM VVC**<sup>**plus**</sup> **, Flux OL et Flux CL pour les moteurs PM.**

**AVIS!**

**N'active pas le contrôle de surtension dans les applications de levage.**

### 4.1.3 Détection de phase moteur

### manquante

#### Limite courant

La limite de courant est contrôlée au par. 4-18 Limite courant et le temps avant que le variateur de fréquence ne se déclenche est contrôlé au par. 14-24 Délais Al./Limit.C.

#### Limite vitesse

Vitesse limite min. : 4-11 Vit. mot., limite infér. [tr/min] ou le par. 4-12 Vitesse moteur limite basse [Hz] limite la gamme de vitesse d'exploitation entre 30 et 50/60 Hz, par exemple. **4 4**

Vitesse limite max. : (4-13 Vit.mot., limite supér. [tr/min] ou 4-19 Frq.sort.lim.hte) limite la fréquence de sortie max. à celle qu'est capable de fournir le variateur de fréquence.

#### ETR

ETR est une caractéristique électronique qui simule un relais bimétallique en s'appuyant sur des mesures internes. La caractéristique est indiquée sur l'Illustration 4.1.

#### Limite tension

L'onduleur s'arrête afin de protéger les transistors et les condensateurs du circuit intermédiaire quand un certain niveau de tension programmé en dur est atteint.

#### Surtempérature

La fonction de détection de phase moteur manquante (4-58 Surv. phase mot.) est activée par défaut pour éviter l'endommagement du moteur s'il manque une phase moteur. Le réglage par défaut est de 1 000 ms, mais il peut être ajusté pour une détection plus rapide.

### 4.1.4 Détection de défaut de phase secteur

Un fonctionnement dans des conditions de déséquilibre important réduit la durée de vie du moteur. Les conditions sont considérées comme sévères si le moteur fonctionne continuellement à hauteur de la charge nominale. Le réglage par défaut déclenche le variateur de fréquence en cas de déséquilibre du secteur (14-12 Fonct.sur désiqui.réseau).

### 4.1.5 Commutation sur la sortie

Une commutation sur la sortie entre le moteur et le variateur de fréquence est autorisée. Des messages d'erreur peuvent apparaître. Activer le démarrage à la volée pour « rattraper » un moteur qui tourne à vide.

### 4.1.6 Protection surcharge

#### Limite couple

La caractéristique de limite de couple protège le moteur contre les surcharges indépendamment de la vitesse. La limite de couple est contrôlée au par. 4-16 Mode moteur limite couple et/ou au par. 4-17 Mode générateur limite couple et le temps avant que l'avertissement de limite de couple ne se déclenche est contrôlé au par. 14-25 Délais Al./C.limit ?.

Le variateur de fréquence comporte des capteurs de température intégrés et réagit immédiatement aux valeurs critiques via les limites programmées en dur.

### 4.1.7 Protec. rotor verrouillé

Dans certaines situations, le rotor se verrouille suite à une charge excessive ou à d'autres facteurs (le palier ou l'application crée une situation de rotor verrouillé). Cela entraîne une surchauffe de l'enroulement du moteur (le mouvement libre du rotor est nécessaire pour un refroidissement correct). Le variateur de fréquence est capable de détecter la situation de rotor verrouillé avec un contrôle de flux PM en boucle ouverte et un contrôle PM VVC<sup>plus</sup> (30-22 Locked Rotor Protection).

### 4.1.8 Déclassement automatique

Le variateur vérifie constamment les niveaux critiques :

- haute température critique sur la carte de commande ou le radiateur ;

- charge moteur élevée ;

- haute tension du circuit intermédiaire ;

- vitesse du moteur faible.

En réponse à un niveau critique, le variateur de fréquence ajuste la fréquence de commutation. Pour des températures internes élevées et critiques, ainsi que pour une vitesse du moteur faible, le variateur de fréquence peut également forcer le modèle PWM sur SFAVM.

<span id="page-42"></span>

**AVIS!**

**Le déclassement automatique est différent lorsque le par. 14-55 Filtre de sortie est réglé sur [2] Filtre sinusoïdal fixe.**

### 4.1.9 Optimisation automatique de l'énergie (AEO)

L'optimisation automatique de l'énergie (AEO) s'adresse au variateur de fréquence pour surveiller en permanence la charge sur le moteur et ajuster la tension de sortie afin de maximiser le rendement. En charge légère, la tension est réduite et le courant du moteur est minimisé. Le moteur bénéficie d'un meilleur rendement, d'un chauffage réduit et d'un fonctionnement plus silencieux. Il n'est pas nécessaire de sélectionner une courbe V/Hz car le variateur de fréquence ajuste automatiquement la tension du moteur.

### 4.1.10 Modulation automatique de la fréquence de commutation

Le variateur de fréquence génère de courtes impulsions électriques afin de former un modèle d'onde CA. La fréquence porteuse correspond au rythme de ces impulsions. Une fréquence porteuse faible (rythme faible) provoque du bruit dans le moteur, rendant la fréquence porteuse préférable. Une fréquence porteuse élevée génère toutefois de la chaleur dans le variateur de fréquence, ce qui peut limiter la quantité de courant disponible pour le moteur. L'utilisation de transistors bipolaires à porte isolée (IGBT) est synonyme de commutation haute vitesse.

La modulation automatique de la fréquence de commutation régule ces conditions automatiquement pour fournir la plus haute fréquence porteuse sans surchauffe du variateur de fréquence. En fournissant une fréquence porteuse régulée élevée, elle réduit le son du moteur à basse vitesse, lorsque le contrôle du bruit audible est critique et produit une puissance de sortie totale vers le moteur lorsque la demande le requiert.

### 4.1.11 Déclassement automatique pour fréquence porteuse élevée

Le variateur de fréquence a été conçu pour un fonctionnement continu à pleine charge à des fréquences porteuses comprises entre 3,0 et 4,5 kHz. Une fréquence porteuse supérieure à 4,5 kHz augmente la chaleur dans le variateur de fréquence et requiert un déclassement du courant de sortie.

Le variateur de fréquence comporte une fonction automatique : le contrôle de la fréquence porteuse dépendant de la charge. Cette fonction permet au moteur de pouvoir profiter de la fréquence porteuse la plus élevée possible permise par la charge.

### 4.1.12 Performance de fluctuation de la puissance

Le variateur de fréquence supporte les fluctuations du secteur telles que les transitoires, les pertes transitoires, les courtes baisses de tension et les surtensions. Le variateur de fréquence compense automatiquement les tensions d'entrée de ±10 % de la valeur nominale afin de fournir une tension moteur et un couple à plein régime. Avec le redémarrage automatique sélectionné, le variateur de fréquence s'allume après le déclenchement de la tension. Avec le démarrage à la volée, le variateur de fréquence synchronise la rotation du moteur avant le démarrage.

### 4.1.13 Atténuation des résonances

Le bruit de résonance du moteur haute fréquence peut être éliminé par l'atténuation des résonances. L'atténuation des fréquences à sélection manuelle ou automatique est disponible.

### 4.1.14 Ventilateurs à température contrôlée

Des capteurs placés dans le variateur de fréquence permettent de contrôler la température des ventilateurs de refroidissement internes. Le ventilateur de refroidissement ne fonctionne pas pendant le fonctionnement à faible charge ou en mode veille ou en pause. Cela réduit le bruit, augmente l'efficacité et prolonge la durée de vie du ventilateur.

### 4.1.15 Conformité CEM

Les interférences électromagnétiques (IEM) ou les interférences radio-électriques (RFI, en cas de radiofréquences) sont des perturbations qui peuvent affecter un circuit électrique à cause d'une induction ou d'un rayonnement électromagnétique à partir d'une source externe. Le variateur de fréquence a été conçu pour être conforme à la norme sur les produits CEM pour les variateurs CEI 61-800-3 ainsi qu'à la norme EN 55011. Pour respecter les niveaux d'émission de la norme EN 55011, le câble du moteur doit être blindé et correctement terminé. Pour plus d'informations concernant la performance CEM, consulter le chapitre 5.2.1 Résultats des essais CEM.

<span id="page-43"></span>

### 4.1.16 Isolation galvanique des bornes de commande

Toutes les bornes de commande et de relais de sortie sont galvaniquement isolées de l'alimentation. Cela signifie que le circuit de commande est entièrement protégé du courant d'entrée. Les bornes de relais de sortie ont besoin de leur propre mise à la terre. Cette isolation est conforme aux exigences strictes de PELV pour l'isolation.

Les composants de l'isolation galvanique sont les suivants :

- L'alimentation, notamment l'isolation du signal

- Le pilotage des IGBT, des transformateurs d'impulsions et des coupleurs optoélectroniques

- Les transducteurs de courant de sortie à effet Hall

## 4.2 Fonctions de protection de l'application

Ce sont les fonctions les plus courantes programmées pour être utilisées sur le variateur de fréquence pour une meilleure performance du système. Elles nécessitent une programmation ou une configuration minimum. La disponibilité de ces fonctions permet d'optimiser la conception d'un système et sans doute d'éviter l'introduction de fonctionnalités ou de composants redondants. Consulter le Guide de programmation spécifique au produit pour obtenir des instructions sur l'activation de ces fonctions.

### 4.2.1 Adaptation automatique au moteur

L'adaptation automatique au moteur (AMA) est une procédure de test automatisée qui mesure les caractéristiques électriques du moteur. L'AMA fournit un modèle électronique précis du moteur. Elle permet au variateur de fréquence de calculer la performance optimale et l'efficacité avec le moteur. Le recours à la procédure AMA maximise par ailleurs la fonction d'optimisation automatique de l'énergie. L'AMA est réalisée sans rotation du moteur et sans désaccouplage de la charge du moteur.

### 4.2.2 Protection thermique du moteur

La protection thermique du moteur est disponible de 3 façons :

- Via la détection directe de la température par l'un des éléments suivants :

   - capteur PTC ou KTY dans les bobines du moteur et connecté à une entrée analogique ou digitale

   - le capteur PT100 ou PT1000 dans les bobines ou paliers du moteur, connecté à la carte d'entrée de capteur MCB 114

   - L'entrée de thermistance PTC sur la carte thermistance PTC MCB 112 (agréée ATEX)

- Un thermocontact mécanique (type Klixon) sur l'entrée digitale

- Via le relais thermique électronique intégré (ETR).

L'ETR calcule la température du moteur en mesurant le courant, la fréquence et le temps de fonctionnement. Le variateur de fréquence affiche la charge thermique sur le moteur en pourcentage et peut émettre un avertissement à une consigne de surcharge programmable. Des options programmables en cas de surcharge permettent au variateur de fréquence d'arrêter le moteur, de réduire la sortie ou d'ignorer la condition. Même à faible vitesse, le variateur de fréquence satisfait aux normes sur les surcharges de moteurs électroniques I2t de classe 20.

![](_img/p0043-22.png){width=302px}

*Illustration 4.1 Caractéristiques ETR*

<span id="page-44"></span>

L'axe des abscisses indique le rapport entre Imoteur et Imoteur nominale. L'axe des ordonnées représente le temps en secondes avant que l'ETR ne se déclenche et fasse disjoncter le variateur de fréquence. Ces courbes montrent la vitesse nominale caractéristique à deux fois la vitesse nominale et à 0,2 fois la vitesse nominale.

À vitesse plus faible, l'ETR se déclenche à une chaleur inférieure en raison du refroidissement moindre du moteur. De cette façon, le moteur est protégé contre les surchauffes même à une vitesse faible. La caractéristique ETR calcule la température du moteur en fonction du courant et de la vitesse réels. La température calculée est visible en tant que paramètre d'affichage au par. 16-18 Thermique moteur.

Une version spéciale de l'ETR est également disponible pour les moteurs Ex-e dans les zones ATEX. Cette fonction permet de saisir une courbe spécifique pour protéger le moteur Ex-e. Le Guide de programmation guide l'utilisation dans la configuration.

### 4.2.3 Panne de secteur

En cas de panne de secteur, le variateur de fréquence continue de fonctionner jusqu'à ce que la tension présente sur le circuit intermédiaire chute en dessous du seuil d'arrêt minimal, qui est généralement inférieur de 15 % à la tension nominale d'alimentation secteur du variateur. La tension secteur disponible avant la panne et la charge du moteur déterminent le temps qui s'écoule avant l'arrêt en roue libre du variateur de fréquence.

Le variateur de fréquence peut être configuré (14-10 Panne secteur) sur différents types de comportement pendant les chutes de tension, par exemple :

- Alarme verrouillée lorsque le circuit intermédiaire est épuisé

- Roue libre avec démarrage à la volée lors du retour du secteur (1-73 Démarr. volée)

- Sauvegarde cinétique

#### Sauvegarde cinétique

Cette sélection permet au variateur de fréquence de fonctionner tant qu'il reste de l'énergie dans le système. Pour les pannes courtes, le fonctionnement est rétabli dès le retour du courant, sans arrêter l'application ou sans perdre à aucun moment le contrôle. Plusieurs variantes de sauvegarde cinétique peuvent être sélectionnées.

Le comportement du variateur de fréquence en cas de chute de la tension peut être configuré aux par. 14-10 Panne secteur et 1-73 Démarr. volée.

### 4.2.4 Régulateur PID intégré

Le contrôleur à action par dérivation, intégral, différentiel (PID) intégré est disponible, ce qui permet d'éliminer le besoin de dispositifs de contrôle auxiliaires. Le contrôleur du PID maintient un contrôle constant des systèmes en boucle fermée lorsque la pression, le débit, la température régulés ou toute autre configuration système doivent être conservés. Le variateur de fréquence peut fournir un contrôle autosuffisant de la vitesse du moteur en réponse à des signaux de retour des capteurs distants.

Le variateur de fréquence adapte 2 signaux de retour de 2 dispositifs différents. Cette fonction permet de réguler un système avec des conditions de retour différentes. Le variateur de fréquence prend des décisions de contrôle en comparant les deux signaux afin d'optimiser la performance du système.

### 4.2.5 Redémarrage automatique

Le variateur de fréquence peut être programmé pour redémarrer automatiquement le moteur après un déclenchement mineur tel qu'une perte de puissance momentanée ou une fluctuation. Cette fonction élimine le besoin de réinitialisation automatique et améliore l'exploitation automatisée de systèmes contrôlés à distance. Le nombre de tentatives de redémarrage ainsi que le temps écoulé entre les tentatives peuvent être limités.

- Décélération ctrlée

#### Démarrage à la volée

Cette sélection permet de rattraper un moteur, à la volée, p. ex. à cause d'une panne de courant. Cette option est très importante pour les centrifugeuses et les ventilateurs.

### 4.2.6 Démarrage à la volée

Le démarrage à la volée permet au variateur de fréquence de se synchroniser avec une rotation du moteur en marche jusqu'à la pleine vitesse, dans les deux sens. Cela évite les déclenchements dus à une surintensité. Cela réduit les contraintes mécaniques sur le système car le moteur ne reçoit aucun changement soudain de la vitesse lorsque le variateur de fréquence démarre.

<span id="page-45"></span>

### 4.2.7 Couple complet à vitesse réduite

Le variateur de fréquence suit une courbe V/Hz variable pour fournir un couple moteur complet, même à vitesse réduite. Le couple de sortie total peut correspondre à la vitesse de fonctionnement maximum du moteur. Au contraire, les convertisseurs à couple variable fournissent un couple de moteur réduit à faible vitesse et les convertisseurs à couple constant fournissent une tension excessive, de la chaleur et un bruit du moteur à un niveau inférieur à la vitesse totale.

### 4.2.8 Bipasse de fréquence

Sur certaines applications, le système peut présenter des vitesses opérationnelles qui créent une résonance mécanique. Cela génère un bruit excessif et endommage certainement les composants mécaniques du système. Le variateur de fréquence est doté de quatre largeurs de bande de fréquence de dérivation programmables. Ces dernières permettent au moteur de dépasser les vitesses qui induisent une résonance du système.

### 4.2.9 Préchauffage du moteur

Pour préchauffer un moteur dans un environnement humide, une petite quantité de courant CC peut être chargée en continu dans le moteur pour le protéger de la condensation et des effets d'un démarrage à froid. Ceci permet d'éliminer la nécessité d'un appareil individuel de chauffage.

### 4.2.10 4 configurations programmables

Le variateur de fréquence possède quatre process qui peuvent être programmés indépendamment les uns des autres. Avec le multi process, il est possible de basculer entre les fonctions programmées de façon indépendante et activées par des entrées digitales ou une commande série. Des process indépendants sont utilisés par exemple pour modifier des références, pour un fonctionnement jour/nuit ou été/hiver ou pour contrôler plusieurs moteurs. Le process actif est affiché sur le LCP.

Les données de process peuvent être copiées d'un variateur de fréquence à un autre en téléchargeant les informations depuis le LCP amovible.

### 4.2.11 Freinage dynamique

Le freinage dynamique est effectué par :

- **Freinage résistance**

Un frein IGBT maintient la surtension sous un certain seuil en dirigeant l'énergie du frein du moteur vers la résistance de freinage connectée (par. 2-10 Fonction Frein et Surtension = [1]).

- **Frein CA**

L'énergie de freinage est répartie dans le moteur en modifiant les conditions de perte dans le moteur. La fonction de frein CA ne peut pas être utilisée dans les applications avec une fréquence de cycle élevée car cela entraîne une surchauffe du moteur (2-10 Fonction Frein et Surtension = [2]).

- **Freinage CC**

Un courant CC en surmodulation ajouté au courant CA fonctionne comme un frein magnétique (2-02 Temps frein CC ≠ 0 s).

### 4.2.12 Commande de frein mécanique en boucle ouverte

Paramètres de contrôle de l'exploitation d'un frein électromagnétique (mécanique), généralement nécessaire dans les applications de levage.

Pour cela, utiliser une sortie de relais (relais 01 ou 02) ou une sortie digitale programmée (bornes 27 ou 29). Cette sortie est normalement fermée lorsque le variateur de fréquence est incapable de « maintenir » le moteur, par exemple du fait d'une charge trop élevée. Sélectionner [32] Ctrl frein mécanique pour des applications avec un frein électromagnétique au par. 5-40 Fonction relais, 5-30 S.digit.born.27 ou 5-31 S.digit.born.29. En cas de sélection de [32] Ctrl frein mécanique, le frein mécanique est fermé lors du démarrage et jusqu'à ce que le courant de sortie dépasse le niveau sélectionné au par. 2-20 Activation courant frein.Pendant l'arrêt, le frein mécanique s'active jusqu'à ce que la vitesse soit inférieure au niveau spécifié au par. 2-21 Activation vit.frein[tr/mn]. Dans une situation où le variateur de fréquence est en état d'alarme, de surcourant ou de surtension, le frein mécanique est immédiatement mis en circuit. C'est aussi le cas en cas d'absence sûre du couple.

**AVIS!**

**Les caractéristiques du mode protection et du retard de déclenchement (14-25 Délais Al./C.limit ? et 14-26 Temps en U limit.) peuvent retarder l'activation du frein mécanique dans un état d'alarme. Ces caractéristiques doivent être activées pour des applications de levage.**

<span id="page-46"></span>

![](_img/p0046-03.png){width=643px}

**Illustration 4.2 Frein mécanique**

### 4.2.13 Commande de frein mécanique en boucle ouverte/Frein mécanique de levage

Le contrôle du frein mécanique de levage prend en charge les fonctions suivantes :

- 2 voies pour le signal de retour du frein mécanique afin d'assurer une plus grande protection contre les comportements imprévus suite à une rupture de câble

- Surveillance du signal de retour du frein mécanique tout au long du cycle. Cela permet de protéger le frein mécanique - en particulier si plusieurs variateurs de fréquence sont raccordés au même arbre.

- L'absence de rampe d'accélération jusqu'au signal de retour confirme que le frein mécanique est ouvert.

- Contrôle de charge amélioré à l'arrêt. Si le par. 2-23 Activation retard frein est défini trop bas, l'avertissement W22 s'active et le couple ne peut pas suivre une rampe de décélération.

- La transition lorsque le moteur reprend la charge du frein peut être configurée. Le par. 2-28 Facteur amplification gain peut être augmenté afin de minimiser le mouvement. Pour une transition très souple, passer de la commande de vitesse à la commande de position pendant le changement.

   - Régler le par. 2-28 Facteur amplification gain sur 0 pour activer la commande de position pendant le 2-25 Tps déclchment frein. Cela active les paramètres 2-30 Position P Start Proportional Gain à 2-33 Speed PID Start Lowpass Filter Time, paramètres PID pour la commande de position.

<span id="page-47"></span>

![](_img/p0047-03.png){width=637px}

**Illustration 4.3 Séquence de déclenchement du frein pour la commande de frein mécanique pour levage. Cette commande de frein est disponible en FLUX avec signal de retour du moteur uniquement, pour les moteurs PM non saillants et asynchrones.**

Les paramètres 2-26 Réf. couple à 2-33 Speed PID Start Lowpass Filter Time sont disponibles uniquement pour la commande de frein mécanique de levage (FLUX avec signal de retour du moteur). Les paramètres 2-30 Position P Start Proportional Gain à 2-33 Speed PID Start Lowpass Filter Time peuvent être configurés pour une transition très souple de la commande de vitesse à la commande de position pendant le par. 2-25 Tps déclchment frein, temps pendant lequel la charge est transférée du frein mécanique vers le variateur de fréquence. Les par.

2-30 Position P Start Proportional Gain à 2-33 Speed PID Start Lowpass Filter Time sont activés lorsque le par. 2-28 Facteur amplification gain est réglé sur 0. Voir l'Illustration 4.3 pour plus d'informations.

**AVIS!**

**Pour prendre connaissance d'un exemple de commande de frein mécanique avancée pour des applications de levage, voir le chapitre 10 Exemples d'applications.**

<span id="page-48"></span>

### 4.2.14 Contrôleur logique avancé (SLC)

Le contrôleur de logique avancé (SLC) est une séquence d'actions définies par l'utilisateur (voir par. 13-52 Action contr. logique avancé [x]) exécutées par le SLC lorsque l'événement associé défini par l'utilisateur (voir par. 13-51 Événement contr. log avancé [x]) est évalué comme étant VRAI par le SLC.

La condition pour un événement peut être un état particulier ou qu'une sortie provenant d'une règle logique ou d'un opérande comparateur devienne VRAI. Cela entraîne une Action associée tel qu'indiqué sur l'Illustration 4.4.

![](_img/p0048-06.png){width=305px}

Lorsque le dernier événement/action a été exécuté, la séquence recommence à partir de l'événement [0]/action [0]. L'Illustration 4.5 donne un exemple avec 4 événements/ actions :

![](_img/p0048-08.png){width=266px}

**Illustration 4.5 Ordre d'éxécution lorsque 4 événements/ actions sont programmés**

#### Comparateurs

Les comparateurs sont utilisés pour comparer des variables continues (c.-à-d. fréquence de sortie, courant de sortie, entrée analogique, etc.) à des valeurs prédéfinies fixes.

![](_img/p0048-12.png){width=305px}

**Illustration 4.6 Comparateurs**

**Illustration 4.4 Événement SCL et action**

#### Règles de Logique

Les événements et actions sont numérotés et liés par paires. Cela signifie que lorsque l'événement [0] est satisfait (atteint la valeur VRAI), l'action [0] est exécutée. Après cela, les conditions d'événement [1] sont évaluées et si elles s'avèrent être VRAI, l'action [1] est exécutée et ainsi de suite. Un seul événement est évalué à chaque fois. Si un événement est évalué comme étant FAUX, rien ne se passe (dans le SLC) pendant l'intervalle de balayage en cours et aucun autre événement n'est évalué. Cela signifie que lorsque le SLC démarre, il évalue l'événement [0] (et uniquement l'événement [0]) à chaque intervalle de balayage. Uniquement lorsque l'événement [0] est évalué comme étant vrai (TRUE), le SLC exécute l'action [0] et commence l’évaluation de l'événement [1]. Il est possible de programmer de 1 à 20 événements et actions.

Associer jusqu'à trois entrées booléennes (entrées VRAI/ FAUX) à partir des temporisateurs, comparateurs, entrées digitales, bits d'état et événements à l'aide des opérateurs logiques ET, OU, PAS.

![](_img/p0048-18.png){width=302px}

![](_img/p0048-19.png){width=81px}

**Illustration 4.7 Règles de Logique**

<span id="page-49"></span>

### 4.2.15 Absence sûre du couple

Pour en savoir plus sur l'Absence sûre du couple, se reporter au Manuel d'utilisation de l'Absence sûre du couple des variateurs de fréquence VLT<sup>®</sup> FC Series.

## 4.3 Danfoss VLT<sup>®</sup> FlexConcept<sup>®</sup>

Danfoss VLT<sup>®</sup> FlexConcept<sup>®</sup> est une solution de variateur de fréquence rentable, à haut rendement énergétique et flexible destinée principalement aux convoyeurs. Le concept comprend le variateur VLT<sup>®</sup> OneGearDrive<sup>®</sup> entraîné par le VLT<sup>®</sup> AutomationDrive FC 302 ou le VLT<sup>®</sup> Decentral Drive FCD 302.

OneGearDrive est essentiellement un moteur à aimant permanent avec un engrenage conique. L'engrenage conique peut être fourni avec différents rapports de vitesse.

![](_img/p0049-08.png){width=7px}

![](_img/p0049-09.png){width=234px}

**Illustration 4.8 OneGearDrive**

Le OneGearDrive peut être entraîné par le VLT<sup>®</sup> AutomationDrive FC 302 et le VLT<sup>®</sup> Decentral Drive FCD 302 dans les puissances suivantes en fonction des exigences de l'application réelle :

- 0,75 kW

- 1,1 kW

- 1,5 kW

- 2,2 kW

- 3,0 kW

Lorsque [1] PM, SPM non saillant a été sélectionné au par. du FC 302 ou du FCD 302, le OneGearDrive peut être sélectionné au par. 1-11 Fabricant moteur et les paramètres recommandés sont définis automatiquement.

Pour plus d'informations, consulter le Guide de programmation des VLT<sup>®</sup> AutomationDrive FC 301/FC 302, le Guide de sélection du VLT<sup>®</sup> [OneGearDrive et www.danfoss.com/](http://www.danfoss.com/BusinessAreas/DrivesSolutions/VLTFlexConcept/) [BusinessAreas/DrivesSolutions/VLTFlexConcept/](http://www.danfoss.com/BusinessAreas/DrivesSolutions/VLTFlexConcept/)

<span id="page-50"></span>
