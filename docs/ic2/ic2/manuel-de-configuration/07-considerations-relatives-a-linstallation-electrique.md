# 7 Considérations relatives à l’installation électrique

- 7 **Considérations relatives à l’installation électrique**

## 7.1 Précautions relatives à l’installation électrique

**AVERTISSEMENT**

##### TENSION INDUITE

La tension induite des câbles moteur de sortie acheminés ensemble peut charger les condensateurs de l’équipement, même lorsque l’équipement est hors tension et verrouillé/étiqueté. Le fait de ne pas acheminer les câbles moteur de sortie séparément ou de ne pas utiliser de câbles blindés peut entraîner la mort ou des blessures graves.

l Acheminer séparément les câbles moteur de sortie ou utiliser des câbles blindés.

l Verrouiller/étiqueter tous les variateurs en même temps.

**ATTENTION**

##### ISOLATION THERMISTANCE

Risque de blessures ou d’endommagement de l’équipement.

l Pour répondre aux exigences d’isolation PELV, utiliser uniquement des thermistances à isolation renforcée ou double.

**REMARQUE**

##### CHALEUR EXCESSIVE ET DÉGÂTS MATÉRIELS

Une surintensité peut produire une chaleur excessive dans le variateur. Si une protection contre les surintensités n’est pas prévue, cela peut entraîner un risque d’incendie et des dégâts matériels.

- Des dispositifs de protection supplémentaires, tels qu’une protection thermique du moteur ou une protection contre les courts-circuits entre le variateur de fréquence et le moteur, sont requis pour les applications multi-moteurs.

- Des fusibles d’entrée sont nécessaires pour assurer une protection contre les courts-circuits et les surcourants. S’ils ne sont pas installés en usine, les fusibles doivent être fournis par l’installateur. Se reporter à la documentation spécifique au produit pour les spécifications des fusibles.

**REMARQUE**

##### DÉGÂTS MATÉRIELS

Le réglage par défaut ne prévoit pas de protection contre la surcharge du moteur. La fonction ETR assure une protection du moteur contre la surcharge de classe 20. En l’absence de réglage de la fonction ETR, la protection du moteur contre la surcharge n’est pas assurée et des dommages matériels peuvent survenir en cas de surchauffe du moteur.

l Activer la fonction ETR. Voir le guide d’application pour plus d’informations.

<span id="page-75"></span>

## 7.2 Schéma de câblage

![](_img/p0075-03.png){width=684px}

**Illustration 37: Schéma de câblage**

- 1 Self CC dans MA05a.

- 2 Le hacheur de freinage intégré s’applique uniquement aux variateurs dans la plage de puissance de 3x380-480 V 2,2 kW (3,0 HP) et au-dessus, et 3x200-240 V 1,5 kW (2 HP) et au-dessus.

- 3 Pas de bornes BR pour les variateurs 1x100-120 V, 1x200-240 V, 3x200-240 V 0,37-0,75 kW (0,5-1,0 HP), et 3x380-480 V 0,37-1,5 kW (0,5-2,0 HP).

- 4 Sélectionner le mode PNP ou NPN via le paramètre P9.4.1.1 Mode E/S digitale (PNP=Source, NPN=Radiateur).

- 5 Utiliser le commutateur S640 (borne du bus) pour permettre la terminaison sur le port RS485 (bornes 68 et 69).

<span id="page-76"></span>

## 7.3 Type de réseau et protection

### 7.3.1 Types de réseau

Le variateur peut fonctionner sur différents types de réseaux avec une tension d’alimentation nominale du réseau :

- TN-S

- TN-C

- TN-C-S

- TT

- IT (uniquement pris en charge par la version C4)

- Réseaux mis à la terre en étoile (pris en charge uniquement sur la version C4)

Pour plus d’informations sur les paramètres liés aux types de réseau, se reporter au guide d’application.

### 7.3.2 Courants sur le conducteur PE et courants d’égalisation/de fuite

Une configuration de mise à la terre de protection (PE) correctement dimensionnée est essentielle pour la sécurité du système de variateur protégeant contre les chocs électriques. Les connexions PE du variateur garantissent la sécurité du système, empêchant les courants de défaut uniques de générer des tensions dangereuses sur les pièces conductrices accessibles, telles que les pièces conductrices de la protection.

Le variateur doit être installé conformément aux exigences de raccordement PE et de liaison de protection supplémentaire spécifiées dans la norme EN 60364-5-54:2011 cl. 543 et 544. Pour la déconnexion automatique en cas de défaut côté moteur, il convient de s’assurer que l’impédance de la connexion PE entre le variateur et le moteur est suffisamment faible pour garantir la conformité à la norme CEI/ EN 60364-4-41:2017 cl. 411 ou 415. L’impédance doit être contrôlée par un test initial et périodique conformément à la norme CEI/EN 60364-4-41:2017.

Des exigences locales peuvent également s’appliquer.

La conception du système conformément à la norme CEI/EN 61800-5-1:2017 garantit l’adéquation au raccordement de PE et à la liaison de protection des pièces conductrices accessibles conformément à la norme EN 60364-5-54:2011. Lorsque le variateur est utilisé comme composant dans des applications spécifiques, des exigences spéciales pour la connexion correcte à la terre, par exemple celles spécifiées dans les normes EN 60204-1:2018 et CEI/EN 61439-1:2021, peuvent s’appliquer.

Dans les réseaux basse tension, des courants peuvent apparaître sur le conducteur de protection (PE), les conducteurs de liaison équipotentielle ainsi que les structures reliées au potentiel de terre comme effet indésirable. Étant donné qu’il existe différentes causes pour ces courants, il est intéressant de les connaître afin de les éviter.

Une configuration de variateur comprend une alimentation réseau, l’onduleur du variateur, son câblage et un moteur avec le côté charge. En raison du comportement des composants actifs et passifs et de la configuration électrique de l’installation, plusieurs phénomènes peuvent se produire et entraîner des courants sur le conducteur de protection.

- Le couplage inductif dû à l’asymétrie des câble d’alimentation réseau et/ou des barres bus peut provoquer un courant PE à la fréquence réseau et à ses harmoniques.

- L’accouplement inductif dû à l’asymétrie des câbles moteur peut provoquer un courant PE à la fréquence fondamentale du moteur.

- Dans le cadre du découplage capacitif du bus CC du filtre EMI avec PE, des courants PE peuvent se produire à 150 Hz/180 Hz.

- La distorsion de tension/le contenu harmonique sur le réseau peut généralement provoquer des courants PE dans la plage 150-2 000 Hz.

- Les courants en mode commun dus à la capacité du câble moteur des phases moteur à PE entraînent généralement des courants PE à la fréquence de commutation et des harmoniques généralement supérieurs à 2 kHz.

<span id="page-77"></span>

Le courant PE provient de plusieurs sources et dépend des différentes configurations système :

- Filtre RFI

- Longueur de câble moteur

- Blindage de câble moteur

- Alimentation du variateur

### 7.3.3 Mesure du courant PE

Étant donné que les courants ont des fréquences différentes, il n’est pas utile de mesurer uniquement une valeur efficace. Au lieu de cela, il est nécessaire d’effectuer une mesure de fréquence/FFT. Pour ce faire, utiliser un oscilloscope approprié ou un équipement de mesure spécifique. Le simple fait d’analyser la valeur effective à l’aide d’une pince de mesure de courant au niveau de la connexion PE du variateur entraîne des résultats insuffisants et trompeurs.

![](_img/p0077-09.png){width=684px}

**Illustration 38: Exemple de mesure FFT**

- **1** f < 50 Hz : Typique pour le couplage inductif dans des **2** f = 150-2 500 Hz : Composants harmoniques types dans le câbles et des conducteurs asymétriques. réseau.

   - f = 150 Hz : Courant en mode commun type dû au redresseur avec bus CC.

![](_img/p0077-13.png){width=364px}

- **3** f > 2 kHz : Courant en mode commun type dû au couplage capacitif entre le câble/moteur et la terre.

<span id="page-78"></span>

**AVERTISSEMENT**

##### RISQUE D’ÉLECTROCUTION – RISQUE DE COURANT DE FUITE > 3,5 MA

- Les courants de fuite dépassent 3,5 mA. Si le variateur n’est pas correctement raccordé à la protection par mise

- à la terre (PE), cela peut entraîner des blessures graves, voire mortelles.

- Veiller à ce que le conducteur de protection par mise à la terre renforcée soit conforme à la norme CEI 60364-5-54 cl. 543.7 ou aux réglementations de sécurité locales pour les équipements à courant de contact élevé. La protection de mise à la terre renforcée du variateur peut être réalisée avec :

- un conducteur PE d’une section minimale de 10 mm<sup>2</sup> (8 AWG) Cu ou 16 mm<sup>2</sup> (6 AWG) Al.

- un conducteur PE supplémentaire de la même section que le conducteur PE d’origine spécifié par la norme CEI 60364-5-54, avec une section minimale de 2,5 mm<sup>2</sup> (14 AWG) (avec protection mécanique) ou 4 mm<sup>2</sup> (12 AWG) (sans protection mécanique).

- un conducteur PE entièrement enfermé dans une protection ou protégé sur toute sa longueur contre les dommages mécaniques.

- une partie de conducteur PE d’un câble de puissance multiconducteur avec une section de conducteur PE minimale de 2,5 mm<sup>2</sup> (14 AWG) (avec connexion à demeure ou enfichable au moyen d’un connecteur industriel. Le câble de puissance multiconducteur doit être installé avec un serre-câble approprié).

- REMARQUE : Dans la norme CEI/EN 60364-5-54 cl. 543.7 et certaines normes d’application (p. ex. CEI/ EN 60204-1), la limite pour l’exigence d’un conducteur de protection de mise à la terre renforcée est un courant de fuite de 10 mA.

**AVERTISSEMENT**

##### RISQUE DE COURANT DE FUITE

Les courants de fuite peuvent dépasser 5 %. Une mauvaise mise à la terre du variateur peut entraîner des blessures graves, voire mortelles.

- S’assurer que la taille minimale du conducteur de terre est conforme aux réglementations de sécurité locales relatives aux équipements à courant de contact élevé.

La mise à la terre de protection (PE) et la liaison équipotentielle sont généralement reliées entre elles de sorte que les courants de liaison équipotentielle sont également répartis sur l’ensemble du système PE.

Les courants PE et leur impact sur le système peuvent être évités ou réduits en utilisant des câbles de moteur courts, des câbles symétriques (en particulier pour les courants nominaux > 50 A) ou des câbles blindés avec une faible capacité entre les conducteurs et PE.

### 7.3.4 Protection du relais de protection différentielle (RCD)

Les relais de protection différentielle (RCD) peuvent être utilisés pour fournir une protection supplémentaire contre les risques d’électrocution et d’incendie dus aux courants de défaut dus à des défauts d’isolation ou à des courants de fuite élevés. Des considérations supplémentaires sont nécessaires lorsque des RCD sont utilisés devant le variateur. Les RCD doivent toujours être installés conformément aux réglementations locales.

<span id="page-79"></span>

**AVERTISSEMENT**

##### RISQUE D’ÉLECTROCUTION ET D’INCENDIE – CONFORMITÉ RCD

Le variateur peut entraîner un courant CC dans le conducteur PE. Si un relais de protection différentielle (RCD) de type B n’est pas utilisé, il se peut que le RCD ne fournisse pas la protection prévue, ce qui peut entraîner la mort, des incendies ou d’autres dangers graves.

l Lorsqu’un RCD est utilisé comme protection contre l’électrocution ou l’incendie, seul un dispositif de type B est autorisé du côté alimentation.

Les dispositifs RCD/RCM ne peuvent pas faire la différence entre les courants de fonctionnement et de défaut et leur fonction peut être altérée. Les RCD peuvent être déclenchés même s’il n’y a pas de défaut d’isolation dans l’installation.

Le courant mesuré par un RCD/RCM sur les phases réseau peut différer du courant PE mesuré. Ceci est dû au fait que le courant PE magnétique couplé n’est pas présent sur les phases réseau.

Les caractéristiques de fréquence des RCD de type B ne sont pas complètement normalisées et des écarts spécifiques au fournisseur doivent être attendus dans la plage de fréquences supérieure. Pour plus d’informations, se reporter à la documentation du RCD concerné.

### 7.3.5 Dispositifs de contrôle de l’isolation

En cas d’exploitation sur un réseau IT, des dispositifs de contrôle de l’isolation peuvent être utilisés pour observer l’intégrité de l’isolation dans le câblage d’alimentation, le moteur, le câblage moteur et le variateur.

Applications typiques :

- Détection préventive de la dégradation du système d’isolation.

- Détection de défaut de terre sur le réseau IT.

Le contrôleur d’isolation est un composant clé sur une installation réseau IT. Il permet une maintenance préventive et avertit en cas de défaut de terre. Il existe plusieurs types de contrôleurs d’isolation avec différents principes de fonctionnement, par exemple l’injection de tension CC, l’injection de tension CC avec polarité alternée et l’injection de courant. Tous les contrôleurs d’isolation ne sont pas compatibles avec les systèmes de variateur en raison des capacités à la terre et des variateurs produisant des tensions en mode commun. Il est essentiel que le contrôleur d’isolation utilisé dans une installation de variateur soit compatible avec les variateurs.

## 7.4 Installation conforme aux critères CEM

### 7.4.1 Directives d’installation conforme aux critères CEM

Ce chapitre présente de manière générale les bonnes pratiques d’installation conformes aux critères de CEM.

Pour exécuter une installation conforme aux critères de CEM, se reporter aux instructions fournies dans le manuel d’utilisation livré avec le variateur.

Se reporter à l’ pour un exemple sur la façon de garantir une installation conforme aux critères CEM.

<span id="page-80"></span>

![](_img/p0080-02.png){width=534px}

![](_img/p0080-03.png){width=329px}

**Illustration 39: Exemple d’installation conforme aux exigences CEM**

- **1** Contrôleur logique programmable (PLC) **2** Câble d’égalisation de 16 mm<sup>2</sup> (6 AWG) minimum **3** Câbles de commande **4** Au moins 200 mm (7,9 po) entre les câbles de commande, moteur et réseau

- **5** Alimentation réseau **6** Protection par mise à la terre renforcée **7** Contacteur de sortie, etc. **8** Rail de mise à la terre **9** Isolation de câble dénudée **10** Toutes les entrées de câble d’un seul côté du panneau **11** Câble moteur **12** Raccordement au moteur (3 phases et protection par mise à la terre)

<span id="page-81"></span>

### 7.4.2 Câbles de puissance et mise à la terre

En fonction du montage et du niveau de conformité CEM requis, l’utilisation de câbles blindés est nécessaire pour les connexions du moteur, du frein et CC. Il est également possible d’utiliser des câbles non blindés dans un conduit métallique.

En cas d’utilisation d’un câble blindé, il est important de raccorder l’écran via une connexion à 360°. Raccorder l’écran à l’aide des brides fournies et éviter les queues de cochon, car elles limitent la fonctionnalité de blindage.

![](_img/p0081-05.png){width=684px}

**Illustration 40: Installation du blindage de câble**

**REMARQUE**

##### CÂBLES BLINDÉS

Si aucun câble blindé ou conduit métallique n’est utilisé, l’unité et l’installation ne sont pas conformes aux limites réglementaires.

Si un câble non blindé est utilisé pour raccorder une résistance de freinage, il est recommandé de tordre les câbles pour réduire le bruit électrique.

S’assurer que les câbles sont aussi courts que possible, afin de réduire le niveau d’interférences de l’ensemble du système et de limiter au maximum les pertes.

**AVERTISSEMENT**

##### RISQUE D’ÉLECTROCUTION – RISQUE DE COURANT DE FUITE > 3,5 MA

- Les courants de fuite dépassent 3,5 mA. Si le variateur n’est pas correctement raccordé à la protection par mise à la terre (PE), cela peut entraîner des blessures graves, voire mortelles.

- Veiller à ce que le conducteur de protection par mise à la terre renforcée soit conforme à la norme CEI 60364-5-54 cl. 543.7 ou aux réglementations de sécurité locales pour les équipements à courant de contact élevé. La protection de mise à la terre renforcée du variateur peut être réalisée avec :

- un conducteur PE d’une section minimale de 10 mm<sup>2</sup> (8 AWG) Cu ou 16 mm<sup>2</sup> (6 AWG) Al.

- un conducteur PE supplémentaire de la même section que le conducteur PE d’origine spécifié par la norme CEI 60364-5-54, avec une section minimale de 2,5 mm<sup>2</sup> (14 AWG) (avec protection mécanique) ou 4 mm<sup>2</sup> (12 AWG) (sans protection mécanique).

- un conducteur PE entièrement enfermé dans une protection ou protégé sur toute sa longueur contre les dommages mécaniques.

- une partie de conducteur PE d’un câble de puissance multiconducteur avec une section de conducteur PE minimale de 2,5 mm<sup>2</sup> (14 AWG) (avec connexion à demeure ou enfichable au moyen d’un connecteur industriel. Le câble de puissance multiconducteur doit être installé avec un serre-câble approprié).

- REMARQUE : Dans la norme CEI/EN 60364-5-54 cl. 543.7 et certaines normes d’application (p. ex. CEI/ EN 60204-1), la limite pour l’exigence d’un conducteur de protection de mise à la terre renforcée est un courant de fuite de 10 mA.

<span id="page-82"></span>

Mettre le variateur à la terre conformément aux normes et directives en vigueur. Utiliser un fil de terre séparé pour la puissance d’entrée, la puissance du moteur et le câblage de commande. Terminer chaque fil de terre séparément, en respectant les exigences de dimension.

Respecter les exigences de câblage du fabricant du moteur lors du raccordement aux moteurs.

Raccourcir au maximum le câble de mise à la terre. La section de câble minimale pour les fils de terre est 10 mm<sup>2</sup> (7 AWG). Il est également possible d’utiliser 2 fils de terre avec terminaison séparée. Ne pas mettre à la terre plusieurs variateurs de fréquence en guirlande (voir l’).

PE

PE

**Illustration 41: Principe de mise à la terre**

### 7.4.3 Câbles de commande

Utiliser des câbles blindés pour le câblage de commande et éviter de placer les fils de commande à côté des câbles de puissance. Idéalement, isoler les câbles de commande des câbles de puissance (alimentation réseau, moteur, frein et CC) en les acheminant séparément ou en maintenant une distance minimale de 200 mm (7,9 po). Pour le blindage optionnel, les deux extrémités des câbles de commande blindés doivent avoir le blindage connecté.

Maintenir les câbles de signal 24 V à l’écart des signaux 110 V ou 230 V des relais, par exemple.

Si le variateur est raccordé à une thermistance, s’assurer que le câblage est blindé et renforcé/doublement isolé. Une tension d’alimentation de 24 V CC est recommandée.

À des fins de communication et pour les lignes de commande/contrôle, suivre la norme de protocole particulière.

## 7.5 Isolation galvanique

La norme PELV offre une protection grâce à une tension extrêmement basse. La protection contre l’électrocution est assurée lorsque l’alimentation électrique est de type PELV et que l’installation est réalisée selon les dispositions des réglementations locales et nationales concernant les alimentations PELV.

Toutes les bornes de commande et de relais 01-03 sont conformes à la PELV (Protective Extra Low Voltage).

L’isolation galvanique est obtenue en respectant les exigences en matière d’isolation renforcée avec les lignes de fuite et les distances correspondantes. Ces exigences sont décrites dans la norme EN 61800-5-1.

<span id="page-83"></span>

Les composants qui forment l’isolation électrique, conformément à l’, répondent également aux exigences en matière d’isolation renforcée avec les essais correspondants décrits dans EN 61800-5-1.

L’isolation galvanique PELV existe à 3 endroits (voir l’) :

Pour conserver l’isolation PELV, toutes les connexions réalisées sur les bornes de commande doivent être de type PELV, par exemple la thermistance doit être à isolation double/renforcée.

![](_img/p0083-05.png){width=684px}

**Illustration 42: Isolation galvanique**

- **1** Relais client

- **3** Alimentation (SMPS) pour carte de commande

- **2** Communication entre la carte de commande et la carte de puissance

- **a** Isolation galvanique fonctionnelle de l’interface de bus standard RS485

**AVERTISSEMENT**

##### RECOMMANDATIONS DE SÉCURITÉ

- Le non-respect de ces recommandations peut entraîner des blessures graves, voire mortelles.

- Avant tout contact avec les parties électriques, s’assurer que les autres entrées de tension, comme la répartition de la charge (connexion du bus CC) et le raccordement moteur en cas de sauvegarde cinétique, ont été déconnectées.

- Respecter le temps de décharge indiqué dans le _chapitre Sécurité_ du manuel d’utilisation.

## 7.6 Courant de fuite à la terre

Suivre les réglementations locales et nationales concernant la mise à la terre de protection de l’équipement en cas de courant de fuite > 3,5 mA. La technologie du variateur implique une commutation de fréquence élevée à des puissances importantes. Cela génère un courant de fuite dans la mise à la terre. Un courant de défaut dans le variateur au niveau des bornes de puissance de sortie peut contenir une composante CC pouvant charger les condensateurs du filtre et entraîner un courant à la terre transitoire. Le courant de fuite à la terre provient de plusieurs sources et dépend des différentes configurations du système, notamment :

- Filtrage RFI.

- Câbles moteur blindés.

- Longueur du câble moteur.

- Alimentation du variateur.

<span id="page-84"></span>

![](_img/p0084-02.png){width=450px}

![](_img/p0084-03.png){width=134px}

**Illustration 43: Influence de la longueur de câble et de la puissance sur le courant de fuite, Pa > Pb**

Le courant de fuite dépend également de la distorsion de la ligne.

![](_img/p0084-06.png){width=684px}

**Illustration 44: Influence de la distorsion de la ligne sur le courant de fuite**

La norme EN/CEI 61800-5-1 (norme produit pour les systèmes de variateur de puissance) exige une attention particulière si le courant de fuite dépasse 3,5 mA. Renforcer la mise à la terre avec les exigences suivantes en matière de protection par mise à la terre :

- Fil de mise à la terre (borne 95) d’au moins 10 mm<sup>2</sup> (8 AWG) de section.

- Deux fils de terre séparés respectant les consignes de dimensionnement.

Voir la norme EN/CEI 61800-5-1 pour plus d’informations.

<span id="page-85"></span>

## 7.7 Installation du moteur

### 7.7.1 Considérations relatives à l’installation du moteur

Pour choisir un variateur de fréquence, tenir compte des aspects suivants :

- **Limites de couple** : Lorsqu’un variateur de fréquence commande un moteur, les limites de couple peuvent être définies pour ce moteur. La sélection d’un variateur de fréquence avec un dimensionnement puissance apparent correspondant au courant ou à la puissance nominale du moteur garantit que la charge requise sera entraînée en toute fiabilité. Il faut néanmoins garder une réserve supplémentaire pour garantir une accélération sans à-coups de la charge et pour gérer les pics de charge occasionnels.

- **Courants nominaux** du variateur et du moteur. Le dimensionnement puissance n’est qu’une indication approximative.

- Corriger la **tension de fonctionnement** .

- S’assurer que le moteur résiste au **pic de tension maximal** sur les bornes du moteur.

- **Plage de vitesse requise** : Un fonctionnement au-dessus de la fréquence nominale d’alimentation du moteur (50 Hz ou 60 Hz) n’est possible qu’à puissance réduite. Un fonctionnement à basse fréquence et à couple élevé peut entraîner une surchauffe du moteur en raison d’un refroidissement insuffisant.

- **Déclassement** : Les moteurs synchrones nécessitent un déclassement, généralement 2 à 3 fois, car le facteur de puissance et donc le courant peuvent être élevés à basse fréquence.

- **Performance de surcharge** : Le variateur limite rapidement le courant à 150 % du courant total. Un moteur standard à vitesse fixe tolère ces surcharges.

- **Arrêt du moteur** : S’il est nécessaire d’arrêter le moteur rapidement, l’utilisation d’une résistance de freinage doit être envisagée (sélectionner les bornes de freinage sur le Variateurs de fréquence iC2-Micro) pour absorber l’énergie.

- Le **sens de rotation** lors du raccordement aux bornes de sortie du variateur de fréquence U-V-W est conforme aux spécifications des normes NEMA MG1 et CEI 60034-8. S’assurer que le sens de rotation est correct dans l’application finale afin d’éviter toute situation potentiellement dangereuse. Si un seul sens de rotation est requis, il est recommandé de paramétrer le variateur pour qu’il fonctionne uniquement dans le sens approprié.

Pour les principes de base de la protection de l’isolation du moteur et des paliers dans les systèmes de variateur de fréquence, voir <u>7.7.3 Isolation du moteur et 7.7.4 Courants de palier.</u>

### 7.7.2 Types de moteurs pris en charge

Les variateurs Variateurs de fréquence iC2-Micro sont compatibles avec :

- Moteurs asynchrones à induction CA.

- Moteurs synchrones à aimants permanents.

Les variateurs sont indépendants du moteur et peuvent être connectés à n’importe quelle marque de moteur. Pour savoir comment configurer les moteurs, se reporter au guide d’application.

Pour plus d’informations sur les types de moteur pris en charge, contacter Danfoss.

### 7.7.3 Isolation du moteur

En raison de la rapidité de commutation et des réflexions dans les câbles, les moteurs sont soumis à des contraintes de tension plus importantes dans les enroulements lorsqu’ils sont alimentés par des variateurs de fréquence plutôt que par une tension d’alimentation sinusoïdale.

Quelle que soit la fréquence, la sortie du variateur de fréquence est composée d’impulsions approximativement de la tension du bus CC du variateur avec un temps de montée court. La tension d’impulsion peut presque doubler aux bornes du moteur, en fonction des caractéristiques d’atténuation et de réflexion du câble moteur et des bornes. Cela sollicite l’isolation de l’enroulement du moteur et peut entraîner sa rupture, ce qui peut provoquer des étincelles.

<span id="page-86"></span>

En fonction de la tension et de la longueur du câble, un filtre ou une isolation renforcée du moteur est nécessaire.

### 7.7.4 Courants de palier

Les variateurs de fréquence peuvent provoquer des tensions en mode commun qui induisent des tensions entre les roulements du moteur, entraînant un flux de courant à travers ceux-ci. Pour protéger contre les courants de palier, utiliser des filtres sinus ou des filtres de mode commun.

De par leur principe de fonctionnement, les variateurs de fréquence occasionnent une série d’effets secondaires indésirables :

- Contrainte d’isolation de l’enroulement du moteur

- Contrainte de paliers

- Bruit de commutation acoustique dans le moteur

- Interférences électromagnétiques

Dans la plupart des applications, ces effets sont acceptables, mais il faut parfois les atténuer. Pour atténuer ces effets, des filtres sont

installés à la sortie des variateurs. Les filtres les plus connus sont les filtres dU/dt, les filtres sinus et les filtres de mode commun.

La fréquence de commutation rapide de la tension de sortie du variateur de fréquence associée à la tension inhérente au mode commun produite par le variateur de fréquence entraîne une tension dans l’arbre. Les asymétries du moteur ou l’utilisation de câbles de moteur asymétriques, en particulier dans les applications haute puissance où le courant du moteur dépasse 100-200 A, peuvent également entraîner une tension dans l’arbre.

**Tableau 53: Atténuation des effets du courant de palier avec des filtres**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Type de filtre</strong></th><th></th></tr>
<tr><td>Filtres dU/dt</td><td>Les filtres dU/dt réduisent la vitesse de rotation des impulsions de tension à la sortie du variateur à des vitesses généralement inférieures à 500 V/μs. Cela réduit la contrainte de l’isolation de l’enroulement du moteur. La forme de la tension reste à modulation d’impulsions en durée. Les filtres dU/dt en option protègent également le système d’isolation du moteur et réduisent les courants de palier.</td></tr>
<tr><td>Filtres sinus</td><td>Un filtre sinus réduit les courants de palier et les réflexions de tension, ainsi que le bruit du moteur. En cas d’utilisation d’un transformateur de sortie, le filtre sinus élimine les composants haute fréquence susceptibles de solliciter le transformateur. Le filtre sinus permet également d’utiliser des câbles moteur beaucoup plus longs.</td></tr>
<tr><td>Filtres de mode commun</td><td>Les filtres de mode commun réduisent les courants de mode commun haute fréquence entre le variateur de fré-quence et le moteur. Les filtres haute fréquence de mode commun sont une bonne solution pour réduire les contraintes des courants de palier, mais l’utilisation de tels filtres n’élimine pas la nécessité d’une installation conforme CEM.</td></tr>
</table>
</div>

### 7.7.5 Protection thermique du moteur

Pendant le fonctionnement, le moteur raccordé au variateur peut être contrôlé pour éviter toute surchauffe.

En fonction de la criticité de la surchauffe, différentes modalités de surveillance peuvent être utilisées :

- Surveillance thermique électronique intégrée du moteur

- Sondes raccordées en externe (PTC selon la norme DIN 44081)

##### Fonction de relais thermique électronique

La fonction de relais thermique électronique (ETR) protège le moteur contre la surcharge thermique sans raccorder de dispositif externe en estimant la température du moteur en fonction de la charge actuelle et du temps.

La fonction ETR répond aux exigences pertinentes de la norme UL 61800-5-1, y compris l’exigence de conservation de la mémoire thermique, et garantit un niveau de protection de classe 20.

<span id="page-87"></span>

ETR est une caractéristique électronique qui simule un relais bimétallique en s’appuyant sur des mesures internes. La courbe caractéristique est indiquée sur l’.

![](_img/p0087-03.png){width=684px}

**Illustration 45: ETR**

L’axe des abscisses indique le rapport entre Imoteur et Imoteur nominal. L’axe des ordonnées représente le temps en secondes avant que l’ETR ne se déclenche et arrête le variateur. Ces courbes montrent la vitesse nominale caractéristique à deux fois la vitesse nominale et à 0,2 fois la vitesse nominale. À vitesse plus faible, l’ETR se déclenche à une chaleur inférieure en raison du refroidissement moindre du moteur. De cette façon, le moteur est protégé contre les surchauffes même à une vitesse faible. La caractéristique ETR calcule la température du moteur en fonction du courant et de la vitesse réels. La température calculée est visible en tant que paramètre d’affichage dans le paramètre P 4.1.5 Charge thermique du moteur.

##### Capteurs connectés en externe

La surveillance peut être effectuée à l’aide d’une entrée analogique ou d’entrées numériques sur la carte d’E/S ou avec des options d’extension fonctionnelle. Les capteurs doivent être à double isolation ou avoir une isolation renforcée entre le moteur et la commande du variateur.

L’entrée analogique permet de mesurer la température à l’aide de capteurs externes.

L’utilisation d’une entrée digitale permet de surveiller avec un capteur PTC. Le PTC doit être connecté à 24 V CC à l’entrée digitale.

Pour plus d’informations sur la configuration des fonctionnalités, se reporter au guide d’application.

## 7.8 Conditions de fonctionnement extrêmes

#### Court-circuit (phase moteur-phase)

Une mesure de courant effectuée sur chacune des trois phases moteur ou sur le bus CC protège le variateur contre les courts-circuits. Un court-circuit entre deux phases de sortie entraîne un surcourant dans le variateur. Le variateur est désactivé individuellement lorsque le courant de court-circuit dépasse la valeur autorisée (défaut 16, court-circuit).

#### Commutation sur la sortie

Les commutations sur la sortie entre le moteur et le variateur sont possibles sans limitation et ne risquent pas d’endommager le variateur. Des messages d’erreur peuvent cependant apparaître.

#### Surtension générée par le moteur

La tension sur le bus CC augmente lorsque le moteur fait office de générateur. Ceci se produit dans deux cas :

- La charge entraîne le moteur (à la fréquence de sortie constante générée par le variateur).

- Lors de la décélération (rampe descendante), si le moment d’inertie est élevé, le frottement est faible et le temps de rampe de décélération est trop court pour que l’énergie se dissipe sous forme de perte du variateur, du moteur et de l’installation.

<span id="page-88"></span>

- Un réglage incorrect de la compensation du glissement risque d’entraîner une tension trop élevée sur le bus CC.

L’unité de commande peut tenter de corriger la rampe dans la mesure du possible (paramètre P 2.3.1 Activation du contrôleur de surtension). Le variateur s’arrête afin de protéger les transistors et les condensateurs du bus CC quand un certain niveau de tension est atteint.

Pour sélectionner la méthode utilisée pour contrôler le niveau de tension du bus CC, voir le paramètre P 2.3.1 Activation du contrôleur de surtension, le paramètre P 3.2.1 Activation du hacheur de freinage et le paramètre P 4.4.2.1 Activation du frein CA.

#### Chute de tension réseau

Lors d’une chute de tension réseau, le variateur continue de fonctionner jusqu’à ce que la tension du bus CC chute en dessous du seuil d’arrêt minimal, à savoir :

- 180 V pour 1x100-120 V.

- 180 V pour 1x200-240 V.

- 202 V pour 3x200-240 V.

- 314 V pour 3x380-480 V.

La tension réseau disponible avant la panne et la charge du moteur déterminent le temps qui s’écoule avant l’arrêt en roue libre de l’onduleur.

#### Surcharge statique en mode VVC+

Lorsque le variateur est surchargé, la limite de couple du paramètre P 5.10.1 Limite du couple moteur/paramètre P 5.10.2 Limite de couple régénérateur est atteinte, l’unité de commande réduit la fréquence de sortie pour réduire la charge.

En cas de surcharge extrême, un surcourant peut se produire et faire disjoncter le variateur après 5 à 10 secondes environ.

Le fonctionnement dans la limite de couple est restreint dans le temps (0 à 60 s) et défini au paramètre P 5.10.6 Retard d’arrêt à la limite de couple.

#### Limite de couple

La limite de couple permet de protéger le moteur de toute surcharge indépendante de la vitesse. La limite de couple est contrôlée par le paramètre P 5.10.1 Limite couple moteur et le paramètre P 5.10.2 Limite de couple régénérateur. Le paramètre P 5.10.6 Retard d’arrêt à la limite de couple contrôle le temps avant que l’avertissement de limite de couple ne se déclenche.

#### Limite de courant

Le paramètre P 2.7.1 Limite de courant de sortie % commande la limite de courant et le paramètre P 2.7.5 Retard d’arrêt à la limite de courant commande le temps avant que l’avertissement de limite de courant ne se déclenche.

#### Vitesse limite minimale

Le paramètre P 5.8.3 Vitesse moteur limite basse [Hz] définit la fréquence de sortie minimale que le variateur peut fournir.

#### Vitesse limite maximale

Le paramètre P 5.8.2 Vitesse moteur limite haute [Hz] ou le paramètre P 2.3.14 Fréquence de sortie max. définit la fréquence de sortie maximale que le variateur peut fournir.

<span id="page-89"></span>

## 7.9 Câble de puissance

### 7.9.1 Considérations relatives aux câbles de puissance

Lors de la sélection des câbles de puissance, tenir compte des éléments suivants :

- L’ensemble du câblage doit être conforme aux réglementations nationales et locales en matière de sections de câble et de température ambiante.

- Les variateurs sont conçus pour être utilisés avec des câbles en cuivre nominaux à 70 °C (158 °F). Sauf indication contraire, la température ambiante du variateur correspond à la valeur nominale du câble.

- Les conducteurs en aluminium sont déconseillés. En cas d’utilisation de conducteurs en aluminium, s’assurer que leur surface est propre et que l’oxydation est éliminée et scellée par une graisse neutre sans acide avant de raccorder le conducteur. Resserrer la vis du bornier au bout de 2 jours du fait de la souplesse de l’aluminium. Il est essentiel de maintenir la connexion étanche aux gaz sous peine de nouvelle oxydation de la surface en aluminium.

- Des cosses de câble sont nécessaires pour le fil PE.

   - ¢ Pour MA01c-MA02c, la cosse de câble recommandée pour le fil PE est JST 8-4 (langue annulaire des bornes sans soudure).

Pour plus de détails sur le dimensionnement du connecteur d’alimentation, voir 4.4 <u>Connecteurs d’alimentation. Les dimensions</u> s’appliquent aux câbles pleins et toronnés.

### 7.9.2 Exigences de couple

Les connexions doivent être serrées au couple correct, voir le tableau suivant.

**Tableau 54: Exigences de couple**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Taille du boîtier de protection</strong></th><th><strong>Réseau et moteur [Nm (po-lb)]</strong></th><th><strong>Connexion CC [Nm (po-lb)]</strong></th><th><strong>Frein [Nm (po-lb)]</strong></th><th><strong>Relais client [Nm (po-lb)]</strong></th><th><strong>Connexion de mise à la terre [Nm (po-lb)]</strong></th></tr>
<tr><td>MA01c</td><td>0,7 (6,2)</td><td>0,7 (6,2)</td><td>–</td><td>0,5 (4,4)</td><td>1,5 (13,3)</td></tr>
<tr><td>MA02c</td><td>0,7 (6,2)</td><td>0,7 (6,2)</td><td>–</td><td>0,5 (4,4)</td><td>1,5 (13,3)</td></tr>
<tr><td>MA01a</td><td>0,7 (6,2)</td><td>Réceptacles droits</td><td>–</td><td>0,5 (4,4)</td><td>1,5 (13,3)</td></tr>
<tr><td>MA02a</td><td>0,7 (6,2)</td><td>Réceptacles droits</td><td>–</td><td>0,5 (4,4)</td><td>1,5 (13,3)</td></tr>
<tr><td>MA03a</td><td>0,7 (6,2)</td><td>Réceptacles droits</td><td>–</td><td>0,5 (4,4)</td><td>1,5 (13,3)</td></tr>
<tr><td>MA04a</td><td>1,2 (10,6)</td><td>1,2 (10,6)</td><td>1,2 (10,6)</td><td>0,5 (4,4)</td><td>2,0 (17,7)</td></tr>
<tr><td>MA05a</td><td>1,2 (10,6)</td><td>1,2 (10,6)</td><td>1,2 (10,6)</td><td>0,5 (4,4)</td><td>2,0 (17,7)</td></tr>
</table>
</div>

## 7.10 Installation électrique

### 7.10.1 Raccordement réseau, moteur et mise à la terre

Le raccordement réseau, moteur et mise à la terre pour les variateurs monophasés et triphasés est illustré dans l’ et l’. Les configurations réelles peuvent varier selon les types d’unités et les équipements optionnels.

**REMARQUE**

Sur les moteurs sans isolation de phase, papier ou autre renforcement d’isolation convenant à un fonctionnement avec alimentation de tension, utiliser un filtre sinus à la sortie du variateur.

<span id="page-90"></span>

![](_img/p0090-02.png){width=684px}

**Illustration 46: Raccordement réseau, moteur et mise à la terre pour les unités monophasées (exemple : MA02c)**

![](_img/p0090-04.png){width=706px}

<span id="page-91"></span>

![](_img/p0091-02.png){width=684px}

**Illustration 47: Raccordement réseau, moteur et mise à la terre des unités triphasées (exemple de MA02a)**

![](_img/p0091-04.png){width=706px}

### 7.10.2 Raccordement du moteur

![](_img/p0091-06.png){width=122px}

**AVERTISSEMENT**

##### TENSION INDUITE

La tension induite des câbles moteur de sortie acheminés ensemble peut charger les condensateurs de l’équipement, même lorsque l’équipement est hors tension et verrouillé/étiqueté. Le fait de ne pas acheminer les câbles moteur de sortie séparément ou de ne pas utiliser de câbles blindés peut entraîner la mort ou des blessures graves.

l Acheminer séparément les câbles moteur de sortie ou utiliser des câbles blindés. l Verrouiller/étiqueter tous les variateurs en même temps.

- Respecter les réglementations locales et nationales pour les tailles de câble. Pour les sections de câble maximales, voir le 4.4 <u>Connecteurs d’alimentation.</u>

- Respecter les exigences de câblage spécifiées par le fabricant du moteur.

- Des caches amovibles pour câbles moteur ou des panneaux d’accès sont prévus en bas des unités IP21/de type 1.

- Ne pas câbler un dispositif de démarrage ou à pôles commutables (p. ex. un moteur Dahlander ou un moteur à bagues à induction) entre le variateur et le moteur.

### 7.10.3 Raccordement au réseau CA

- Dimensionner les câbles en fonction du courant d’entrée du variateur. Pour les sections de câble maximales, voir <u>4.4 Connecteurs d’alimentation.</u>

<span id="page-92"></span>

- Respecter les réglementations locales et nationales pour les tailles de câble.

   **1.** Brancher les câbles de puissance d’entrée CA aux bornes N et L pour les unités monophasées ou aux bornes L1, L2 et L3 pour les unités triphasées, comme indiqué dans l’ (voir <u>7.10.1 Raccordement réseau, moteur et mise à la terre</u> pour en savoir plus).

L1/L L2 L3/N 3 200–240 V AC   / 3 380–480 V AC L1/L L2 L3/N

1 100–120 V AC   / 1 200–240 V AC

**Illustration 48: Raccordements des câbles monophasés et triphasés**

**2.** En fonction de la configuration de l’équipement, relier la puissance d’entrée aux bornes d’entrée réseau ou à un sectionneur d’entrée.

**3.** Relier le câble à la terre conformément aux instructions de mise à la terre, voir 7.4.2 <u>Câbles de puissance et mise à la terre.</u>

### 7.10.4 Types de bornes de commande

![](_img/p0092-10.png){width=684px}

**Illustration 49: Numéros et emplacements des bornes de commande**

![](_img/p0092-12.png){width=706px}

**Tableau 55: Descriptions des bornes**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Borne</strong></th><th><strong>Paramètre</strong></th><th><strong>Réglage par défaut</strong></th><th><strong>Description</strong></th></tr>
<tr><td colspan="4"><strong>E/S digitales, E/S impulsions</strong></td></tr>
<tr><td>12</td><td>–</td><td>+24 V CC</td><td>Tension d’alimentation 24 V CC. Le courant maximum de sortie est 100 mA.</td></tr>
<tr><td>13</td><td>Paramètre P 9.4.1.2 E.digit.born.13</td><td>[8] Démarrage</td><td>Entrée digitale.</td></tr>
<tr><td>14</td><td>Paramètre P 9.4.1.3 E.digit.born.14</td><td>[10] Inversion</td><td>Entrée digitale.</td></tr>
<tr><td rowspan="3">15</td><td>Paramètre P 9.4.1.4 E.digit.born.15</td><td>[1] Reset</td><td rowspan="3">Peut être sélectionné pour une entrée ou une sortie digitale, ou une sortie impulsions. Le réglage par défaut est entrée digitale.</td></tr>
<tr><td>Paramètre P 9.4.2.2 S.digit.born.15</td><td>[0] Inactif</td></tr>
<tr><td>Paramètre P9.4.5.1 Sortie impulsions born.15</td><td>[0] Inactif</td></tr>
<tr><td>17</td><td>Paramètre P 9.4.1.5 E.digit.born.17</td><td>[14] Jogging</td><td>Entrée digitale.</td></tr>
</table>
</div>

<span id="page-93"></span>

**Tableau 55: Descriptions des bornes** (suite)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Borne</strong></th><th><strong>Paramètre</strong></th><th><strong>Réglage par défaut</strong></th><th><strong>Description</strong></th></tr>
<tr><td>18</td><td>Paramètre P 9.4.1.6 E.digit.born.18</td><td>[0] Inactif</td><td>Entrée digitale, peut également être utilisée pour l’entrée impulsions.</td></tr>
<tr><td>20</td><td>–</td><td>–</td><td>Commune aux entrées digitales et analogiques.</td></tr>
<tr><td colspan="4"><strong>Entrées/sorties analogiques</strong></td></tr>
<tr><td>31</td><td>Paramètre P 9.5.1.1 Mode borne 31</td><td>[0] 0-20 mA</td><td>Sortie analogique programmable. Le signal analogique est de 0-20 mA ou 4-20 mA à un maximum de 500 Ω.</td></tr>
<tr><td>32</td><td>–</td><td>+10 V CC</td><td>Tension d’alimentation analogique de 10 V CC. Un maxi-mum de 25 mA est généralement utilisé pour un potentio-mètre ou une thermistance.</td></tr>
<tr><td>33</td><td>Paramètre P 9.5.2.1 Mode borne 33</td><td>[1] Mode tension</td><td>Entrée analogique. Sélection possible entre mode tension ou courant.</td></tr>
<tr><td>34</td><td>Paramètre P 9.5.3.1 Mode borne 34</td><td>[1] Mode tension</td><td>Entrée analogique. Sélection possible entre mode tension ou courant.</td></tr>
<tr><td>35</td><td>–</td><td>–</td><td>Commune aux entrées digitales et analogiques.</td></tr>
<tr><td colspan="4"><strong>Communication série</strong></td></tr>
<tr><td>61</td><td>–</td><td>–</td><td>Commune pour l’interface RS485.</td></tr>
<tr><td>68 (+)</td><td>Groupe de paramètres G10.1 Réglages port FC</td><td>–</td><td rowspan="2">Interface RS485. Un commutateur est fourni pour la résis-tance de la terminaison.</td></tr>
<tr><td>69 (-)</td><td>Groupe de paramètres G10.1 Réglages port FC</td><td>–</td></tr>
<tr><td colspan="4"><strong>Relais</strong></td></tr>
<tr><td>01, 02, 03</td><td>Paramètre P 9.4.3.1 Fonction relais</td><td>[9] Défaut</td><td>Sortie relais forme C. Ces relais se trouvent à différents em-placements en fonction de la configuration du variateur<br>et de sa taille. Utilisable pour une tension CA ou CC et des charges résistives ou inductives.</td></tr>
</table>
</div>

### 7.10.5 Tailles des fils de commande et longueurs de dénudage

Les connexions s’effectuent en enfonçant un fil solide dans le connecteur. En cas d’utilisation d’un fil flexible (multiconducteur), il est recommandé d’utiliser des embouts. Lorsqu’un fil flexible est utilisé sans embout, le connecteur est poussé à l’aide d’un petit tournevis, comme indiqué sur l’. La taille maximale du tournevis est de 3 mm.

<span id="page-94"></span>

![](_img/p0094-02.png){width=706px}

*Illustration 50: Insertion des fils dans le connecteur*

**Tableau 56: Dimensionnement des câbles pour la borne d’E/S**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Type de câble</strong></th><th><strong>Section [mm<sup>2</sup> (AWG)]</strong></th><th><strong>Longueur de dénudage A [mm (po)]</strong></th></tr>
<tr><td>Solide</td><td>0,2-1,5 (24-16)</td><td>8,5-9,5 (0,33-0,37)</td></tr>
<tr><td>Souple avec embout</td><td>0,2-1,5 (24-16)</td><td>8,5-9,5 (0,33-0,37)</td></tr>
</table>
</div>

**Tableau 57: Dimensionnement des câbles pour la borne RS485**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Type de câble</strong></th><th><strong>Section [mm<sup>2</sup> (AWG)]</strong></th><th><strong>Longueur de dénudage A [mm (po)]</strong></th></tr>
<tr><td>Solide</td><td>0,25-1,5 (24-16)</td><td>5-6 (0,20-0,24)</td></tr>
<tr><td>Souple avec embout</td><td>0,25-1,5 (24-16)</td><td>5-6 (0,20-0,24)</td></tr>
</table>
</div>

### 7.10.6 Raccordement du blindage de câble

Le blindage de câble doit être parfaitement en contact avec la bride CEM sur la plaque CEM. L’isolation du câble doit être enlevée et le blindage de câble doit être dégagé sur toute la longueur. Éviter les queues de cochon.

<span id="page-95"></span>

![](_img/p0095-02.png){width=684px}

**Illustration 51: Raccordement correct du blindage de câble**

La méthode privilégiée consiste à sécuriser les câbles de communication série et de commande avec des étriers de blindage à chaque extrémité pour garantir le meilleur contact de câble haute fréquence possible.

Si le potentiel de la terre entre le variateur et le PLC est différent, du bruit électrique peut perturber l’ensemble du système. Remédier à ce problème en installant un câble d’égalisation aussi près que possible du câble de commande. Section de câble minimum : 16 mm<sup>2</sup> (6 AWG).

![](_img/p0095-06.png){width=684px}

*Illustration 52: Étriers de blindage à chaque extrémité*

![](_img/p0095-07.png){width=689px}

**Illustration 53: Raccordement par un condensateur 100 nF**

Pour éviter les parasites CEM sur la communication série, la borne 61 est mise à la terre via une liaison RC interne. Utiliser des câbles à paires torsadées afin de réduire l’interférence entre les conducteurs. La méthode recommandée est montrée à l’.

<span id="page-96"></span>

![](_img/p0096-02.png){width=684px}

**Illustration 54: Câbles à paire torsadée**

![](_img/p0096-04.png){width=706px}

![](_img/p0096-05.png){width=684px}

**Illustration 55: Câbles à paire torsadée sans borne 61**

![](_img/p0096-07.png){width=706px}

### 7.10.7 Répartition de la charge/frein

**Tableau 58: Bornes de raccordement**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Répartition de la charge</td><td>-UDC et +UDC/+BR</td></tr>
<tr><td>Freinage</td><td>-BR et +UDC/+BR</td></tr>
</table>
</div>

- Pour les variateurs MA01a, MA02a et MA03a, câble avec connecteur recommandé (Réceptacles et languettes FASTON totalement isolés Ultra-Pod, 521366-2, TE Connectivity).

- Pour les autres tailles de boîtier, raccorder les câbles sur la borne correspondante et serrer. Pour connaître le couple de serrage maximal requis, voir à l’arrière du cache du bornier.

![](_img/p0096-13.png){width=706px}

![](_img/p0096-14.png){width=684px}

![](_img/p0096-15.png){width=355px}

*Illustration 56: Câblage du connecteur de répartition de la charge et du frein*

<span id="page-97"></span>

![](_img/p0097-01.png){width=706px}

**Illustration 57: Connexion à la répartition de la charge et au frein**

**REMARQUE**

##### FONCTION DE FREIN DE MA02A

Pour MA02a, seuls les variateurs 3x200-240 V et 3x380-480 V sont pourvus d’une fonction de frein.

- Ne pas raccorder le câble du frein aux variateurs MA02a 1x200-240 V.

![](_img/p0097-07.png){width=684px}

**Illustration 58: Fonction de frein de MA02a (3 x 380-480 V)**

<span id="page-98"></span>
