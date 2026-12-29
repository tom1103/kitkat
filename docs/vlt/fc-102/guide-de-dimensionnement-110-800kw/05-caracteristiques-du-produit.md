# 5 Caractéristiques du produit

## 5.1 Caractéristiques opérationnelles automatisées

### 5.1.2 Protection contre la surtension

#### Surtension générée par le moteur

Les caractéristiques opérationnelles automatisées sont actives lorsque le variateur est en fonctionnement. La plupart ne nécessitent aucune programmation ni configuration. Le variateur comporte un large éventail de fonctions de protection intégrées afin de se protéger et de protéger également le moteur qu'il fait fonctionner.

Pour plus d'informations sur l'une des configurations requises, en particulier les paramètres du moteur, consulter le guide de programmation.

### 5.1.1 Protection contre les courts-circuits

#### Moteur (phase-phase)

Une mesure de courant effectuée sur chacune des trois phases moteur protège le variateur contre les courtscircuits. Un court-circuit entre deux phases de sortie se traduit par un surcourant dans l'onduleur. L'onduleur est désactivé si le courant de court-circuit dépasse la valeur limite (alarme 16, Trip Lock (Alarme verrouillée)).

#### Côté secteur

Un variateur fonctionnant correctement limite le courant qu'il tire de l'alimentation. Il est néanmoins recommandé d'utiliser des fusibles et/ou des disjoncteurs du côté de l'alimentation comme protection en cas de panne d'un composant interne au variateur (première panne). Des fusibles doivent être installés côté secteur pour la conformité UL.

**AVIS!**

**L'utilisation de fusibles et/ou de disjoncteurs est obligatoire afin d'assurer la conformité aux normes CEI 60364 pour CE et NEC 2009 pour UL.**

#### Résistance de freinage

Le variateur est protégé contre les courts-circuits dans la résistance de freinage.

#### Répartition de la charge

Pour protéger le bus CC contre les courts-circuits et les variateurs contre la surcharge, installer des fusibles CC en série avec les bornes de répartition de la charge de toutes les unités connectées.

La tension dans le circuit intermédiaire augmente lorsque le moteur est utilisé comme générateur. Cette situation se présente dans les cas suivants :

- La charge fait tourner le moteur à une fréquence de sortie constante générée par le variateur, ce **5 5**

- qui signifie que l’énergie est fournie par la charge.

- Lors de la décélération (arrêt en rampe), si le moment d’inertie est élevé, le frottement est faible et le temps de rampe de décélération est trop court pour que l’énergie se dissipe sous forme de perte dans l’ensemble du système d’entraînement.

- Un réglage incorrect de la compensation du glissement entraîne une tension plus élevée du circuit intermédiaire.

- Force contre-électromotrice FCEM issue du fonctionnement du moteur PM. Si le moteur PM est en roue libre à un régime élevé, la FCEM peut éventuellement dépasser la tolérance de tension maximum du variateur et provoquer des dommages. Pour empêcher cela, la valeur du paramétre 4-19 Max Output Frequency est automatiquement limitée sur la base d’un calcul interne reposant sur la valeur du paramétre 1-40 Back EMF at 1000 RPM, du paramétre 1-25 Motor Nominal Speed et du paramétre 1-39 Motor Poles.

**AVIS!**

**Pour éviter que le moteur dépasse la vitesse limite (par exemple à cause d’une charge entraînante trop importante), équiper le variateur d’une résistance de freinage.**

La surtension peut être gérée en utilisant une fonction de freinage (paramétre 2-10 Brake Function) et/ou un contrôle de surtension (paramétre 2-17 Over-voltage Control).

#### Fonctions de freinage

Raccorder une résistance de freinage pour la dissipation de l’énergie excédentaire. Le raccordement d’une résistance de freinage permet une tension bus CC plus élevée lors du freinage.

Le freinage CA permet d’améliorer le freinage sans utiliser de résistance de freinage. Cette fonction commande une surmagnétisation du moteur lorsque celui-ci sert de générateur. L’augmentation des pertes électriques dans le moteur permet aux fonctions OVC d’augmenter le couple de freinage sans dépasser la limite de surtension.

<span id="page-20"></span>

**AVIS!**

**Le freinage CA n’est pas aussi efficace que le freinage dynamique par résistance.**

#### Contrôle de la surtension (OVC)

En allongeant automatiquement la rampe de décélération, l’OVC réduit le risque d’arrêt du variateur en raison d’une surtension sur le circuit intermédiaire.

**AVIS!**

**L’OVC peut être activé pour un moteur PM dans tous les modes de contrôle, les PM VVC**<sup>**+**</sup> **, Flux OL et Flux CL pour les moteurs PM.**

### 5.1.3 Détection d'absence de phase moteur

La fonction de détection d'absence de phase moteur (paramétre 4-58 Missing Motor Phase Function) est activée par défaut pour éviter l'endommagement du moteur s'il manque une phase moteur. Le réglage par défaut est de 1 000 ms, mais il peut être ajusté pour une détection plus rapide.

### 5.1.4 Détection de déséquilibre de tension d’alimentation

Une exploitation dans des conditions de déséquilibre important de la tension d’alimentation réduit la durée de vie du moteur et du variateur. Les conditions sont considérées comme sévères si le moteur fonctionne continuellement à hauteur de la charge nominale. Le réglage par défaut arrête le variateur en cas de déséquilibre de la tension d’alimentation (paramétre 14-12 Response to Mains Imbalance).

### 5.1.5 Commutation sur la sortie

Il est permis d'ajouter un commutateur à la sortie entre le moteur et le variateur, mais cela peut entraîner l'affichage de messages d'erreur. Danfoss ne recommande pas d'utiliser cette fonction sur des variateurs 525-690 V reliés à un réseau électrique IT.

### 5.1.6 Protection surcharge

#### Limite de couple

La caractéristique de limite de couple protège le moteur contre les surcharges indépendamment de la vitesse. La limite de couple est contrôlée au paramétre 4-16 Torque Limit Motor Mode et au paramétre 4-17 Torque Limit Generator Mode. Le temps avant que l’avertissement de limite de couple ne se déclenche est contrôlé au paramétre 14-25 Trip Delay at Torque Limit.

#### Limite de courant

La limite de courant est contrôlée au paramétre 4-18 Current Limit et le temps avant que le variateur ne s’arrête est contrôlé au paramétre 14-24 Trip Delay at Current Limit.

#### Vitesse limite

Vitesse limite minimale : le Paramétre 4-11 Motor Speed Low Limit [RPM] ou le paramétre 4-12 Motor Speed Low Limit [Hz] limite la plage de vitesses d’exploitation minimum du variateur.

Vitesse limite maximale : le Paramétre 4-13 Motor Speed High Limit [RPM] ou le paramétre 4-19 Max Output Frequency limite la fréquence de sortie maximum que le variateur peut fournir.

#### Relais thermique électronique (ETR)

ETR est une caractéristique électronique qui simule un relais bimétallique en s’appuyant sur des mesures internes. La courbe caractéristique est indiquée sur l’Illustration 5.1.

#### Limite tension

L’onduleur s’arrête afin de protéger les transistors et les condensateurs du circuit intermédiaire quand un certain niveau de tension programmé en dur est atteint.

#### Surtempérature

Le variateur comporte des capteurs de température intégrés et réagit immédiatement aux valeurs critiques via les limites programmées en dur.

### 5.1.7 Protection rotor verrouillé

Dans certaines situations, le rotor se verrouille suite à une charge excessive ou à d'autres facteurs. Le rotor verrouillé ne présente pas une capacité de refroidissement suffisante, ce qui peut surchauffer le bobinage du moteur. Le variateur est capable de détecter la situation de rotor verrouillé avec un contrôle de flux PM en boucle ouverte et un contrôle PM VVC<sup>+</sup> (paramétre 30-22 Locked Rotor Detection).

### 5.1.8 Déclassement automatique

Le variateur vérifie constamment les niveaux critiques suivants :

- température trop élevée sur la carte de commande ou le dissipateur de chaleur

- charge moteur élevée

- haute tension du circuit intermédiaire

- vitesse du moteur faible.

En réponse à un niveau critique, le variateur ajuste la fréquence de commutation. Pour des températures internes élevées, ainsi que pour une vitesse du moteur faible, le variateur peut également forcer le modèle PWM sur SFAVM.

<span id="page-21"></span>

**AVIS!**

**Le déclassement automatique est différent lorsque le paramétre 14-55 Output Filter est réglé sur [2] Filtre sinus fixe.**

### 5.1.9 Optimisation automatique de l’énergie

L'optimisation automatique de l'énergie (AEO) s'adresse au variateur pour surveiller la charge sur le moteur en continu et ajuster la tension de sortie afin de maximiser le rendement. En charge légère, la tension est réduite et le courant du moteur est minimisé. Le moteur profite :

- d'un meilleur rendement

- d'un chauffage réduit

- d'un fonctionnement plus silencieux.

Il n'est pas nécessaire de sélectionner une courbe V/Hz car le variateur ajuste automatiquement la tension du moteur.

### 5.1.10 Modulation automatique de la fréquence de commutation

Le variateur génère de courtes impulsions électriques afin de former un modèle d'onde CA. La fréquence de commutation correspond au rythme de ces impulsions. Une fréquence de commutation faible (rythme faible) provoque du bruit dans le moteur, il est donc préférable d'opter pour une fréquence de commutation plus élevée. Une fréquence de commutation élevée génère toutefois de la chaleur dans le variateur, ce qui peut limiter la quantité de courant disponible pour le moteur.

La modulation automatique de la fréquence de commutation régule ces conditions automatiquement pour fournir la plus haute fréquence de commutation sans surchauffe du variateur. En fournissant une fréquence de commutation régulée élevée, elle réduit le son du moteur à basse vitesse, lorsque le contrôle du bruit audible est critique et produit une puissance de sortie totale vers le moteur lorsque la demande le requiert.

### 5.1.11 Déclassement automatique pour fréquence de commutation élevée

Le variateur a été conçu pour un fonctionnement continu à pleine charge à des fréquences de commutation comprises entre 1,5 et 2 kHz pour 380-480 V, et 1 et 1,5 kHz pour 525-690 V. La plage de fréquences dépend de la puissance et de la tension nominale. Une fréquence de commutation supérieure à la plage maximale autorisée augmente la chaleur dans le variateur et requiert un déclassement du courant de sortie.

Le variateur comporte une fonction automatique : le contrôle de la fréquence de commutation dépendant de la charge. Cette fonction permet au moteur de profiter de la fréquence de commutation la plus élevée possible permise par la charge.

### 5.1.12 Performance de fluctuation de la puissance

Le variateur supporte les fluctuations du secteur telles que les :

- transitoires

- chutes de courant momentanées

- brèves chutes de tension

- surtensions.

Le variateur compense automatiquement les tensions d'entrée de ± 10 % de la valeur nominale afin de fournir une tension nominale du moteur et un couple à plein régime. Avec le redémarrage automatique sélectionné, le variateur se met sous tension après le déclenchement de la tension. Avec le démarrage à la volée, le variateur synchronise la rotation du moteur avant le démarrage.

### 5.1.13 Atténuation des résonances

L'atténuation des résonances élimine le bruit de résonance du moteur haute fréquence. L'atténuation des fréquences à sélection manuelle ou automatique est disponible.

### 5.1.14 Ventilateurs à température contrôlée

Des capteurs placés dans le variateur régulent l'exploitation des ventilateurs de refroidissement internes. Souvent, les ventilateurs de refroidissement ne fonctionnent pas à faible charge ou en mode veille ou en pause. Ces capteurs réduisent le bruit, augmentent l'efficacité et prolongent la durée de vie du ventilateur.

### 5.1.15 Conformité CEM

Les interférences électromagnétiques (EMI) et les interférences radio-électriques (RFI) sont des perturbations qui peuvent affecter un circuit électrique à cause d'une induction ou d'un rayonnement électromagnétique à partir d'une source externe. Le variateur a été conçu pour être conforme à la norme sur les produits CEM pour les variateurs CEI 61-800-3 ainsi qu'à la norme européenne EN 55011. Les câbles du moteur doivent être blindés et correctement terminés pour respecter les niveaux d'émission de la norme EN 55011. Pour plus d'informations concernant la performance CEM, consulter le chapitre 10.14.1 Résultats des essais CEM.

<span id="page-22"></span>

### 5.1.16 Isolation galvanique des bornes de commande

### 5.2.3 Protection thermique du moteur

La protection thermique du moteur est disponible :

Toutes les bornes de commande et de relais de sortie sont galvaniquement isolées de l'alimentation secteur, ce qui protège entièrement le circuit de commande du courant d'entrée. Les bornes de relais de sortie ont besoin de leur propre mise à la terre. Cette isolation est conforme aux exigences strictes de tension extrêmement basse (PELV) pour l'isolation.

#### Les composants de l'isolation galvanique sont les suivants :

- l'alimentation, notamment l'isolation du signal

- le pilotage des IGBT, des transformateurs d'impulsions et des coupleurs optoélectroniques

- les transducteurs de courant de sortie à effet Hall.

## 5.2 Fonctions de protection de l'application

Les fonctions personnalisées des applications sont les fonctions les plus couramment programmées sur le variateur pour une meilleure performance du système. Elles nécessitent une programmation ou une configuration minimum. Consulter le guide de programmation pour obtenir des instructions sur l'activation de ces fonctions.

### 5.2.1 Adaptation automatique au moteur

L'adaptation automatique au moteur (AMA) est une procédure de test automatisée qui mesure les caractéristiques électriques du moteur. L'AMA fournit un modèle électronique précis du moteur, ce qui permet au variateur de calculer la performance optimale et le rendement. Le recours à la procédure AMA maximise par ailleurs la fonction d'optimisation automatique de l'énergie du variateur. L'AMA est réalisée sans rotation du moteur et sans désaccouplage de la charge du moteur.

### 5.2.2 Contrôleur intégré du PID

Le contrôleur intégré à action proportionnelle, intégrale, dérivée (PID) élimine le besoin de dispositifs de contrôle auxiliaires. Le contrôleur du PID maintient un contrôle constant des systèmes en boucle fermée lorsque la pression, le débit, la température doivent être régulés ou toute autre configuration système doit être conservée.

- par détection directe de la température à l'aide

   - d'un capteur PTC ou KTY dans les bobinages du moteur et connecté à une entrée analogique ou digitale standard

   - d'un PT100 ou PT1000 dans les bobinages et paliers du moteur, connecté à la carte VLT<sup>®</sup> Sensor Input Card MCB 114

   - d'une entrée de thermistance PTC sur la VLT<sup>®</sup> PTC Thermistor Card MCB 112 (homologuée ATEX)

- par un thermocontact mécanique (type Klixon) sur une entrée digitale

- par relais thermique électronique intégré (ETR).

L'ETR calcule la température du moteur en mesurant le courant, la fréquence et le temps de fonctionnement. Le variateur affiche la charge thermique sur le moteur en pourcentage et peut émettre un avertissement à une consigne de surcharge programmable.

Des options programmables en cas de surcharge permettent au variateur d'arrêter le moteur, de réduire la sortie ou d'ignorer la condition. Même à faible vitesse, le variateur satisfait aux normes sur les surcharges de moteurs électroniques I2t de classe 20.

![](_img/p0022-25.png){width=302px}

*Illustration 5.1 Caractéristiques ETR*

Le variateur peut utiliser deux signaux de retour provenant de deux dispositifs différents, ce qui permet de réguler le système en fonction de différentes exigences de signal de retour. Le variateur prend des décisions de contrôle en comparant les deux signaux afin d'optimiser la performance du système.

<span id="page-23"></span>

L'axe des abscisses indique le rapport entre Imoteur et Imoteur nominale. L'axe des ordonnées représente le temps en secondes avant que l'ETR ne se déclenche et fasse disjoncter le variateur. Ces courbes montrent la vitesse nominale caractéristique à deux fois la vitesse nominale et à 0,2 fois la vitesse nominale.

À vitesse plus faible, l'ETR se déclenche à une chaleur inférieure en raison du refroidissement moindre du moteur. De cette façon, le moteur est protégé contre les surchauffes même à une vitesse faible. La caractéristique ETR calcule la température du moteur en fonction du courant et de la vitesse réels. La température calculée est visible en tant que paramètre d'affichage au paramétre 16-18 Motor Thermal.

Une version spéciale de l'ETR est également disponible pour les moteurs Ex-e dans les zones ATEX. Cette fonction permet de saisir une courbe spécifique pour protéger le moteur Ex-e. Consulter le guide de programmation pour obtenir des instructions concernant la configuration.

### 5.2.4 Protection thermique du moteur pour moteurs Ex-e

Le variateur est équipé d’une fonction de surveillance thermique ETR ATEX pour l’exploitation de moteurs Ex-e conformes à la norme EN-60079-7. Associée à un dispositif de surveillance PTC agréé ATEX tel que la VLT<sup>®</sup> PTC Thermistor Card MCB 112 ou un dispositif externe, l’installation n’a pas besoin d’homologation individuelle par un organisme agréé.

La fonction de surveillance thermique ETR ATEX permet d’utiliser un moteur Ex-e au lieu d’un moteur Ex-d plus cher, plus grand et plus lourd. La fonction s’assure que le variateur limite le courant du moteur pour empêcher toute surchauffe.

#### Exigences liées au moteur Ex-e

- S’assurer que le moteur Ex-e est homologué pour une exploitation dans des zones dangereuses (zone ATEX 1/21, zone ATEX 2/22) avec des variateurs. Le moteur doit être certifié pour la zone dangereuse spécifique.

- Installer le moteur Ex-e dans la zone 1/21 ou 2/22 de la zone dangereuse, selon l’homologation du moteur.

**AVIS!**

- S’assurer que le moteur Ex-e est équipé d’un dispositif de protection du moteur contre la surcharge conforme aux directives ATEX. Ce dispositif surveille la température dans les bobinages du moteur. En cas de niveau de température critique ou de dysfonctionnement, le dispositif coupe le moteur.

   - L’option VLT<sup>®</sup> PTC Thermistor MCB 112 permet de surveiller la température du moteur conformément aux directives ATEX. Il est nécessaire que le variateur soit équipé de 3-6 thermistances PTC en série, conformément à DIN 44081 ou 44082.

   - Il est également possible d’utiliser un dispositif de protection PTC externe, agréé ATEX.

- Un filtre sinus est requis lorsque les conditions suivantes s’appliquent :

   - des câbles longs (pics de tension) ou une tension secteur accrue produisent des tensions supérieures à la tension maximum admissible au niveau des bornes du moteur

   - la fréquence de commutation minimale du variateur ne satisfait pas aux exigences du fabricant du moteur. La fréquence de commutation minimale du variateur est indiquée comme valeur par défaut dans le paramétre 14-01 Switching Frequency.

#### Compatibilité du moteur et du variateur

Pour les moteurs certifiés conformes à la norme EN-60079-7, une liste de données comprenant les limites et règles est fournie par le fabricant du moteur sous forme de fiche technique, ou sur la plaque signalétique du moteur. Lors de la planification, de l’installation, de la mise en service, de l’exploitation et de l’entretien, respecter les limites et règles fournies par le fabricant en ce qui concerne :

- Fréquence de commutation minimale.

- Courant maximal.

- Fréquence moteur minimale.

- Fréquence moteur maximale.

**Installer le variateur à l’extérieur de la zone dangereuse.**

<span id="page-24"></span>

L’Illustration 5.2 montre l’emplacement des exigences sur la plaque signalétique du moteur.

![](_img/p0024-04.png){width=308px}

![](_img/p0024-05.png){width=313px}

**Illustration 5.2 Plaque signalétique du moteur indiquant les exigences du variateur**

Au moment de choisir un variateur et un moteur, Danfoss précise les exigences supplémentaires suivantes pour garantir une protection thermique adéquate du moteur :

- Ne pas dépasser le rapport maximal autorisé entre la taille du variateur et la taille du moteur. La valeur caractéristique est IVLT, n≤2xIm,n

- Tenir compte de toutes les chutes de tension entre le variateur et le moteur. Si le moteur tourne à une tension inférieure à celle indiquée dans les caractéristiques U/f, le courant peut augmenter, ce qui déclenche une alarme.

Pour de plus amples informations, voir l’exemple d’application dans le chapitre 12 Exemples d’applications.

### 5.2.5 Chute de tension secteur

Lors d’une chute de la tension secteur, le variateur continue de fonctionner jusqu’à ce que la tension du circuit intermédiaire chute en dessous du seuil d’arrêt minimal. Ce seuil est généralement inférieur de 15 % à la tension nominale d’alimentation la plus basse. La tension secteur disponible avant la panne et la charge du moteur déterminent le temps qui s’écoule avant l’arrêt en roue libre du variateur.

Le variateur peut être configuré (paramétre 14-10 Mains Failure) sur différents types de comportement pendant les chutes de tension secteur :

- alarme verrouillée lorsque le circuit intermédiaire est épuisé

- roue libre avec démarrage à la volée lors du retour du secteur (paramétre 1-73 Flying Start)

- sauvegarde cinétique

- décélération contrôlée.

#### Démarrage à la volée

Cette sélection permet de rattraper un moteur, à la volée, p. ex. à cause d’une chute de tension secteur. Cette option est importante pour les centrifugeuses et les ventilateurs.

#### Sauvegarde cinétique

Cette sélection permet au variateur de fonctionner tant qu’il reste de l’énergie dans le système. Pour les pannes courtes, le fonctionnement est rétabli dès le retour du courant, sans arrêter l’application ou sans perdre à aucun moment le contrôle. Plusieurs variantes de sauvegarde cinétique peuvent être sélectionnées.

Configurer le comportement du variateur en cas de chute de la tension secteur, au paramétre 14-10 Mains Failure et au paramétre 1-73 Flying Start.

### 5.2.6 Redémarrage automatique

Le variateur peut être programmé pour redémarrer automatiquement le moteur après un déclenchement mineur tel qu'une perte de puissance momentanée ou une fluctuation. Cette fonction élimine le besoin de réinitialisation manuelle et améliore l'exploitation automatisée de systèmes contrôlés à distance. Le nombre de tentatives de redémarrage et le temps écoulé entre les tentatives peuvent être limités.

<span id="page-25"></span>

### 5.2.7 Couple complet à vitesse réduite

Le variateur suit une courbe V/Hz variable pour fournir un couple moteur complet, même à vitesse réduite. Le couple de sortie total peut correspondre à la vitesse de fonctionnement maximum du moteur. Ce variateur est différent des variateurs à couple variable et à couple constant. Les variateurs à couple variable fournissent un couple moteur réduit à basse vitesse tandis que les variateurs à couple constant génèrent une tension, une chaleur et un bruit du moteur excédentaires en dessous de la pleine vitesse.

### 5.2.11 Contrôleur logique avancé (SLC)

Le contrôleur logique avancé (SLC) est une séquence d’actions définies par l’utilisateur (voir paramétre 13-52 SL Controller Action [x]) exécutées par le SLC lorsque l’événement associé défini par l’utilisateur (voir paramétre 13-51 SL Controller Event [x]) est évalué comme étant VRAI par le SLC.

La condition d’un événement peut être un état particulier ou le fait qu’une sortie provenant d’une règle logique ou d’un opérande comparateur devienne VRAI. Cela entraîne une action associée comme indiqué sur l’Illustration 5.3.

### 5.2.8 Bipasse de fréquence

Sur certaines applications, le système peut présenter des vitesses opérationnelles qui créent une résonance mécanique. Cela génère un bruit excessif et endommage certainement les composants mécaniques du système. Le variateur est doté de 4 largeurs de bande de fréquence de bipasse programmables. Ces dernières permettent au moteur de dépasser les vitesses qui induisent une résonance du système.

### 5.2.9 Préchauffage du moteur

Pour préchauffer un moteur dans un environnement froid ou humide, une petite quantité de courant CC peut être chargée en continu dans le moteur pour le protéger de la condensation et des effets d'un démarrage à froid. Cela permet d'éliminer la nécessité d'un appareil individuel de chauffage.

### 5.2.10 Process programmables

Le variateur possède 4 process qui peuvent être programmés indépendamment les uns des autres. Avec le multi process, il est possible de basculer entre les fonctions programmées de façon indépendante et activées par des entrées digitales ou une commande série. Des process indépendants sont utilisés par exemple pour modifier des références, pour un fonctionnement jour/nuit ou été/hiver ou pour contrôler plusieurs moteurs. Le LCP affiche le process actif.

Les données de process peuvent être copiées d'un variateur à un autre en téléchargeant les informations depuis le LCP amovible.

![](_img/p0025-15.png){width=305px}

**Illustration 5.3 Événement SLC et action**

Les événements et actions sont chacun numérotés et liés par paires (états), ce qui signifie que lorsqu’un événement [0] est rempli (atteint la valeur VRAI), l’action [0] est exécutée. Après l’exécution de la 1<sup>re</sup> action, les conditions de l’événement suivant sont évaluées. Si l’événement est évalué comme étant vrai, l’action correspondante est alors exécutée. Un seul événement est évalué à chaque fois. Si un événement est évalué comme étant FAUX, rien ne se passe dans le SLC pendant l’intervalle de balayage en cours et aucun autre événement n’est évalué. Lorsque le SLC démarre, il évalue uniquement l’événement [0] à chaque intervalle de balayage. Ce n’est que lorsque l’événement [0] est évalué comme étant vrai que le SLC exécute l’action [0] et commence l’évaluation de l’événement suivant. Il est possible de programmer de 1 à 20 événements et actions.

<span id="page-26"></span>

Lorsque le dernier événement/la dernière action a été exécuté(e), la séquence recommence à partir de l’événement [0]/action [0]. L’Illustration 5.4 donne un exemple avec 4 événements/actions :

![](_img/p0026-05.png){width=282px}

**Illustration 5.4 Ordre d’exécution lorsque 4 événements/ actions sont programmés**

## Comparateurs

Les comparateurs sont utilisés pour comparer des variables continues (c.-à-d. fréquence de sortie, courant de sortie, entrée analogique, etc.) à des valeurs prédéfinies fixes.

![](_img/p0026-09.png){width=305px}

**Illustration 5.5 Comparateurs**

## Règles logiques

Associer jusqu’à 3 entrées booléennes (entrées VRAI/FAUX) à partir des temporisateurs, comparateurs, entrées digitales, bits d’état et événements à l’aide des opérateurs logiques ET, OU, PAS.

![](_img/p0026-13.png){width=302px}

### 5.2.12 Safe Torque Off

La fonction Safe Torque Off (STO) est utilisée pour arrêter le variateur dans des situations d’arrêt d’urgence. Le variateur peut utiliser la fonction STO avec des moteurs asynchrones, synchrones et à magnétisation permanente.

Pour plus d’informations sur Safe Torque Off, y compris sur l’installation et la mise en service, se reporter au manuel d’utilisation de la fonction Safe Torque Off de la série VLT<sup>®</sup> FC.

## Conditions de responsabilité

Le client est chargé de s’assurer que le personnel sait comment installer et exploiter la fonction Safe Torque Off

en :

   - ayant lu et compris les réglementations de sécurité concernant la santé et la sécurité, et la prévention des accidents

   - ayant compris les directives générales et de sécurité données dans le manuel d’utilisation de la fonction Safe Torque Off de la série VLT<sup>®</sup> FC

   - ayant une bonne connaissance des normes générales et de sécurité relatives à l’application spécifique.

- 5.3 Fonctions spécifiques au VLT<sup>®</sup> HVAC Drive FC 102

Un variateur utilise le fait que les ventilateurs et les pompes centrifuges suivent les lois de la proportionnalité pour ces applications. Pour plus d'informations, se reporter au chapitre 5.3.1 Utiliser un variateur pour économiser de l’énergie.

### 5.3.1 Utiliser un variateur pour économiser de l’énergie

Le principal avantage de l’utilisation d’un variateur pour réguler la vitesse des ventilateurs et des pompes repose sur les économies d’électricité obtenues. Comparé à d’autres technologies et systèmes de contrôle, un variateur offre le moyen de contrôle d’énergie optimal pour la régulation des ventilateurs et des pompes.

Par. 13-44 Logic Rule Boolean 3

**Illustration 5.6 Règles logiques**

<span id="page-27"></span>

![](_img/p0027-03.png){width=306px}

**Illustration 5.7 Énergie économisée avec capacité réduite du ventilateur**

## Exemple d’économies d’énergie

L’Illustration 5.9 décrit le rapport entre débit, pression et puissance consommée en tr/min. Comme indiqué dans l’Illustration 5.9, le débit est régulé en modifiant les tr/min.. En diminuant la vitesse de 20 % seulement par rapport à la vitesse nominale, le débit est réduit de 20 %, car il est directement proportionnel aux tr/min. La consommation d’électricité est, quant à elle, réduite de 50 %.

Si le système en question ne fonctionne avec un débit à 100 % que pendant quelques jours par an, tandis que la moyenne est inférieure à 80 % du débit nominal, la quantité d’énergie économisée est même supérieure à 50 %.

![](_img/p0027-08.png){width=124px}

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Q</td><td>Débit</td><td>P</td><td>Puissance</td></tr>
<tr><td>Q1</td><td>Débit nominal</td><td>P1</td><td>Puissance nominale</td></tr>
<tr><td>Q2</td><td>Débit réduit</td><td>P2</td><td>Puissance réduite</td></tr>
<tr><td>H</td><td>Pression</td><td>n</td><td>Commande de vitesse</td></tr>
<tr><td>H1</td><td>Pression nominale</td><td>n1</td><td>Vitesse nominale</td></tr>
<tr><td>H2</td><td>Pression réduite</td><td>n2</td><td>Vitesse réduite</td></tr>
</table>
</div>

**Tableau 5.1 Définitions des lois de la proportionnalité**

![](_img/p0027-11.png){width=307px}

**Illustration 5.8 Courbes de ventilateur pour des volumes de ventilation réduits**

![](_img/p0027-13.png){width=307px}

![](_img/p0027-14.png){width=199px}

*Illustration 5.9 Lois de la proportionnalité*

<span id="page-28"></span>

## Comparaison des économies d’énergie

La solution apportée par le variateur Danfoss offre des économies plus élevées par rapport aux solutions d’économie d’énergie traditionnelles. Le variateur régule la vitesse d’un ventilateur en fonction de la charge thermique du système et fonctionne comme un système de gestion des bâtiments.

Le graphique (Illustration 5.10) illustre les économies d’énergie typiques que l’on obtient avec 3 solutions bien connues lorsque le volume du ventilateur est réduit à 60 %. Comme l’indique le graphique, des économies de plus de 50 % sont réalisées dans des applications typiques.

![](_img/p0028-06.png){width=307px}

Les registres de décharge réduisent la puissance consommée. Les aubes directrices d’entrée offrent une réduction de 40 % mais l’installation est onéreuse. La solution apportée par le variateur Danfoss réduit la consommation d’énergie de plus de 50 % et est facile à installer.

## Exemple avec un débit variable sur 1 année

L’Illustration 5.11 se base sur les caractéristiques d’une pompe fournies dans sa fiche technique. Le résultat obtenu révèle des économies d’énergie de plus de 50 % selon la répartition du débit donnée sur l’année. La période de récupération dépend du prix du kWh et du prix du variateur. Dans le cas présent, cela revient à moins d’une année si l’on compare avec les systèmes à vannes et vitesse constante.

![](_img/p0028-10.png){width=298px}

*Illustration 5.11 Répartition du débit sur 1 année*

**Illustration 5.10 Trois systèmes habituels d’économies d’énergie**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="3"><strong>m³/h</strong></th><th colspan="2"><strong>Répartition</strong></th><th colspan="2"><strong>Régulation par vanne</strong></th><th colspan="2"><strong>Contrôle d’entraînement</strong></th></tr>
<tr><td rowspan="2"><strong>%</strong></td><td rowspan="2"><strong>Heures</strong></td><td><strong>Puissance</strong></td><td><strong>Consommation</strong></td><td><strong>Puissance</strong></td><td><strong>Consommation</strong></td></tr>
<tr><td><strong>A1-B1</strong></td><td><strong>kWh</strong></td><td><strong>A1-C1</strong></td><td><strong>kWh</strong></td></tr>
<tr><td>350</td><td>5</td><td>438</td><td>42,5</td><td>18615</td><td>42,5</td><td>18615</td></tr>
<tr><td>300</td><td>15</td><td>1314</td><td>38,5</td><td>50589</td><td>29,0</td><td>38106</td></tr>
<tr><td>250</td><td>20</td><td>1752</td><td>35,0</td><td>61320</td><td>18,5</td><td>32412</td></tr>
<tr><td>200</td><td>20</td><td>1752</td><td>31,5</td><td>55188</td><td>11,5</td><td>20148</td></tr>
<tr><td>150</td><td>20</td><td>1752</td><td>28,0</td><td>49056</td><td>6,5</td><td>11388</td></tr>
<tr><td>100</td><td>20</td><td>1752</td><td>23,0</td><td>40296</td><td>3,5</td><td>6132</td></tr>
<tr><td><strong>Σ</strong></td><td>100</td><td>8760</td><td>–</td><td>275064</td><td>–</td><td>26801</td></tr>
</table>
</div>

**Tableau 5.2 Calcul des économies d’énergie**

<span id="page-29"></span>

![](_img/p0029-03.png){width=307px}

**Illustration 5.12 Économies d’énergie dans une application de pompe**

### 5.3.2 Utiliser un variateur pour un meilleur contrôle

## Démarreur étoile/triangle ou démarreur progressif non requis

Lors du démarrage de gros moteurs, il est nécessaire, dans beaucoup de pays, d'utiliser un équipement qui limite le courant de démarrage. Dans les systèmes plus traditionnels, des démarreurs étoile/triangle ou des démarreurs progressifs sont largement utilisés. Ces démarreurs de moteur ne sont pas nécessaires lorsqu'on utilise un variateur. Comme indiqué à l'Illustration 5.13, un variateur ne consomme pas plus que le courant nominal.

![](_img/p0029-08.png){width=307px}

![](_img/p0029-09.png){width=313px}

**Illustration 5.13 Consommation de courant avec un variateur**

On obtient un meilleur contrôle en utilisant un variateur pour réguler le débit ou la pression d'un système. Un variateur peut faire varier la vitesse du ventilateur ou de la pompe pour obtenir un contrôle variable du débit et de la pression en utilisant le contrôleur intégré du PID. De plus, un variateur peut adapter rapidement la vitesse du ventilateur ou de la pompe aux nouvelles conditions de débit ou de pression du système.

## Compensation cos φ

En règle générale, le VLT<sup>®</sup> HVAC Drive FC 102 a un cos φ de 1 et fournit une correction du facteur de puissance du cos φ du moteur. Ainsi, il n'est pas nécessaire de tenir compte du cos φ du moteur lors de la configuration de l'unité de correction du facteur de puissance.

<span id="page-30"></span>

### 5.3.3 L'utilisation d'un variateur permet de réaliser des économies

Le variateur permet d'éviter le recours à certains équipements qui auraient pu être nécessaires. Le coût d'installation est à peu près identique pour les 2 systèmes indiqués à l'Illustration 5.14 et à l'Illustration 5.15.

## Coût sans variateur

**5 5**

![](_img/p0030-06.png){width=627px}

![](_img/p0030-07.png){width=649px}

**Illustration 5.14 Système de ventilateur traditionnel**

<span id="page-31"></span>

![](_img/p0031-02.png){width=124px}

![](_img/p0031-03.png){width=643px}

![](_img/p0031-04.png){width=649px}

**Illustration 5.15 Système de ventilateur contrôlé par des variateurs**

<span id="page-32"></span>

### 5.3.4 Solutions VLT<sup>®</sup> HVAC Drive FC 102

#### 5.3.4.1 Volume d'air variable

Les systèmes à volume d'air variable (VAV) sont utilisés pour contrôler la ventilation et la température afin de répondre aux besoins d'un bâtiment. Les systèmes VAV centraux sont considérés comme la méthode la plus efficace d'un point de vue énergétique pour assurer la climatisation des bâtiments. Les systèmes centraux sont plus efficaces que les systèmes répartis. L'efficacité provient de l'utilisation de ventilateurs et de refroidisseurs plus grands et donc plus efficaces que les petits moteurs et les refroidisseurs par air répartis. Les économies découlent également des besoins d'entretien réduits.

## Solution VLT<sup>®</sup>

Tandis que registres et IGV permettent de maintenir une pression constante dans le réseau de conduites, une solution de variateur réduit considérablement la consommation d'énergie ainsi que la complexité de l'installation. Au lieu de créer une baisse de pression artificielle ou d'entraîner une diminution de l'efficacité du ventilateur, le variateur diminue la vitesse du ventilateur pour fournir le débit et la pression nécessaires au système.

Lorsque la vitesse de dispositifs centrifuges tels que des ventilateurs diminue, la pression et le débit qu'ils produisent décroissent aussi. La puissance consommée est réduite.

Le ventilateur de retour est fréquemment contrôlé pour maintenir une différence de circulation d'air fixe entre l'alimentation et le retour. L'utilisation du contrôleur avancé du PID du HVAC Drive peut éviter le recours à des contrôleurs supplémentaires.

![](_img/p0032-10.png){width=641px}

![](_img/p0032-11.png){width=356px}

*Illustration 5.16 Variateurs utilisés dans un système à volume d'air variable*

Pour plus d'informations, consulter le fournisseur Danfoss pour la note applicative Volume de l'air variable : amélioration des systèmes de ventilation VAV.

<span id="page-33"></span>

#### 5.3.4.2 Volume d'air constant

Les systèmes à volume d'air constant (CAV) sont des systèmes de ventilation centraux servant à fournir une quantité minimale d'air frais tempéré à de grandes zones communes. Ils ont précédé les systèmes VAV et sont présents dans les anciens bâtiments commerciaux multizones. Ces systèmes préchauffent l'air frais avec des unités de traitement d'air (AHU) équipées de bobines de chauffage. Ils sont souvent utilisés aussi pour la climatisation de bâtiments car ils comportent une bobine de refroidissement. Des bobines de ventilateur sont souvent utilisées pour participer aux besoins de chauffage et de refroidissement des zones individuelles.

## Solution VLT<sup>®</sup>

Avec un variateur, des économies d'énergie significatives peuvent être obtenues tout en maintenant un contrôle approprié du bâtiment. Les capteurs de température ou de CO2 peuvent être utilisés comme signaux de retour vers les variateurs. Lorsqu'il est nécessaire de contrôler la température, la qualité de l'air ou les deux, un système CAV peut être contrôlé pour fonctionner sur la base des conditions réelles du bâtiment. Lorsque le nombre de personnes dans les zones contrôlées baisse, les besoins en air frais diminuent. Le capteur de CO2 détecte les niveaux inférieurs et réduit la vitesse du ventilateur d'alimentation. Le ventilateur de retour vise à maintenir un point de consigne de pression statique ou une différence fixe entre les circulations d'air d'alimentation et de retour.

La commande de température doit varier en fonction de la température extérieure et du nombre de personnes dans la zone contrôlée. Lorsque la température est inférieure au point de consigne, le ventilateur d'alimentation peut réduire sa vitesse. Le ventilateur de retour vise à maintenir un point de consigne de pression statique. En diminuant la circulation d'air, l'énergie utilisée pour chauffer ou refroidir l'air frais est également réduite, d'où de plus grandes économies.

De par ses caractéristiques, le variateur HVAC spécialisé de Danfoss peut être utilisé pour améliorer les performances d'un système CAV. L'un des problèmes associés au contrôle d'un système de ventilation est la mauvaise qualité de l'air. La fréquence minimale programmable peut être réglée pour maintenir une quantité minimale d'air fourni indépendamment du signal de retour ou de référence. Le variateur comprend également un contrôleur du PID à trois zones et à trois points de consigne permettant de contrôler à la fois la température et la qualité de l'air. Même si les besoins en matière de température sont satisfaits, le variateur maintient un niveau d'air fourni suffisant pour convenir au capteur de qualité de l'air. Le contrôleur peut surveiller et comparer deux signaux de retour pour contrôler le ventilateur de retour en maintenant une différence de circulation d'air fixe entre les conduites d'alimentation et de retour.

![](_img/p0033-09.png){width=641px}

**Illustration 5.17 Variateur utilisé dans un système à volume d'air constant**

Pour plus d'informations, consulter le fournisseur Danfoss pour la note applicative Volume d'air constant : amélioration des systèmes de ventilation CAV.

<span id="page-34"></span>

#### 5.3.4.3 Ventilateur de tour de refroidissement

Les ventilateurs de tour de refroidissement sont utilisés pour refroidir l'eau du condenseur dans les systèmes de refroidissement par eau. Les refroidisseurs par eau constituent le moyen le plus efficace pour générer de l'eau froide. Ils sont 20 % plus efficaces que les refroidisseurs par air. Selon le climat, les tours de refroidissement sont souvent plus efficaces d'un point de vue énergétique pour refroidir l'eau du condenseur des refroidisseurs.

Les tours de refroidissement refroidissent l'eau du condenseur par évaporation. L'eau du condenseur est pulvérisée dans la tour de refroidissement sur le garnissage pour augmenter sa surface active. Le ventilateur de la tour souffle de l'air sur le garnissage et de l'eau pulvérisée pour faciliter l'évaporation. L'évaporation libère l'énergie de l'eau, faisant ainsi chuter sa température. L'eau froide est collectée dans le bassin des tours de refroidissement où elle est pompée à nouveau vers le condenseur des refroidisseurs et le cycle est répété.

## Solution VLT<sup>®</sup>

Grâce à un variateur, la vitesse des ventilateurs des tours de refroidissement peut être régulée pour maintenir la température de l'eau du condenseur. Les variateurs peuvent également être utilisés pour allumer ou éteindre le ventilateur selon les besoins. Avec le VLT<sup>®</sup> HVAC Drive de Danfoss, lorsque la vitesse des ventilateurs de tour de refroidissement descend en dessous d'un certain seuil, l'effet de refroidissement diminue. Lors de l'utilisation d'une boîte de vitesse pour entraîner le ventilateur de tour, une vitesse minimale de 40-50 % peut être nécessaire. Le réglage de la fréquence minimale programmable par le client est disponible pour maintenir cette fréquence minimale même lorsque les références de retour ou de vitesse exigent des vitesses inférieures.

Il est possible de programmer le variateur pour passer en mode veille et arrêter le ventilateur jusqu'à ce qu'une vitesse supérieure soit nécessaire. De plus, certains ventilateurs de tour de refroidissement ont des fréquences indésirables pouvant causer des vibrations. Ces fréquences sont facilement évitables en programmant les plages de fréquences de bipasse sur le variateur.

<span id="page-35"></span>

## Caractéristiques du produit

![](_img/p0035-02.png){width=644px}

![](_img/p0035-03.png){width=58px}

**Illustration 5.18 Variateurs utilisés avec un ventilateur de tour de refroidissement**

Pour plus d'informations, consulter le fournisseur Danfoss pour la note applicative Ventilateur de tour de refroidissement : amélioration de la commande du ventilateur de tour de refroidissement.

<span id="page-36"></span>

#### 5.3.4.4 Pompes de condenseur

Les pompes de retour d'eau du condenseur sont d'abord utilisées pour faire circuler l'eau dans la section du condenseur des refroidisseurs par eau et dans la tour de refroidissement associée. L'eau du condenseur absorbe la chaleur de la section du condenseur et la relâche dans l'atmosphère de la tour de refroidissement. Ces systèmes constituent le moyen le plus efficace pour générer de l'eau froide. Ils sont 20 % plus efficaces que les refroidisseurs par air.

## Solution VLT<sup>®</sup>

En ajoutant des variateurs aux pompes d'eau de condenseur, il n'est pas nécessaire d'équilibrer les pompes avec une soupape d'étranglement ou de rogner la roue de la pompe.

L'utilisation d'un variateur au lieu d'une soupape d'étranglement économise l'énergie qui aurait été absorbée par la soupape. Cette modification peut entraîner des économies de 15-20 % ou plus. Le rognage de la roue de la pompe est irréversible. Si les conditions changent et si un débit plus élevé est nécessaire, la roue doit être remplacée.

![](_img/p0036-08.png){width=642px}

**Illustration 5.19 Variateur utilisé avec une pompe de condenseur**

Pour plus d'informations, consulter le fournisseur Danfoss pour la note applicative Pompes de condenseur : amélioration des systèmes de pompage d'eau de condenseur.

<span id="page-37"></span>

#### 5.3.4.5 Pompes primaires

Les pompes primaires dans un système de pompage primaire/secondaire peuvent maintenir un débit constant dans les dispositifs qui présentent des difficultés d'exploitation ou de contrôle lorsqu'ils sont exposés à un débit variable. La technique de pompage primaire/secondaire découple la boucle de production primaire de la boucle de distribution secondaire. Le découplage permet à des dispositifs tels que les refroidisseurs d'obtenir un débit constant et de fonctionner correctement tout en autorisant une variation du débit dans le reste du système. Lorsque le débit de l'évaporateur diminue dans un refroidisseur, l'eau commence à devenir trop froide. Dans ce cas, le refroidisseur tente de diminuer sa capacité de refroidissement. Si le débit tombe trop bas ou trop rapidement, le refroidisseur ne peut pas délester suffisamment sa charge et la sécurité de température d'évaporateur basse arrête le refroidisseur qui nécessite alors un reset manuel. Cette situation est fréquente dans les grandes installations, notamment lorsque deux refroidisseurs ou plus sont installés en parallèle lorsqu'aucun pompage primaire/secondaire n'est utilisé.

## Solution VLT<sup>®</sup>

Un variateur peut être ajouté au système primaire pour remplacer la soupape d'étranglement et/ou le rognage des roues, favorisant une baisse des dépenses d'exploitation. Voici deux méthodes de contrôle :

- Un débitmètre installé à la décharge de chaque refroidisseur peut contrôler directement la pompe puisque le débit souhaité est connu et constant. En utilisant le contrôleur du PID, le variateur maintient en permanence le débit approprié, en compensant même la résistance changeante dans la boucle de canalisation primaire alors que les refroidisseurs et leurs pompes démarrent et s'arrêtent.

- L'opérateur peut utiliser une détermination de vitesse locale en diminuant la fréquence de sortie jusqu'à obtention de la configuration du débit souhaitée. L'utilisation d'un variateur pour diminuer la vitesse des pompes est très similaire au rognage de la roue des pompes, tout en étant plus efficace. L'entrepreneur en équilibrage diminue simplement la vitesse de la pompe jusqu'à ce que le débit approprié soit obtenu et fixe la vitesse définie. La pompe fonctionne à cette vitesse à chaque démarrage du refroidisseur. Comme la boucle primaire ne dispose pas de vannes de régulation ou d'autres dispositifs qui peuvent provoquer un changement de la courbe du système, et comme l'écart dû au démarrage et à l'arrêt des pompes et des refroidisseurs est petit, la vitesse fixée reste appropriée. Si le débit doit être augmenté ultérieurement au cours de la vie du système, le variateur peut simplement augmenter la vitesse des pompes, sans recourir à une nouvelle roue de pompe.

<span id="page-38"></span>

![](_img/p0038-03.png){width=614px}

**Illustration 5.20 Variateurs utilisés avec des pompes primaires dans un système de pompage primaire/secondaire**

Pour plus d'informations, consulter le fournisseur Danfoss pour la note applicative Pompes primaires : amélioration du pompage primaire dans un système primaire/secondaire.

<span id="page-39"></span>

#### 5.3.4.6 Pompes secondaires

Les pompes secondaires dans un système de pompage primaire/secondaire d’eau froide sont utilisées pour répartir l’eau froide vers les charges depuis la boucle de production primaire. Le système de pompage primaire/secondaire est utilisé pour découpler de manière hydronique une boucle de canalisation d’une autre. Dans ce cas, la pompe primaire maintient un débit constant dans les refroidisseurs, ce qui permet aux pompes secondaires de varier le débit, d’augmenter le contrôle et d’économiser de l’énergie.

Si le concept de configuration primaire/secondaire n’est pas utilisé et si un système à volume variable est conçu, lorsque le débit tombe trop bas ou trop vite, le refroidisseur ne peut pas délester sa charge correctement. La sécurité de température basse de l’évaporateur arrête alors le refroidisseur qui nécessite ensuite un reset manuel. Cette situation est fréquente sur les grandes installations notamment lorsqu’au moins deux refroidisseurs sont installés en parallèle.

## Solution VLT<sup>®</sup>

Le système primaire/secondaire avec vannes bidirectionnelles favorise le contrôle de l’énergie et du système, en utilisant des variateurs afin d’accroître encore les économies d’énergie et le potentiel de contrôle. Avec un capteur correctement placé, l’ajout de variateurs permet à la vitesse des pompes de suivre la courbe du système au lieu de la courbe de la pompe, ce qui élimine le gaspillage d’énergie et la plupart des problèmes de surpressurisation auxquels les vannes bidirectionnelles sont parfois soumises.

Lorsque les charges surveillées sont atteintes, les vannes bidirectionnelles se ferment, ce qui augmente la pression différentielle mesurée dans la charge et la vanne bidirectionnelle. Lorsque cette pression différentielle commence à augmenter, la pompe est ralentie pour maintenir la hauteur de contrôle également appelée valeur de consigne. Cette valeur de consigne est calculée en ajoutant la baisse de pression de la charge à celle de la vanne bidirectionnelle dans les conditions de la configuration.

**AVIS!**

**Lorsque plusieurs pompes sont installées en parallèle, elles doivent fonctionner à la même vitesse pour accroître les économies d’énergie, soit avec des variateurs individuels dédiés soit avec un seul variateur entraînant plusieurs pompes en parallèle.**

![](_img/p0039-11.png){width=634px}

*Illustration 5.21 Variateurs utilisés avec des pompes secondaires dans un système de pompage primaire/secondaire*

![](_img/p0039-12.png){width=8px}

Pour plus d’informations, se reporter à la note applicative du fournisseur de Danfoss intitulée Pompes secondaires : amélioration du pompage secondaire dans un système primaire/secondaire.

<span id="page-40"></span>

## 5.4 Contrôleur de cascade de base

Le contrôleur de cascade de base est utilisé pour les applications de pompe où une certaine pression (hauteur) ou un certain niveau doit être maintenu(e) au-dessus d’une large plage dynamique. Faire fonctionner une grosse pompe à vitesse variable sur une plage étendue n’est pas une solution idéale en raison de la faible efficacité de la pompe à faible vitesse. Dans la pratique, la limite pour la pompe est de 25 % de la vitesse nominale à pleine charge.

Avec le contrôleur de cascade de base, le variateur commande un moteur (principal) à vitesse variable en tant que pompe à vitesse variable et permet le démarrage et l’arrêt de 2 pompes à vitesse constante supplémentaires. Raccorder les pompes à vitesse constante supplémentaires directement au secteur ou via des démarreurs progressifs. Le changement de vitesse de la pompe initiale fournit une commande de vitesse variable au système. La vitesse variable maintient la pression constante, ce qui entraîne une réduction de la fatigue du système et un fonctionnement plus silencieux des systèmes de pompage.

![](_img/p0040-06.png){width=291px}

**Illustration 5.22 Contrôleur de cascade de base**

## Pompe principale fixe

Les moteurs doivent avoir les mêmes dimensions. Le contrôleur de cascade de base permet au variateur de contrôler jusqu’à 3 pompes de taille égale à l’aide des 2 relais intégrés au variateur. Lorsque la pompe variable (principale) est raccordée directement au variateur, les 2 relais intégrés contrôlent les 2 autres pompes. Lorsque les alternances de pompe principale sont activées, les pompes sont raccordées aux relais intégrés et le variateur peut faire fonctionner 2 pompes.

## Alternance de la pompe principale

Les moteurs doivent avoir les mêmes dimensions. Cette fonction permet de faire fonctionner le variateur par cycle entre les pompes du système (max. 2 pompes). Dans cette exploitation, le temps de fonctionnement entre les pompes est compensé par la réduction des besoins de maintenance des pompes et par l’augmentation de la fiabilité et de la durée de vie du système. L’alternance de la pompe principale peut avoir lieu sur un signal de commande ou au démarrage (en ajoutant une autre pompe).

L’ordre peut être une alternance manuelle ou un signal d’événement d’alternance. Si l’événement d’alternance est sélectionné, l’alternance de la pompe principale a lieu chaque fois que l’événement se produit. Les sélections incluent :

- Lorsqu’une temporisation d’alternance expire.

- À une heure prédéfinie du jour.

- Lorsque la pompe principale passe en mode veille.

La charge réelle du système détermine le déclenchement.

Un paramètre séparé n’autorise l’alternance que si la capacité totale nécessaire est > 50 %. La capacité totale des pompes est déterminée par la capacité de la pompe principale plus celles des pompes à vitesse fixe.

## Gestion de la largeur de bande

Dans les systèmes à contrôle en cascade, afin d’éviter une commutation fréquente des pompes à vitesse fixe, la pression du système voulue est maintenue dans une largeur de bande plutôt qu’à un niveau constant. La largeur de bande de déclenchement offre la largeur de bande nécessaire à l’exploitation. Lorsqu’une modification importante et rapide intervient dans la pression du système, la largeur de bande prioritaire se substitue à la largeur de bande de déclenchement pour éviter une réponse immédiate à un changement de pression de courte durée. Un retard de dépassement de largeur de bande peut être programmé pour empêcher le déclenchement jusqu’à ce que la pression du système se soit stabilisée et qu’un contrôle normal soit établi.

Lorsque le contrôleur de cascade est activé et que le variateur émet une alarme d’arrêt, la hauteur du système est maintenue par le déclenchement et l’arrêt des pompes à vitesse fixe. Pour éviter des déclenchements et des arrêts fréquents et minimiser les fluctuations de pression, une largeur de bande à vitesse fixe plus large est utilisée au lieu de la largeur de bande de déclenchement.

<span id="page-41"></span>

#### 5.4.1.1 Démarrage de la pompe avec alternance de la pompe principale

Avec l'alternance de la pompe principale activée, un maximum de deux pompes peut être contrôlé. Sur un ordre d'alternance, le PID s'arrête, la pompe principale décélère jusqu'à la fréquence minimale (fmin) et, après une temporisation, accélère jusqu'à la fréquence maximale (fmax). Lorsque la vitesse de la pompe principale atteint la fréquence d'arrêt, la pompe à vitesse fixe s'arrête. La pompe principale continue à accélérer puis décélère jusqu'à l'arrêt et les deux relais s'arrêtent.

![](_img/p0041-06.png){width=228px}

**Illustration 5.23 Alternance de la pompe principale**

- L'état cascade est un affichage de l'état du contrôleur de cascade. L'affichage indique les informations suivantes :

   - Le contrôleur de cascade est désactivé.

   - Toutes les pompes sont éteintes.

   - Une urgence a arrêté toutes les pompes.

   - Toutes les pompes fonctionnent.

   - Les pompes à vitesse fixe sont en cours de déclenchement/d'arrêt.

   - L'alternance de pompe principale est en cours.

- L'arrêt en l'absence de débit assure que toutes les pompes à vitesse fixe s'arrêtent individuellement jusqu'à ce que l'état d'absence de débit disparaisse.

## 5.5 Vue d'ensemble du freinage dynamique

Le freinage dynamique ralentit le moteur à l'aide d'une des méthodes suivantes :

- Freinage CA

Après un retard, le relais de la pompe à vitesse fixe démarre et cette pompe devient la nouvelle pompe principale. La nouvelle pompe principale accélère jusqu'à la vitesse maximale puis décélère jusqu'à la vitesse minimale. Lors de la rampe de décélération et lorsqu'elle atteint la fréquence de démarrage, l'ancienne pompe principale démarre maintenant sur le secteur comme nouvelle pompe à vitesse fixe.

Si la pompe principale a fonctionné à la fréquence minimale (fmin) pendant une durée programmée, avec une pompe à vitesse fixe en fonctionnement, la pompe principale contribue peu au système. Lorsque la valeur programmée de la temporisation expire, la pompe principale est enlevée, évitant des problèmes de réchauffement d'eau.

#### 5.4.1.2 État et fonctionnement du système

Si la pompe principale passe en mode veille, la fonction est affichée sur le LCP. Il est possible d'alterner la pompe principale en mode veille.

Lorsque le contrôleur de cascade est activé, le LCP affiche l'état d'exploitation de chaque pompe et du contrôleur de cascade. Les informations affichées comprennent :

- L'état des pompes est un affichage de l'état des relais affectés à chaque pompe. L'affichage montre les pompes désactivées, éteintes, en fonctionnement sur le variateur ou sur le secteur/ démarreur de moteur.

L'énergie de freinage est répartie dans le moteur en modifiant les conditions de perte dans le moteur (paramétre 2-10 Brake Function = [2]). La fonction de freinage CA ne peut pas être utilisée dans les applications avec des cycles élevés car cela entraîne une surchauffe du moteur.

- Freinage CC

Un courant CC en surmodulation ajouté au courant CA fonctionne comme un frein magnétique (paramétre 2-02 DC Braking Time ≠ 0 s).

- Freinage résistance Un hacheur de freinage (IGBT) maintient la surtension sous un certain seuil en dirigeant l'énergie du frein du moteur vers la résistance de freinage connectée (paramétre 2-10 Brake Function = [1]). Pour plus d'informations sur comment choisir une résistance de freinage, consulter le manuel de configuration du VLT<sup>®</sup> Brake Resistor MCE 101.

Pour les variateurs équipés de l'option de freinage, un hacheur de freinage (IGBT), avec les bornes 81(R-) et 82(R +), est inclus pour la connexion d'une résistance de freinage externe.

La fonction du hacheur de freinage (IGBT) consiste à limiter la tension du circuit intermédiaire chaque fois que la limite de tension maximale est dépassée. Pour ce faire, le hacheur de freinage (IGBT) commute la résistance montée en externe, au niveau du bus CC, pour supprimer la tension CC excessive présente dans les condensateurs du bus.

<span id="page-42"></span>

L'installation externe de la résistance de freinage présente les avantages de pouvoir choisir la résistance en fonction des besoins de l'application, de dissiper l'énergie hors du panneau de commande et de protéger le variateur contre les surchauffes si la résistance de freinage est en surcharge.

## Alimentation de secours

En cas de défaut secteur, tous les variateurs reliés peuvent être alimentés via le circuit intermédiaire depuis une alimentation de secours. L’application peut continuer de fonctionner ou suivre une procédure d’arrêt contrôlé.

## Conditions préalables

Le signal de gâchette du hacheur de freinage (IGBT) émane de la carte de commande et est transmis au hacheur de freinage via la carte de puissance et la carte de commande de gâchette. De plus, les cartes de puissance et de commande surveillent le hacheur de freinage (IGBT) pour éviter les éventuels courts-circuits. La carte de puissance surveille également la résistance de freinage pour éviter les éventuelles surcharges.

Les conditions préalables suivantes doivent être remplies avant d’envisager toute répartition de la charge :

- Le variateur doit être équipé de bornes de répartition de la charge.

- La série de produits doit être identique. Utiliser uniquement des variateurs VLT<sup>®</sup> HVAC Drive FC 102 avec d’autres variateurs VLT<sup>®</sup> HVAC Drive FC 102.

## 5.6 Vue d'ensemble de la répartition de la charge

- Les variateurs doivent être placés à proximité les uns des autres pour que le câblage entre eux ne soit pas plus long que 25 m (82 pi).

La répartition de la charge est une fonction permettant de raccorder des circuits CC de plusieurs variateurs, afin de créer un système multi-variateurs pour faire tourner 1 charge mécanique. La répartition de la charge présente les avantages suivants :

- Les variateurs doivent avoir la même tension nominale.

- Lors de l’ajout d’une résistance de freinage dans une configuration de répartition de la charge, tous les variateurs doivent être équipés d’un hacheur de freinage.

## Économies d’énergie

Un moteur fonctionnant en mode régénératif peut alimenter des variateurs fonctionnant en mode entraînement moteur.

- Des fusibles doivent être ajoutés aux bornes de répartition de la charge.

Pour un schéma d’une application de répartition de la charge respectant les meilleures pratiques, voir l’Illustration 5.24.

## Moins de besoin de pièces de rechange

Généralement, seule une résistance de freinage est nécessaire pour l’ensemble du système de variateur au lieu d’une résistance de freinage par variateur.

![](_img/p0042-22.png){width=601px}

![](_img/p0042-23.png){width=8px}

**Illustration 5.24 Schéma d’une application de répartition de la charge respectant les meilleures pratiques**

<span id="page-43"></span>

## Répartition de la charge

Les unités avec option de répartition de la charge intégrée comportent les bornes 89 (+) CC et 88 (-) CC. Dans le variateur, ces bornes sont raccordées au bus CC devant la bobine de réactance du circuit intermédiaire et les condensateurs du bus.

Les bornes de répartition de la charge peuvent être raccordées dans deux configurations différentes.

- Les bornes relient les circuits de bus CC de plusieurs variateurs entre eux. Cette configuration permet à une unité en mode régénératif de partager sa tension du bus excessive avec une autre unité en mode entraînement moteur. La répartition de la charge peut ainsi réduire la nécessité de résistances de freinage dynamique externes, tout en économisant de l'énergie. Le nombre d'unités pouvant être raccordées de cette façon est infini tant qu'elles présentent toutes la même tension nominale. En outre, selon la taille et le nombre d'unités, il peut s'avérer nécessaire d'installer des bobines de réactance CC et des fusibles CC dans les connexions du circuit intermédiaire, et des bobines de réactance CA sur le secteur. Cette configuration requiert des considérations spécifiques.

- Le variateur est alimenté exclusivement par une source CC. Cette configuration nécessite :

   - une source CC

   - un moyen d'abaisser la tension dans le bus CC lors de la mise sous tension.

## 5.7 Vue d'ensemble de la régénération

La régénération se produit généralement dans des applications à freinage continu, comme des grues/dispositifs de levage, des convoyeurs descendants et des centrifuges dans lesquelles l'énergie est extraite d'un moteur en décélération.

L'énergie excédentaire est éliminée du variateur par l'une des options suivantes :

- le hacheur de freinage permet la dissipation de l'énergie excédentaire sous forme de chaleur dans les bobines de résistance de freinage

- les bornes régénératrices permettent le raccordement d'une unité de régénération tierce au variateur, ce qui permet de renvoyer l'énergie excédentaire au réseau électrique.

Renvoyer l'énergie excédentaire au réseau électrique est le moyen le plus efficace d'utiliser l'énergie régénérée dans des applications utilisant un freinage continu.

## 5.8 Vue d'ensemble du refroidissement par le canal de ventilation arrière

Une gaine de canal de ventilation arrière fait passer de l’air de refroidissement sur les dissipateurs de chaleur, tout en évitant au maximum la zone électronique. Un joint IP54/Type 12 se trouve entre la gaine de canal de ventilation arrière et la partie électronique du variateur VLT<sup>®</sup> . Ce refroidissement par le canal de ventilation arrière permet d’évacuer 90 % des pertes de chaleur directement vers l’extérieur du boîtier. Cette conception améliore la fiabilité et prolonge la vie du composant en réduisant considérablement les températures intérieures et la contamination des composants électroniques. Différents kits de refroidissement par le canal de ventilation arrière permettent de rediriger la circulation de l’air en fonction de besoins particuliers.

<span id="page-44"></span>

### 5.8.1 Circulation de l’air dans les boîtiers D1h–D8h

**5 5**

![](_img/p0044-04.png){width=579px}

![](_img/p0044-05.png){width=8px}

**Illustration 5.25 Configuration de circulation d’air standard pour les boîtiers D1h/D2h (gauche), D3h/D4h (centre) et D5h–D8h (droite)**

![](_img/p0044-07.png){width=386px}

![](_img/p0044-08.png){width=148px}

![](_img/p0044-09.png){width=9px}

**Illustration 5.26 Configuration de circulation d’air en option à l’aide de kits de refroidissement par canal de ventilation arrière pour les boîtiers D1h–D8h.**

**(Gauche) Kit de refroidissement avec entrée basse et sortie arrière pour les boîtiers D1h/D2h. (Centre) Kit de refroidissement avec entrée basse et sortie haute pour les boîtiers D3h/D4h. (Droite) Kit de refroidissement avec entrée arrière et sortie arrière pour les boîtiers D5–D8h.**

<span id="page-45"></span>

### 5.8.2 Circulation de l'air dans les boîtiers E1h-E4h

![](_img/p0045-03.png){width=138px}

![](_img/p0045-04.png){width=296px}

**5 5**

**Illustration 5.27 Configuration de circulation d'air standard pour E1h/E2h (gauche) et E3h/E4h (droite)**

![](_img/p0045-07.png){width=163px}

![](_img/p0045-08.png){width=275px}

**Illustration 5.28 Configuration de circulation d'air par l'arrière en option pour E1h/E2h (gauche) et E3h/E4h (droite)**

<span id="page-46"></span>
