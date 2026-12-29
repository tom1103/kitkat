# 6 Application logicielle iC7-Automation

## 6.1 Vue d’ensemble

Les variateurs iC7 offrent un contrôle moteur de précision et sont équipés de fonctions intégrées de sécurité fonctionnelle, de sécurité et de connectivité.

Les deux ensembles d’application logicielle disponibles pour les variateurs de fréquence iC7-Automation sont :

- L’application Industrie est incluse de série dans les variateurs iC7-Automation, sauf si une autre application a été sélectionnée lors de la commande du variateur. L’application logicielle Industrie offre une commande de vitesse et de couple combinée à un large éventail de fonctionnalités qui prennent en charge diverses applications exigeantes.

- L’application Motion offre la même gamme de principes de contrôle du moteur que l’application logicielle Industrie avec, en plus, des capacités de positionnement et de synchronisation. L’application Motion peut être sélectionnée lors de la commande du variateur ou ultérieurement en tant que mise à niveau sur site.

Pour plus d’informations sur les fonctionnalités et sur la manière de les configurer, consulter le _guide d’application Industrie de la série iC7_ et le _guide d’application Motion de la série iC7_ .

## 6.2 Fonctions de base

### 6.2.1 Vue d’ensemble des fonctions de base

Les fonctions de base de l’application logicielle Industrie de la série iC7 comprennent, entre autres, l’utilisation des références, la commande E/S et les affichages, et la commande de frein mécanique. Cette section décrit brièvement les fonctions de base qui permettent au variateur de contrôler n’importe quelle application.

### 6.2.2 Commande E/S et affichages

En fonction de la configuration matérielle du variateur, des entrées digitales et analogiques ainsi que des sorties digitales, analogiques et relais sont disponibles. Les E/S peuvent être configurées et utilisées pour commander l’application à partir du variateur.

Si des options d’extension fonctionnelle sont installées sur le variateur, les paramètres associés et les sélections d’E/S s’affichent automatiquement dans la structure des paramètres.

### 6.2.3 Utilisation des références

Des références provenant de sources multiples peuvent être définies, en fonction des besoins de l’application.

Sources de référence :

- Entrées analogiques

- Entrées digitales sous forme d’entrée impulsions ou de potentiomètre digital

- Référence provenant d’un bus de terrain

- Jusqu’à huit vitesses préréglées, quatre couples préréglés ou huit process préréglés, pouvant chacun être configuré individuellement (sélectionnable à l’aide d’un paramètre, d’un bus de terrain ou d’entrées digitales)

- Référence locale depuis le panneau de commande

- Référence logique

Les signaux de référence peuvent être configurés et mis à l’échelle individuellement pour chaque mode d’exploitation (vitesse, couple et process). Il est possible de les ajouter, de les soustraire et de les multiplier, ce qui génère la référence pour le variateur. La référence finale est mise à l’échelle de -100 % à 100 %.

<span id="page-31"></span>

### 6.2.4 Rampes

L’application prend en charge quatre rampes linéaires et rampes S, une rampe variable qui peut être réglée avec une valeur analogique et la rampe anti-balancement qui empêche le balancement d’une charge pendant le mouvement horizontal.

Les rampes linéaires assurent une accélération et une décélération constantes. Les rampes S permettent une accélération et une décélération non linéaires, avec une transition en douceur au début et à la fin du processus d’accélération et de décélération.

### 6.2.5 Arrêt rapide

Dans certains cas, il peut être nécessaire d’arrêter l’application rapidement. À cette fin, le variateur prend en charge un temps de rampe de décélération spécifique allant de la vitesse du moteur synchrone à 0 tr/min.

### 6.2.6 Sens de rotation limite

Le moteur peut être préréglé pour fonctionner dans un seul sens de rotation (positif ou négatif), évitant ainsi un sens de rotation imprévu.

### 6.2.7 Marche par à-coups avec modes jogging

Des réglages de vitesse prédéfinis peuvent être utilisés pendant la mise en service, la maintenance ou l’entretien. Les fonctions couvrent le mode Ralentissement (fonctionnement à vitesse réduite), le mode Jogging (fonctionnement à vitesse prédéfinie) et le mode Prioritaire (fonctionnement qui annule tous les réglages de référence).

### 6.2.8 Bipasse vitesse

Des vitesses de moteur spécifiques peuvent être contournées pendant le fonctionnement. Cette fonction permet de limiter ou d’éviter la résonance mécanique de la machine, limitant ainsi les vibrations et le bruit du système.

### 6.2.9 Démarrage à la volée

Le démarrage à la volée permet au variateur de se synchroniser sur un moteur en rotation libre avant de prendre le contrôle du moteur. La prise de contrôle du moteur à la vitesse réelle minimise les contraintes mécaniques sur le système. Cette fonction est utile dans les applications de ventilateurs et de centrifugeuses, par exemple.

### 6.2.10 Chute de la tension réseau

En cas de chute de la tension réseau et si le variateur ne peut pas continuer à fonctionner, il est possible de sélectionner des actions correctives prédéfinies. Ces actions incluent un arrêt, une mise en roue libre ou la réalisation d’une rampe de décélération contrôlée.

### 6.2.11 Sauvegarde cinétique

La sauvegarde cinétique permet au variateur de garder le contrôle en cas de coupure de courant s’il y a suffisamment d’énergie dans le système, comme de l’inertie, ou lors de l’abaissement d’une charge. La fonction permet un arrêt contrôlé de la machine.

### 6.2.12 Atténuation des résonances

Le bruit haute fréquence de résonance du moteur peut être éliminé par l’atténuation des résonances. Des atténuations des résonances automatique et manuelle sont disponibles.

### 6.2.13 Préchauffage du moteur

Dans des environnements froids et humides, le moteur doit être préchauffé pour éviter la condensation et les démarrages à froid. La fonction Démarrage CC génère un courant CC dans les enroulements du moteur, maintenant la température au-dessus de la température ambiante.

<span id="page-32"></span>

### 6.2.14 Commande de frein mécanique

Dans les applications telles que les grues, les ascenseurs et dispositifs de levage ou les convoyeurs en descente, un frein mécanique est utilisé pour maintenir la charge à l’arrêt, lorsque le moteur n’est pas contrôlé par le variateur ou lorsque l’alimentation est coupée.

La fonction de commande de frein mécanique garantit un passage en douceur entre le frein mécanique et le moteur maintenant la charge, en contrôlant l’activation et la désactivation du frein mécanique.

### 6.2.15 Statisme

La fonction de statisme garantit que plusieurs moteurs, chacun contrôlé par un variateur et connecté à un arbre mécanique commun, partagent la charge. Cette fonction est généralement utilisée sur les grues, les treuils ou les systèmes de convoyeurs plus grands contrôlés par au moins deux moteurs.

## 6.3 Contrôleurs

### 6.3.1 Vue d’ensemble

La commande de vitesse et de couple est incluse dans les applications logicielles Industrie et Motion. Outre les fonctions de commande communes, chaque application logicielle dispose d’une fonction de commande supplémentaire pour répondre aux besoins de l’application.

**Tableau 4: Fonctions de commande dans l’application logicielle iC7-Automation**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Caractéristiques</strong></th><th><strong>industrie</strong></th><th><strong>Motion</strong></th></tr>
<tr><td>Contrôle de vitesse</td><td>x</td><td>x</td></tr>
<tr><td>Commande de couple</td><td>x</td><td>x</td></tr>
<tr><td>Contrôle de process</td><td>x</td><td>–</td></tr>
<tr><td>Positionnement</td><td>–</td><td>x</td></tr>
</table>
</div>

### 6.3.2 Contrôleur de vitesse

Un contrôleur du PI de vitesse intégré permet un contrôle précis de la vitesse de rotation du moteur. Le contrôleur offre un contrôle en boucle ouverte et fermée.

Le mode boucle ouverte ne nécessite pas de capteur externe pour mesurer le signal de retour. Cela facilite l’installation et la mise en service et élimine le risque de capteurs défectueux.

En mode boucle fermée, un capteur de vitesse est ajouté, offrant un contrôle très précis.

La fonction de **réglage automatique** intégrée permet d’optimiser les paramètres du contrôleur de vitesse.

### 6.3.3 Contrôleur de couple

Un contrôleur de couple intégré permet un contrôle optimal du couple. Généralement, le contrôle de tension est utilisé pour les treuils ou les extrudeuses. Le variateur offre à la fois un contrôle en boucle ouverte où les capteurs de courant assurent le retour, et un contrôle en boucle fermée avec un retour fourni par un capteur de vitesse externe.

### 6.3.4 Contrôle de process

Le contrôleur de process peut contrôler un process dans un système où une pression, un débit ou une température constant(e) est nécessaire, par exemple. Le retour de l’application est connecté au variateur, fournissant la valeur de process réelle. En contrôlant la vitesse du moteur, le contrôleur garantit que la sortie correspond à la référence fournie. La source de référence et les signaux de retour sont convertis et mis à l’échelle aux valeurs réelles contrôlées. Le contrôleur assure une régulation PID complète, qui comprend la configuration des paramètres PID, et est optimisé par la fonction de réglage automatique intégrée.

<span id="page-33"></span>

### 6.3.5 Contrôleur de position

Un contrôleur de position intégré permet un contrôle précis de la position du mouvement linéaire ou rotatif. Le contrôle de position est toujours en boucle fermée, basé sur un contrôleur du PID, mais le retour de position peut être :

- La position mesurée par un appareil physique, par exemple un codeur

- La position du rotor estimée par le contrôle moteur, appelée « positionnement sans capteur »

Ce contrôleur de position constitue la base des fonctions intégrées de contrôle du mouvement telles que le mode positionnement et synchronisation.

## 6.4 Fonctions de contrôle moteur

### 6.4.1 Types de moteur

Le variateur prend en charge les moteurs standard tels que :

- Moteurs asynchrones

- Moteurs à magnétisation permanente

### 6.4.2 Caractéristiques de couple

Différentes caractéristiques de charge sont prises en charge pour répondre aux besoins réels de l’application :

- **Couple variable :** Caractéristique de charge typique des ventilateurs et des pompes centrifuges, où la charge est proportionnelle au carré de la vitesse.

- **Couple constant :** Caractéristique de charge utilisée dans les mécanismes où le couple est nécessaire sur toute la plage de vitesse. Les applications types sont les convoyeurs, les extrudeuses, les décanteurs, les compresseurs et les treuils.

### 6.4.3 Principes de contrôle du moteur

Différents principes de contrôle peuvent être sélectionnés pour contrôler le moteur, en fonction des besoins de l’application :

- Contrôle U/f pour un fonctionnement simple en boucle ouverte.

- VVC+ (contrôle vectoriel de tension) en boucle ouverte et fermée, pour les applications générales.

- FVC+ (contrôle vectoriel du flux) en boucle ouverte et fermée, pour les applications exigeantes nécessitant des réponses rapides ou une grande précision de vitesse ou de couple.

### 6.4.4 Données de la plaque signalétique du moteur

Les données types du moteur pour le variateur sont prédéfinies en usine. Les données prédéfinies permettent le fonctionnement de la plupart des moteurs. Lors de la mise en service, les données réelles du moteur sont saisies dans les réglages du variateur pour optimiser le contrôle moteur.

### 6.4.5 Adaptation automatique au moteur (AMA)

L’adaptation automatique au moteur (AMA) optimise les paramètres du moteur pour améliorer les performances de l’arbre. Sur la base des données de l’étiquette de produit du moteur et des mesures du moteur à l’arrêt, les paramètres clés du moteur sont recalculés et utilisés pour affiner l’algorithme de contrôle moteur.

### 6.4.6 Optimisation automatique de l’énergie (AEO)

La fonction d’optimisation automatique de l’énergie (AEO) optimise le contrôle en se concentrant sur la réduction de la consommation d’énergie au point de charge réel.

<span id="page-34"></span>

### 6.4.7 Freinage de la charge

#### 6.4.7.1 Vue d’ensemble du freinage de la charge

Pour le freinage contrôlé de la charge réalisé par le variateur, différentes fonctions peuvent être utilisées. La fonction spécifique est sélectionnée en fonction de l’application et de la vitesse d’arrêt de la charge nécessaire.

#### 6.4.7.2 Freinage par résistance

Dans les applications qui nécessitent un freinage rapide ou continu, un variateur équipé d’un hacheur de freinage est généralement utilisé. L’énergie excédentaire générée par le moteur pendant le freinage de l’application se dissipe dans une résistance de freinage connectée. La performance de freinage dépend de la valeur nominale spécifique du variateur et de la résistance de freinage sélectionnée.

#### 6.4.7.3 Contrôle de surtension (OVC)

Si le temps de freinage n’est pas critique ou si la charge varie, la fonction de contrôle de surtension (OVC) peut être utilisée pour contrôler l’arrêt de l’application. Le variateur prolonge le temps de la rampe de décélération lorsqu’il n’est pas possible de freiner pendant la période de décélération définie. Cette fonction ne doit pas être utilisée dans les applications de levage, les systèmes à forte inertie ou les applications nécessitant un freinage continu.

#### 6.4.7.4 Freinage CC

En cas de freinage à faible vitesse, il est possible d’améliorer le freinage du moteur en utilisant la fonction de freinage CC. Le logiciel offre un freinage CC configurable pour le contrôle du moteur à induction. Il injecte un courant CC défini par l’utilisateur.

#### 6.4.7.5 Freinage CA

Dans les applications avec fonctionnement non cyclique du moteur, le freinage CA peut être utilisé pour raccourcir le temps de freinage. L’énergie excédentaire est dissipée en augmentant les pertes dans le moteur pendant le freinage. Les performances dépendent du type de moteur et offrent les meilleures performances sur les moteurs asynchrones.

#### 6.4.7.6 Maintien CC

Le logiciel offre la possibilité de configurer la fonction Démarrage CC pour maintien CC avant de passer au contrôle moteur normal.

#### 6.4.7.7 Répartition de la charge

Dans certaines applications, au moins deux variateurs contrôlent l’application en même temps. Si l’un des variateurs freine un moteur, l’énergie excédentaire peut être transmise au bus CC d’un variateur entraînant un moteur, ce qui entraîne une réduction de la consommation d’énergie totale. Cette fonction est généralement pratique, par exemple, dans les décanteurs et les machines textiles, où des variateurs de plus petite puissance fonctionnent en mode générateur.

## 6.5 Fonctions de protection

### 6.5.1 Fonctionnalités de protection du moteur

Le variateur offre diverses fonctions pour protéger le moteur et l’application.

La mesure du courant de sortie fournit des informations pour protéger le moteur. Il est possible de détecter les surcourants, les courtscircuits, les défauts de terre et les connexions de phase moteur perdues et de mettre en place les protections appropriées.

La surveillance des limites de vitesse, de courant et de couple fournit une protection supplémentaire au moteur et à l’application. Dans des conditions de charge extrêmes, cela assure également une protection contre le calage du moteur.

La protection du rotor bloqué empêche le variateur de démarrer avec un rotor moteur bloqué.

<span id="page-35"></span>

Une protection thermique du moteur est fournie, soit en calculant la température du moteur en fonction de la charge réelle, soit par des capteurs de température externes connectés à Temperature Measurement OC7T0. Les types de capteurs pris en charge sont Pt100, Pt1000, Ni1000, KTY84 et KTY81.

### 6.5.2 Protection du réseau

Le variateur offre une protection contre les conditions du réseau électrique susceptibles d’affecter le bon fonctionnement. Le déséquilibre et la perte de phase du réseau sont contrôlés. Lorsque le déséquilibre dépasse les limites spécifiées, le variateur émet une réponse configurable et des mesures correctives peuvent être prises.

La fréquence d’alimentation est également surveillée et, lorsque le variateur se trouve en dehors des limites acceptables, il réagit de la manière configurée. De plus, le logiciel du variateur offre une protection optionnelle contre les sous-tensions et une réponse configurable aux pics de réseau.

### 6.5.3 Fonctions de protection du variateur

Le variateur est surveillé et protégé pendant le fonctionnement.

Les capteurs de température intégrés mesurent la température réelle et fournissent des informations pertinentes pour protéger le variateur. Si la température dépasse ses conditions de température nominales, un déclassement des paramètres opérationnels est appliqué. Si la température est en dehors de la plage de fonctionnement autorisée, le variateur cesse de fonctionner.

Le courant du moteur est contrôlé en permanence sur les 3 phases. En cas de court-circuit entre deux phases ou de défaut à la terre, le variateur détecte le court-circuit et s’éteint immédiatement. Si le courant de sortie dépasse ses valeurs nominales en cours de fonctionnement pendant une durée supérieure à celle autorisée, la capacité de surcharge est réduite jusqu’à ce que les conditions soient rétablies.

La tension du bus CC du variateur est contrôlée. Si elle dépasse des niveaux critiques, le variateur émet un avertissement. Si le problème persiste, le variateur cesse de fonctionner.

### 6.5.4 Protection des filtres externes ou des résistances de freinage

Les résistances de freinage sont contrôlées pour détecter une surcharge thermique (selon une charge thermique calculée ou par un capteur externe), un court-circuit et des connexions manquantes.

Le variateur peut également surveiller la température des filtres connectés en externe.

### 6.5.5 Déclassement automatique

Le déclassement automatique du variateur permet le fonctionnement en continu même si les conditions de fonctionnement nominales sont dépassées. La température, une tension du bus CC élevée, une charge élevée du moteur ou un fonctionnement proche de 0 Hz sont des facteurs types qui ont une incidence sur le fonctionnement. Le déclassement est généralement appliqué comme une diminution de la fréquence de commutation ou un changement du type de modulation, entraînant des pertes thermiques plus faibles.

## 6.6 Fonctions de surveillance

### 6.6.1 Fonctions de surveillance

Le variateur offre un large éventail de fonctions de surveillance fournissant des informations sur les conditions de fonctionnement réelles. Voici quelques exemples :

##### Contrôle vitesse

Il est possible de contrôler la vitesse du moteur en cours de fonctionnement. Si la vitesse dépasse les limites minimale ou maximale, l’utilisateur en est informé et peut entreprendre les actions appropriées.

<span id="page-36"></span>

##### Surveillance de la température

Les températures du variateur et des capteurs externes connectés peuvent être surveillées. Vous pouvez ainsi surveiller les conditions de fonctionnement du variateur et de l’application associée.

##### Surveillance du réseau

En fonctionnement, le variateur peut surveiller les conditions du réseau. Il mesure la tension du réseau pour chaque phase d’alimentation et la fréquence du réseau, et calcule le déséquilibre de la tension du réseau et la distorsion harmonique totale (THDv).

### 6.6.2 Journal des événements

Un journal des événements donne accès aux derniers avertissements et défauts enregistrés, fournissant des informations pertinentes pour l’analyse des événements qui se sont produits dans le variateur.

### 6.6.3 Enregistrement et stockage des données

L’enregistrement des données d’exploitation du variateur et du process associé est possible pendant le fonctionnement. L’enregistrement peut être continu ou déclenché par des événements spécifiques. Les données sont stockées sur la carte micro-SD installée sur le variateur, ou transmises directement à MyDrive Insight. Cette fonction permet de collecter des données pour une analyse détaillée du fonctionnement et des événements survenant pendant le fonctionnement.

### 6.6.4 Maintenance préventive

Les éléments de l’application doivent être inspectés et entretenus périodiquement en raison de l’usure pendant le fonctionnement. Par exemple, les paliers moteur, les capteurs de signal de retour, les joints et les filtres sont sujets à l’usure et doivent être entretenus ou remplacés. La maintenance préventive permet de programmer les intervalles d’entretien dans le variateur. Le variateur émet un avertissement lorsqu’une maintenance est nécessaire.

Dix éléments de maintenance préventive peuvent être programmés dans le variateur. Les informations suivantes doivent être précisées pour chaque élément :

- Le type de déclencheur qui active la maintenance (par exemple, Heures de fonctionnement)

- Intervalle de maintenance (par exemple 1 000 heures)

Les paramètres peuvent également être réglés individuellement via le bus de terrain.

## 6.7 Sécurité fonctionnelle

Une fonction Safe Torque Off avec double entrée est disponible en série sur le variateur. Un signal de retour Safe Torque Off supplémentaire indique l’état du variateur.

D’autres fonctions de sécurité fonctionnelle sont disponibles en option. L’ensemble de fonctions couvre un large éventail de fonctions de sécurité fonctionnelle qui peuvent être utilisées à la fois dans une configuration sans capteur et en boucle fermée. Un bus de terrain de sécurité est également pris en charge en option.

## 6.8 Fonctions de sécurité

**REMARQUE**

Ne connecter pas le variateur directement à Internet, car la connectivité de bout en bout n’est pas sécurisée via les outils logiciels Danfoss. Il est recommandé que les variateurs soient installés par du personnel autorisé et formé, conscient des risques de sécurité sur les réseaux et pouvant atténuer les menaces dans le réseau. En général, toute personne ayant un accès physique peut accéder au variateur et le configurer.

Le variateur offre les fonctionnalités de cybersécurité suivantes :

- Chaîne de démarrage sécurisée

<span id="page-37"></span>

- Micrologiciels et applications logicielles signés et chiffrés

- Mises à jour logicielles sécurisées

- Vérification des licences

- Connectivité sécurisée pour toutes les interfaces de communication

## 6.9 Fonctionnalités de l’application logicielle Motion

### 6.9.1 Positionnement

L’application logicielle Motion prend en charge plusieurs configurations pour le contrôle moteur, le contrôle de la vitesse et le positionnement, avec et sans retour, ce qui permet une adaptation à la plupart des applications.

### 6.9.2 Mode positionnement

Les variateurs iC7 offrent trois types de positionnement de base :

- Positionnement absolu

- Positionnement relatif

- Positionnement d’approche

La différence entre les types de positionnement est le point de référence utilisé pour la cible de positionnement.

### 6.9.3 Mode synchronisation

En mode synchronisation, le variateur est commandé par la position. La position cible est donnée par un signal maître qui prend en compte le rapport de vitesse, synchronisant ainsi le mouvement du suiveur avec le maître et formant un arbre électronique.

### 6.9.4 Retour au point d’origine

La fonction Retour au point d’origine est utilisée pour définir le point zéro de la machine, créant ainsi une relation entre la position physique de la machine et les valeurs de position enregistrées par le variateur. Le retour au point d’origine est nécessaire dans différentes situations en fonction du mode d’exploitation et du type de retour.

### 6.9.5 Sonde d’approche

La fonction Sonde d’approche capture la position réelle au front d’un signal sur une entrée digitale, indépendamment du mode d’exploitation. Deux sondes d’approche simultanées sont prises en charge, appelés Sonde d’approche 1 et Sonde d’approche 2.

### 6.9.6 Mouvement superposé

Un mouvement superposé est un positionnement en plus d’un mouvement sous-jacent en mode vitesse ou synchronisation, utilisé pour décaler la position pendant le fonctionnement. Le mouvement superposé est contrôlé par un générateur de profil séparé, qui calcule un profil de vitesse en plus du mouvement sous-jacent sur la base de la distance, de la vitesse et des rampes.

## 6.10 Outils logiciels

### 6.10.1 Vue d’ensemble des outils logiciels

Danfoss propose une suite d’outils logiciels de bureau conçus pour offrir un fonctionnement facile et le plus haut niveau de personnalisation des variateurs de fréquence.

Les API et l’interface de dispositif Danfoss permettent d’intégrer les outils dans des systèmes et des processus commerciaux propriétaires. Les outils MyDrive® prennent en charge tout le cycle de vie du variateur, de la conception du système à l’entretien. Certains outils sont disponibles gratuitement et d’autres nécessitent un abonnement.

Pour plus d’informations sur les outils MyDrive®, voir la documentation MyDrive.

<span id="page-38"></span>

### 6.10.2 MyDrive® Select

MyDrive® Select effectue le dimensionnement du variateur de fréquence en fonction des courants en charge du moteur calculés, de la température ambiante et des limitations de courant. Les résultats de dimensionnement sont disponibles en format graphique et numérique, et incluent des calculs de rendement, de pertes de puissance et de courants en charge de l’onduleur. Les documents obtenus sont disponibles au format .pdf ou .xls, et peuvent être importés dans MyDrive® Harmonics pour évaluer la distorsion harmonique ou valider la conformité aux normes et aux recommandations les plus reconnues en matière d’harmoniques.

[MyDrive® Select est disponible en tant qu’outil en ligne sur select.mydrive.danfoss.com, et en tant qu’application pour appareil mobile](https://select.mydrive.danfoss.com) pouvant être téléchargée depuis les boutiques d’applications.

### 6.10.3 MyDrive® Harmonics

MyDrive® Harmonics évalue les avantages que constitue l’ajout de solutions d’atténuation des harmoniques dans une installation, et calcule la distorsion harmonique du système. L’évaluation peut être effectuée à la fois pour les nouvelles installations et lors de l’extension d’une installation existante.

La version gratuite offre une vue d’ensemble rapide des performances générales attendues du système. La version expert de MyDrive® Harmonics nécessite un abonnement, et offre d’autres fonctionnalités, notamment la possibilité d’enregistrer et de partager des projets harmoniques, d’importer des projets depuis MyDrive® Select et d’ajouter des produits d’atténuation des harmoniques Danfoss.

MyDrive® est disponible en tant qu’outil en ligne sur <u>[https://harmonics.mydrive.danfoss.com.](https://harmonics.mydrive.danfoss.com)</u>

### 6.10.4 MyDrive® ecoSmart™

MyDrive® ecoSmart™ détermine l’efficacité énergétique du variateur utilisé et la classe d’efficacité du système conformément à la norme CEI 61800-9.

MyDrive® ecoSmart™ utilise des informations sur le moteur, les points de charge et le variateur de fréquence sélectionnés pour calculer la classe d’efficacité et l’efficacité à charge partielle d’un variateur de fréquence Danfoss, soit pour un variateur autonome (CDM), soit pour un variateur équipé d’un moteur (PDS).

[MyDrive® ecoSmart™ est disponible en tant qu’outil en ligne sur ecosmart.mydrive.danfoss.com, et en tant qu’application pour appareil](https://ecosmart.mydrive.danfoss.com) mobile pouvant être téléchargée depuis les boutiques d’applications.

### 6.10.5 MyDrive® Insight

MyDrive® Insight est un outil logiciel pour la mise en service, la configuration et la surveillance des variateurs. MyDrive® Insight peut être utilisé pour configurer les paramètres, mettre à niveau le logiciel et configurer les fonctions de sécurité fonctionnelle et de surveillance conditionnelle. Une carte micro-SD peut être utilisée comme appareil de stockage pour l’enregistrement de données, la création de sauvegardes et la restauration du système à partir d’une sauvegarde.

La fonction Logic de MyDrive® Insight permet de personnaliser et de contrôler les variateurs via une interface utilisateur graphique sans avoir besoin d’un outil de programmation séparé. Elle permet des contrôles conditionnels, la détection et le diagnostic des défauts, ainsi que la création d’une logique de séquençage et d’interverrouillage. Des blocs de fonctions programmables avec entrées et sorties peuvent être connectés pour contrôler les sorties digitales ou analogiques du variateur. Pour plus d’informations, voir le Guide d’application de la fonction Logic de MyDrive® Insight.

[MyDrive® Insight peut être téléchargé sur https://suite.mydrive.danfoss.com.](https://suite.mydrive.danfoss.com)

<span id="page-39"></span>
