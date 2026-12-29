# 1 Installation

## 1.1 Sensibilisation à la sécurité et à l’installation

Avant d’installer le variateur, lire toutes les consignes et précautions de sécurité figurant dans ce guide d’installation. Documentation complémentaire : le manuel de configuration et le guide de programmation correspondant au produit, ainsi que le guide de sécurité fonctionnel, sont accessibles via le code QR figurant sur la couverture. Les outils PC et le calculateur de rendement de MyDrive® Energy peuvent être téléchargés sur <u>[www.danfoss.com.](https://www.danfoss.com/en/products/dds/low-voltage-drives/)</u>

## 1.2 Vue d'ensemble de la sécurité

Pour installer le produit en toute sécurité :

- Vérifier que le contenu de la livraison est correct et complet.

- Ne jamais installer ou démarrer des unités endommagées. En cas de signes de dommages, contacter immédiatement la société de transport pour présenter une réclamation.

- Suivre les instructions de ce guide et les guides de produits spécifiques.

- S'assurer que tout le personnel travaillant sur ou avec le produit a bien lu et assimilé ce guide et tous les guides supplémentaires du produit. Contacter Danfoss si les informations fournies ne sont pas claires ou font défaut.

## 1.3 Groupe cible et qualications nécessaires

Afin de garantir l'utilisation des produits sans problème et en toute sécurité, le transport, le stockage, l’installation, le fonctionnement et la maintenance doivent être assurés de manière adéquate et fiable. Seul du personnel qualifié est autorisé à effectuer toutes les activités liées à ces tâches. Par définition, le personnel qualifié est un personnel correctement formé, connaissant l’équipement, les systèmes et les circuits et autorisé à les installer, à les mettre en service et à les entretenir conformément aux lois et aux réglementations en vigueur. En outre, il doit être familiarisé avec les instructions et les mesures de sécurité décrites dans ce guide et d'autres guides pertinents. Il est interdit aux électriciens non qualifiés d’effectuer des opérations d’installation électrique ou de dépannage.

Une formation spécialisée est requise pour les réparations. Seul le personnel Danfoss qualifié et agréé est autorisé à réparer cet équipement.

## 1.4 Symboles de sécurité

Les symboles suivants sont utilisés dans ce manuel :

**DANGER**

Indique une situation dangereuse qui, si elle n’est pas évitée, entraînera des blessures graves, voire mortelles.

**AVERTISSEMENT**

Indique une situation dangereuse qui, si elle n’est pas évitée, peut entraîner des blessures graves, voire mortelles.

**ATTENTION**

Indique une situation dangereuse qui, si elle n’est pas évitée, peut entraîner des blessures superficielles à modérées.

**REMARQUE**

Donne des informations considérées comme importantes, mais ne présentant pas de danger (p. ex. messages concernant des dégâts matériels).

<span id="page-19"></span>

## 1.5 Précautions de sécurité

**AVERTISSEMENT**

#### ABSENCE DE SENSIBILISATION À LA SÉCURITÉ

Avant de commencer l’installation, lire toutes les consignes et précautions de sécurité figurant dans ce guide d’installation. Des documents supplémentaires comme le manuel d’utilisation spécifique au produit, le manuel de configuration et le guide de programmation, ainsi que les guides de sécurité fonctionnelle, sont accessibles via le QR code sur le capot avant. Les outils PC et MyDrive® Energy peuvent être téléchargés sur www.danfoss.com.

Ce guide contient des informations importantes visant à éviter les blessures et les dommages causés à l’équipement ou au système. Si ces informations ne sont pas prises en compte, cela risque d’entraîner des blessures graves voire mortelles, ou de provoquer des dommages importants sur l’équipement.

- Veiller à bien comprendre les dangers et les mesures de sécurité liés à l’application concernée.

- Avant d’effectuer des travaux d’électricité sur le variateur, verrouiller et étiqueter toutes les sources d’alimentation du variateur.

**AVERTISSEMENT**

#### LEVAGE DE CHARGE LOURDE

Le variateur peut être lourd. Le levage incorrect d’objets lourds peut entraîner la mort, des blessures ou des dommages matériels.

- Respecter les réglementations de sécurité locales concernant le levage.

- Vérifier le poids du variateur. Le poids est indiqué sur l’extérieur du carton d’expédition.

- En cas d’utilisation d’un équipement de levage, s’assurer qu’il est en bon état de fonctionnement et peut soulever en toute sécurité le poids du variateur.

l Tester le levage du variateur pour vérifier le centre de gravité. Repositionner le point de levage s’il n’est pas de niveau.

**AVERTISSEMENT**

#### TENSION DANGEREUSE

Les variateurs contiennent une tension dangereuse lorsqu’ils sont connectés à l’alimentation CA ou CC. Le non-respect de la réalisation de l’installation, du démarrage et de la maintenance par du personnel qualifié peut entraîner la mort ou des blessures graves.

- L’installation, le démarrage et la maintenance doivent uniquement être effectués par du personnel qualifié.

<span id="page-20"></span>

**AVERTISSEMENT**

#### TEMPS DE DÉCHARGE

Le variateur contient des condensateurs de bus CC qui peuvent rester chargés même lorsque le variateur n’est pas alimenté. Une haute tension peut être présente même lorsque les voyants d’avertissement sont éteints. Le non-respect du temps d’attente spécifié après la mise hors tension avant un entretien ou une réparation peut entraîner des blessures graves, voire mortelles.

- Arrêter le moteur.

- Débrancher toutes les sources d’alimentation, y compris les moteurs à magnétisation permanente.

- Attendre que les condensateurs soient complètement déchargés. Le temps de décharge est indiqué sur le variateur.

- Vérifier que la décharge est complète en mesurant les niveaux de tension de bus CC et CA.

**AVERTISSEMENT**

#### DÉMARRAGE IMPRÉVU

Lorsque le variateur est raccordé au réseau CA ou aux bornes CC, le moteur peut démarrer à tout moment, ce qui peut entraîner un risque de mort, de blessures graves ou de dégâts matériels.

- Arrêter le variateur et le moteur avant de configurer les paramètres.

- S’assurer que le variateur ne peut pas être démarré par un commutateur externe, une commande de bus de terrain, un signal

- de référence d’entrée provenant du panneau de commande, ou après la suppression d’une condition de défaut.

- Débrancher le variateur du réseau si la sécurité des personnes l’exige, afin d’éviter un démarrage imprévu du moteur.

- Vérifier que le variateur, le moteur et tout équipement entraîné sont prêts à fonctionner.

**AVERTISSEMENT**

#### RISQUE DE CHOC ÉLECTRIQUE ET D’INCENDIE

Le variateur peut provoquer un courant CC dans le conducteur de terre sur un réseau d’alimentation flottant/ non mis à la terre lorsqu’une phase est mise à la terre. La non-utilisation d’un relais de protection différentielle (RCD) de type B peut entraîner un choc électrique ou un incendie.

l Utiliser un relais de protection différentielle (RCD) de type B côté alimentation.

<span id="page-21"></span>

**AVERTISSEMENT**

#### RISQUE DE CHOC ÉLECTRIQUE

En raison de la capacité parasite du câble moteur blindé, les courants de fuite sont supérieurs à 3,5 mA. Le fait de ne pas mettre correctement le variateur à la terre peut entraîner la mort ou des blessures graves.

- S’assurer que la taille minimale du conducteur de terre est conforme aux réglementations de sécurité locales relatives aux équipements à courant de contact élevé.

- Utiliser un conducteur de terre renforcé conformément à la norme CEI 60364-5-54 cl. 543.7 ou aux réglementations de sécurité locales relatives aux équipements avec un courant de fuite >3,5 mA.

- Pour une mise à la terre renforcée :

Utiliser un conducteur de terre d’une section minimale de 10 mm<sup>2</sup> (8 AWG) Cu ou 16 mm<sup>2</sup> (6 AWG) Al, ou un conducteur de terre supplémentaire de la même section que le conducteur de terre d’origine tel que spécifié par la norme CEI 60364-5-54, avec une section minimale de 2,5 mm<sup>2</sup> (14 AWG) à protection mécanique ou de 4 mm<sup>2</sup> (12 AWG) sans protection mécanique.

Utiliser un conducteur de terre à l’intérieur d’une protection ou protégé sur toute sa longueur contre les dommages mécaniques.

Utiliser un conducteur de terre qui fait partie d’un câble de puissance multiconducteur avec une

section de conducteur PE minimale de 2,5 mm<sup>2</sup> (14 AWG) et qui est raccordé à demeure ou branché au moyen d’un connecteur industriel. Le câble de puissance multiconducteur doit être installé avec un serre-câble approprié.

**AVERTISSEMENT**

#### DANGER DE PANNE INTERNE

Une panne interne dans le variateur peut entraîner des blessures graves si le variateur n’est pas correctement fermé.

l Avant la mise sous tension, s’assurer que tous les caches de sécurité sont en place et fermement fixés.

**AVERTISSEMENT**

#### ISOLATION THERMISTANCE

Risque de blessures ou d’endommagement de l’équipement.

l Pour répondre aux exigences d’isolation PELV, utiliser uniquement des thermistances à isolation renforcée ou double.

**AVERTISSEMENT**

#### RISQUE D’INCENDIE – CONDITION SPÉCIALE

Les produits de type ouvert/IP20 avec condition spéciale sur l’étiquette n’assurent pas une atténuation complète des risques d’incendie.

- Installer le variateurs de type ouvert/IP20 à l’intérieur d’une protection supplémentaire ou dans une zone non combustible à accès restreint assurant une protection adéquate contre la propagation du feu.

**REMARQUE**

#### DELTA MIS À LA TERRE

Le variateur n’est pas conçu pour fonctionner sur un réseau triangle mis à la terre.

<span id="page-22"></span>

**REMARQUE**

#### CHALEUR EXCESSIVE ET DÉGÂTS MATÉRIELS

Un surcourant peut produire une chaleur excessive dans le variateur. Si une protection contre les surcourants n’est pas prévue, cela peut entraîner un risque d’incendie et des dégâts matériels.

- Utiliser des dispositifs de protection supplémentaires tels que des fusibles, des protection contre les surcharges de moteur ou une protection des circuits moteur (MCP) entre le variateur et le moteur pour les applications à moteurs multiples.

- Des dispositifs de protection sont nécessaires pour assurer une protection contre les courts-circuits et les surcourants. S’ils ne sont pas installés en usine, les fusibles et disjoncteurs doivent être fournis par l’installateur. Pour plus d’informations, se reporter au manuel de configuration.

**REMARQUE**

#### DOMMAGE DU MOTEUR

La protection contre les surcharges du moteur n’est pas activée par défaut. En l’absence de réglage de la fonction ETR, la protection du moteur contre la surcharge n’est pas assurée et des dommages au moteur peuvent survenir en cas de surchauffe du moteur.

- Pour fournir une protection du moteur contre la surcharge de classe 20, activer la fonction ETR. Pour plus d’informations, se reporter au guide de programmation.

## 1.6 Outils nécessaires

- Aide au levage

- Ruban à mesurer

- Foret avec mèches assorties

- Tournevis (Torx, Phillips, à fente)

- Clé avec douilles de 7-17 mm

- Extensions de douille

- Poinçon pour tôle et/ou pince

- Pince à sertir

## 1.7 Vérication du paquet et de son contenu

Vérifier que les éléments fournis et les informations figurant sur l’étiquette du produit correspondent bien à la commande. L’étiquette du produit se trouve sur l’extérieur du variateur. Utiliser un lecteur de codes-barres compatible Data Matrix ECC 200 pour obtenir le code du modèle, le code produit, le numéro de série ainsi que la date de fabrication à partir du code 2D sur l’étiquette du produit.

<span id="page-23"></span>

![](_img/p0023-02.png){width=521px}

![](_img/p0023-03.png){width=8px}

Illustration **1: Exemple d’étiquette de produit**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>1</td><td>Code type</td><td>2</td><td>Code produit (P/N) et numéro de série (S/N)</td></tr>
<tr><td>3</td><td>Dimensionnement puissance</td><td>4</td><td>Entrées/sorties tension, fréquence et courant</td></tr>
<tr><td>5</td><td>Classe de protection du variateur</td><td>6</td><td>Taille du boîtier de protection</td></tr>
<tr><td>7</td><td>Code 2D</td><td>8</td><td>Étiquette du produit avec temps de décharge</td></tr>
</table>
</div>

## 1.8 Installation conforme aux critères CEM

Pour plus d’informations, se reporter au manuel d’utilisation ou de configuration.

- Utiliser des câbles blindés pour la sortie du moteur (des câbles non blindés dans un conduit métallique sont acceptables), le frein, CC et le câblage de commande.

- Veiller à utiliser des câbles moteur, du frein et CC aussi courts que possible pour réduire le niveau d’interférences émises par le système dans son ensemble. Prévoir un espace d’au moins 200 mm (7,9 po) entre l’entrée réseau, les câbles moteur et les câbles de commande.

- Utiliser des étriers de raccordement CEM appropriés pour assurer un bon contact électrique entre la plaque de montage et le châssis métallique de la protection en passant par les vis de montage.

- Si les points de raccordement du blindage présentent une différence de potentiel de tension, connecter un fil d’égalisation à faible impédance parallèlement au câble blindé.

- En cas d’utilisation de relais, de câbles de commande, d’une interface signal, d’un bus de terrain ou d’un frein, raccorder le blindage au coffret aux deux extrémités. Si le chemin de mise à la terre présente une impédance élevée, est bruyant ou est porteur de courant, rompre le raccordement du blindage à une extrémité pour éviter des boucles de courant à la terre.

## 1.9 Installation du variateur

<span id="page-24"></span>

**AVERTISSEMENT**

#### RISQUE DE CHOC

Tout contact avec un moteur non couvert, l’alimentation réseau, une fiche de raccordement CC ou une borne peut entraîner des blessures graves, voire mortelles.

l Tous les connecteurs et capots de protection des bornes pour les connexions du moteur, du réseau et CC doivent être installés dans la protection IP20 pour assurer une classe de protection IP20. Si la fiche et les caches du bornier ne sont pas installés, la classe de protection est considérée IP00.

**L’emplacement d’installation est important.** Pour l’installation sur panneau, se reporter au manuel de configuration du produit.

Le courant de sortie total est disponible lorsque les conditions d’installation suivantes sont remplies. Pour les températures et altitudes en dehors de cette plage, voir les sections _Déclassement_ du manuel de configuration.

- Température maximale de l’air ambiant : voir l’étiquette du produit.

l

l

- Température minimale de l’air ambiant : 0<sup>º</sup> C (32<sup>º</sup> F).

- Altitude < 1 000 m (3 280 pi) au-dessus du niveau de la mer.

1. Identifier la taille du boîtier de protection. Voir Illustration <u>1.</u>

2. Identifier toutes les options nécessitant un câblage et une configuration supplémentaires à l’aide du code type. Voir l’étape 1 de la section _Illustrations_ .

Le code QR figurant sur le capot permet d’ouvrir la page de recherche de documentation. Utiliser le numéro d’option pour rechercher la documentation correspondante. Par exemple, utiliser MCA 120 pour rechercher la documentation sur le VLT® PROFINET MCA 120.

3. S’assurer que l’environnement de fonctionnement et l’installation électrique satisfont aux exigences suivantes.

   - a. Intérieur non climatisé/degré de pollution 2.

   - b. Catégorie de surtension 3.

4. Examiner le schéma de câblage. Voir l’étape 2 de la section _Illustrations_ .

L’ensemble du câblage doit être conforme aux réglementations nationales et locales en matière de sections de câble et de température ambiante. Des raccordements desserrés peuvent être à l’origine de défauts de l’équipement ou d’une baisse des performances. Serrer les bornes en respectant le couple de serrage approprié indiqué à l’étape 9 de la section _Illustrations_ .

5. Vérifier les spécifications des fusibles et du disjoncteur. Dans certains cas, une taille spécifique du boîtier de protection est donnée entre parenthèses, ce qui indique que l’élément s’applique uniquement à cette taille du boîtier de protection. Voir l’étape 3 de la section _Illustrations_ .

L’utilisation du variateur convient sur un circuit capable de délivrer un courant nominal de court-circuit (SCCR) allant jusqu’à 100 kA à 480/600 V. Pour les caractéristiques nominales du disjoncteur et du commutateur SCCR, se reporter au manuel de configuration du produit.

6. Consulter les spécifications du câble de puissance. L’étape 4 de la section _Illustrations_ indique les tailles de câble maximales.

Utiliser un fil de cuivre d’une valeur nominale minimale de 70<sup>°</sup> C (158<sup>°</sup> F). Pour les câbles en aluminium, se reporter au manuel de configuration du produit.

<span id="page-25"></span>

7. Installer le variateur en suivant les étapes numérotées de la section _Illustrations_ . Certaines illustrations/étapes concernent des tailles spécifiques de boîtier de protection et sont signalées comme telles.

   - a. Fixer les éléments du sac d’accessoires au variateur. Voir l’étape 5 de la section _Illustrations_ .

Consulter l’étiquette du produit pour identifier le type de protection (châssis/IP20 ou type 1/IP21). Dans certaines régions, des pièces IP21 peuvent être installées en usine. Toutefois, ces pièces doivent être retirées temporairement pour installer d’autres accessoires et câbles de puissance.

- b. Monter le variateur sur ou contre une surface de montage solide et non combustible, comme du béton ou du métal. Assurer un refroidissement correct en laissant un dégagement minimum au-dessus et en dessous du variateur. Voir l’étape 6 de la section _Illustrations_ .

- c. Créer des ouvertures dans la plaque d’entrée des câbles. Voir l’étape 7 de la section _Illustrations_ .

- d. Installer le câblage de commande. Voir l’étape 8 de la section _Illustrations_ .

- e. Installer le câblage de mise à la terre, puis le câblage du moteur, et enfin le câblage réseau. Voir l’étape 9 de la section _Illustrations_ .

Pour les unités de type 1/IP21, installer les pièces grisées indiquées à l’étape 5.1 de la section _Illustrations_ .

   - f. Acheminer les câbles de commande vers le côté gauche de tous les variateurs, à l’exception du B3. Pour les variateurs B3, acheminer les câbles de commande vers le côté droit.

8. Fixer solidement le capot au variateur.

9. Effectuer la configuration initiale du variateur et du moteur. Consulter le guide de programmation du produit concerné.

Les options de sécurité fonctionnelles nécessitent un câblage et un paramétrage supplémentaires. Voir le manuel d’utilisation de la sécurité fonctionnelle spécifique, tel que le _manuel d’utilisation de la fonction Safe Torque Off_ , pour plus d’informations sur l’installation de l’option de sécurité.

## 1.10 Mode incendie/urgence

En cas de fonctionnement en mode incendie/urgence, le variateur de fréquence peut être programmé pour se sacrifier afin que les applications (par exemple, la ventilation ou les pompes à eau) continuent de fonctionner aussi longtemps que possible.

Avant d’activer le mode incendie/urgence, vérifier que tous les paramètres pertinents pour le moteur et l’application sont configurés correctement. Danfoss recommande de faire fonctionner l’application de la vitesse minimale à la vitesse maximale, puis de l’arrêter complètement pour vérifier qu’elle fonctionne parfaitement, sans déclencher d’avertissement ou d’alarme sur le panneau de commande local. Le non-respect de cette étape avant l’activation du mode incendie/urgence peut entraîner une perte de la garantie. Pour plus d’instructions au sujet de la configuration du mode incendie/urgence, se reporter au groupe de paramètres 24-** Fonct. application 2 dans le guide de programmation correspondant au produit ou l’agence Danfoss locale.

## 1.11 Pertes de puissance et efficacité

Pour les données de perte de puissance, y compris les pertes à charge partielle, voir <u>[https://energy.mydrive.danfoss.com.](https://energy.mydrive.danfoss.com)</u>

<span id="page-26"></span>
