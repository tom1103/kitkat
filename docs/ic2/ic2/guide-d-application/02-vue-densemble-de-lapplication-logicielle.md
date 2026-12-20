# 2 Vue d’ensemble de l’application logicielle

## 2.1 Vue d’ensemble de l’application logicielle IC2-Micro

L’application logicielle est le logiciel standard par défaut livré avec les Variateurs de fréquence iC2-Micro. Les fonctions sont brièvement décrites dans les sections suivantes :

- Fonctions de base

- Contrôleurs

- Caractéristiques de protection

- Outils logiciels

## 2.2 Fonctions de base

### 2.2.1 Vue d’ensemble des fonctions de base

L’application logicielle comprend un large éventail de fonctions de base qui permettent au variateur de commander n’importe quelle application à l’aide du variateur iC2-Micro.

### 2.2.2 Utilisation de références

Les références provenant de sources multiples, correspondant aux besoins de contrôle de l’application, peuvent être définies librement.

Sources de référence :

- Entrées analogiques

- Entrées digitales (peuvent également être définies comme entrée impulsions)

- Référence provenant d’un bus de terrain

- Paramètres internes

- Référence locale depuis le panneau de commande

- Potentiomètre intégré sur le panneau de commande

Des signaux de référence peuvent être ajoutés, qui génèrent la référence vers le variateur de fréquence. La référence finale est mise à l’échelle de -100 % à 100 %.

### 2.2.3 Deux configurations

Le variateur de fréquence propose 2 configurations. Chaque configuration peut être paramétrée indépendamment pour répondre à divers besoins d’application.

Il est possible de passer d’une configuration à l’autre pendant le fonctionnement, ce qui permet un changement rapide.

### 2.2.4 Rampes

Les rampes linéaires, sinusoïdales et sinusoïdales 2 sont prises en charge sur le variateur de fréquence. Les rampes linéaires assurent une accélération constante. Les rampes sinusoïdales assurent une accélération non linéaire avec une transition en douceur au début et à la fin du processus d’accélération.

### 2.2.5 Arrêt rapide

Dans certains cas, il peut être nécessaire d’arrêter l’application rapidement. À cette fin, le variateur prend en charge un temps de rampe de décélération spécifique allant de la vitesse du moteur synchrone à 0 tr/min.

<span id="page-16"></span>

### 2.2.6 Sens de rotation limite

Le sens de rotation du moteur peut être préréglé pour fonctionner dans un seul sens (sens horaire ou antihoraire), évitant ainsi tout sens de rotation involontaire.

### 2.2.7 Commutateur de phase moteur

Si les câbles de phase moteur ont été installés dans le mauvais ordre lors du montage, le sens de rotation peut être modifié. Il n’est alors plus nécessaire de modifier l’ordre des phases moteur.

### 2.2.8 Marche par à-coups avec modes jogging

Le variateur de fréquence comporte des réglages de vitesse prédéfinis à utiliser lors de la mise en service, de la maintenance ou de l’entretien. Le fonctionnement en mode jogging est réglé à la vitesse prédéfinie.

### 2.2.9 Bipasse de la fréquence

Des fréquences moteur spécifiques peuvent être contournées pendant le fonctionnement. Cette fonction permet de minimiser et d’éviter la résonance mécanique de la machine, limitant les vibrations et le bruit du système en utilisant les paramètres de limites de bande basse et haute.

### 2.2.10 Redémarrage automatique

En cas de défaut mineur et de déclenchement, le variateur peut redémarrer automatiquement, ce qui évite de réinitialiser manuellement le variateur. Cela améliore le fonctionnement automatisé dans les systèmes contrôlés à distance. Veiller à ce que des situations dangereuses ne puissent pas se produire lors de l’utilisation du redémarrage automatique.

### 2.2.11 Démarrage à la volée

Le démarrage à la volée permet au variateur de se synchroniser sur un moteur en rotation libre avant de prendre le contrôle du moteur. La prise de contrôle du moteur à la vitesse réelle minimise les contraintes mécaniques sur le système. Par exemple, cette fonction est utile dans les applications de ventilateurs et de centrifugeuses.

### 2.2.12 Chute de la tension réseau

En cas de chute de la tension réseau, lorsque le variateur ne peut pas continuer à fonctionner, il est possible de sélectionner des actions prédéfinies, p. ex. arrêt, roue libre ou réalisation d’une rampe de décélération contrôlée.

### 2.2.13 Sauvegarde cinétique

La sauvegarde cinétique permet au variateur de garder le contrôle s’il y a suffisamment d’énergie dans le système, par exemple en tant qu’inertie ou lors de l’abaissement d’une charge. Cela permet un arrêt contrôlé de la machine.

### 2.2.14 Atténuation des résonances

Le bruit de résonance du moteur haute fréquence peut être éliminé par l’atténuation des résonances. Deux modes d’amortissement de fréquence sont disponibles : automatique et manuel.

### 2.2.15 Commande de frein mécanique

Dans les applications telles que les palans simples, les palettiseurs, les entrepôts stéréoscopiques ou les convoyeurs en descente, un frein mécanique est utilisé pour maintenir la charge à l’arrêt, lorsque le moteur n’est pas contrôlé par le variateur ou lorsque l’alimentation est coupée.

La fonction de commande de frein mécanique garantit un passage en douceur entre le frein mécanique et le moteur maintenant la charge, en contrôlant l’activation et la désactivation du frein mécanique.

<span id="page-17"></span>

### 2.2.16 Contrôleurs

Le variateur comporte 3 contrôleurs différents qui permettent un contrôle optimal de l’application en cours. Les contrôleurs couvrent :

- Contrôle de process

- Commande de vitesse en boucle ouverte

- Commande de couple, boucle ouverte

##### Contrôleur de process

Le contrôleur de process peut contrôler un process, par exemple dans un système où une pression, un débit ou une température constant(e) est nécessaire. Un retour de l’application est connecté au variateur, fournissant la valeur de sortie réelle. Le contrôleur garantit que la sortie correspond à la référence fournie en contrôlant la vitesse du moteur. La source de référence et les signaux de retour sont convertis et mis à l’échelle aux valeurs réelles contrôlées.

##### Contrôleur de vitesse

La commande de vitesse en boucle ouverte assure un contrôle précis de la vitesse de rotation des moteurs.

En mode boucle ouverte (sans signal de retour externe de la vitesse), il n’est pas nécessaire d’utiliser des capteurs externes. La commande de vitesse en boucle ouverte facilite l’installation et la mise en service, et élimine le risque de capteurs défectueux.

##### Contrôleur de couple

Un contrôleur de couple intégré assure un contrôle optimal du couple et prend en charge le contrôle en boucle ouverte.

## 2.3 Commande E/S et affichages

En fonction de la configuration matérielle du variateur, des entrées digitales et analogiques, des sorties digitales et analogiques et des sorties relais sont disponibles. Les E/S peuvent être configurées et utilisées pour commander l’application à partir du variateur.

Toutes les E/S peuvent être utilisées comme nœuds E/S distants, car elles sont toutes adressées par le bus de terrain du variateur.

## 2.4 Fonctions de contrôle moteur

### 2.4.1 Vue d’ensemble des fonctions de contrôle moteur

La fonction contrôle moteur couvre un large éventail d’applications, allant des applications les plus simples aux applications nécessitant un contrôle moteur haute performance.

### 2.4.2 Types de moteur

Le variateur prend en charge les moteurs standard tels que :

- Moteurs à induction

- Moteurs à magnétisation permanente

### 2.4.3 Caractéristiques de charge

Différentes caractéristiques de charge sont prises en charge pour répondre aux besoins réels de l’application :

- **Couple variable :** Caractéristique de charge typique des ventilateurs et des pompes centrifuges, où la charge est proportionnelle au carré de la vitesse.

- **Couple constant :** Caractéristique de charge utilisée dans les mécanismes où le couple est nécessaire sur toute la plage de vitesse. Les applications types sont les tapis roulants, les extrudeuses, les décanteurs, les surpresseurs et les treuils.

### 2.4.4 Principe Contrôle Moteur

Différents principes de contrôle peuvent être sélectionnés pour contrôler le moteur, en fonction des besoins de l’application :

- Commande U/f pour commande spéciale

<span id="page-18"></span>

- Régulation VVC+ pour les besoins des applications générales

### 2.4.5 Plaque signalétique du moteur et catalogue

Les données typiques du moteur pour le variateur actuel sont préréglées en usine, ce qui permet de faire fonctionner la plupart des moteurs. Lors de la mise en service, les données réelles du moteur sont saisies dans les réglages du variateur, ce qui optimise le contrôle moteur.

### 2.4.6 Adaptation automatique au moteur (AMA)

L’adaptation automatique au moteur (AMA) optimise les paramètres du moteur pour améliorer les performances de l’arbre. Sur la base des données de la plaque signalétique du moteur et des mesures du moteur à l’arrêt, les paramètres clés du moteur sont recalculés et utilisés pour affiner l’algorithme de contrôle moteur.

### 2.4.7 Optimisation automatique de l’énergie (AEO)

La fonction d’optimisation automatique de l’énergie (AEO) optimise le contrôle en se concentrant sur la réduction de la consommation d’énergie au point de charge réel.

## 2.5 Freinage de la charge

### 2.5.1 Vue d’ensemble du freinage de la charge

Lors du freinage du moteur commandé par le variateur, différentes fonctions peuvent être utilisées. La fonction spécifique est sélectionnée d’après l’application et la vitesse d’arrêt nécessaire.

### 2.5.2 Freinage par résistance

Dans les cas où un freinage continu ou rapide est nécessaire, on utilise généralement un variateur équipé d’un hacheur de freinage. L’énergie excédentaire générée par le moteur pendant le freinage de l’application se dissipera dans une résistance de freinage connectée. La performance de freinage dépend de la valeur nominale spécifique du variateur et de la résistance de freinage sélectionnée.

### 2.5.3 Contrôle de surtension (OVC)

Si le temps de freinage n’est pas critique ou si la charge varie, la fonction de contrôle de surtension (OVC) est utilisée pour contrôler l’arrêt de l’application. Le variateur prolonge le temps de la rampe de décélération lorsqu’il n’est pas possible de freiner pendant la période de décélération définie. Ne pas utiliser OVC dans les opérations de levage, dans les systèmes à forte inertie ou lorsqu’un freinage continu est nécessaire.

### 2.5.4 Freinage CC

En cas de freinage à faible vitesse, il est possible d’améliorer le freinage du moteur en utilisant la fonction de freinage CC. Elle ajoute un faible courant CC au-dessus du courant CA, ce qui augmente légèrement la capacité de freinage.

### 2.5.5 Freinage CA

Dans les applications avec fonctionnement non cyclique du moteur, le freinage CA peut être utilisé pour raccourcir le temps de freinage et est uniquement pris en charge pour les moteurs à induction. L’énergie excédentaire est dissipée en augmentant les pertes dans le moteur pendant le freinage.

### 2.5.6 Maintien CC

Le maintien CC fournit un couple de maintien limité sur le rotor à l’arrêt.

<span id="page-19"></span>

### 2.5.7 Répartition de la charge

Dans certaines applications, deux variateurs ou plus contrôlent l’application en même temps. Si l’un des variateurs freine un moteur, l’énergie excédentaire peut être transmise au bus CC d’un variateur entraînant un moteur, avec une réduction de la consommation énergétique totale. Cette fonction est pratique, par exemple, dans les décanteurs et les cardeurs, où des variateurs de plus petite puissance fonctionnent en mode générateur.

## 2.6 Fonctions de protection

### 2.6.1 Protections du réseau

Le variateur offre une protection contre les conditions du réseau électrique susceptibles d’affecter le bon fonctionnement.

Le déséquilibre et la perte de phase du réseau sont contrôlés. Si le déséquilibre dépasse les seuils internes, un avertissement est émis et l’utilisateur peut prendre les mesures appropriées.

En cas de sous-tension ou de surtension sur le réseau, le variateur émet un avertissement et arrête le fonctionnement si le problème persiste ou dépasse des limites critiques.

### 2.6.2 Fonctions de protection du variateur

Le variateur est surveillé et protégé pendant le fonctionnement.

Les capteurs de température intégrés mesurent la température réelle et fournissent des informations pertinentes pour protéger le variateur. Si la température dépasse ses conditions de température nominales, un déclassement est appliqué. Si la température est en dehors de la plage de fonctionnement autorisée, le variateur cesse de fonctionner.

Le courant du moteur est contrôlé en permanence sur les 3 phases. En cas de court-circuit entre deux phases ou de défaut à la terre, le variateur détecte ce fait et s’éteint immédiatement. Si le courant de sortie dépasse ses valeurs nominales en cours de fonctionnement pendant une durée supérieure à celle autorisée, le variateur s’arrête et signale un défaut de surcharge.

La tension du bus CC du variateur est contrôlée. Si elle dépasse des niveaux critiques, un avertissement est émis et le variateur s’arrête. Si le problème persiste, le variateur émet un défaut.

### 2.6.3 Fonctionnalités de protection du moteur

Le variateur offre diverses fonctions pour protéger le moteur et l’application.

La mesure du courant de sortie fournit des informations pour protéger le moteur. Il est possible de détecter les surcourants, les courtscircuits, les défauts de mise à la terre et les connexions de phase moteur perdues et de mettre en place les protections appropriées.

La surveillance des limitations de vitesse, de courant et de couple fournit une protection supplémentaire au moteur et à l’application.

La protection du rotor bloqué empêche le variateur de démarrer avec un rotor moteur bloqué.

La protection thermique du moteur est fournie soit en calculant la température du moteur en fonction de la charge réelle, soit au moyen de capteurs de température externes, p. ex. PTC.

### 2.6.4 Protection des composants connectés en externe

Il est possible de surveiller les options raccordées en externe, comme les résistances de freinage.

Les résistances de freinages sont contrôlées pour détecter une surcharge thermique, un court-circuit et une connexion manquante.

### 2.6.5 Déclassement automatique

Le déclassement automatique du variateur permet le fonctionnement en continu même si les conditions de fonctionnement nominales sont dépassées. La température, une tension du bus CC élevée, une charge élevée du moteur ou un fonctionnement proche de 0 Hz sont des facteurs typiques qui ont une incidence. Le déclassement est généralement appliqué comme une diminution de la fréquence de commutation ou un changement du type de modulation, entraînant des pertes thermiques plus faibles.

<span id="page-20"></span>

## 2.7 Fonctions de surveillance

### 2.7.1 Vue d’ensemble des fonctions de surveillance

Le variateur offre un large éventail de fonctions de surveillance fournissant des informations sur les conditions de fonctionnement, les conditions du réseau et les données historiques du variateur. L’accès à ces informations permet d’analyser les conditions de fonctionnement et d’identifier les défauts.

### 2.7.2 Contrôle vitesse

Il est possible de contrôler la vitesse du moteur en cours de fonctionnement. Si la vitesse dépasse les limites minimale et maximale, l’utilisateur en est informé et peut entreprendre les actions appropriées.

### 2.7.3 Journal des événements et compteurs d’exploitation

Le journal des événements donne accès aux derniers défauts enregistrés, fournissant des informations pertinentes pour l’analyse de ce qui s’est produit dans le variateur.

Les compteurs d’exploitation fournissent des informations sur l’utilisation du variateur. Exemples d’affichages disponibles : heures d’exploitation, heures de fonctionnement, kWh utilisé, nombre de mises sous tension, surtensions et surtempératures.

## 2.8 Outils logiciels

### 2.8.1 Vue d’ensemble des outils logiciels

Danfoss propose une suite d’outils logiciels de bureau conçus pour offrir un fonctionnement facile et le plus haut niveau de personnalisation des variateurs de fréquence.

Les API et l’interface de dispositif Danfoss permettent d’intégrer les outils dans des systèmes et des processus commerciaux exclusifs. Les outils MyDrive® prennent en charge tout le cycle de vie du variateur, de la conception du système à l’entretien. Certains outils sont disponibles gratuitement et d’autres nécessitent un abonnement.

Pour plus d’informations sur les outils MyDrive®, voir la documentation MyDrive.

### 2.8.2 MyDrive® Select

MyDrive® Select effectue le dimensionnement du variateur de fréquence en fonction des courants en charge du moteur calculés, de la température ambiante et des limitations de courant. Les résultats de dimensionnement sont disponibles en format graphique et numérique, et incluent des calculs de rendement, de pertes de puissance et de courants en charge de l’onduleur. Les documents obtenus sont disponibles au format .pdf ou .xls, et peuvent être importés dans MyDrive® Harmonics pour évaluer la distorsion harmonique ou valider la conformité aux normes et aux recommandations les plus reconnues en matière d’harmoniques.

[MyDrive® Select est disponible en tant qu’outil en ligne sur select.mydrive.danfoss.com, et en tant qu’application pour appareil mobile](https://select.mydrive.danfoss.com) pouvant être téléchargée depuis les boutiques d’applications.

### 2.8.3 MyDrive® Harmonics

MyDrive® Harmonics évalue les avantages que constitue l’ajout de solutions d’atténuation des harmoniques dans une installation, et calcule la distorsion harmonique du système. L’évaluation peut être effectuée à la fois pour les nouvelles installations et lors de l’extension d’une installation existante.

La version gratuite offre une vue d’ensemble rapide des performances générales attendues du système. La version expert de MyDrive® Harmonics nécessite un abonnement, et offre d’autres fonctionnalités, notamment la possibilité d’enregistrer et de partager des projets harmoniques, d’importer des projets depuis MyDrive® Select et d’ajouter des produits d’atténuation des harmoniques Danfoss.

<span id="page-21"></span>

### 2.8.4 MyDrive® Energy

MyDrive® Energy combine en un seul outil les fonctionnalités de calcul de l’énergie du système de variateur et de classification du rendement. Il utilise les paramètres de base du système pour générer des indicateurs d’efficacité et estimer les économies d’énergie et les réductions de CO₂ potentielles pour les systèmes de variateurs.

- Le calculateur d’efficacité (anciennement MyDrive® ecoSmart) respecte les normes CEI 61800-9-2 pour les définitions des classes IE et IES, et calcule la classe d’efficacité ainsi que l’efficacité à charge partielle des variateurs Danfoss.

- Le calculateur d’énergie permet d’évaluer l’efficacité au niveau du système et analyse la consommation d’énergie et les économies. Des paramètres supplémentaires tels que les coûts énergétiques, les émissions de CO₂ et les profils de charge spécifiques au système peuvent être ajoutés pour obtenir des résultats plus précis.

[MyDrive® Energy est disponible en tant qu’outil en ligne sur https://energy.mydrive.danfoss.com/.](https://energy.mydrive.danfoss.com/)

### 2.8.5 MyDrive® Insight

MyDrive® Insight est un outil logiciel pour la mise en service, l’ingénierie et la surveillance des variateurs. MyDrive® Insight peut être utilisé pour configurer les paramètres, mettre à niveau le logiciel et configurer les fonctions de sécurité et de surveillance conditionnelle.

La sauvegarde, la restauration du système à partir d’une sauvegarde et l’enregistrement de données dans MyDrive® Insight prennent en charge l’utilisation d’une carte micro-SD comme dispositif de stockage.

<span id="page-22"></span>
