# 5 Variateurs de fréquence iC7

## 5.1 Vue d’ensemble

Le variateur de fréquence iC7 est conçu comme un variateur modulaire et configurable, qui peut être complété par des extensions fonctionnelles pour répondre aux besoins des applications. Toutes les options sont configurables et peuvent être sélectionnées lors de la commande du variateur. Des extensions fonctionnelles, des bus de terrain et des logiciels supplémentaires peuvent également être ajoutés ultérieurement en tant que mise à niveau sur site.

Le variateur se compose d’un module de puissance, d’une unité de commande et d’un ensemble d’application logicielle. En outre, une gamme d’options et d’accessoires est disponible. Les ensembles et fonctionnalités d’application logicielle disponibles sont décrits dans le chapitre _Application logicielle série iC7_ .

## 5.2 Modèles de variateur et désignations du châssis

Les variateurs de fréquence iC7 ont une désignation du châssis qui indique les caractéristiques des produits. Les désignations sont utilisées dans ce guide, par exemple dans les illustrations et les données techniques.

La désignation du châssis se compose de 4 ou 5 caractères, par exemple **FA04b** :

- Le 1er caractère est fixe et indique que le matériel assure la fonctionnalité du variateur de fréquence. Pour les variateurs de fréquence de la série iC7, **F** est utilisé comme 1er caractère.

- Le 2ecaractère indique la classe de protection :

   - ¢ **A** : IP20/UL

   - ¢ **B** : IP54/UL type 12 ou IP55/UL type 12

   - ¢ **K** : IP21/UL type 1

- Les 3e et 4e caractères sont un nombre consécutif de 02 à 12. Le numéro est associé à un châssis spécifique du produit, qui est utilisé, par exemple, dans les tableaux de courant nominal.

- Le 5e caractère est optionnel et concerne uniquement les châssis qui présentent des variantes spécifiques et donc des dimensions différentes :

   - ¢ **a** : Profondeur et hauteur standard

   - ¢ **b** : Profondeur étendue

   - ¢ **c** : Hauteur étendue

Les dimensions de chaque type de châssis sont indiquées au chapitre _Dimensions extérieures et des bornes_ .

Exemples de désignations du châssis utilisées dans ce guide :

- La désignation du châssis FA04b se traduit par un châssis IP20/UL type ouvert 04 avec une profondeur étendue.

- La désignation du châssis FK06 se traduit par un châssis IP21/UL type 1 06.

- Si la référence dans une illustration, un texte ou un tableau s’applique à toutes les variantes, le 2e caractère est remplacé par un **x** , par exemple Fx06, indiquant FA06, FB06 et FK06.

- Si la référence concerne toutes les variantes d’une classe de protection spécifique, la référence est décrite avec les deux premiers caractères uniquement, par exemple **FA** indiquant tous les châssis de FA02 à FA12 avec la classe de protection IP20/UL type ouvert.

## 5.3 Module de puissance

Les variateurs sont conçus pour s’adapter à divers sites d’installation, sont disponibles dans différentes classes de protection, et conviennent donc à une installation dans des armoires, directement sur des machines, dans des salles de contrôle dédiées et librement installés.

- Les châssis IP20/UL type ouvert sont conçus pour une installation dans des armoires fermées et des configurations similaires.

<span id="page-24"></span>

- Les châssis IP21/UL type 1 sont conçus pour une installation en intérieur.

- Les châssis IP54/IP55/UL type 12 sont conçus pour une utilisation dans des environnements où le variateur est exposé à la poussière et à l’eau.

![](_img/p0024-03.png){width=683px}

- **1** IP20/UL type ouvert, FA02 **2** IP20/UL type ouvert, FA06 **3** IP21/UL type 1, FK09 **4** IP54/IP55/UL type 12, FB11

**Illustration 3: Offre de châssis dans la gamme iC7-Automation**

Les variantes de châssis sont désignées par quatre ou cinq caractères, dont les deux premiers indiquent la classe de protection et les autres indiquent les dimensions physiques du châssis. Pour plus de détails sur les caractères de la désignation du châssis, voir 5.2 <u>Modèles de variateur et désignations du châssis.</u>

Les variateurs peuvent être utilisés dans une large plage de températures. La plage de température de fonctionnement standard est comprise entre -30 °C et +50 °C (-22 °F et +122 °F). Avec le déclassement, la température de fonctionnement maximale augmente à 60 °C (140 °F). Pour plus d’informations sur le déclassement, voir 10.6.1 <u>Vue d’ensemble du déclassement en fonction des conditions de fonctionnement.</u>

Les variateurs sont conçus pour fonctionner à des altitudes allant jusqu’à 4 400 m (14 400 pi). Un déclassement doit être envisagé pour les altitudes supérieures à 1 000 m (3 280 pi).

Les châssis IP20/UL type ouvert (jusqu’à 43 A, 400 V) sont équipés de connecteurs d’alimentation enfichables pour faciliter l’installation et le remplacement. La sortie du moteur est protégée contre les courts-circuits, les défauts de terre et la surcharge. Une surveillance thermique est également prévue pour protéger le moteur. La commutation illimitée sur la sortie permet d’utiliser un contacteur ou déconnecte entre le variateur et le moteur. Les variateurs peuvent faire fonctionner des moteurs connectés en parallèle.

Les variateurs d’une puissance nominale supérieure ou égale à 206 A (Fx09-Fx12, 400 V) utilisent un refroidissement par canal arrière, où l’air de refroidissement est évacué des armoires ou des salles de refroidissement, ce qui réduit le besoin de refroidissement supplémentaire. La technologie des caloducs est appliquée dans les radiateurs des châssis Fx09-Fx12.

<span id="page-25"></span>

Les filtres intégrés optimisent la performance CEM, réduisent les harmoniques sur le réseau et répondent aux exigences de sortie :

- Les filtres CEM intégrés peuvent être adaptés aux exigences d’installation liées à la CEM. L’offre couvre les variateurs sans filtre, les filtres à utiliser dans les réseaux industriels (variantes conformes à C3 et C2) et les filtres conformes aux installations domestiques (conformes à C1). La longueur maximale du câble moteur est de 300 m (984 pi). Pour plus de détails sur les longueurs de câble, voir <u>8.9 Longueur de câble.</u>

- Tous les variateurs intègrent un filtre de bus CC qui réduit la distorsion harmonique sur le réseau.

- Des filtres dU/dt externes, des filtres sinus, des filtres harmoniques et des filtres HF de mode commun sont disponibles en tant qu’accessoires en option. Pour plus d’informations sur les filtres, voir le chapitre _Filtres et options de freinage_ .

## 5.4 Options de module de puissance

L’architecture du produit permet d’ajouter des options matérielles configurables qui renforcent la robustesse de l’installation :

- Un hacheur de freinage améliore les performances de freinage en dissipant l’énergie excédentaire dans une résistance de freinage connectée. Le hacheur de freinage est monté de série pour les unités dans des châssis jusqu’à 43 A (FA02-FA05, 400 V).

- Les bornes CC permettent une connexion commune des batteries de condensateurs CC de plusieurs variateurs, ce qui permet de partager l’énergie excédentaire pendant le fonctionnement. Pour plus de détails, voir _Utilisation des connexions CC dans le Guide d’application des variateurs de fréquence iC7-Automation_ . Les châssis jusqu’à 43 A (FA02-FA05, 400 V) sont équipés des bornes CC de série.

- Un interrupteur d’alimentation en option permet de déconnecter manuellement l’alimentation réseau, ce qui augmente la sécurité pendant l’entretien. L’interrupteur d’alimentation est verrouillé avec le cache ou la porte de l’armoire pour les empêcher de s’ouvrir alors que l’alimentation n’est pas déconnectée. Si l’interrupteur d’alimentation est sélectionné lors de la commande d’un variateur, il est préinstallé dans celui-ci.

- Des fusibles intégrés en option offrant une protection supplémentaire contre les pannes à l’intérieur du variateur sont disponibles pour les variateurs IP21 et IP54/IP55.

- Une protection contre les contacts en option devant les bornes de puissance offre une protection supplémentaire contre les contacts accidentels lorsque la porte du coffret est ouverte. Si l’option de protection contre les contacts est sélectionnée lors de la commande des châssis FK09-FK12 et FB09-FB12, elle est préinstallée dans le variateur en usine. Les kits de protection contre les contacts peuvent également être commandés en tant qu’accessoires et installés dans le cadre d’une mise à niveau sur site.

- Les variateurs sont conçus pour répondre aux conditions typiques d’installation et d’utilisation en intérieur. En cas d’exposition du variateur à des environnements plus difficiles, des cartes à circuits imprimés tropicalisées peuvent être sélectionnées pour offrir une meilleure protection contre l’environnement. Les variateurs à partir de 206 A (Fx09-Fx12, 400 V) sont équipés de cartes électroniques revêtues en option.

- Un panneau d’accès au radiateur est disponible pour les variateurs dans la plage à partir de 206 A (Fx09-Fx12, 400 V) et permet un accès facile pour nettoyer les ailettes du radiateur dans le canal de refroidissement.

## 5.5 Unité de commande et interfaces

### 5.5.1 Unité de commande et interfaces

Le variateur comporte une unité de commande intégrée, composée d’une carte de commande avec sécurité fonctionnelle intégrée, de ports Ethernet intégrés, d’emplacements pour des cartes optionnelles supplémentaires, et d’un panneau de commande. Voir l’Illustration <u>4</u> pour la mécanique de l’unité de commande.

<span id="page-26"></span>

![](_img/p0026-01.png){width=683px}

- **1** Carte de commande **2** Carte de l’interface **3** Option placée à l’emplacement C **4** Connecteurs de l’option **5** Plaque CEM **6** Protection borniers **7** Panneau de commande **8** Options placées aux emplacements A et B **9** Plaque CEM **10** Carte d’E/S de base

**Illustration 4: Mécanique de l’unité de commande**

iC7-Automation est fourni avec l’ensemble d’application logicielle **Industrie** . Des applications optionnelles peuvent être incluses en usine ou ajoutées ultérieurement à l’aide d’un jeton de preuve d’achat.

### 5.5.2 Carte de commande et E/S standard

La carte de commande est évolutive et offre ainsi une grande souplesse d’utilisation. Elle protège la configuration et le fonctionnement du variateur, et est facile à connecter grâce aux bornes enfichables.

- Sécurité accrue : Des fonctions de sécurité intégrées basées sur une puce cryptographique dans le variateur protègent contre les modifications non autorisées des réglages et du logiciel du variateur.

- Lecteur de carte mémoire : Le lecteur de carte micro-SD permet de mettre à niveau le logiciel, d’enregistrer des données ou de copier des paramètres d’un variateur à un autre. Les données sont protégées par les fonctions de sécurité du variateur.

- Bornes de commande enfichables : Les bornes sont enfichables et permettent le pontage des fils de commande.

- Bornes de commande à isolation (galvanique) PELV : Toutes les bornes de commande et de relais de sortie sont galvaniquement isolées de l’alimentation. L’isolation est conforme aux exigences de tension extrêmement basse (PELV) pour l’isolation.

- Sécurité fonctionnelle intégrée (SIL3) : La carte de commande fournit la fonction de sécurité Safe Torque Off (STO) avec une entrée double canal isolée galvaniquement jusqu’à PL e et SIL3, et un signal de retour STO à des fins diagnostiques.

- E/S de base flexible : La carte d’E/S de base en option ajoute quatre entrées digitales, deux entrées/sorties digitales combinées, deux entrées analogiques, une sortie analogique et deux sorties relais pour étendre la connectivité du variateur. Il est possible d’ajouter des options d’E/S supplémentaires dans quatre emplacements d’options maximum. Les options offrent des fonctionnalités

<span id="page-27"></span>

supplémentaires telles que des relais, des E/S digitales et analogiques, un dispositif de prise en charge du codeur/résolveur, la mesure de la température et des E/S de sécurité fonctionnelle.

- Alimentation externe 24 V CC : Le variateur offre la possibilité de connecter une alimentation externe 24 V CC à la carte de commande pour permettre le fonctionnement continu du bus de terrain et des programmes de commande, lorsque l’alimentation réseau est coupée.

### 5.5.3 Interfaces de communication

Les variateurs disposent de ports de communication intégrés :

- Les ports Ethernet X1 et X2 permettent les connexions aux systèmes de bus de terrain, avec prise en charge de la connexion en série et des connexions uniques. Le protocole sélectionné est préconfiguré en usine. Modbus TCP est proposé de série, et d’autres protocoles tels que PROFINET RT et EtherNet/IP sont disponibles préinstallés en usine ou peuvent être activés ultérieurement à l’aide d’un jeton de preuve d’achat. Des protocoles de bus de terrain sécurisés sont également pris en charge.

- Le port Ethernet X0 est disponible pour la connexion à un PC ou à des outils similaires utilisés pour la mise en service ou l’entretien.

De plus, le protocole de surveillance OPC UA peut être ajouté en tant que bus secondaire aux protocoles de bus de terrain Ethernet standard.

### 5.5.4 Panneaux de commande

La série iC7 propose une large gamme d’interfaces indiquant des affichages d’état simples via une communication sans fil vers des interfaces utilisateur avancées permettant d’accéder aux paramètres et aux réglages du variateur.

![](_img/p0027-10.png){width=682px}

**Illustration 5: Options de panneau de commande**

- **Blind Panel OPX00** : Le Blind Panel comporte des voyants indiquant l’état du variateur et de la connexion du bus de terrain. Il est généralement utilisé lorsqu’une interaction limitée est nécessaire avec le variateur après l’installation et la mise en service, ou lorsque les variateurs sont commandés par bus de terrain.

- **Control Panel 2.8 OPX20** : Le Control Panel 2.8 est généralement utilisé lorsque l’on s’attend à interagir régulièrement avec le variateur. Le Control Panel 2.8 comporte les voyants d’état et de bus de terrain de base, un affichage graphique de 2,8 pouces et des boutons de retour tactiles. Le halo autour des boutons de navigation indique l’état du variateur et est visible de loin.

Des kits de montage sont disponibles pour le montage externe des panneaux de commande. Pour plus d’informations, voir <u>7.5.4 Kits de</u>

<u>montage et câbles du panneau de commande.</u>

### 5.5.5 Sécurité fonctionnelle

Le variateur offre une configuration évolutive des fonctions de sécurité fonctionnelle.

<span id="page-28"></span>

Une entrée Safe Torque Off (SIL 3, PL e) double canal isolée galvaniquement est proposée de série dans le variateur. Il contient également une sortie de retour STO qui peut être utilisée comme signal d’état ou comme signal de diagnostic vers un équipement de sécurité externe. Cette version de sécurité fonctionnelle ne peut pas être mise à niveau sur site.

Il est également possible de sélectionner une option de sécurité fonctionnelle avec STO, SS1-t et prise en charge du bus de terrain de sécurité. Cette option comprend une entrée double canal configurable et prend en charge les fonctions STO et Arrêt de sécurité temporisé 1 (SS1-t). Des bus de terrain sécurisés sont également pris en charge.

Pour plus de détails sur la commande d’options de sécurité fonctionnelle, voir 12.2.4 <u>Caractéristiques de la carte de commande (+Bxxx).</u>

## 5.6 Capacité de surcharge

### 5.6.1 Vue d’ensemble du profil de charge

Lors de la sélection d’un variateur, il est important de connaître les caractéristiques et le cycle de charge de l’application pour garantir des performances optimales.

Le courant de sortie nominal est sélectionné en fonction du profil de charge de l’application. En outre, un déclassement du courant de sortie peut être nécessaire, par exemple, si la température de fonctionnement est augmentée ou si le variateur est installé à une altitude supérieure à 1 000 m (3 300 pi). Pour plus d’informations sur le déclassement, voir 10.6.1 <u>Vue d’ensemble du déclassement en fonction des conditions de fonctionnement.</u>

Les variateurs iC7 sont classés selon trois catégories de courant de sortie :

- **Surcharge faible (LO)** : 110 % de charge pendant au moins 1 minute toutes les 10 minutes

- **Surcharge élevée (HO1)** : Jusqu’à 160 % de charge pendant 1 minute toutes les 10 minutes, avec un couple de décrochage allant jusqu’à 200 %

- **Surcharge élevée avec usage intensif (HO2)** : Jusqu’à 160 % de charge pendant 1 minute toutes les 5 minutes, avec un couple de décrochage allant jusqu’à 200 %, au démarrage du process

![](_img/p0028-12.png){width=630px}

![](_img/p0028-13.png){width=9px}

**Illustration 6: Courbes de surcharge faible, surcharge élevée et surcharge élevée avec usage intensif**

Pour le démarrage des moteurs, un couple de décrochage de courte durée peut être appliqué pendant 3 s. La valeur nominale dépend du réglage et du courant nominal actuel.

Pour les valeurs nominales des variateurs à la tension et à la fréquence nominales, voir 8.2.2 <u>Valeurs nominales pour les variateurs de fréquence avec une tension d’alimentation de 380-500 V.</u>

MyDrive® Select peut également être utilisé pour prendre en charge la sélection du variateur, y compris les calculs et les optimisations.

### 5.6.2 Surcharge faible (LO)

Le profil de surcharge faible prend en charge les applications fonctionnant à une charge constante ou à variation lente, lorsqu’une capacité de surcharge limitée est nécessaire. Il est généralement utilisé dans des applications avec une charge de couple variable.

Le profil de surcharge faible permet au variateur de fonctionner à **110 % de charge pendant au moins 1 minute toutes les 10 minutes** .

Les applications types dans lesquelles le profil de surcharge faible est utilisé sont les suivantes :

- Ventilateurs

<span id="page-29"></span>

- Pompes centrifuges

- Soufflantes et aérateurs

- Compresseurs à vis

### 5.6.3 Surcharge élevée (HO1)

Le profil de surcharge élevée est caractéristique des applications qui nécessitent une surcharge à court terme plus élevée et des opérations à couple constant. Les applications types du profil de surcharge élevée sont celles à mouvement continu.

Pour les variateurs jusqu’à Fx08, la sortie nominale HO1 est évaluée au même niveau que pour une surcharge faible. Pour Fx09-Fx12, la valeur nominale de sortie est définie pour une taille de moteur inférieure par rapport au profil de surcharge faible.

Avec le profil de surcharge élevée, le variateur peut fonctionner avec une charge **allant jusqu’à 160 % pendant 1 minute toutes les 10 minutes, avec un couple de décrochage allant jusqu’à 200 %** , en fonction de la taille. Pour les données spécifiques au variateur, voir <u>8.2.2 Valeurs nominales pour les variateurs de fréquence avec une tension d’alimentation de 380-500 V.</u>

Les applications types dans lesquelles le profil de surcharge élevée est utilisé sont les suivantes :

- Convoyeurs

- Centrifugeuses

- Décanteuses

- Compresseurs à piston

- Pompes à piston

- Mélangeurs

- Agitateurs

- Escaliers mécaniques

- Extrudeuses (fonctionnement continu)

### 5.6.4 Surcharge élevée avec usage intensif (HO2)

Le profil de surcharge élevée avec usage intensif est utilisé lorsque l’application fonctionne périodiquement de manière intermittente ou continue. La charge cyclique qui en résulte nécessite de prendre en considération l’utilisation du variateur afin de garantir les performances et la durée de vie nécessaires. Un couple de démarrage à court terme plus élevé est souvent nécessaire.

Pour bénéficier de la performance dynamique accrue et ne pas compromettre la durée de vie, le courant de sortie est réduit d’une taille de moteur par rapport à la valeur nominale de HO1.

Avec le profil de surcharge élevée avec usage intensif, le variateur peut fonctionner **avec une charge allant jusqu’à 160 % pendant 1 minute toutes les 5 minutes, avec un couple de décrochage allant jusqu’à 200 %** , en fonction du courant nominal.

Les applications types dans lesquelles le profil de surcharge élevée avec usage intensif est utilisé sont les suivantes :

- Extrudeuses

- Convoyeurs à accélération continue

- Ascenseurs et dispositifs de levage

- Grues

- Applications de positionnement

- Pompes de dosage

<span id="page-30"></span>
