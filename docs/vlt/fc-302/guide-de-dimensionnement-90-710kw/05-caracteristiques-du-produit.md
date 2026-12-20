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

La tension dans le circuit intermédiaire augmente lorsque le moteur est utilisé comme générateur. Cette situation se présente dans les cas suivants :

- La charge fait tourner le moteur à une fréquence de sortie constante générée par le variateur, ce qui signifie que l'énergie est fournie par la charge.

- Lors de la décélération (arrêt en rampe), si le moment d'inertie est élevé, le frottement est faible et le temps de rampe de décélération est trop court pour que l'énergie se dissipe sous forme de perte dans l'ensemble du système d'entraînement.

- Un réglage incorrect de la compensation du glissement entraîne une tension plus élevée du circuit intermédiaire.

- Force contre-électromotrice FCEM issue du fonctionnement du moteur PM. Si le moteur PM est en roue libre à un régime élevé, la FCEM peut éventuellement dépasser la tolérance de tension maximum du variateur et provoquer des dommages. Pour empêcher cela, la valeur du paramétre 4-19 Max Output Frequency est automatiquement limitée sur la base d'un calcul interne reposant sur la valeur du paramétre 1-40 Back EMF at 1000 RPM, du paramétre 1-25 Motor Nominal Speed et du paramétre 1-39 Motor Poles.

**AVIS!**

**Pour éviter que le moteur dépasse la vitesse limite (par exemple à cause d'une charge entraînante trop importante), équiper le variateur d'une résistance de freinage.**

La surtension peut être gérée en utilisant une fonction de freinage (paramétre 2-10 Brake Function) et/ou un contrôle de surtension (paramétre 2-17 Over-voltage Control).

#### Répartition de la charge

Pour protéger le bus CC contre les courts-circuits et les variateurs contre la surcharge, installer des fusibles CC en série avec les bornes de répartition de la charge de toutes les unités connectées.

#### Fonctions de freinage

Raccorder une résistance de freinage pour la dissipation de l'énergie excédentaire. Le raccordement d'une résistance de freinage permet une tension bus CC plus élevée lors du freinage.

Le freinage CA permet d'améliorer le freinage sans utiliser de résistance de freinage. Cette fonction commande une surmagnétisation du moteur lorsque celui-ci sert de générateur. L'augmentation des pertes électriques dans le moteur permet aux fonctions OVC d'augmenter le couple de freinage sans dépasser la limite de surtension.

<span id="page-19"></span>

**AVIS!**

**Le freinage CA n'est pas aussi efficace que le freinage dynamique par résistance.**

#### Contrôle de la surtension (OVC)

En allongeant automatiquement la rampe de décélération, l'OVC réduit le risque d'arrêt du variateur en raison d'une surtension sur le circuit intermédiaire.

**AVIS!**

**L'OVC peut être activé pour un moteur PM dans tous les modes de contrôle, les PM VVC**<sup>**+**</sup> **, Flux OL et Flux CL pour les moteurs PM.**

**AVIS!**

**Ne pas activer le contrôle de surtension dans les applications de levage.**

### 5.1.3 Détection d'absence de phase moteur

La fonction de détection d'absence de phase moteur (paramétre 4-58 Surv. phase mot.) est activée par défaut pour éviter l'endommagement du moteur s'il manque une phase moteur. Le réglage par défaut est de 1 000 ms, mais il peut être ajusté pour une détection plus rapide.

### 5.1.4 Détection de déséquilibre de tension d’alimentation

de couple ne se déclenche est contrôlé au paramétre 14-25 Délais Al./C.limit ?.

#### Limite de courant

La limite de courant est contrôlée au paramétre 4-18 Limite courant et le temps avant que le variateur ne s’arrête est contrôlé au paramétre 14-24 Délais Al./Limit.C.

#### Vitesse limite

Vitesse limite minimale : le Paramétre 4-11 Vit. mot., limite infér. [tr/min] ou le paramétre 4-12 Vitesse moteur limite basse [Hz] limite la plage de vitesses d’exploitation minimum du variateur. Vitesse limite maximale : le Paramétre 4-13 Vit.mot., limite **5 5** supér. [tr/min] ou le paramétre 4-19 Frq.sort.lim.hte limite la fréquence de sortie maximum que le variateur peut fournir.

#### Relais thermique électronique (ETR)

ETR est une caractéristique électronique qui simule un relais bimétallique en s’appuyant sur des mesures internes. La courbe caractéristique est indiquée sur l’Illustration 5.1.

#### Limite tension

L’onduleur s’arrête afin de protéger les transistors et les condensateurs du circuit intermédiaire quand un certain niveau de tension programmé en dur est atteint.

#### Surtempérature

Le variateur comporte des capteurs de température intégrés et réagit immédiatement aux valeurs critiques via les limites programmées en dur.

### 5.1.7 Protection rotor verrouillé

Une exploitation dans des conditions de déséquilibre important de la tension d’alimentation réduit la durée de vie du moteur et du variateur. Les conditions sont considérées comme sévères si le moteur fonctionne continuellement à hauteur de la charge nominale. Le réglage par défaut arrête le variateur en cas de déséquilibre de la tension d’alimentation (paramétre 14-12 Fonct.sur désiqui.réseau).

### 5.1.5 Commutation sur la sortie

Il est permis d'ajouter un commutateur à la sortie entre le moteur et le variateur, mais cela peut entraîner l'affichage de messages d'erreur. Danfoss ne recommande pas d'utiliser cette fonction sur des variateurs 525-690 V reliés à un réseau électrique IT.

### 5.1.6 Protection surcharge

#### Limite de couple

La caractéristique de limite de couple protège le moteur contre les surcharges indépendamment de la vitesse. La limite de couple est contrôlée au paramétre 4-16 Mode moteur limite couple et au paramétre 4-17 Mode générateur limite couple. Le temps avant que l’avertissement de limite

Dans certaines situations, le rotor se verrouille suite à une charge excessive ou à d'autres facteurs. Le rotor verrouillé ne présente pas une capacité de refroidissement suffisante, ce qui peut surchauffer le bobinage du moteur. Le variateur est capable de détecter la situation de rotor verrouillé avec un contrôle de flux PM en boucle ouverte et un contrôle PM VVC<sup>+</sup> (paramétre 30-22 Protec. rotor verr.).

### 5.1.8 Déclassement automatique

Le variateur vérifie constamment les niveaux critiques suivants :

- température trop élevée sur la carte de commande ou le dissipateur de chaleur ;

- charge moteur élevée ;

- haute tension du circuit intermédiaire ;

- vitesse du moteur faible.

En réponse à un niveau critique, le variateur ajuste la fréquence de commutation. Pour des températures internes élevées, ainsi que pour une vitesse du moteur faible, le variateur peut également forcer le modèle PWM sur SFAVM.

<span id="page-20"></span>

**AVIS!**

**Le déclassement automatique est différent lorsque le paramétre 14-55 Filtre de sortie est réglé sur [2] Filtre sinus fixe.**

### 5.1.9 Optimisation automatique de l’énergie

L'optimisation automatique de l'énergie (AEO) s'adresse au variateur pour surveiller la charge sur le moteur en continu et ajuster la tension de sortie afin de maximiser le rendement. En charge légère, la tension est réduite et le courant du moteur est minimisé. Le moteur profite :

- d'un meilleur rendement ;

- d'un chauffage réduit ;

- d'un fonctionnement plus silencieux.

Il n'est pas nécessaire de sélectionner une courbe V/Hz car le variateur ajuste automatiquement la tension du moteur.

### 5.1.10 Modulation automatique de la fréquence de commutation

Le variateur génère de courtes impulsions électriques afin de former un modèle d'onde CA. La fréquence de commutation correspond au rythme de ces impulsions. Une fréquence de commutation faible (rythme faible) provoque du bruit dans le moteur, il est donc préférable d'opter pour une fréquence de commutation plus élevée. Une fréquence de commutation élevée génère toutefois de la chaleur dans le variateur, ce qui peut limiter la quantité de courant disponible pour le moteur.

La modulation automatique de la fréquence de commutation régule ces conditions automatiquement pour fournir la plus haute fréquence de commutation sans surchauffe du variateur. En fournissant une fréquence de commutation régulée élevée, elle réduit le son du moteur à basse vitesse, lorsque le contrôle du bruit audible est critique et produit une puissance de sortie totale vers le moteur lorsque la demande le requiert.

### 5.1.11 Déclassement automatique pour fréquence de commutation élevée

Le variateur a été conçu pour un fonctionnement continu à pleine charge à des fréquences de commutation comprises entre 1,5 et 2 kHz pour 380-500 V, et 1 et 1,5 kHz pour 525-690 V. La plage de fréquences dépend de la puissance et de la tension nominale. Une fréquence de commutation supérieure à la plage maximale autorisée augmente la chaleur dans le variateur et requiert un déclassement du courant de sortie.

Le variateur comporte une fonction automatique : le contrôle de la fréquence de commutation dépendant de la charge. Cette fonction permet au moteur de profiter de la fréquence de commutation la plus élevée possible permise par la charge.

### 5.1.12 Performance de fluctuation de la puissance

Le variateur supporte les fluctuations du secteur telles que les :

- transitoires ;

- chutes de courant momentanées ;

- brèves chutes de tension ;

- surtensions.

Le variateur compense automatiquement les tensions d'entrée de ± 10 % de la valeur nominale afin de fournir une tension nominale du moteur et un couple à plein régime. Avec le redémarrage automatique sélectionné, le variateur se met sous tension après le déclenchement de la tension. Avec le démarrage à la volée, le variateur synchronise la rotation du moteur avant le démarrage.

### 5.1.13 Atténuation des résonances

L'atténuation des résonances élimine le bruit de résonance du moteur haute fréquence. L'atténuation des fréquences à sélection manuelle ou automatique est disponible.

### 5.1.14 Ventilateurs à température contrôlée

Des capteurs placés dans le variateur régulent l'exploitation des ventilateurs de refroidissement internes. Souvent, les ventilateurs de refroidissement ne fonctionnent pas à faible charge ou en mode veille ou en pause. Ces capteurs réduisent le bruit, augmentent l'efficacité et prolongent la durée de vie du ventilateur.

### 5.1.15 Conformité CEM

Les interférences électromagnétiques (EMI) et les interférences radio-électriques (RFI) sont des perturbations qui peuvent affecter un circuit électrique à cause d'une induction ou d'un rayonnement électromagnétique à partir d'une source externe. Le variateur a été conçu pour être conforme à la norme sur les produits CEM pour les variateurs CEI 61-800-3 ainsi qu'à la norme européenne EN 55011. Les câbles du moteur doivent être blindés et correctement terminés pour respecter les niveaux d'émission de la norme EN 55011. Pour plus d'informations concernant la performance CEM, consulter le chapitre 10.14.1 Résultats des essais CEM.

<span id="page-21"></span>

### 5.1.16 Isolation galvanique des bornes de commande

### 5.2.3 Protection thermique du moteur

La protection thermique du moteur est disponible :

Toutes les bornes de commande et de relais de sortie sont galvaniquement isolées de l'alimentation secteur, ce qui protège entièrement le circuit de commande du courant d'entrée. Les bornes de relais de sortie ont besoin de leur propre mise à la terre. Cette isolation est conforme aux exigences strictes de tension extrêmement basse (PELV) pour l'isolation.

#### Les composants de l'isolation galvanique sont les suivants :

- l'alimentation, notamment l'isolation du signal ;

- le pilotage des IGBT, des transformateurs d'impulsions et des coupleurs optoélectroniques ;

- les transducteurs de courant de sortie à effet Hall.

## 5.2 Fonctions de protection de l'application

Les fonctions personnalisées des applications sont les fonctions les plus couramment programmées sur le variateur pour une meilleure performance du système. Elles nécessitent une programmation ou une configuration minimum. Consulter le guide de programmation pour obtenir des instructions sur l'activation de ces fonctions.

### 5.2.1 Adaptation automatique au moteur

L'adaptation automatique au moteur (AMA) est une procédure de test automatisée qui mesure les caractéristiques électriques du moteur. L'AMA fournit un modèle électronique précis du moteur, ce qui permet au variateur de calculer la performance optimale et le rendement. Le recours à la procédure AMA maximise par ailleurs la fonction d'optimisation automatique de l'énergie du variateur. L'AMA est réalisée sans rotation du moteur et sans désaccouplage de la charge du moteur.

### 5.2.2 Régulateur PID intégré

Le régulateur à action proportionnelle, intégrale, dérivée (PID) intégré élimine le besoin de dispositifs de contrôle auxiliaires. Le régulateur PID maintient un contrôle constant des systèmes en boucle fermée lorsque la pression, le débit, la température doivent être régulés ou toute autre configuration système doit être conservée.

Le variateur peut utiliser deux signaux de retour provenant de deux dispositifs différents, ce qui permet de réguler le système en fonction de différentes exigences de signal de retour. Le variateur prend des décisions de contrôle en comparant les deux signaux afin d'optimiser la performance du système.

- par détection directe de la température à l'aide

   - d'un capteur PTC ou KTY dans les bobinages du moteur et connecté à une entrée analogique ou digitale standard ;

   - d'un PT100 ou PT1000 dans les bobinages et paliers du moteur, connecté à la carte VLT<sup>®</sup> Sensor Input Card MCB 114 ;

   - d'une entrée de thermistance PTC sur la VLT<sup>®</sup> PTC Thermistor Card MCB 112 (homologuée ATEX) ;

- par un thermocontact mécanique (type Klixon) sur une entrée digitale ;

- par relais thermique électronique intégré (ETR).

L'ETR calcule la température du moteur en mesurant le courant, la fréquence et le temps de fonctionnement. Le variateur affiche la charge thermique sur le moteur en pourcentage et peut émettre un avertissement à une consigne de surcharge programmable.

Des options programmables en cas de surcharge permettent au variateur d'arrêter le moteur, de réduire la sortie ou d'ignorer la condition. Même à faible vitesse, le variateur satisfait aux normes sur les surcharges de moteurs électroniques I2t de classe 20.

![](_img/p0021-26.png){width=302px}

*Illustration 5.1 Caractéristiques ETR*

L'axe des abscisses indique le rapport entre Imoteur et Imoteur nominale. L'axe des ordonnées représente le temps en secondes avant que l'ETR ne se déclenche et fasse disjoncter le variateur. Ces courbes montrent la vitesse nominale caractéristique à deux fois la vitesse nominale et à 0,2 fois la vitesse nominale.

À vitesse plus faible, l'ETR se déclenche à une chaleur inférieure en raison du refroidissement moindre du moteur.

<span id="page-22"></span>

De cette façon, le moteur est protégé contre les surchauffes même à une vitesse faible. La caractéristique ETR calcule la température du moteur en fonction du courant et de la vitesse réels. La température calculée est visible en tant que paramètre d'affichage au paramétre 16-18 Thermique moteur.

Une version spéciale de l'ETR est également disponible pour les moteurs Ex-e dans les zones ATEX. Cette fonction permet de saisir une courbe spécifique pour protéger le moteur Ex-e. Consulter le guide de programmation pour obtenir des instructions concernant la configuration.

### 5.2.4 Protection thermique du moteur pour moteurs Ex-e

Le variateur est équipé d'une fonction de surveillance thermique ETR ATEX pour l'exploitation de moteurs Ex-e conformes à la norme EN-60079-7. Lorsqu'elle est associée à un dispositif de surveillance PTC agréé ATEX comme l'option VLT<sup>®</sup> PTC Thermistor Card MCB 112 ou un dispositif externe, l'installation n'a pas besoin d'homologation individuelle par un organisme agréé.

La fonction de surveillance thermique ETR ATEX permet d'utiliser un moteur Ex-e au lieu d'un moteur Ex-d plus cher, plus grand et plus lourd. La fonction s'assure que le variateur limite le courant du moteur pour empêcher toute surchauffe.

      - série, conformément à DIN 44081 ou 44082.

   - Il est également possible d'utiliser un dispositif de protection PTC externe, agréé ATEX.

- Un filtre sinus est requis lorsque

   - des câbles longs (pics de tension) ou une tension secteur accrue produisent des tensions supérieures à la tension maximum admissible au niveau des bornes du moteur ;

   - la fréquence de commutation minimale du variateur ne satisfait pas aux exigences du fabricant du moteur. La fréquence de commutation minimale du variateur est indiquée comme valeur par défaut dans le paramétre 14-01 Fréq. commut..

#### Compatibilité du moteur et du variateur

Pour les moteurs certifiés conformes à EN-60079-7, une liste de données comprenant les limites et règles est fournie par le fabricant du moteur sous forme de fiche technique, ou sur la plaque signalétique du moteur. Lors de la planification, de l'installation, de la mise en service, de l'exploitation et de l'entretien, respecter les limites et règles fournies par le fabricant en ce qui concerne :

- Fréquence de commutation minimale.

#### Exigences liées au moteur Ex-e

- S'assurer que le moteur Ex-e est homologué pour une exploitation dans des zones dangereuses (zone ATEX 1/21, zone ATEX 2/22) avec des variateurs. Le moteur doit être certifié pour la zone dangereuse spécifique.

- Installer le moteur Ex-e dans la zone 1/21 ou 2/22 de la zone dangereuse, selon l'homologation du moteur.

**AVIS!**

#### Installer le variateur à l'extérieur de la zone dangereuse.

- S'assurer que le moteur Ex-e est équipé d'un dispositif de protection du moteur contre la surcharge conforme aux directives ATEX. Ce dispositif surveille la température dans les bobinages du moteur. En cas de niveau de température critique ou de dysfonctionnement, le dispositif coupe le moteur.

- Courant maximal.

- Fréquence moteur minimale.

- Fréquence moteur maximale.

L'Illustration 5.2 montre l'emplacement des exigences sur la plaque signalétique du moteur.

Au moment de choisir un variateur et un moteur, Danfoss précise les exigences supplémentaires suivantes pour garantir une protection thermique adéquate du moteur :

   - Ne pas dépasser le rapport maximal autorisé entre la taille du variateur et la taille du moteur. La valeur caractéristique est IVLT, n ≤ 2 x Im,n

   - Tenir compte de toutes les chutes de tension entre le variateur et le moteur. Si le moteur tourne à une tension inférieure à celle indiquée dans les caractéristiques U/f, le courant peut augmenter, ce qui déclenche une alarme.

- L'option VLT<sup>®</sup> PTC Thermistor Card MCB 112 permet de surveiller la température du moteur conformément aux directives ATEX. Il est nécessaire que le variateur soit équipé de 3-6 thermistances PTC en

<span id="page-23"></span>

![](_img/p0023-03.png){width=308px}

![](_img/p0023-04.png){width=313px}

**Illustration 5.2 Plaque signalétique du moteur indiquant les exigences du variateur**

Pour de plus amples informations, voir l'exemple d'application dans le chapitre 12 Exemples d'applications.

### 5.2.5 Chute de tension secteur

Lors d’une chute de la tension secteur, le variateur continue de fonctionner jusqu’à ce que la tension du circuit intermédiaire chute en dessous du seuil d’arrêt minimal. Ce seuil est généralement inférieur de 15 % à la tension nominale d’alimentation la plus basse. La tension secteur disponible avant la panne et la charge du moteur déterminent le temps qui s’écoule avant l’arrêt en roue libre du variateur.

Le variateur peut être configuré (paramétre 14-10 Panne secteur) sur différents types de comportement pendant les chutes de tension secteur :

- alarme verrouillée lorsque le circuit intermédiaire est épuisé ;

- roue libre avec démarrage à la volée lors du retour du secteur (paramétre 1-73 Démarr. volée) ;

- sauvegarde cinétique ;

- décélération contrôlée.

#### Démarrage à la volée

#### Sauvegarde cinétique

Cette sélection permet au variateur de fonctionner tant qu’il reste de l’énergie dans le système. Pour les pannes courtes, le fonctionnement est rétabli dès le retour du courant, sans arrêter l’application ou sans perdre à aucun moment le contrôle. Plusieurs variantes de sauvegarde cinétique peuvent être sélectionnées.

Configurer le comportement du variateur en cas de chute de la tension secteur, au paramétre 14-10 Panne secteur et au paramétre 1-73 Démarr. volée.

### 5.2.6 Redémarrage automatique

Le variateur peut être programmé pour redémarrer automatiquement le moteur après un déclenchement mineur tel qu'une perte de puissance momentanée ou une fluctuation. Cette fonction élimine le besoin de réinitialisation manuelle et améliore l'exploitation automatisée de systèmes contrôlés à distance. Le nombre de tentatives de redémarrage et le temps écoulé entre les tentatives peuvent être limités.

### 5.2.7 Couple complet à vitesse réduite

Le variateur suit une courbe V/Hz variable pour fournir un couple moteur complet, même à vitesse réduite. Le couple de sortie total peut correspondre à la vitesse de fonctionnement maximum du moteur. Ce variateur est différent des variateurs à couple variable et à couple constant. Les variateurs à couple variable fournissent un couple moteur réduit à basse vitesse tandis que les variateurs à couple constant génèrent une tension, une chaleur et un bruit du moteur excédentaires en dessous de la pleine vitesse.

### 5.2.8 Bipasse de fréquence

Sur certaines applications, le système peut présenter des vitesses opérationnelles qui créent une résonance mécanique. Cela génère un bruit excessif et endommage certainement les composants mécaniques du système. Le variateur est doté de 4 largeurs de bande de fréquence de bipasse programmables. Ces dernières permettent au moteur de dépasser les vitesses qui induisent une résonance du système.

### 5.2.9 Préchauffage du moteur

Pour préchauffer un moteur dans un environnement froid ou humide, une petite quantité de courant CC peut être chargée en continu dans le moteur pour le protéger de la condensation et des effets d'un démarrage à froid. Cela permet d'éliminer la nécessité d'un appareil individuel de chauffage.

Cette sélection permet de rattraper un moteur, à la volée, p. ex. à cause d’une chute de tension secteur. Cette option est importante pour les centrifugeuses et les ventilateurs.

<span id="page-24"></span>

### 5.2.10 Process programmables

Le variateur possède 4 process qui peuvent être programmés indépendamment les uns des autres. Avec le multi process, il est possible de basculer entre les fonctions programmées de façon indépendante et activées par des entrées digitales ou une commande série. Des process indépendants sont utilisés par exemple pour modifier des références, pour un fonctionnement jour/nuit ou été/hiver ou pour contrôler plusieurs moteurs. Le LCP affiche le process actif.

Les données de process peuvent être copiées d'un variateur à un autre en téléchargeant les informations depuis le LCP amovible.

### 5.2.11 Contrôleur logique avancé (SLC)

Le contrôleur logique avancé (SLC) est une séquence d’actions définies par l’utilisateur (voir paramétre 13-52 Action contr. logique avancé [x]) exécutées par le SLC lorsque l’événement associé défini par l’utilisateur (voir paramétre 13-51 Événement contr. log avancé [x]) est évalué comme étant VRAI par le SLC.

La condition d’un événement peut être un état particulier ou le fait qu’une sortie provenant d’une règle logique ou d’un opérande comparateur devienne VRAI. Cela entraîne une action associée comme indiqué sur l’Illustration 5.3.

![](_img/p0024-09.png){width=301px}

![](_img/p0024-10.png){width=122px}

![](_img/p0024-11.png){width=58px}

[0] est rempli (atteint la valeur VRAI), l’action [0] est exécutée. Après l’exécution de la 1<sup>re</sup> action, les conditions de l’événement suivant sont évaluées. Si l’événement est évalué comme étant vrai, l’action correspondante est alors exécutée. Un seul événement est évalué à chaque fois. Si un événement est évalué comme étant FAUX, rien ne se passe dans le SLC pendant l’intervalle de balayage en cours et aucun autre événement n’est évalué. Lorsque le SLC démarre, il évalue uniquement l’événement [0] à chaque intervalle de balayage. Ce n’est que lorsque l’événement [0] est évalué comme étant vrai que le SLC exécute l’action [0] et commence l’évaluation de l’événement suivant. Il est possible de programmer de 1 à 20 événements et actions.

Lorsque le dernier événement/la dernière action a été exécuté(e), la séquence recommence à partir de l’événement [0]/action [0]. L’Illustration 5.4 donne un exemple avec 4 événements/actions :

![](_img/p0024-14.png){width=299px}

**Illustration 5.4 Ordre d’exécution lorsque 4 événements/ actions sont programmés**

#### Comparateurs

Les comparateurs sont utilisés pour comparer des variables continues (c.-à-d. fréquence de sortie, courant de sortie, entrée analogique, etc.) à des valeurs prédéfinies fixes.

![](_img/p0024-18.png){width=305px}

**Illustration 5.5 Comparateurs**

#### Règles logiques

**Illustration 5.3 Événement SLC et action**

Les événements et actions sont chacun numérotés et liés par paires (états), ce qui signifie que lorsqu’un événement

Associer jusqu’à 3 entrées booléennes (entrées VRAI/FAUX) à partir des temporisateurs, comparateurs, entrées digitales, bits d’état et événements à l’aide des opérateurs logiques ET, OU, PAS.

<span id="page-25"></span>

![](_img/p0025-03.png){width=302px}

*Illustration 5.6 Règles logiques*

### 5.2.12 Safe Torque Off

La fonction Safe Torque Off (STO) est utilisée pour arrêter le variateur dans des situations d'arrêt d'urgence.

Pour plus d'informations sur Safe Torque Off, y compris sur l'installation et la mise en service, se reporter au manuel d'utilisation de Safe Torque Off.

#### Conditions de responsabilité

Le client est chargé de s'assurer que le personnel sait comment installer et exploiter la fonction Safe Torque Off en :

- ayant lu et compris les réglementations de sécurité concernant la santé et la sécurité, et la prévention des accidents ;

- ayant compris les directives générales et de sécurité données dans le manuel d'utilisation de Safe Torque Off ;

- ayant une bonne connaissance des normes générales et de sécurité relatives à l'application spécifique.

## 5.3 Vue d'ensemble du freinage dynamique

Le freinage dynamique ralentit le moteur à l'aide d'une des méthodes suivantes :

- Freinage CA

L'énergie de freinage est répartie dans le moteur en modifiant les conditions de perte dans le moteur (paramétre 2-10 Fonction Frein et Surtension = [2]). La fonction de freinage CA ne peut pas être utilisée dans les applications avec des cycles élevés car cela entraîne une surchauffe du moteur.

comment choisir une résistance de freinage, consulter le manuel de configuration du VLT<sup>®</sup> Brake Resistor MCE 101.

Pour les variateurs équipés de l'option de freinage, un hacheur de freinage (IGBT), avec les bornes 81(R-) et 82(R +), est inclus pour la connexion d'une résistance de freinage externe.

La fonction du hacheur de freinage (IGBT) consiste à limiter la tension du circuit intermédiaire chaque fois que la limite de tension maximale est dépassée. Pour ce faire, le hacheur de freinage (IGBT) commute la résistance montée en externe, au niveau du bus CC, pour supprimer la tension CC excessive présente dans les condensateurs du bus.

L'installation externe de la résistance de freinage présente les avantages de pouvoir choisir la résistance en fonction des besoins de l'application, de dissiper l'énergie hors du panneau de commande et de protéger le variateur contre les surchauffes si la résistance de freinage est en surcharge.

Le signal de gâchette du hacheur de freinage (IGBT) émane de la carte de commande et est transmis au hacheur de freinage via la carte de puissance et la carte de commande de gâchette. De plus, les cartes de puissance et de commande surveillent le hacheur de freinage (IGBT) pour éviter les éventuels courts-circuits. La carte de puissance surveille également la résistance de freinage pour éviter les éventuelles surcharges.

## 5.4 Vue d'ensemble de la gestion de frein mécanique

Un frein de maintien mécanique est une pièce externe d'équipement montée directement sur l'arbre du moteur qui effectue un freinage statique. Lors d'un freinage statique, un frein s'enclenche sur le moteur une fois la charge arrêtée. Un frein de maintien est soit contrôlé par un PLC soit directement par une sortie digitale du variateur.

**AVIS!**

**Un variateur ne peut pas fournir le contrôle de sécurité d'un frein mécanique. Un circuit de redondance pour la commande de frein doit être inclus dans l'installation.**

- Freinage CC

Un courant CC en surmodulation ajouté au courant CA fonctionne comme un frein magnétique (paramétre 2-02 Temps frein CC ≠ 0 s).

**•** Freinage résistance Un hacheur de freinage (IGBT) maintient la surtension sous un certain seuil en dirigeant l'énergie du frein du moteur vers la résistance de freinage connectée (paramétre 2-10 Fonction Frein et Surtension = [1]). Pour plus d'informations sur

<span id="page-26"></span>

### 5.4.1 Frein mécanique en contrôle boucle ouverte

Dans les applications de levage, il est généralement nécessaire de commander un frein électromécanique. Il faut utiliser une sortie relais (relais 1 ou relais 2) ou une sortie digitale programmée (borne 27 ou 29). Cette sortie est normalement fermée aussi longtemps que le variateur est incapable de maintenir le moteur. Au paramétre 5-40 Fonction relais (paramètre de tableau), au paramétre 5-30 S.digit.born.27 ou au paramétre 5-31 S.digit.born.29, sélectionner [32] Ctrl frein mécanique pour les applications équipées d'un frein électromagnétique.

En cas de sélection de [32] Ctrl frein mécanique, le relais de frein mécanique reste fermé pendant le démarrage et jusqu'à ce que le courant de sortie dépasse le niveau sélectionné au paramétre 2-20 Activation courant frein.. Pendant l'arrêt, le frein mécanique se ferme lorsque la vitesse est inférieure au niveau sélectionné au paramétre 2-21 Activation vit.frein[tr/mn]. Dans une situation où le variateur est en état d'alarme, notamment de surtension, le frein mécanique est immédiatement activé. Le frein mécanique se met également en circuit en présence de Safe Torque Off.

Tenir compte des éléments suivants lors de l'utilisation du frein électromécanique :

- Utiliser une sortie relais ou une sortie digitale (borne 27 ou 29). Si nécessaire, utiliser un contacteur.

- S'assurer que la sortie est désactivée tant que le variateur n'est pas en mesure de faire tourner le moteur. Les exemples incluent les situations où la charge est trop importante ou où le moteur n'est pas encore monté.

- Avant de connecter le frein mécanique, sélectionner [32] Ctrl frein mécanique dans le groupe de paramètres 5-4* Relais (ou dans le groupe de paramètres 5-3* Sorties digitales).

- Le frein est relâché lorsque le courant du moteur dépasse la valeur réglée au paramétre 2-20 Activation courant frein..

- Le frein est serré lorsque la fréquence de sortie est inférieure à la fréquence définie au paramétre 2-21 Activation vit.frein[tr/mn] ou au paramétre 2-22 Activation vit. Frein[Hz] et seulement si le variateur exécute un ordre d'arrêt.

**AVIS!**

**Pour les applications de levage vertical ou autre, s'assurer que la charge peut être stoppée en cas d'urgence ou de défaillance. Si le variateur est en mode alarme ou en situation de surtension, le frein mécanique intervient immédiatement.**

Dans les applications de levage, veiller à ce que les limites de couple définies au paramétre 4-16 Mode moteur limite couple et au paramétre 4-17 Mode générateur limite couple soient inférieures à la limite de courant réglée au paramétre 4-18 Limite courant. Il est également recommandé de régler le paramétre 14-25 Délais Al./C.limit ? sur 0, le paramétre 14-26 Temps en U limit. sur 0 et le paramétre 14-10 Panne secteur sur [3] Roue libre.

<span id="page-27"></span>

![](_img/p0027-03.png){width=513px}

**Illustration 5.7 Commande de frein mécanique en boucle ouverte**

### 5.4.2 Frein mécanique par commande en boucle fermée

Le VLT<sup>®</sup> AutomationDrive FC 302 dispose d'une commande de frein mécanique conçue pour les applications de levage et prend en charge les fonctions suivantes :

- 2 voies pour le signal de retour du frein mécanique, ce qui protège contre les comportements imprévus suite à une rupture de câble ;

- surveillance du signal de retour du frein mécanique tout au long du cycle. Cela permet de protéger le frein mécanique, en particulier si plusieurs variateurs sont raccordés au même arbre ;

- absence de rampe d'accélération jusqu'à ce que le signal de retour confirme que le frein mécanique est ouvert ;

- contrôle de charge amélioré à l'arrêt ;

- la transition lorsque le moteur reprend la charge du frein peut être configurée.

Le Paramétre 1-72 Fonction au démar. [6] Déclcht frein levage active le frein mécanique de levage. La principale différence avec une commande de frein mécanique courante repose sur la fonction de freinage mécanique pour levage qui contrôle directement le relais du frein. Au lieu de déterminer un courant pour le déclenchement du frein, le couple appliqué au frein fermé avant déclenchement est défini. Comme le couple est défini directement, le réglage est plus précis pour les applications de levage.

La stratégie de freinage mécanique pour levage s'appuie sur la séquence suivante en 3 étapes, où le contrôle moteur et le déclenchement du frein sont synchronisés afin d'obtenir le déclenchement du frein le plus souple possible.

1. Prémagnétiser le moteur.

Pour s'assurer qu'il y a un maintien dans le moteur et vérifier qu'il est monté correctement, le moteur doit d'abord être prémagnétisé.

2. Appliquer le couple au frein fermé. Lorsque la charge est maintenue par le frein mécanique, seule sa direction peut être déterminée mais pas sa taille. Lorsque le frein ouvre, le moteur doit reprendre la charge. Pour faciliter la prise en charge, un couple défini par l'utilisateur (paramétre 2-26 Réf. couple) est appliqué dans le sens de levage. Ce process est utilisé pour initialiser le contrôleur de vitesse qui reprend finalement la charge. Pour réduire l'usure de la boîte de vitesse due au jeu de transmission des engrenages, le couple accélère.

<span id="page-28"></span>

3. Déclencher le frein.

Lorsque le couple atteint la valeur définie au paramétre 2-26 Réf. couple, le frein se déclenche. La valeur réglée au paramétre 2-25 Tps déclchment frein détermine le retard avant que la charge ne soit déclenchée. Pour réagir aussi rapidement que possible sur l'étape de charge qui suit le déclenchement du frein, le régulateur PID de vitesse peut être amplifié pour augmenter le gain proportionnel.

![](_img/p0028-05.png){width=637px}

**Illustration 5.8 Séquence de déclenchement du frein pour la commande de frein mécanique pour levage**

Les paramètres compris entre le Paramétre 2-26 Réf. couple et le paramétre 2-33 Speed PID Start Lowpass Filter Time sont disponibles uniquement pour la commande de frein mécanique de levage (FLUX avec signal de retour du moteur). Les paramètres compris entre le Paramétre 2-30 Position P Start Proportional Gain et le paramétre 2-33 Speed PID Start Lowpass Filter Time peuvent être configurés pour une transition souple de la commande de vitesse à la commande de position pendant le paramétre 2-25 Tps déclchment frein, temps pendant lequel la charge est transférée du frein mécanique vers le variateur.

Les paramètres compris entre le Paramétre 2-30 Position P Start Proportional Gain et le paramétre 2-33 Speed PID Start Lowpass Filter Time sont activés lorsque le paramétre 2-28 Facteur amplification gain est réglé sur 0. Voir l'Illustration 5.8 pour plus d'informations.

**AVIS!**

**Pour prendre connaissance d'un exemple de commande de frein mécanique avancée pour des applications de levage, voir le chapitre 12 Exemples d'applications.**

## 5.5 Vue d'ensemble de la répartition de la charge

La répartition de la charge est une fonction permettant de raccorder des circuits CC de plusieurs variateurs, afin de créer un système multi-variateurs pour faire tourner 1 charge mécanique. La répartition de la charge présente les avantages suivants :

## Économies d'énergie

Un moteur fonctionnant en mode régénératif peut alimenter des variateurs fonctionnant en mode entraînement moteur.

## Moins de besoin de pièces de rechange

Généralement, seule une résistance de freinage est nécessaire pour l'ensemble du système de variateur au lieu d'une résistance de freinage par variateur.

<span id="page-29"></span>

## Alimentation de secours

En cas de défaut secteur, tous les variateurs reliés peuvent être alimentés via le circuit intermédiaire depuis une alimentation de secours. L'application peut continuer de fonctionner ou suivre une procédure d'arrêt contrôlé.

## Conditions préalables

Les conditions préalables suivantes doivent être remplies avant d'envisager toute répartition de la charge :

- Le variateur doit être équipé de bornes de répartition de la charge.

- La série de produits doit être identique. N'utiliser que des variateurs VLT<sup>®</sup> AutomationDrive FC 302 avec d'autres variateurs VLT<sup>®</sup> AutomationDrive FC 302.

- Les variateurs doivent être placés à proximité les uns des autres pour que le câblage entre eux ne soit pas plus long que 25 m (82 pi).

- Les variateurs doivent avoir la même tension nominale.

- Lors de l'ajout d'une résistance de freinage dans une configuration de répartition de la charge, tous les variateurs doivent être équipés d'un hacheur de freinage.

- Des fusibles doivent être ajoutés aux bornes de répartition de la charge.

Pour un schéma d'une application de répartition de la charge respectant les meilleures pratiques, voir l'Illustration 5.9.

![](_img/p0029-15.png){width=601px}

**Illustration 5.9 Schéma d'une application de répartition de la charge respectant les meilleures pratiques**

## Répartition de la charge

Les unités avec option de répartition de la charge intégrée comportent les bornes 89 (+) CC et 88 (-) CC. Dans le variateur, ces bornes sont raccordées au bus CC devant la bobine de réactance du circuit intermédiaire et les condensateurs du bus.

Les bornes de répartition de la charge peuvent être raccordées dans deux configurations différentes.

- Les bornes relient les circuits de bus CC de plusieurs variateurs entre eux. Cette configuration permet à une unité en mode régénératif de partager sa tension du bus excessive avec une autre unité en mode entraînement moteur. La répartition de la charge peut ainsi réduire la nécessité de résistances de freinage dynamique externes, tout en économisant de l'énergie. Le nombre d'unités pouvant être raccordées de cette façon est infini tant qu'elles présentent toutes la même tension nominale. En outre, selon la taille et le nombre d'unités, il peut s'avérer nécessaire d'installer des bobines de réactance CC et des fusibles CC dans les connexions du circuit intermédiaire, et des bobines de réactance CA sur le secteur. Cette configuration requiert des considérations spécifiques.

<span id="page-30"></span>

- Le variateur est alimenté exclusivement par une source CC. Cette configuration nécessite :

   - une source CC ;

   - un moyen d'abaisser la tension dans le bus CC lors de la mise sous tension.

## 5.6 Vue d'ensemble de la régénération

La régénération se produit généralement dans des applications à freinage continu, comme des grues/dispositifs de levage, des convoyeurs descendants et des centrifuges dans lesquelles l'énergie est extraite d'un moteur en décélération.

L'énergie excédentaire est éliminée du variateur par l'une des options suivantes :

- le hacheur de freinage permet la dissipation de l'énergie excédentaire sous forme de chaleur dans les bobines de résistance de freinage ;

- les bornes régénératrices permettent le raccordement d'une unité de régénération tierce au variateur, ce qui permet de renvoyer l'énergie excédentaire au réseau électrique.

Renvoyer l'énergie excédentaire au réseau électrique est le moyen le plus efficace d'utiliser l'énergie régénérée dans des applications utilisant un freinage continu.

## 5.7 Vue d'ensemble du refroidissement par le canal de ventilation arrière

Une gaine de canal de ventilation arrière fait passer de l’air de refroidissement sur les dissipateurs de chaleur, tout en évitant au maximum la zone électronique. Un joint IP54/Type 12 se trouve entre la gaine de canal de ventilation arrière et la partie électronique du variateur VLT<sup>®</sup> . Ce refroidissement par le canal de ventilation arrière permet d’évacuer 90 % des pertes de chaleur directement vers l’extérieur du boîtier. Cette conception améliore la fiabilité et prolonge la vie du composant en réduisant considérablement les températures intérieures et la contamination des composants électroniques. Différents kits de refroidissement par le canal de ventilation arrière permettent de rediriger la circulation de l’air en fonction de besoins particuliers.

### 5.7.1 Circulation de l’air dans les boîtiers D1h–D8h

![](_img/p0030-15.png){width=579px}

![](_img/p0030-16.png){width=8px}

**Illustration 5.10 Configuration de circulation d’air standard pour les boîtiers D1h/D2h (gauche), D3h/D4h (centre) et D5h–D8h (droite).**

<span id="page-31"></span>

![](_img/p0031-02.png){width=386px}

![](_img/p0031-03.png){width=148px}

![](_img/p0031-04.png){width=9px}

**Illustration 5.11 Configuration de circulation d’air en option à l’aide de kits de refroidissement par canal de ventilation arrière pour les boîtiers D1h–D8h.**

**(Gauche) Kit de refroidissement avec entrée basse et sortie arrière pour les boîtiers D1h/D2h. (Centre) Kit de refroidissement avec entrée basse et sortie haute pour les boîtiers D3h/D4h.**

**(Droite) Kit de refroidissement avec entrée arrière et sortie arrière pour les boîtiers D5–D8h.**

<span id="page-32"></span>

### 5.7.2 Circulation de l'air dans les boîtiers E1h-E4h

![](_img/p0032-04.png){width=138px}

![](_img/p0032-05.png){width=296px}

**Illustration 5.12 Configuration de circulation d'air standard pour E1h/E2h (gauche) et E3h/E4h (droite)**

![](_img/p0032-07.png){width=163px}

![](_img/p0032-08.png){width=275px}

**Illustration 5.13 Configuration de circulation d'air par l'arrière en option pour E1h/E2h (gauche) et E3h/E4h (droite)**

<span id="page-33"></span>
