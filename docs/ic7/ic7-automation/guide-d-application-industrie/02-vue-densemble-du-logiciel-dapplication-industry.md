# 2 Vue d’ensemble du logiciel d’application Industry

## 2.1 Vue d’ensemble de l’application Industry

L’iC7-Automation est fourni de série avec le logiciel d’application Industry. Le logiciel d’application Industrie offre un large éventail de fonctionnalités prenant en charge une large sélection d’applications génériques. Ces fonctionnalités sont décrites brièvement dans les sections suivantes :

## 2.2 Fonctions de base

### 2.2.1 Contrôle et états des E/S

En fonction de la configuration matérielle du variateur, des entrées digitales et analogiques ainsi que des sorties digitales, analogiques et relais sont disponibles. Les E/S peuvent être configurées et utilisées pour commander l’application à partir du variateur.

Si des options d’extension fonctionnelle sont installées sur le variateur, les paramètres associés et les sélections d’E/S s’affichent automatiquement dans la structure des paramètres.

### 2.2.2 Utilisation des références

Des références provenant de sources multiples peuvent être définies, en fonction des besoins de l’application.

Sources de référence :

- Entrées analogiques

- Entrées digitales comme entrée impulsions

- Bus de terrain

- Jusqu’à huit vitesses préréglées, quatre couples préréglés ou huit process préréglés, pouvant chacun être configuré individuellement (sélectionnable à l’aide d’un paramètre, d’un bus de terrain ou d’entrées digitales)

- Référence locale depuis le panneau de commande

- Référence logique

Les signaux de référence peuvent être configurés et mis à l’échelle individuellement pour chaque mode d’exploitation (vitesse, couple et process). Il est possible de les ajouter, de les soustraire et de les multiplier, ce qui génère la référence pour le variateur.

### 2.2.3 Rampes

L’application prend en charge quatre rampes linéaires et rampes S, une rampe variable qui peut être réglée avec une valeur analogique et la rampe anti-balancement qui empêche le balancement d’une charge pendant le mouvement horizontal.

Les rampes linéaires assurent une accélération et une décélération constantes. Les rampes S permettent une accélération et une

décélération non linéaires, avec une transition en douceur au début et à la fin du processus d’accélération et de décélération.

### 2.2.4 Arrêt rapide

Dans certains cas, il peut être nécessaire d’arrêter l’application rapidement. À cette fin, le variateur prend en charge un temps de rampe de décélération spécifique allant de la vitesse du moteur synchrone à 0 tr/min.

### 2.2.5 Sens de rotation limite

Le moteur peut être préréglé pour fonctionner dans un seul sens de rotation (positif ou négatif), évitant ainsi un sens de rotation imprévu.

<span id="page-16"></span>

### 2.2.6 Marche par à-coups avec modes jogging

Des réglages de vitesse prédéfinis peuvent être utilisés pendant la mise en service, la maintenance ou l’entretien. Les fonctions couvrent le mode Ralentissement (fonctionnement à vitesse réduite), le mode Jogging (fonctionnement à vitesse prédéfinie) et le mode Prioritaire (fonctionnement qui annule tous les réglages de référence).

### 2.2.7 Bipasse vitesse

Des vitesses de moteur spécifiques peuvent être contournées pendant le fonctionnement. Cette fonction permet de limiter ou d’éviter la résonance mécanique de la machine, limitant ainsi les vibrations et le bruit du système.

### 2.2.8 Démarrage à la volée

Le démarrage à la volée permet au variateur de se synchroniser sur un moteur en rotation libre avant de prendre le contrôle du moteur. La prise de contrôle du moteur à la vitesse réelle minimise les contraintes mécaniques sur le système. Cette fonction est utile dans les applications de ventilateurs et de centrifugeuses, par exemple.

### 2.2.9 Chute de la tension réseau

En cas de chute de la tension réseau et si le variateur ne peut pas continuer à fonctionner, il est possible de sélectionner des actions correctives prédéfinies. Ces actions incluent un arrêt, une mise en roue libre ou la réalisation d’une rampe de décélération contrôlée.

### 2.2.10 Sauvegarde cinétique

La sauvegarde cinétique permet au variateur de garder le contrôle en cas de coupure de courant s’il y a suffisamment d’énergie dans le système, comme de l’inertie, ou lors de l’abaissement d’une charge. La fonction permet un arrêt contrôlé de la machine.

### 2.2.11 Atténuation des résonances

Le bruit haute fréquence de résonance du moteur peut être éliminé par l’atténuation des résonances. Des atténuations des résonances automatique et manuelle sont disponibles.

### 2.2.12 Préchauffage du moteur

Dans des environnements froids et humides, le moteur doit être préchauffé pour éviter la condensation et les démarrages à froid. La fonction Démarrage CC génère un courant CC dans les enroulements du moteur, maintenant la température au-dessus de la température ambiante.

### 2.2.13 Commande de frein mécanique

Dans les applications telles que les grues, les ascenseurs et dispositifs de levage ou les convoyeurs en descente, un frein mécanique est utilisé pour maintenir la charge à l’arrêt, lorsque le moteur n’est pas contrôlé par le variateur ou lorsque l’alimentation est coupée.

La fonction de commande de frein mécanique garantit un passage en douceur entre le frein mécanique et le moteur maintenant la charge, en contrôlant l’activation et la désactivation du frein mécanique.

### 2.2.14 Statisme

La fonction de statisme garantit que plusieurs moteurs, chacun contrôlé par un variateur et connecté à un arbre mécanique commun, partagent la charge. Cette fonction est généralement utilisée sur les grues, les treuils ou les systèmes de convoyeurs plus grands contrôlés par au moins deux moteurs.

## 2.3 Contrôleurs

### 2.3.1 Contrôleur de vitesse

Un contrôleur du PI de vitesse intégré permet un contrôle précis de la vitesse de rotation du moteur. Le contrôleur offre un contrôle en boucle ouverte et fermée.

<span id="page-17"></span>

Le mode boucle ouverte ne nécessite pas de capteur externe pour mesurer le signal de retour. Cela facilite l’installation et la mise en service et élimine le risque de capteurs défectueux.

En mode boucle fermée, un capteur de vitesse est ajouté, offrant un contrôle très précis.

La fonction de **réglage automatique** intégrée permet d’optimiser les paramètres du contrôleur de vitesse.

### 2.3.2 Contrôleur de couple

Un contrôleur de couple intégré permet un contrôle optimal du couple. Généralement, le contrôle de tension est utilisé pour les treuils ou les extrudeuses. Le variateur offre à la fois un contrôle en boucle ouverte où les capteurs de courant assurent le retour, et un contrôle en boucle fermée avec un retour fourni par un capteur de vitesse externe.

### 2.3.3 Contrôleur de process

Le contrôleur de process peut contrôler un process dans un système où une pression, un débit ou une température constant(e) est nécessaire, par exemple. Le retour de l’application est connecté au variateur, fournissant la valeur de process réelle. Le contrôleur veille à ce que la sortie corresponde à la référence de vitesse souhaitée. La source de référence et les signaux de retour sont convertis et mis à l’échelle aux valeurs réelles contrôlées. Le contrôleur assure une régulation PID complète, qui comprend la configuration des paramètres PID, et est optimisé par la fonction de réglage automatique intégrée.

## 2.4 Fonctions de contrôle moteur

### 2.4.1 Types de moteur

Le variateur prend en charge les moteurs standard tels que :

- Moteurs asynchrones

- Moteurs à magnétisation permanente

- Moteurs à réluctance synchrones

### 2.4.2 Caractéristiques de couple

Différentes caractéristiques de charge sont prises en charge pour répondre aux besoins réels de l’application :

- **Couple variable :** Caractéristique de charge typique des ventilateurs et des pompes centrifuges, où la charge est proportionnelle au carré de la vitesse.

- **Couple constant :** Caractéristique de charge utilisée dans les mécanismes où le couple est nécessaire sur toute la plage de vitesse. Les applications types sont les convoyeurs, les extrudeuses, les décanteurs, les compresseurs et les treuils.

### 2.4.3 Principes de contrôle du moteur

Différents principes de contrôle peuvent être sélectionnés pour contrôler le moteur, en fonction des besoins de l’application :

<span id="page-18"></span>

**Tableau 1: Vue d’ensemble des principes de contrôle du moteur.**

|**Principe**|**Description**|**Cas d’utilisation**|**Les applications**|
|---|---|---|---|
|FVC+<br>Contrôle vectoriel de flux +|l<br>Hautes performances<br>basées sur une véritable<br>orientation de champ et un<br>fonctionnement fluide à<br>quatre quadrants<br>l<br>Pour moteurs à<br>réluctance asynchrone, à<br>magnétisation permanente<br>et synchrone.<br>l<br>Contrôle de couple et de<br>vitesse<br>l<br>Boucle ouverte ou boucle<br>fermée avec codeur|l<br>Bonnes performances<br>de l’arbre avec un bon<br>amortissement<br>l<br>Applications en boucle<br>fermée<br>l<br>Commande de couple<br>l<br>Moteurs haute puissance (><br>100 kW)<br>l<br>Commande de vitesse nulle<br>et faible<br>l<br>Inversion de la vitesse<br>l<br>Limite de couple rapide<br>l<br>Contrôle de surtension<br>dynamique et rapide du bus<br>CC|l<br>Extrudeuses<br>l<br>Applications de levage et<br>grues<br>l<br>Enroulement, déroulement<br>l<br>Générateur<br>l<br>Dynamomètres, bancs<br>d’essai<br>l<br>Machines textiles<br>l<br>Propulsion, propulseurs<br>l<br>Convoyeurs|
|VVC+<br>Contrôle vectoriel de tension +|l<br>Performance moyenne<br>basée sur le modèle à l’état<br>stable<br>l<br>Pour moteurs asynchrones<br>et à magnétisation<br>permanente<br>l<br>Contrôle de vitesse<br>uniquement<br>l<br>Boucle ouverte<br>l<br>Boucle fermée pour<br>moteurs asynchrones<br>l<br>Moins sensible aux erreurs<br>de paramètres moteur|l<br>Lorsque les données<br>du moteur ne sont pas<br>disponibles<br>l<br>Lorsqu’il n’est pas pratique<br>d’exécuter l’adaptation<br>automatique au moteur<br>(AMA)<br>l<br>Moteurs haute vitesse|l<br>Pompes<br>l<br>Ventilateurs et soufflants<br>l<br>Chillers<br>l<br>Compresseurs haute vitesse<br>l<br>Forage haute vitesse<br>l<br>Convoyeurs simples|
|U/f<br>Volts par hertz|l<br>Performances faibles à<br>moyennes basées sur le<br>modèle à l’état stable<br>l<br>Régulation de fréquence<br>l<br>Pas de fonctions auxiliaires<br>(démarrage à la volée,<br>contrôle de surtension,<br>limite de courant,<br>compensation du<br>glissement)|l<br>Dépannage<br>l<br>Essais de mise en service<br>peu complexes<br>l<br>Lorsqu’une fréquence de<br>sortie exacte est requise<br>l<br>Charges non motrices|l<br>Pompes<br>l<br>Ventilateurs<br>l<br>Charges non motrices|

### 2.4.4 Données de la plaque signalétique du moteur

Les données moteur typiques du variateur sont préréglées en usine pour correspondre à la taille du variateur. Les données prédéfinies permettent le fonctionnement de la plupart des moteurs. Lors de la mise en service, les données réelles du moteur sont saisies dans les réglages du variateur pour optimiser le contrôle moteur.

<span id="page-19"></span>

### 2.4.5 Adaptation automatique au moteur (AMA)

L’adaptation automatique au moteur (AMA) optimise les paramètres du moteur pour améliorer les performances de l’arbre et l’efficacité énergétique. En fonction des données figurant sur l’étiquette du moteur et des mesures du moteur à l’arrêt, les principaux paramètres du moteur sont recalculés pour affiner l’algorithme de contrôle moteur.

### 2.4.6 Optimisation automatique de l’énergie (AEO)

La fonction d’optimisation automatique de l’énergie (AEO) optimise le contrôle en se concentrant sur la réduction de la consommation d’énergie au point de charge réel.

## 2.5 Freinage de la charge

### 2.5.1 Vue d’ensemble du freinage de la charge

Pour le freinage contrôlé de la charge réalisé par le variateur, différentes fonctions peuvent être utilisées. La fonction spécifique est sélectionnée en fonction de l’application et de la vitesse d’arrêt de la charge nécessaire.

### 2.5.2 Freinage par résistance

Dans les applications qui nécessitent un freinage rapide ou continu, un variateur équipé d’un hâcheur de freinage est généralement utilisé. L’énergie excédentaire générée par le moteur pendant le freinage de l’application se dissipe dans une résistance de freinage connectée.

### 2.5.3 Contrôle de surtension (OVC)

Si le temps de freinage n’est pas critique ou si la charge varie, la fonction de contrôle de surtension (OVC) peut être utilisée pour contrôler l’arrêt de l’application. Le variateur prolonge le temps de la rampe de décélération lorsqu’il n’est pas possible de freiner pendant la période de décélération définie. Cette fonction ne doit pas être utilisée dans les applications de levage, les systèmes à forte inertie ou les applications nécessitant un freinage continu.

### 2.5.4 Freinage CC

La fonction DC Brake est utile lors du freinage à basse vitesse. Le variateur offre un freinage CC configurable pour le contrôle du moteur à induction. Il injecte un courant CC défini par l’utilisateur.

### 2.5.5 Freinage CA

Dans les applications avec fonctionnement non cyclique du moteur, le freinage CA peut être utilisé pour raccourcir le temps de freinage. L’énergie excédentaire est dissipée en augmentant les pertes dans le moteur pendant le freinage. Les performances dépendent du type de moteur et offrent les meilleures performances sur les moteurs asynchrones.

### 2.5.6 Maintien CC

Le variateur offre la possibilité de configurer la fonction Démarrage CC pour maintien CC avant de passer au contrôle moteur normal.

### 2.5.7 Répartition de la charge

Dans certaines applications, au moins deux variateurs contrôlent l’application en même temps. Si l’un des variateurs freine un

moteur, l’énergie excédentaire peut être transmise au bus CC d’un variateur entraînant un moteur, ce qui entraîne une réduction de la consommation d’énergie totale. Cette fonction est généralement pratique, par exemple, dans les décanteurs et les machines textiles, où des variateurs de plus petite puissance fonctionnent en mode générateur.

<span id="page-20"></span>

## 2.6 Fonctions de protection

### 2.6.1 Protection du réseau

Le variateur protège l’application contre les conditions du réseau électrique susceptibles d’affecter le bon fonctionnement. Le déséquilibre et la perte de phase du réseau sont contrôlés. Lorsque le déséquilibre dépasse les limites spécifiées, le variateur émet une réponse configurable et les mesures appropriées peuvent être prises.

La fréquence d’alimentation est également surveillée et, lorsqu’elle se trouve en dehors des limites acceptables, le variateur réagit selon la configuration définie. Le variateur offre par ailleurs des protections contre les basses tensions et les hautes tensions.

### 2.6.2 Protection du variateur

Le variateur se surveille et se protège en permanence.

Des capteurs de température intégrés mesurent la température des composants concernés. Si la température est proche du maximum, un déclassement des paramètres opérationnels est appliqué pour assurer le fonctionnement de l’application, mais à un niveau de performance inférieur. Si la température est en dehors de la plage de fonctionnement autorisée, le variateur cesse de fonctionner.

Le courant du moteur est contrôlé en permanence sur les 3 phases. En cas de court-circuit entre deux phases ou au niveau de la mise à la terre, le variateur le détecte et s’éteint immédiatement. Si le courant de sortie dépasse ses valeurs nominales en cours de fonctionnement pendant une durée supérieure à celle autorisée, la capacité de surcharge est réduite jusqu’à ce que les conditions soient rétablies.

La tension du bus CC du variateur est contrôlée. Si elle dépasse des niveaux critiques, le variateur émet un avertissement. Si le problème persiste, le variateur cesse de fonctionner.

### 2.6.3 Protection du moteur

Le variateur propose différentes fonctions pour protéger le moteur et indirectement l’application.

La mesure du courant de sortie fournit des informations pour protéger le moteur. Il est possible de détecter les surcourants, les courtscircuits, les défauts de terre et les connexions de phase moteur perdues et de mettre en place les protections appropriées.

La surveillance des limites de vitesse, de courant et de couple assure une protection supplémentaire pour le moteur et l’application. Dans des conditions de charge extrêmes, cela assure également une protection contre le calage du moteur.

La fonction de protection de rotor bloqué empêche le variateur de démarrer lorsque le rotor du moteur est bloqué.

Une protection thermique du moteur est fournie, soit en calculant la température du moteur en fonction de la charge réelle, soit par des capteurs de température externes connectés au variateur. Les types de capteurs pris en charge sont Pt100, Pt1000, Ni1000, KTY84 et KTY81.

### 2.6.4 Protection des filtres externes ou des résistances de freinage

Les résistances de freinage sont contrôlées pour détecter une surcharge thermique (selon une charge thermique calculée ou par un capteur externe), un court-circuit et des connexions manquantes.

Le variateur peut également surveiller la température des filtres connectés en externe.

### 2.6.5 Déclassement automatique

Le déclassement automatique du variateur permet le fonctionnement en continu même si les conditions de fonctionnement nominales sont dépassées. Il s’agit d’une réponse aux limites dépassées au niveau du réseau, du moteur et des fonctions d’autoprotection du variateur. Facteurs types ayant une incidence sur le fonctionnement : température élevée, tension du bus CC élevée, charge moteur élevée ou fonctionnement proche de 0 Hz. Le déclassement est généralement appliqué comme une diminution de la fréquence de commutation ou un changement du type de modulation, entraînant des pertes thermiques plus faibles.

<span id="page-21"></span>

## 2.7 Journal de surveillance, d’enregistrement et d’historique

### 2.7.1 Fonctions de surveillance

Le variateur offre un large éventail de fonctions de surveillance fournissant des informations sur les conditions de fonctionnement réelles. Voici quelques exemples :

##### Contrôle vitesse

Il est possible de contrôler la vitesse du moteur en cours de fonctionnement. Si la vitesse dépasse les limites minimale ou maximale, l’utilisateur en est informé et peut entreprendre les actions appropriées.

##### Surveillance de la température

Les températures du variateur et des capteurs externes connectés peuvent être surveillées. Vous pouvez ainsi surveiller les conditions de fonctionnement du variateur et de l’application associée.

##### Surveillance du réseau

En fonctionnement, le variateur peut surveiller les conditions du réseau. Il mesure la tension du réseau pour chaque phase

d’alimentation et la fréquence du réseau, et calcule le déséquilibre de la tension du réseau et la distorsion harmonique totale (THDv).

### 2.7.2 Journal des événements

Un journal des événements donne accès aux derniers avertissements et défauts enregistrés, fournissant des informations pertinentes pour l’analyse des événements qui se sont produits dans le variateur.

### 2.7.3 Enregistrement et stockage des données

L’enregistrement des données d’exploitation du variateur et du process associé est possible pendant le fonctionnement. L’enregistrement peut être continu ou déclenché par des événements spécifiques. Les données sont stockées sur la carte micro-SD installée sur le variateur, ou transmises directement à MyDrive Insight. Cette fonction permet de collecter des données pour une analyse détaillée du fonctionnement et des événements survenant pendant le fonctionnement.

### 2.7.4 Maintenance préventive

Les éléments de l’application doivent être inspectés et entretenus périodiquement en raison de l’usure pendant le fonctionnement. Par exemple, les paliers moteur, les capteurs de signal de retour, les joints et les filtres sont sujets à l’usure et doivent être entretenus ou remplacés. La maintenance préventive permet de programmer les intervalles d’entretien dans le variateur. Le variateur émet un avertissement lorsqu’une maintenance est nécessaire.

Dix éléments de maintenance préventive peuvent être programmés dans le variateur. Les informations suivantes doivent être précisées pour chaque élément :

- Le type de déclencheur qui active la maintenance (par exemple, Heures de fonctionnement)

- Intervalle de maintenance (par exemple 1 000 heures)

Les paramètres peuvent également être réglés individuellement via le bus de terrain.

## 2.8 Sécurité fonctionnelle

Une fonction Safe Torque Off avec double entrée est disponible en série sur le variateur. Un signal de retour Safe Torque Off supplémentaire indique l’état du variateur.

D’autres fonctions de sécurité fonctionnelle sont disponibles en option. L’ensemble de fonctions couvre un large éventail de fonctions de sécurité fonctionnelle qui peuvent être utilisées à la fois dans une configuration sans capteur et en boucle fermée. Un bus de terrain de sécurité est également pris en charge en option.

<span id="page-22"></span>

## 2.9 Outils logiciels

### 2.9.1 Vue d’ensemble des outils logiciels

Danfoss propose une suite d’outils logiciels de bureau conçus pour offrir un fonctionnement facile et le plus haut niveau de personnalisation des variateurs de fréquence.

Les API et l’interface de dispositif Danfoss permettent d’intégrer les outils dans des systèmes et des processus commerciaux propriétaires. Les outils MyDrive® prennent en charge tout le cycle de vie du variateur, de la conception du système à l’entretien. Certains outils sont disponibles gratuitement et d’autres nécessitent un abonnement.

Pour plus d’informations sur les outils MyDrive®, voir la documentation MyDrive.

### 2.9.2 MyDrive® Select

MyDrive® Select effectue le dimensionnement du variateur de fréquence en fonction des courants en charge du moteur calculés, de la température ambiante et des limitations de courant. Les résultats de dimensionnement sont disponibles en format graphique et numérique, et incluent des calculs de rendement, de pertes de puissance et de courants en charge de l’onduleur. Les documents obtenus sont disponibles au format .pdf ou .xls, et peuvent être importés dans MyDrive® Harmonics pour évaluer la distorsion harmonique ou valider la conformité aux normes et aux recommandations les plus reconnues en matière d’harmoniques.

[MyDrive® Select est disponible en tant qu’outil en ligne sur select.mydrive.danfoss.com, et en tant qu’application pour appareil mobile](https://select.mydrive.danfoss.com) pouvant être téléchargée depuis les boutiques d’applications.

### 2.9.3 MyDrive® Harmonics

MyDrive® Harmonics évalue les avantages que constitue l’ajout de solutions d’atténuation des harmoniques dans une installation, et calcule la distorsion harmonique du système. L’évaluation peut être effectuée à la fois pour les nouvelles installations et lors de l’extension d’une installation existante.

La version gratuite offre une vue d’ensemble rapide des performances générales attendues du système. La version expert de MyDrive® Harmonics nécessite un abonnement, et offre d’autres fonctionnalités, notamment la possibilité d’enregistrer et de partager des projets harmoniques, d’importer des projets depuis MyDrive® Select et d’ajouter des produits d’atténuation des harmoniques Danfoss.

[MyDrive® est disponible en tant qu’outil en ligne sur https://harmonics.mydrive.danfoss.com.](https://harmonics.mydrive.danfoss.com)

### 2.9.4 MyDrive® ecoSmart™

MyDrive® ecoSmart™ détermine l’efficacité énergétique du variateur utilisé et la classe d’efficacité du système conformément à la norme CEI 61800-9.

MyDrive® ecoSmart™ utilise des informations sur le moteur, les points de charge et le variateur de fréquence sélectionnés pour calculer la classe d’efficacité et l’efficacité à charge partielle d’un variateur de fréquence Danfoss, soit pour un variateur autonome (CDM), soit pour un variateur équipé d’un moteur (PDS).

[MyDrive® ecoSmart™ est disponible en tant qu’outil en ligne sur ecosmart.mydrive.danfoss.com, et en tant qu’application pour appareil](https://ecosmart.mydrive.danfoss.com) mobile pouvant être téléchargée depuis les boutiques d’applications.

### 2.9.5 MyDrive® Insight

MyDrive® Insight est un outil logiciel pour la mise en service, la configuration et la surveillance des variateurs. MyDrive® Insight peut être utilisé pour configurer les paramètres, mettre à niveau le logiciel et configurer les fonctions de sécurité fonctionnelle et de surveillance conditionnelle. Une carte micro-SD peut être utilisée comme appareil de stockage pour l’enregistrement de données, la création de sauvegardes et la restauration du système à partir d’une sauvegarde.

<span id="page-23"></span>

La fonction Logic de MyDrive® Insight permet de personnaliser et de contrôler les variateurs via une interface utilisateur graphique sans avoir besoin d’un outil de programmation séparé. Elle permet des contrôles conditionnels, la détection et le diagnostic des défauts, ainsi que la création d’une logique de séquençage et d’interverrouillage. Des blocs de fonctions programmables avec entrées et sorties peuvent être connectés pour contrôler les sorties digitales ou analogiques du variateur. Pour plus d’informations, voir le Guide d’application de la fonction Logic de MyDrive® Insight.

MyDrive® Insight peut être téléchargé sur <u>[https://suite.mydrive.danfoss.com.](https://suite.mydrive.danfoss.com)</u>

## 2.10 Fonctions de sécurité

**REMARQUE**

Ne connecter pas le variateur directement à Internet, car la connectivité de bout en bout n’est pas sécurisée via les outils logiciels Danfoss. Il est recommandé que les variateurs soient installés par du personnel autorisé et formé, conscient des risques de sécurité sur les réseaux et pouvant atténuer les menaces dans le réseau. En général, toute personne ayant un accès physique peut accéder au variateur et le configurer.

Le variateur offre les fonctionnalités de cybersécurité suivantes :

- Chaîne de démarrage sécurisée

- Micrologiciels et applications logicielles signés et chiffrés

- Mises à jour logicielles sécurisées

- Vérification des licences

- Connectivité sécurisée pour toutes les interfaces de communication

## 2.11 Fonctions de contrôle moteur pour la commande FVC+ et VVC+

### 2.11.1 Compatibilité des fonctions de contrôle moteur pour le contrôle FVC+ et VVC+

Le tableau ci-dessous indique si les types de moteur et les fonctions associées au contrôle moteur sont compatibles avec les principes de contrôle moteur.

**Tableau 2: Fonctions de contrôle moteur et types de moteur**

|**Type de moteu**|**r/fonction**|**Moteurs à i**|**nduction**|**Moteurs à m**<br>**manente**|**agnétisation per-**|**Moteurs à ré**<br>**chrones**|**luctance syn-**|
|---|---|---|---|---|---|---|---|
|||**FVC+**|**VVC+**|**FVC+**|**VVC+**|**FVC+**|**VVC+**|
|Type de mo-<br>teur|Moteur à in-<br>duction (IM)|X|X|-|-|-|-|
||Moteur à ma-<br>gnétisation<br>permanente<br>saillant (SPM)|-|-|X|X|-|-|
||Moteur à ma-<br>gnétisation<br>permanente<br>non saillant<br>(IPM)|-|-|X|X|-|-|
||Moteur syn-<br>chrone à réluc-<br>tance (SRM)|-|-|-|-|X|-|

<span id="page-24"></span>

|**Type de moteu**|**r/fonction**|**Moteurs à**|**induction**|**Moteurs à m**<br>**manente**|**agnétisation per-**|**Moteurs à ré**<br>**chrones**|**luctance syn-**|
|---|---|---|---|---|---|---|---|
|||**FVC+**|**VVC+**|**FVC+**|**VVC+**|**FVC+**|**VVC+**|
|Retour vitesse|Boucle ouverte|X|X|X|X|X|-|
||Boucle fermée<br>(avec option<br>résolveur co-<br>deur)|X|X|X|-|X|-|
|Utilisation des<br>références|Contrôle de vi-<br>tesse|X|X|X|X|X|-|
||Commande de<br>couple|X|-|X|-|X|-|
||Rampe linéaire|X|X|X|X|X|-|
||Rampe S|X|X|X|X|X|-|
||Statisme|X|X|X|X|X|-|
||Fenêtrage de<br>la commande<br>de couple|X|-|X|-|X|-|
|Gestion des li-|Limite Vit.|X|X|X|X|X|-|
|mites|Limite de<br>couple|X|X|X|X|X|-|
||Limite de cou-<br>rant|X|X|X|X|X|-|
||Limite de puis-<br>sance|X|X|X|X|X|-|
||Contrôle de la<br>surtension|X|X|X|X|X|-|
||Contrôle de<br>sous-tension|X|X|X|X|X|-|

<span id="page-25"></span>

|**Type de moteu**|**r/fonction**|**Moteurs à i**|**nduction**|**Moteurs à m**<br>**manente**|**agnétisation per-**|**Moteurs à ré**<br>**chrones**|**luctance syn-**|
|---|---|---|---|---|---|---|---|
|||**FVC+**|**VVC+**|**FVC+**|**VVC+**|**FVC+**|**VVC+**|
|Fonctions<br>auxiliaires|Démarrage à la<br>volée|X|X|X|X|-|-|
||Optimisation<br>automatique<br>de l'énergie<br>(AEO)|X|X|X|X|X|-|
||Action perte<br>de puissance|X|X|X|X|X|-|
||Freinage CA<br>(frein de flux)|X|X|X|-|X|-|
||Magnétisation<br>de démarrage|X|X|-|-|-|-|
||Freinage CC|X|X|X|X|X|-|
||Injection CC en<br>arrêt|X|X|X|X|X|-|
||Magnétisation<br>d’état Arrêt|X|X|-|-|-|-|
||Détection de<br>la position ini-<br>tiale|-|-|X|X|X|-|
||Parking du ro-<br>tor|-|-|X|X|X|-|
|Fonctions de|AMA à l’arrêt|X|X|X|X|X|-|
|mise en ser-<br>vice|Mesure de<br>l’inertie|X|-|X|-|X|-|
||Réglage auto-<br>matique de la<br>commande de<br>vitesse|X|-|X|-|X|-|
|Filtres|Filtre sinus|-|X|-|X|-|-|
||Filtres harmo-<br>niques avan-<br>cés|X|X|X|X|X|-|

<span id="page-26"></span>

|**Type de moteu**|**r/fonction**|**Moteurs à**|**induction**|**Moteurs à m**<br>**manente**|**agnétisation per-**|**Moteurs à ré**<br>**chrones**|**luctance syn-**|
|---|---|---|---|---|---|---|---|
|||**FVC+**|**VVC+**|**FVC+**|**VVC+**|**FVC+**|**VVC+**|
|Fonctionnalité|Commande|X|-|X|-|X|-|
|et protections|de frein méca-|||||||
|des processus|nique|||||||
||Absence de<br>phase moteur|X|X|X|X|X|-|
||Protection<br>thermique du<br>moteur ex-<br>terne|X|X|X|X|X|-|
||Relais ther-<br>mique électro-<br>nique (ETR)|X|X|X|X|X|-|

### 2.11.2 Injection de tension à haute fréquence

Pour les moteurs synchrones à pôles saillants sous FVC+, l’injection de tension haute fréquence (HFVI) est une solution de remplacement du codeur/résolveur pour la détection de la position du rotor à basse vitesse. Si le moteur présente une saillance suffisante (généralement supérieure à 1.1), l’HFVI permet aux applications de fonctionner en boucle ouverte avec des performances similaires à celles en boucle fermée.

Dans un moteur à pôles saillants, le matériau magnétique du rotor n’est pas symétrique en rotation, contrairement à un moteur à pôles non saillants. En d’autres termes, le trajet magnétique dans les différents diamètres du rotor peut varier. Cette variation entraîne différentes valeurs d’inductances Lq et Ld, qui peuvent être utilisées pour déterminer l’orientation du rotor. Le rapport de saillance (SR) est le rapport entre Lq et Ld.

#### Mise en service de l’HFVI

Déroulement type de mise en service de l’HFVI :

**1.** Réglez 4.3.1.1 Principe de contrôle du moteur sur FVC+.

**2.** Saisissez les données de l’étiquette produit dans 4.2.4 Moteur à aimants permanents et réglez 4.2.1.1 Type de moteur.

**3.** Exécutez l’AMA complète : Réglez 4.2.1.3 Mode AMA sur Données moteur et démarrez le variateur.

**4.** Activez l’HFVI en réglant 4.3.3.5 Mode vitesse faible sur Injection HF.

Pendant que l’HVFI est activée, le rapport de saillance est validé.

**Tableau 3: Rapports de saillance**

|**Rapport de saillance (Lq/Ld)**|**Réponse du variateur**|
|---|---|
|SR ≤ 1,1|Démarrage du moteur empêché.|
|1,1 < SR < 1,5|Avertissement émis dans le journal des événements. Les capacités de suivi peuvent être réduites.|

#### Paramètres de l’HFVI

Les paramètres de configuration se trouvent tous sous 4.3.3 Réglages FVC+. L’HFVI est activée en réglant 4.3.3.5 Mode vitesse faible (1 sur l’image suivante) sur Injection HF.

<span id="page-27"></span>

![](_img/p0027-02.png){width=682px}

**Illustration 1: Paramètres de l’HFVI**

Les réglages de base sont effectués à l’aide des 3 paramètres suivants :

- 4.3.3.10 Gain de tension du contrôle injection HF % (2) : Définit l’amplitude de la tension injectée en pourcentage de la tension injectée recommandée.

- 4.3.3.11 Largeur de bande du contrôle d'injection HF % (3) : Définit la largeur de bande de l’estimation de position en pourcentage de la largeur de bande recommandée.

- 4.3.3.14 Fréquence d’injection HF (6) : Paramètre optionnel permettant de forcer la fréquence d’injection à une valeur spécifique. Si elle est réglée sur zéro, la fréquence d’injection recommandée est utilisée.

La tension injectée et la fréquence recommandées sont calculées en fonction des données du moteur.

Pour garantir des niveaux de saillance suffisants dans toutes les conditions de charge, des réglages plus avancés peuvent être définis à l’aide de ces 3 paramètres :

- 4.3.3.12 Gain comp. angle d’injection HF (4) : Décalage dépendant de la charge par rapport à l’angle estimé du rotor.

- 4.3.3.13 Décalage comp. angle d’injection HF (5) : Décalage par rapport à l’angle estimé du rotor.

- 4.3.3.15 Rapport de référence IdIq (7) : Désactive le schéma de contrôle du courant de magnétisation existant, comme MTPA, et introduit un courant de magnétisation sous forme de pourcentage du courant de couple. Ce paramètre peut être utilisé pour forcer le moteur à fonctionner à des niveaux de courant de magnétisation élevés, si cela est nécessaire pour garantir des niveaux de saillance suffisants.

Ces 3 paramètres nécessitent des informations détaillées sur le flux du moteur dans diverses conditions de fonctionnement.

## 2.12 PROFIdrive - Standard Telegram 1

### 2.12.1 Vue d’ensemble

Le télégramme standard 1 est mis en œuvre conformément au profil d’application PROFIdrive de classe 1, tel que défini dans le diagramme standard et d’état de la machine PROFIdrive. Peut être utilisé avec iC7 les applications de moteurs de série

### 2.12.2 Mot de contrôle

**Tableau 4: Bits du mot de contrôle dans le télégramme standard 1 PROFIdrive**

|**Nombre de**|**Nom**|**Description**|
|---|---|---|
|**bits**|||
|0|Marche/arrêt|0 : Arrêt.|
|||1 : Marche.|
|1|Arrêt en roue libre|0 : Arrêt en roue libre.|
|||1 : Pas d’arrêt en roue libre.|

<span id="page-28"></span>

**Tableau 4: Bits du mot de contrôle dans le télégramme standard 1 PROFIdrive - (suite)**

|**Nombre de**<br>**bits**|**Nom**|**Description**|
|---|---|---|
|2|Arrêt rapide|0 : Arrêt rapide.<br>1 : Pas d’arrêt rapide.|
|3|Exploitation|0 : Exploitation inactive.|
|||1 : Exploitation active.|
|4|Générateur de rampe|0 : Réinitialiser le générateur de rampe. La sortie du RFG est réglée sur<br>0. Le variateur décélère selon la limite de courant ou la limite de tension<br>du bus CC.<br>1 : Activer le générateur de rampe (RFG).|
|5|Gel|0 : Geler le générateur de rampe. Gèle la fréquence de sortie actuelle<br>(en Hz).<br>1 : Dégeler le générateur de rampe.|
|6|Activer la consigne.|1 : Activer la consigne.<br>0 : Désactiver la consigne.|
|7|Acquitter le défaut|0 : Pas de fonction.|
|||0⇒1 : Acquitte les défauts.<sup>(1)</sup>|
|8|Jogging 1|0 : Jog 1 off.<br>1 : Jog 1 on.<br>Le fonctionnement est activé, le variateur est à l’arrêt et STW1 bit 4, 5, 6 :<br>0. Le variateur fonctionne selon la rampe jusqu’à la consigne de jogging 1.|
|9|Jogging 2|0 : Jog 2 désactivé.<br>1 : Jog 2 activé.<br>Le fonctionnement est activé, le variateur est à l’arrêt et STW1 bit 4, 5, 6 :<br>0. Le variateur fonctionne selon la rampe jusqu’à la consigne de jogging 2.|
|10|Commande par PLC|0 : Ignore les données de traitement actuelles. Cela dépend du sous-<br>module où se trouve le CTW. S’il est nécessaire de couvrir des signaux,<br>le profil CTW/STW (par exemple, Profil de vitesse iC) doit figurer dans la<br>liste des signaux.|
|||1 : Utilise les données de traitement (commandées par PLC).|
|11|–|Réservé|
|12|Définis par l’utilisateur|Ces bits sont réservés au contrôle avancé spécifique à l’application. Pour|
|13|Définis par l’utilisateur|plus d’informations, se reporter au chapitre_Descriptions des paramètres_<br>dans le guide d’application.|
|14|Définis par l’utilisateur||
|15|Définis par l’utilisateur||

_1) L’acquittement est déclenché par le front lors du passage de la logique 0 à la logique 1._

<span id="page-29"></span>

### 2.12.3 Mot d’état (STW) dans le télégramme standard 1 PROFIdrive

**Tableau 5: Bits du mot d’état dans le télégramme standard 1 PROFIdrive**

|**Numéro de bit**|**Nom**|**Description**|
|---|---|---|
|0|Ready to switch on|1 = Prêt à la mise sous tension.<br>0 = Pas prêt à la mise sous tension.|
|1|Ready to operate|1 = Prêt à fonctionner.<br>0 = Pas prêt à fonctionner.|
|2|Operation enabled|1 = Exploitation activée.<br>0 = Exploitation désactivée.|
|3|Operation fault|1 = Défaut présent.<br>0 = Pas de défaut.|
|4|Coast stop|1 = Arrêt en roue libre non activé (pas<br>d’OFF2).<br>0 = Arrêt en roue libre activé (OFF2).|
|5|Quick stop|1 = Arrêt rapide non activé (pas d’OFF3).<br>0 = Arrêt rapide activé (OFF3).|
|6|Switching on inhibited|1 = Mise sous tension inhibée.<br>0 = Mise sous tension non inhibée.|
|7|Warning|1 = Un avertissement s’est produit.<br>0 = Il n’y a pas d’avertissements.|
|8|Speed=reference/Speed<>reference|1 = La vitesse actuelle du moteur corres-<br>pond à la référence de vitesse actuelle dans<br>une tolérance donnée. La tolérance est spé-<br>cifique au produit.<br>Le moteur tourne, mais la vitesse actuelle<br>est différente de la référence de vitesse pré-<br>définie. Cela peut se produire, par exemple,<br>lorsque la vitesse accélère ou décélère pen-<br>dant le démarrage ou l’arrêt.|
|9|Bus control/Local operation|1 = L’appareil est contrôlé et réagit aux E/S<br>et aux données de traitement.<br>0 = Le dispositif ne réagit pas aux ordres<br>du bus de terrain pour l’une des raisons<br>suivantes :<br>l<br>CTW bit 10 = 0.<br>l<br>L’IHM est en mode local.<br>l<br>MyDrive® Insight a pris le contrôle.<br>l<br>Les sources de commande n’incluent<br>pas le bus de terrain.|

<span id="page-30"></span>

**Tableau 5: Bits du mot d’état dans le télégramme standard 1 PROFIdrive - (suite)**

|**Numéro de bit**|**Nom**|**Description**|
|---|---|---|
|10|Frequency limit ok/Out of frequency limit|1 = La fréquence de sortie se situe dans les<br>limites définies pour le moteur.<br>0 = La fréquence de sortie dépasse les li-<br>mites du moteur définies par les para-<br>mètres.|
|||Les vitesses limites sont définies par les pa-<br>ramètres suivants :<br>l<br>P 5.8.3.4 High Speed Warning<br>l<br>P 5.8.3.9 Low Speed Monitor Limit|
|11|User defined|Ces bits permettent de mapper la fonc-|
|12|User defined|tionnalité de l’application du variateur<br>en fonction du mot d’état. Le mappage|
|13|User defined|<br>s’effectue à l’aide de paramètres. Pour plus|
|14|User defined|d’informations, se reporter au chapitre|
|15|User defined|Descriptions des paramètres du guide<br>d’application.|

### 2.12.4 Machine d’état PROFIdrive

Dans le profil de contrôle PROFIdrive, les bits de contrôle remplissent différentes fonctions :

- Les bits 0 à 3 exécutent les fonctions de démarrage et de mise hors tension de base.

- Les bits 4 à 10 assurent le contrôle orienté application.

- Les bits 12 à 15 peuvent être configurés à différentes fins.

Voir l’Illustration 2 pour le diagramme de transition d’état de base, où les bits de contrôle 0 à 3 contrôlent les transitions et le bit d’état correspondant indique l’état réel. Les points noirs indiquent la priorité des signaux de commande. Un petit nombre de points indique une priorité inférieure et un grand nombre de points indique une priorité supérieure.

Le diagramme d’état général est défini dans la norme PROFIdrive.

<span id="page-31"></span>

![](_img/p0031-02.png){width=682px}

*Illustration 2: Diagramme d’état général*

## 2.13 Profil de vitesse iC

### 2.13.1 Vue d’ensemble

Le profil de vitesse iC est utilisé avec les applications moteur série iC7. Le profil iC Speed diffère du profil PROFIdrive car il ne dispose pas d’un diagramme d’état. Il est uniquement commandé par l’état 1/0 réel des bits de commande, et non par l’ordre dans lequel ils sont manipulés.

### 2.13.2 Mot de contrôle

**Tableau 6: Bits du mot de contrôle du Profil de vitesse iC**

![](_img/p0031-08.png){width=704px}

<span id="page-32"></span>

**Tableau 6: Bits du mot de contrôle du Profil de vitesse iC - (suite)**

|**Numéro de**<br>**bit**|**Nom**|**Description**|
|---|---|---|
|4|Pas d’arrêt rapide/Arrêt rapide|1 : Pas de fonction.<br>0 : Effectue un arrêt rapide sur le variateur et décélère la vitesse du<br>moteur jusqu’à l’arrêt, comme défini au paramètre de rampe d’arrêt<br>rapide.|
|5|Pas de maintien/Maintien – fréquence de<br>sortie|1 : Pas de fonction.<br>0 : Maintient la fréquence de sortie actuelle (en Hz).|
|6|Démarrage/Pas de démarrage|1 : Si les autres conditions de démarrage sont remplies, cette sélection<br>permet au variateur de démarrer le moteur.<br>0 : Arrête le variateur et décélère la vitesse du moteur, comme défini au<br>paramètre ramp down.|
|7|Reset|0⇒1 : Acquitter les défauts.<sup>(1)</sup><br>0 : Pas de fonction.|
|8|Jog/No jog|1 : Règle la fréquence de sortie à la vitesse de jogging définie dans le<br>paramètre de vitesse de jogging.<br>0 : Pas de fonction.|
|9|Sélection de la rampe|1 : La rampe 2 est active.<br>0 : La rampe 1 est active.|
|10|Données valides|1 : Utiliser les données de traitement (commande par PLC).<br>0 : Ignore les données de traitement actuelles. Cela dépend du sous-<br>module où se trouve le CTW. S’il est nécessaire de couvrir des signaux,<br>le profil CTW/STW (par exemple, Profil de vitesse iC) doit figurer dans la<br>liste des signaux.<br>Utiliser les données précédemment traitées lorsque le bit de données va-<br>lides était Vrai (pas de commande par PLC).|
|11|Réservé|Réservé à un usage ultérieur.|
|12|Entrée digitale de bus de terrain 1|Ces bits sont réservés au contrôle avancé spécifique à l’application. Sé-|
|13|Entrée digitale de bus de terrain 2|lectionnez la valeurCTW bit xpour n’importe quel paramètre d’entrée<br>afin d’utiliser ce signal pour activer une fonction sélectionnée. Pour plus|
|14<br>15|Entrée digitale de bus de terrain 3<br>Entrée digitale de bus de terrain 4|<br>d’informations, se reporter au chapitre_Descriptions des paramètres_du<br>guide d’application.|

_1) L’acquittement est déclenché par le front lorsque la logique passe de 0 à 1. Pour acquitter les défauts, il faut impérativement que la condition de déclenchement ait été supprimée et que l’acquittement requis ait été effectué._

<span id="page-33"></span>

### 2.13.3 Mot d’état (STW) dans Profil de vitesse iC

**Tableau 7: Bits du mot d’état du Profil de vitesse iC**

|**Numéro de**<br>**bit**|**Nom**|**Description**|
|---|---|---|
|0|Control ready|1 = Les commandes de l’appareil sont prêtes et réagissent aux données<br>de traitement.<br>0 = Les commandes de l’appareil ne sont pas prêtes et ne réagissent pas<br>aux données de traitement.|
|1|Frequency converter ready|1 = Le variateur de fréquence est prêt à fonctionner.<br>0 = Le variateur de fréquence n’est pas prêt à fonctionner. Ce statut<br>n’implique pas de défauts et d’avertissements, puisqu’ils sont indiqués<br>ailleurs sur leurs bits respectifs.|
|2|Coast|1 = Il n’y a pas de signaux de roue libre actifs et le moteur peut démarrer<br>lorsqu’un signal de démarrage est donné.<br>0 = Le variateur de fréquence comporte un signal de roue libre actif et a<br>démarré le moteur.|
|3|Fault|1 = Un défaut s’est produit et un signal d’acquittement est nécessaire<br>pour rétablir le fonctionnement.<br>0 = Il n’y a pas de défaut.|
|4|Reserved|Réservées.|
|5|Reserved|Réservées.|
|6|Reserved|Réservées.|
|7|Avertissement|1 = Un avertissement est actif.<br>0 = Il n’y a pas d’avertissements.|
|8|Speed=reference|1 = La vitesse actuelle du moteur correspond à la référence de vitesse ac-<br>tuelle dans une tolérance donnée. La tolérance est spécifique au produit.<br>0 = Le moteur fonctionne, mais la vitesse actuelle est différente de la réfé-<br>rence de vitesse actuelle, par exemple lors de l’accélération ou de la décé-<br>lération de la vitesse au démarrage ou à l’arrêt.|
|9|Bus control/Local operation|1 = L’appareil est contrôlé et réagit aux E/S et aux données de traitement.<br>0 = L’appareil ne réagit pas aux ordres du bus de terrain pour l’une des<br>raisons suivantes :<br>l<br>CTW bit 10 = 0.<br>l<br>L’IHM est en mode local.<br>l<br>MyDrive® Insight a pris le contrôle.<br>l<br>Les sources de commande n’incluent pas le bus de terrain.|
|10|Frequency limit|1 = La fréquence de sortie se situe dans les limites définies pour le mo-<br>teur.<br>0 = La fréquence de sortie a dépassé les limites définies pour le moteur.<br>Les vitesses limites sont réglées avec les paramètres :<br>l<br>P 5.8.3.1 Positive Speed Limit<br>l<br>P 5.8.3.2 Negative Speed Limit<br>l<br>P 5.8.3.3 Minimum Speed Limit|

<span id="page-34"></span>

**Tableau 7: Bits du mot d’état du Profil de vitesse iC - (suite)**

|**Numéro de**|**Nom**|**Description**|
|---|---|---|
|**bit**|||
|11|Operation|1 = Le processus est en cours et le moteur peut fonctionner ou démarrer à|
|||tout moment.|
|||0 = Il n’y a pas de demandes de démarrage actives et le processus ne<br>s’exécute pas. Le moteur est en roue libre et ne démarre pas.|
|12|Reserved|Réservées.|
|13|Reserved|Réservées.|
|14|User defined|Ces bits sont réservés au contrôle avancé spécifique à l’application. Pour|
|15|User defined|plus d’informations, se reporter au chapitre Descriptions des paramètres<br>du guide d’application.|

<span id="page-35"></span>
