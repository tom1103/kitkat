# 5 Intégration du système

## 5.1 Conditions ambiantes de fonctionnement

### 5.1.1 Humidité

Même si le variateur de fréquence peut fonctionner convenablement à une humidité relative élevée (jusqu'à une humidité relative de 95 %), la condensation doit toujours être évitée. Il existe un risque spécifique de condensation quand le variateur de fréquence est plus froid que l'air ambiant humide. L'humidité contenue dans l'air peut se condenser sur les composants électroniques et provoquer des courts-circuits. De la condensation se dépose sur les unités non alimentées. Il est conseillé d'installer un élément thermique dans l'armoire lorsqu'il existe un risque de condensation lié aux conditions ambiantes. Éviter toute installation dans des endroits exposés au gel.

Sinon, le fait d'exploiter le variateur de fréquence en mode veille (avec le dispositif relié au secteur) peut aider à réduire le risque de condensation. Vérifier cependant si la dissipation de puissance est suffisante pour garder les circuits du variateur de fréquence secs.

### 5.1.2 Température

Les limites de température ambiante minimale et maximale sont spécifiées pour tous les variateurs de fréquence. Le fait d'éviter des températures ambiantes extrêmes prolonge la durée de vie de l'équipement et maximise la fiabilité du système global. Respecter les recommandations répertoriées pour une performance et une longévité optimales de l'équipement.

- Même si les variateurs de fréquence peuvent fonctionner à des températures pouvant descendre jusqu'à -10 °C, le fonctionnement correct à charge nominale est garanti à 0 °C ou plus uniquement.

- Ne pas dépasser la limite de température maximale.

- La durée de vie des composants électroniques baisse de 50 % tous les 10 °C lorsqu'ils sont utilisés au-dessus de leur température de conception.

- Même les dispositifs présentant des niveaux de protection IP54, IP55 ou IP66 doivent être utilisés dans les plages de température ambiante spécifiées.

- Une climatisation supplémentaire de l'armoire ou du site d'installation peut s'avérer nécessaire.

### 5.1.3 Température et refroidissement

Des ventilateurs sont intégrés aux variateurs de fréquence afin de garantir un refroidissement optimal. Le ventilateur principal force le débit d'air le long des ailettes de refroidissement du dissipateur de chaleur, ce qui garantit le refroidissement de l'air interne. Certaines tailles de puissance comportent un petit ventilateur secondaire près de la carte de commande, ce qui garantit la circulation de l'air interne afin d'éviter les points chauds. Le ventilateur principal est contrôlé par la température interne du variateur de fréquence et la vitesse augmente progressivement avec la température, réduisant le bruit et la consommation d'énergie lorsque les besoins sont faibles et garantissant un refroidissement maximal en cas de besoin. Le contrôle du ventilateur peut être adapté via le par. 14-52 Contrôle ventil pour s'adapter à toutes les applications, mais aussi pour une protection contre les effets negatifs du refroidissement dans des conditions très froides. En cas de surtempérature à l'intérieur du variateur de fréquence, il déclasse la fréquence de commutation et le modèle (voir le chapitre 5.1.4 Déclassement manuel pour plus d'informations).

Les limites de température ambiante minimale et maximale sont spécifiées pour tous les variateurs de fréquence. Le fait d'éviter des températures ambiantes extrêmes prolonge la durée de vie des variateurs de fréquence et maximise la fiabilité du système global. Respecter les recommandations répertoriées pour une performance et une longévité optimales de l'équipement.

- Même si les variateurs de fréquence peuvent fonctionner à des températures jusqu'à -10 °C, un fonctionnement correct à charge nominale est garanti uniquement à 0 °C ou plus.

- Ne pas dépasser la limite de température maximale.

- Ne pas dépasser la température moyenne sur 24 h maximum. (La température moyenne sur 24 h correspond à la température ambiante max. moins 5 °C. Exemple : la température max. est de 50 °C et la température moyenne maximum sur 24 h de 45 °C)

- Respecter les conditions d'espace libre minimum en haut et en bas (chapitre 8.2.1.1 Dégagement).

<span id="page-51"></span>

- En règle générale, la durée de vie des composants électroniques baisse de 50 % tous les 10 ºC lorsqu'ils sont utilisés à une température supérieure à la température de conception.

- Même les dispositifs présentant des niveaux de protection élevés doivent être conformes aux plages de température ambiante spécifiées.

- Une climatisation supplémentaire de l'armoire ou du site d'installation peut s'avérer nécessaire.

### 5.1.4 Déclassement manuel

Envisager le déclassement dans l'une des conditions suivantes.

- Fonctionnement au-dessus de 1 000 m (faible pression atmosphérique)

- Fonctionnement à basse fréquence

- Câbles moteur longs

- Câbles présentant une section large

- Température ambiante élevée

Pour plus d'informations, se reporter au

#### 5.1.4.2 Déclassement pour basse pression atmosphérique

La capacité de refroidissement de l'air est amoindrie en cas de faible pression atmosphérique.

Au-dessous de 1 000 m, aucun déclassement n'est nécessaire, mais au-dessus de 1 000 m, la température ambiante (TAMB) ou le courant de sortie maximal (Isortie) doit être déclassé conformément à l'Illustration 5.1.

![](_img/p0051-17.png){width=275px}

**Illustration 5.1 Déclassement du courant de sortie en fonction de l'altitude à TAMB, MAX pour les châssis de tailles A, B et C. À des altitudes supérieures à 2 000 m, contacter Danfoss au sujet de la norme PELV.**

chapitre 6.2.6 Déclassement pour température ambiante.

#### 5.1.4.1 Déclassement pour fonctionnement à faible vitesse

Lorsqu'un moteur est raccordé à un variateur de fréquence, il est nécessaire de vérifier que son refroidissement est adapté.

Le niveau de chauffe dépend de la charge sur le moteur ainsi que de la vitesse et de la durée de fonctionnement.

##### Applications de couple constant (mode CT)

Un problème peut survenir à faible vitesse de rotation dans des applications de couple constant. Dans une application de couple constant, un moteur peut surchauffer à des vitesses faibles en raison du peu d'air de refroidissement venant du ventilateur intégré au moteur. Si le moteur doit fonctionner en continu à une vitesse de rotation inférieure à la moitié de la vitesse nominale, il convient donc de lui apporter un supplément d'air de refroidissement (ou d'utiliser un moteur conçu pour ce type de fonctionnement).

Une autre solution consiste à réduire le degré de charge du moteur en sélectionnant un moteur plus grand. Cependant, la conception du variateur de fréquence impose des limites quant à la taille du moteur.

Une autre solution consiste à diminuer la température ambiante à haute altitude et donc à garantir un courant de sortie de 100 %. Voici un exemple de lecture du graphique : la situation à 2 000 m est élaborée pour un protection de type B avec TAMB, MAX = 50° C. À une température de 45°C (TAMB, MAX - 3,3 K), 91 % du courant de sortie nominal est disponible. À une température de 41,7 °C, 100 % du courant de sortie nominal est disponible.

![](_img/p0051-27.png){width=302px}

**Illustration 5.2 Déclassement du courant de sortie en fonction de l'altitude à TAMB, MAX pour les protections de types D3h.**

##### Applications de couple variable (quadratique) (VT)

Dans les applications VT telles que pompes centrifuges et ventilateurs, lorsque le couple est proportionnel au carré de la vitesse et la puissance est proportionnelle au cube de la vitesse, il n'y a pas besoin de refroidissement ou de déclassement du moteur.

<span id="page-52"></span>

### 5.1.5 Bruit acoustique

Le bruit acoustique du variateur de fréquence provient de 3 sources

- Bobines du circuit intermédiaire CC

- Filtre RFI obstrué

- Ventil. int.

Se reporter au chapitre 6.2.9 Bruit acoustique pour obtenir les données sur le bruit acoustique.

### 5.1.6 Vibrations et chocs

Le variateur de fréquence est testé selon la procédure basée sur les normes CEI 68-2-6/34/35 et 36. Ces tests soumettent l'appareil à des forces de 0,7 g, dans la plage de 18 à 1 000 Hz de façon aléatoire, dans 3 directions, pendant 2 heures. Tous les variateurs de fréquence Danfoss répondent aux spécifications correspondant à ces conditions lorsque l'appareil est à montage mural ou au sol, mais aussi lorsqu'il est monté dans les panneaux fixes au mur ou au sol.

### 5.1.7 Atmosphères agressives

#### 5.1.7.1 Gaz

Les gaz agressifs, tels que le sulfure d'hydrogène, le chlore ou l'ammoniaque, peuvent endommager les composants électriques et mécaniques du variateur de fréquence. La contamination de l'air de refroidissement peut également entraîner la décomposition graduelle des pistes de cartes de circuit imprimé et les joints de porte. Des contaminants agressifs sont souvent présents dans les stations d'épuration des eaux usées ou les piscines. Un signe clair d'atmosphère agressive est la corrosion du cuivre.

Dans des atmosphères explosives, les protections IP restreintes sont recommandées avec les cartes de circuit imprimé à revêtement conforme. Voir le Tableau 5.1 pour connaître les valeurs des revêtements conformes.

**AVIS!**

**Le variateur de fréquence est livré en standard avec un revêtement de classe 3C2. Le revêtement de classe 3C3 est disponible à la demande.**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="3"><strong>Type de gaz</strong></th><th rowspan="3"><strong>Unité</strong></th><th colspan="5"><strong>Classe</strong></th></tr>
<tr><td><strong>3C1</strong></td><td colspan="2"><strong>3C2</strong></td><td colspan="2"><strong>3C3</strong></td></tr>
<tr><td></td><td><strong>Valeur moyenne</strong></td><td><strong>Valeur max.</strong></td><td><strong>Valeur moyenne</strong></td><td><strong>Valeur max.</strong></td></tr>
<tr><td>Sel marin</td><td>n/a</td><td>Aucun</td><td colspan="2">Brouillard salin</td><td colspan="2">Brouillard salin</td></tr>
<tr><td>Oxydes de soufre</td><td>mg/m<sup>3</sup></td><td>0,1</td><td>0,3</td><td>1,0</td><td>5,0</td><td>10</td></tr>
<tr><td>Sulfure d'hydrogène</td><td>mg/m<sup>3</sup></td><td>0,01</td><td>0,1</td><td>0,5</td><td>3,0</td><td>10</td></tr>
<tr><td>Chlore</td><td>mg/m<sup>3</sup></td><td>0,01</td><td>0,1</td><td>0,03</td><td>0,3</td><td>1,0</td></tr>
<tr><td>Chlorure d'hydrogène</td><td>mg/m<sup>3</sup></td><td>0,01</td><td>0,1</td><td>0,5</td><td>1,0</td><td>5,0</td></tr>
<tr><td>Fluorure d'hydrogène</td><td>mg/m<sup>3</sup></td><td>0,003</td><td>0,01</td><td>0,03</td><td>0,1</td><td>3,0</td></tr>
<tr><td>Ammoniaque</td><td>mg/m<sup>3</sup></td><td>0,3</td><td>1,0</td><td>3,0</td><td>10</td><td>35</td></tr>
<tr><td>Ozone</td><td>mg/m<sup>3</sup></td><td>0,01</td><td>0,05</td><td>0,1</td><td>0,1</td><td>0,3</td></tr>
<tr><td>Azote</td><td>mg/m<sup>3</sup></td><td>0,1</td><td>0,5</td><td>1,0</td><td>3,0</td><td>9,0</td></tr>
</table>
</div>

**Tableau 5.1 Classes des revêtements conformes**

Les valeurs maximales sont des valeurs de crête transitoires qui ne doivent pas dépasser 30 minutes par jour.

<span id="page-53"></span>

#### 5.1.7.2 Exposition à la poussière

L'installation de variateurs de fréquence dans des environnements fortement exposés à la poussière est souvent inévitable. La poussière affecte les unités montées au mur ou sur châssis avec un niveau de protection IP55 ou IP66 mais aussi les dispositifs à montage en armoire présentant un niveau de protection IP21 ou IP20. Les trois aspects décrits ci-dessous doivent être pris en compte quand des variateurs de fréquence sont installés dans ces environnements.

##### Refroidissement réduit

La poussière se dépose sur la surface du dispositif et à l'intérieur, sur les cartes de circuit imprimé et les composants électroniques. Ces dépôts agissent comme des couches isolantes et gênent le transfert de chaleur dans l'air ambiant, réduisant la capacité de refroidissement. Les composants deviennent plus chauds. Les composants électroniques vieillissent prématurément et la durée de vie de l'unité diminue. Les dépôts de poussière sur le radiateur au dos de l'unité réduisent également la durée de vie de cette dernière.

##### Ventilateurs de refroidissement

Le débit d'air de refroidissement de l'unité est produit par des ventilateurs, qui sont généralement situés au dos du dispositif. Les rotors de ventilateur disposent de petits roulements dans lesquels la poussière peut pénétrer et agir comme un abrasif. Cela entraîne un endommagement des paliers et une panne du ventilateur.

##### Filtres

Les variateurs de fréquence haute puissance sont équipés de ventilateurs de refroidissement qui expulsent l'air chaud situé à l'intérieur du dispositif. Au-dessus d'une certaine dimension, ces ventilateurs sont équipés de tapis de filtre. Ces filtres peut rapidement se boucher s'ils sont utilisés dans des environnements très poussiéreux. Des mesures de prévention sont nécessaires dans ces conditions.

##### Maintenance périodique

Dans les conditions décrites ci-dessus, il est recommandé de nettoyer le variateur de fréquence pendant la maintenance périodique. Éliminer la poussière qui s'est déposée sur le radiateur et les ventilateurs, puis nettoyer les tapis de filtre.

#### 5.1.7.3 Atmosphères potentiellement explosives

Les systèmes utilisés dans des atmosphères potentiellement explosives doivent répondre aux conditions particulières. La directive européenne 94/9/VCE décrit le fonctionnement des dispositifs électroniques dans des atmosphères potentiellement explosives.

La température des moteurs contrôlés par des variateurs de fréquence dans des atmosphères potentiellement explosives doit être surveillée avec une sonde de température PTC. Les moteurs avec protection de classe « d » ou « e » sont approuvés pour cet environnement.

- La classification e vise à empêcher la production d'étincelles. Le variateur FC 302 dont la version micrologicielle est V6.3x ou supérieure est équipé d'une fonction de « surveillance thermique ETR AREX » pour le fonctionnement de moteurs Ex-e spécialement approuvés. Associée au dispositif de surveillance PTC agréé ATEX tel que la carte thermistance PTC MCB 112, l'installation n'a pas besoin d'homologation individuelle par un organisme agréé, en d'autres termes pas besoin de paires appariées.

- La classification d vise à garantir qu'en cas d'étincelles, elle sera confinée dans un espace protégé. Même s'ils ne requièrent aucune approbation, des câblages et un confinements spéciaux sont nécessaires.

- La combinaison d/e est la plus utiliséé dans les atmosphères potentiellement explosives. Le moteur lui-même présente une classe de protection contre l'inflammation « e », alors que le câblage du moteur et l'environnement de connexion sont exécutés en conformité avec la classe de protection « e ». La restriction sur l'espace de connexion « e » porte sur la tension maximale autorisée dans cet espace. La tension de sortie d'un variateur de fréquence se limite généralement à la tension secteur. La modulation de la tension de sortie peut générer une tension de crête élevée pour la classification e. Dans la pratique, l'utilisation d'un filtre sinus au niveau de la sortie du variateur de fréquence s'est avérée efficace pour atténuer les grands pics de tension.

<span id="page-54"></span>

**AVIS!**

**Ne jamais installer de variateur de fréquence dans une atmosphère potentiellement explosive. Installer le variateur de fréquence dans une armoire située à l'extérieur de cette zone. L'utilisation d'un filtre sinus au niveau de la sortie du variateur de fréquence est aussi recommandée pour atténuer la tension de la montée dv/dt et le pic de tension. Raccourcir au maximum les câbles du moteur.**

**AVIS!**

**Les unités VLT**<sup>®</sup> **AutomationDrive comportant l'option MCB 112 disposent de la surveillance par thermistance du moteur certifiée PTB pour les atmosphères potentiellement explosives. Des câbles de moteur blindés ne sont pas nécessaires quand les variateurs de fréquence sont utilisés avec des filtres de sortie sinusoïdaux.**

### 5.1.8 Maintenance

Les modèles de variateur de fréquence Danfoss sont sans entretien jusqu' à 90 kW. Les variateurs de fréquence haute puissance (110 kW ou plus) intègrent des tapis de filtre qui doivent être nettoyés de temps en temps par l'opérateur, selon l'exposition à la poussière et aux contaminants. Des intervalles d'entretien des ventilateurs (environ 3 ans) et des condensateurs (environ 5 ans) sont recommandés dans la plupart des environnements.

### 5.1.9 Stockage

Comme tout équipement électronique, les variateurs de fréquence doivent être entreposés dans un endroit sec. Aucune mise en forme périodique (charge du condensateur) n'est nécessaire pendant le stockage.

## 5.2 Généralités concernant les normes CEM

Les interférences électriques sont généralement produites par conduction à des fréquences comprises entre 150 kHz et 30 MHz. Des interférences en suspension dans l'air émanant du système du variateur de fréquence (30 MHz-1 GHz) sont notamment générées par l'onduleur, le câble du moteur et le moteur.

Comme le montre l'Illustration 5.3, les courants de fuite sont imputables à la capacitance dans le câble moteur et au rapport dU/dt élevé de la tension du moteur. La mise en œuvre d'un câble moteur blindé augmente le courant de fuite (voir l'Illustration 5.3) car les câbles blindés ont une capacité par rapport à la terre supérieure à celle des câbles non blindés. L'absence de filtrage du courant de fuite se traduit par une perturbation accentuée du réseau dans la plage d'interférence radioélectrique inférieure à 5 MHz environ. Étant donné que le courant de fuite (I1) est renvoyé vers l'unité via le blindage (I3), en principe, le champ électromagnétique (I4) émis par le câble blindé du moteur est donc faible, conformément à l'Illustration 5.3.

Le blindage réduit l'interférence rayonnée mais augmente les perturbations basses fréquences sur le secteur. Relier le blindage du câble moteur à la fois au côté moteur et au côté variateur de fréquence. Pour cela, il convient d'utiliser les brides pour blindage intégrées afin d'éviter des extrémités blindées torsadées (queues de cochon). Les queues de cochon augmentent l'impédance du blindage à des fréquences élevées, ce qui réduit l'effet du blindage et accroît le courant de fuite (I4).

En cas d'utilisation d'un câble blindé pour le relais, le câble de commande, l'interface signal et le frein, raccorder le blindage à la protection, aux deux extrémités. Dans certaines situations toutefois, il est nécessaire de casser le blindage pour éviter les boucles de courant.

Il est recommandé de garder l'équipement étanche dans son emballage jusqu'à l'installation.

<span id="page-55"></span>

![](_img/p0055-01.png){width=649px}

**Illustration 5.3 Situation à l'origine de courants de fuite**

En cas de raccordement du blindage sur une plaque destinée au montage du variateur de fréquence, cette plaque doit être métallique afin de pouvoir renvoyer les courants de blindage vers l'appareil. Il importe également d'assurer un bon contact électrique à partir de la plaque de montage à travers les vis de montage et jusqu'au châssis du variateur de fréquence.

En cas d'utilisation de câbles non blindés, certaines exigences en matière d'émission ne sont pas respectées mais les exigences d'immunité sont respectées.

Utiliser les câbles de moteur et de la résistance de freinage les plus courts possibles pour réduire le niveau d'interférences émises par le système dans son ensemble (unité et installation). Éviter de placer les câbles du moteur et du frein à côté de câbles sensibles aux perturbations. Les interférences radioélectriques supérieures à 50 MHz (rayonnées) sont générées en particulier par les composants électroniques de commande.

<span id="page-56"></span>

### 5.2.1 Résultats des essais CEM

Les résultats des essais suivants ont été obtenus sur un système regroupant un variateur de fréquence, un câble de commande blindé, un boîtier de commande doté d'un potentiomètre ainsi qu'un moteur et un câble moteur blindé (Ölflex Classic 100 CY) à une fréquence de commutation nominale. Le Tableau 5.2 indique les longueurs maximum de câble pour obtenir la conformité.

**AVIS!**

**Les conditions peuvent changer significativement pour les autres process.**

**AVIS!**

**Consulter le Tableau 9.19 pour les câbles moteur parallèles.**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Filtre de type RFI</strong></th><th></th><th colspan="3"><strong>Émission transmise</strong></th><th colspan="3"><strong>Émission par rayonnement</strong></th></tr>
<tr><td></td><td></td><td colspan="3"><strong>Longueur de câble [m]</strong></td><td colspan="3"></td></tr>
<tr><td rowspan="2"><strong>Normes et exigences</strong></td><td><strong>EN 55011/CISPR 11</strong></td><td><strong>Classe B</strong></td><td><strong>Classe A groupe 1</strong></td><td><strong>Classe A Groupe 2</strong></td><td><strong>Classe B</strong></td><td><strong>Classe A Groupe 1</strong></td><td><strong>Classe A Groupe 2</strong></td></tr>
<tr><td><strong>EN/CEI 61800-3</strong></td><td><strong>Catégorie C1</strong></td><td><strong>Catégorie C2</strong></td><td><strong>Catégorie C3</strong></td><td><strong>Catégorie C1</strong></td><td><strong>Catégorie C2</strong></td><td><strong>Catégorie C3</strong></td></tr>
<tr><td colspan="8"><strong>H1</strong></td></tr>
<tr><td>FC 301</td><td>0-37 kW 200-240 V</td><td>10</td><td>50</td><td>50</td><td>Non</td><td>Oui</td><td>Oui</td></tr>
<tr><td></td><td>0-75 kW 380-480 V</td><td>10</td><td>50</td><td>50</td><td>Non</td><td>Oui</td><td>Oui</td></tr>
<tr><td>FC 302</td><td>0-37 kW 200-240 V</td><td>50</td><td>150</td><td>150</td><td>Non</td><td>Oui</td><td>Oui</td></tr>
<tr><td></td><td>0-75 kW 380-480 V</td><td>50</td><td>150</td><td>150</td><td>Non</td><td>Oui</td><td>Oui</td></tr>
<tr><td colspan="7"><strong>H2/H5</strong></td><td></td></tr>
<tr><td>FC 301</td><td>0-3,7 kW 200-240 V</td><td>Non</td><td>Non</td><td>5</td><td>Non</td><td>Non</td><td>Oui</td></tr>
<tr><td>FC 302</td><td>5,5-37 kW 200-240 V<sup>2)</sup></td><td>Non</td><td>Non</td><td>25</td><td>Non</td><td>Non</td><td>Oui</td></tr>
<tr><td></td><td>0-7,5 kW 380-500 V</td><td>Non</td><td>Non</td><td>5</td><td>Non</td><td>Non</td><td>Oui</td></tr>
<tr><td></td><td>11-75 kW 380-500 V<sup>2)</sup></td><td>Non</td><td>Non</td><td>25</td><td>Non</td><td>Non</td><td>Oui</td></tr>
<tr><td></td><td>11-22 kW 525-690 V<sup>2)</sup></td><td>Non</td><td>Non</td><td>25</td><td>Non</td><td>Non</td><td>Oui</td></tr>
<tr><td></td><td>30-75 kW 525-690 V<sup>2)</sup></td><td>Non</td><td>Non</td><td>25</td><td>Non</td><td>Non</td><td>Oui</td></tr>
<tr><td colspan="8"><strong>H3</strong></td></tr>
<tr><td>FC 301</td><td>0-1,5 kW 200-240V</td><td>2,5</td><td>25</td><td>25</td><td>Non</td><td>Oui</td><td>Oui</td></tr>
<tr><td></td><td>0-1,5 kW 380-480 V</td><td>2,5</td><td>25</td><td>25</td><td>Non</td><td>Oui</td><td>Oui</td></tr>
<tr><td colspan="8"><strong>H4</strong></td></tr>
<tr><td>FC 302</td><td>1,1-7,5 kW 525-690 V</td><td>Non</td><td>100</td><td>100</td><td>Non</td><td>Oui</td><td>Oui</td></tr>
<tr><td></td><td>11-22 kW 525-690 V</td><td>Non</td><td>100</td><td>100</td><td>Non</td><td>Oui</td><td>Oui</td></tr>
<tr><td></td><td>11-37 kW 525-690 V<sup>3</sup></td><td>Non</td><td>150</td><td>150</td><td>Non</td><td>Oui</td><td>Oui</td></tr>
<tr><td></td><td>30-75 kW 525-690 V</td><td>Non</td><td>150</td><td>150</td><td>Non</td><td>Oui</td><td>Oui</td></tr>
<tr><td colspan="8"><strong>Hx</strong><sup>1)</sup></td></tr>
<tr><td>FC 302</td><td>0,75-75 kW 525-600 V</td><td>Non</td><td>Non</td><td>Non</td><td>Non</td><td>Non</td><td>Non</td></tr>
</table>
</div>

**Tableau 5.2  Résultats du test CEM (émissions) Longueur de câble du moteur maximale**

1) Les versions Hx peuvent être utilisées conformément à la norme EN/CEI 61800-3 catégorie C4.

2) T5, 22-45 kW et T7, 22-75 kW sont conformes à la classe A groupe 1 avec un câble moteur de 25 m. Certaines restrictions s'appliquent à l'installation (contacter Danfoss pour plus de détails).

Hx, H1, H2, H3, H4 ou H5 est défini dans le code de type en pos. 16-17 pour les filtres CEM (voir le Tableau 7.1).

3) IP20

<span id="page-57"></span>

### 5.2.2 Conditions d'émission

La norme produit CEM pour les variateurs de fréquence définit 4 catégories (C1, C2, C3 et C4) avec des exigences spécifiques pour les émissions et l'immunité. Le Tableau 5.3 fournit la définition des 4 catégories et la classification équivalente de la norme EN 55011.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Catégorie</strong></th><th><strong>Définition</strong></th><th><strong>Classe d'émission équivalente dans la norme EN 55011</strong></th></tr>
<tr><td>C1</td><td>Variateurs de fréquence installés dans un environnement premier (habitat et commerce) avec une tension d'alimentation inférieure à 1 000 V.</td><td>Classe B</td></tr>
<tr><td>C2</td><td>Variateurs de fréquence installés dans un environnement premier (habitat et commerce) avec une tension d'alimentation inférieure à 1 000 V, qui ne sont ni enfichables ni amovibles et prévus pour être installés et mis en service par un professionnel.</td><td>Classe A groupe 1</td></tr>
<tr><td>C3</td><td>Variateurs de fréquence installés dans un environnement second (industriel) avec une tension d'alimentation inférieure à 1 000 V.</td><td>Classe A groupe 2</td></tr>
<tr><td>C4</td><td>Variateurs de fréquence installés dans un environnement second avec une tension d'alimentation égale ou supérieure à 1 000 V ou un courant nominal égal ou supérieur à 400 A ou prévus pour un usage dans des systèmes complexes.</td><td>Aucune limite. Un plan CEM doit être effectué.</td></tr>
</table>
</div>

**Tableau 5.3 Corrélation entre la norme CEI 61800-3 et la norme EN 55011**

Lorsque les normes d'émissions génériques (transmises) sont utilisées, les variateurs de fréquence doivent être conformes aux limites définies dans le Tableau 5.4 :

|**Environnement**|**Norme d'émission**<br>**générique**|**Classe**<br>**d'émission**<br>**équivalente**<br>**dans la norme**<br>**EN 55011**|
|---|---|---|
|Environnement|Norme EN/CEI 61000-6-3|Classe B|
|premier|concernant les émissions||
|(habitat et|dans les environnements||
|commerce)|résidentiels, commerciaux et<br>de l'industrie légère.||

|**Environnement**|**Norme d'émission**<br>**générique**|**Classe**<br>**d'émission**<br>**équivalente**<br>**dans la norme**<br>**EN 55011**|
|---|---|---|
|Environnement|Norme EN/CEI 61000-6-4|Classe A groupe|
|second|concernant les émissions|1|
|(environnement|dans les environnements||
|industriel)|industriels.||

**Tableau 5.4 Corrélation entre la norme d'émission générique et la norme EN 55011**

### 5.2.3 Conditions d'immunité

Les conditions d'immunité des variateurs de fréquence dépendent de l'environnement dans lequel ils sont installés. Les exigences sont plus strictes pour l'environnement industriel que pour les environnements résidentiels et commerciaux. Tous les variateurs de fréquence Danfoss sont conformes aux exigences pour l'environnement industriel et par conséquent aux exigences moindres des environnements résidentiels et commerciaux, offrant ainsi une importante marge de sécurité.

Afin de pouvoir documenter l'immunité à l'égard d'interférences provenant de phénomènes de commutation électrique, les essais suivants d'immunité ont été réalisés conformément aux normes de base suivantes :

- **EN 61000-4-2 (CEI 61000-4-2) :** décharges électrostatiques (DES). Simulation de l'influence des décharges électrostatiques générées par le corps humain.

- **EN 61000-4-3 (CEI 61000-4-3) :** champ électromagnétique rayonné à modulation d'amplitude : simulation de l'influence des radars, matériels de radiodiffusion et appareils de communication mobiles.

- **EN 61000-4-4 (CEI 61000-4-4) :** rafales. Simulation d'interférences provoquées par un contacteur en ouverture, un relais ou un dispositif analogue.

- **EN 61000-4-5 (CEI 61000-4-5) :** transitoires. Simulation de transitoires provoqués, par exemple, par la foudre dans des installations situées à proximité.

- **EN 61000-4-6 (CEI 61000-4-6) :** mode commun RF. Simulation de l'effet d'équipement de transmission connecté par des câbles de raccordement.

<span id="page-58"></span>

Voir le par. Tableau 5.5.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Norme de base</strong></th><th><strong>Rafale</strong><br><strong>CEI 61000-4-4</strong></th><th><strong>Surtension CEI 61000-4-5</strong></th><th><strong>Décharge électro-statique CEI 61000-4-2</strong></th><th><strong>Champ électromagnétique rayonné</strong><br><strong>CEI 61000-4-3</strong></th><th><strong>Tension mode commun RF CEI 61000-4-6</strong></th></tr>
<tr><td><strong>Critère d'acceptation</strong></td><td><strong>B</strong></td><td><strong>B</strong></td><td><strong>B</strong></td><td><strong>A</strong></td><td><strong>A</strong></td></tr>
<tr><td colspan="6"><strong>Plage de tension : 200-240 V, 380-500 V, 525-600 V, 525-690 V</strong></td></tr>
<tr><td>Ligne</td><td>4 kV CM</td><td>2 kV/2 Ω DM<br>4 kV/12 Ω CM</td><td>—</td><td>—</td><td>10 VRMS</td></tr>
<tr><td>Moteur</td><td>4 kV CM</td><td>4 kV/2 Ω<sup>1)</sup></td><td>—</td><td>—</td><td>10 VRMS</td></tr>
<tr><td>Frein</td><td>4 kV CM</td><td>4 kV/2 Ω<sup>1)</sup></td><td>—</td><td>—</td><td>10 VRMS</td></tr>
<tr><td>Répartition de la charge</td><td>4 kV CM</td><td>4 kV/2 Ω<sup>1)</sup></td><td>—</td><td>—</td><td>10 VRMS</td></tr>
<tr><td>Fils de commande</td><td>2 kV CM</td><td>2 kV/2 Ω<sup>1)</sup></td><td>—</td><td>—</td><td>10 VRMS</td></tr>
<tr><td>Bus standard</td><td>2 kV CM</td><td>2 kV/2 Ω<sup>1)</sup></td><td>—</td><td>—</td><td>10 VRMS</td></tr>
<tr><td>Fils du relais</td><td>2 kV CM</td><td>2 kV/2 Ω<sup>1)</sup></td><td>—</td><td>—</td><td>10 VRMS</td></tr>
<tr><td>Options d'application et de bus de terrain</td><td>2 kV CM</td><td>2 kV/2 Ω<sup>1)</sup></td><td>—</td><td>—</td><td>10 VRMS</td></tr>
<tr><td>câble LCP</td><td>2 kV CM</td><td>2 kV/2 Ω<sup>1)</sup></td><td>—</td><td>—</td><td>10 VRMS</td></tr>
<tr><td>Alimentation externe<br>24 V CC</td><td>2 V CM</td><td>0,5 kV/2 Ω DM 1 kV/12 Ω CM</td><td>—</td><td>—</td><td>10 VRMS</td></tr>
<tr><td>Protection</td><td>—</td><td>—</td><td>8 kV AD 6 kV CD</td><td>10 V/m</td><td>—</td></tr>
</table>
</div>

**Tableau 5.5 Schéma d'immunité CEM**

1) Injection sur blindage de câble

### 5.2.4 Isolation du moteur

La conception moderne des moteurs à utiliser avec des variateurs de fréquence présente un niveau élevé d'isolation pour représenter la nouvelle génération d'IGBT haute fréquence avec un dU/dt élevé. Pour un réajustement sur des moteurs anciens, il est nécessaire de confirmer l'isolation du moteur ou d'atténuer avec un filtre dU/dt ou si nécessaire un filtre sinus. dU/dt

Pour les longueurs de câble du moteur ≤ à la longueur de câble répertoriée au chapitre 6.2 Spécifications générales, l'isolation du moteur recommandée est indiquée dans le Tableau 5.6. Si un moteur présente une valeur d'isolation nominale inférieure, il est conseillé d'utiliser un filtre du/dt ou sinus.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Tension secteur nominale [V]</strong></th><th><strong>Isolation du moteur [V]</strong></th></tr>
<tr><td>UN ≤ 420</td><td>ULL standard = 1 300</td></tr>
<tr><td>420 V &lt; UN ≤ 500</td><td>ULL renforcée = 1 600</td></tr>
<tr><td>500 V &lt; UN ≤ 600</td><td>ULL renforcée = 1 800</td></tr>
<tr><td>600 V &lt; UN ≤ 690</td><td>ULL renforcée = 2 000</td></tr>
</table>
</div>

**Tableau 5.6 Isolation du moteur**

<span id="page-59"></span>

### 5.2.5 Courants des paliers de moteur

Pour minimiser les courants d'entraînement des paliers et des arbres, relier les éléments ci-dessous à la machine entraînée :

- le variateur de fréquence

- le moteur

- la machine entraînée

- le moteur

##### Stratégies d'atténuation standard

1. Utiliser un palier isolé.

2. Appliquer des procédures d'installation rigoureuses.

   - 2a Veiller à ce que le moteur et la charge moteur soient alignés.

   - 2b Respecter strictement la réglementation CEM.

   - 2c Renforcer le PE de façon à ce que l'impédance haute fréquence soit inférieure dans le PE aux fils d'alimentation d'entrée.

   - 2d Permettre une bonne connexion haute fréquence entre le moteur et le variateur de fréquence par exemple avec un câble armé muni d'un raccord à 360° dans le moteur et le variateur de fréquence.

   - 2e Veiller à ce que l'impédance entre le variateur de fréquence et la mise à la terre soit inférieure à l'impédance de la mise à la terre de la machine. Cela peut s'avérer difficile pour les pompes.

   - 2f Procéder à une mise à la terre directe entre le moteur et la charge moteur.

3. Abaisser la fréquence de commutation de l'IGBT.

4. Modifier la forme de l'onde de l'onduleur, 60° AVM au lieu de SFAVM.

5. Installer un système de mise à la terre de l'arbre ou utiliser un raccord isolant.

6. Appliquer un lubrifiant conducteur.

7. Utiliser si possible des réglages minimum de la vitesse.

8. Veiller à ce que la tension de la ligne soit équilibrée jusqu'à la terre. Cela peut s'avérer difficile pour les réseaux IT, TT, TN-CS ou les systèmes de colonne mis à la terre.

9. Utiliser un filtre dU/dt ou sinus.

## 5.3 Perturbations alimentation secteur/ harmoniques

Un variateur de fréquence consomme un courant non sinusoïdal qui accroît le courant d'entrée IRMS. Un courant non sinusoïdal peut être transformé à l'aide d'une analyse de Fourier en une somme de courants sinusoïdaux de fréquences différentes, c'est-à-dire en harmoniques de courant In différents dont la fréquence de base est égale à 50 Hz :

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Harmoniques de courant</td><td>I1</td><td>I5</td><td>I7</td></tr>
<tr><td>Hz</td><td>50</td><td>250</td><td>350</td></tr>
</table>
</div>

**Tableau 5.7 Courant non sinusoïdal transformé**

Les harmoniques de courant ne contribuent pas directement à la consommation de puissance mais elles augmentent les pertes de chaleur de l'installation (transformateurs, câbles). De ce fait, dans les installations caractérisées par un pourcentage élevé de charges redressées, il convient de maintenir les harmoniques de courant à un niveau faible afin d'éviter la surcharge du transformateur et la surchauffe des câbles.

![](_img/p0059-30.png){width=291px}

**Illustration 5.4 Bobines du circuit intermédiaire**

**AVIS!**

**Certaines harmoniques de courant sont susceptibles de perturber les équipements de communication reliés au même transformateur ou de provoquer des résonances dans les connexions avec les unités de correction du facteur de puissance.**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th></th><th><strong>Courant d'entrée</strong></th></tr>
<tr><td>IRMS</td><td>1,0</td></tr>
<tr><td>I1</td><td>0,9</td></tr>
<tr><td>I5</td><td>0,4</td></tr>
<tr><td>I7</td><td>0,2</td></tr>
<tr><td>I11-49</td><td>&lt; 0,1</td></tr>
</table>
</div>

**Tableau 5.8 Comparaison entre les harmoniques de courant et le courant d'entrée RMS**

Pour produire des harmoniques de courant bas, le variateur de fréquence est doté en standard de bobines de circuit intermédiaire. Les bobines CC réduisent le taux d'harmoniques (THD) à 40 %.

<span id="page-60"></span>

### 5.3.1 Effet des harmoniques dans un système de distribution de puissance

Sur l'Illustration 5.5, un transformateur est connecté côté primaire à un point de couplage commun PCC1, sur l'alimentation en moyenne tension. Le transformateur présente une impédance Zxfr et alimente un certain nombre de charges. Le point de couplage commun où toutes les charges sont connectées ensemble est PCC2. Chaque charge est connectée via des câbles présentant une impédance Z1, Z2, Z3.

![](_img/p0060-05.png){width=307px}

**Illustration 5.5 Petit réseau de distribution**

Les harmoniques de courant prélevées par des charges non linéaires provoquent une distorsion de la tension en raison de la baisse de cette dernière sur les impédances du réseau de distribution. Des impédances supérieures entraînent des niveaux plus élevés de distorsion de la tension.

La distorsion de courant est liée aux performances des appareils et à la charge individuelle. La distorsion de tension est quant à elle liée aux performances du système. Il est impossible de déterminer la distorsion de tension sur le PCC en ne connaissant que les performances d'harmoniques de la charge. Pour prévoir la distorsion sur le PCC, la configuration du système de distribution et les impédances associées doivent être identifiées.

Un terme couramment utilisé pour décrire l'impédance d'un réseau est le rapport de court-circuit Rsce, défini comme le rapport entre la puissance apparente du courtcircuit de l'alimentation au point PCC (Ssc) et la puissance apparente nominale de la charge (Sequ).

Sce Rsce = Séqu

U<sup>2</sup> où Ssc = Zalimentation<sup>et Séqu =U×Iéqu</sup>

##### L'effet négatif des harmoniques est double

- Les harmoniques de courant contribuent à des pertes système (dans le câblage, transformateur).

- La distorsion de tension des harmoniques entraîne des perturbations sur les autres charges et augmentent leurs pertes.

![](_img/p0060-15.png){width=104px}

![](_img/p0060-17.png){width=298px}

**Illustration 5.6 Effets négatifs des harmoniques**

### 5.3.2 Normes et exigences quant aux limites d'harmoniques

Les exigences relatives aux limites d'harmoniques peuvent être :

- des exigences spécifiques à l'application

- des normes à respecter

Les exigences spécifiques à l'application sont liées à une installation particulière où des raisons techniques limitent les harmoniques.

<span id="page-61"></span>

##### Exemple

Un transformateur de 250 kVA avec deux moteurs de 2 110 kW connectés est suffisant si l'un des moteurs est branché directement en ligne et que l'autre est alimenté via un variateur de fréquence. Cependant, le transformateur est sous-dimensionné si les deux moteurs sont alimentés par variateur de fréquence. L'utilisation de moyens supplémentaires pour réduire les harmoniques dans l'installation ou le choix de variantes de variateur à charge harmonique faible permet le fonctionnement des deux moteurs avec des variateurs de fréquence.

Il existe diverses normes, réglementations et recommandations pour atténuer les harmoniques. Différentes normes s'appliquent dans des zones géographiques et des industries variées. Les normes suivantes sont les plus courantes :

- IEC61000-3-2

Toujours envisager une atténuation des harmoniques si la charge du transformateur présente une contribution non linéaire d'au moins 40 %.

### 5.3.4 Calcul d'harmoniques

Danfoss propose des outils de calcul des harmoniques (voir le chapitre 9.6.5 Logiciel PC).

## 5.4 Isolation galvanique (PELV)

### 5.4.1 PELV - Protective Extra Low Voltage

La norme PELV offre une protection grâce à une tension extrêmement basse. La protection contre l'électrocution est assurée lorsque l'alimentation électrique est de type PELV et que l'installation est réalisée selon les dispositions des réglementations locales et nationales concernant les alimentations PELV.

- IEC61000-3-12

- IEC61000-3-4

- IEEE 519

- G5/4

Voir le Manuel de configuration de l'AHF 005/010 pour obtenir les détails spécifiques à chaque norme.

En Europe, le THVD maximum est de 8 % si l'installation est connectée via le réseau public. Si l'installation dispose de son propre transformateur, la limite du THVD est de 10 %. Le VLT<sup>®</sup> AutomationDrive a été conçu pour supporter un THVD de 10 %.

### 5.3.3 Atténuation des harmoniques

Lorsqu'une suppression supplémentaire des harmoniques est nécessaire, Danfoss propose une large gamme de matériel d'atténuation. Voici ces équipements :

- variateurs à 12 impulsions,

Toutes les bornes de commande et de relais 01-03/04-06 sont conformes à la norme PELV (Protective Extra Low Voltage) à l'exception des unités au sol sur trépied supérieures à 400 V.

L'isolation galvanique est obtenue en respectant les exigences en matière d'isolation renforcée avec les lignes de fuite et les distances correspondantes. Ces exigences sont décrites dans la norme EN 61800-5-1.

Les composants qui forment l'isolation électrique décrite ci-dessous répondent également aux exigences en matière d'isolation renforcée avec les essais correspondants décrits dans la norme EN 61800-5-1.

L'isolation galvanique PELV existe à six endroits (voir l'Illustration 5.7) :

Pour conserver l'isolation PELV, toutes les connexions réalisées sur les bornes de commande doivent être de type PELV : la thermistance doit être à isolation double/ renforcée.

- filtres AHF

- variateurs à charge harmonique faible,

- Filtres actifs

Le choix de la solution appropriée dépend de plusieurs facteurs :

- réseau (distorsion de fond, déséquilibre du réseau, résonance et type d'alimentation (transformateur/générateur)) ;

- application (profil, nombre et taille des charges) ;

- exigences/réglementations locales/nationales (IEEE519, CEI, G5/4, etc.) ;

   1. Alimentation (SMPS) comprenant une isolation de signaux du circuit intermédiaire.

   2. Pilotage des IGBT par transformateurs d'impulsions/coupleurs optoélectroniques.

   3. Transformateurs de courant.

   4. Coupleur optoélectronique, module de freinage.

   5. Courant d'appel interne, RFI et circuits de mesure de la température.

   6. Relais personnalisés.

   7. Frein mécanique.

- coût total de propriété (coûts initiaux, rendement, maintenance, etc.).

<span id="page-62"></span>

![](_img/p0062-03.png){width=313px}

## 5.5 Fonctions de freinage

La fonction de freinage est utilisée pour freiner la charge sur l'arbre du moteur, par freinage dynamique ou mécanique.

### 5.5.1 Sélection de la résistance de freinage

La résistance de freinage garantit que l'énergie est absorbée par celle-ci et non par le variateur de fréquence. Pour plus d'informations, consulter le Manuel de configuration de la résistance de freinage.

**Illustration 5.7 Isolation galvanique**

L'isolation galvanique fonctionnelle (a et b sur le schéma) est destinée à l'option de secours 24 V et à l'interface du bus standard RS-485.

**AVERTISSEMENT**

**Installation à haute altitude : À des altitudes supérieures à 2 000 m, merci de contacter Danfoss en ce qui concerne la norme PELV.**

**AVERTISSEMENT**

**Tout contact avec les pièces électriques, même après la mise hors tension de l'appareil, peut entraîner des blessures graves voire mortelles. Veiller également à déconnecter d'autres entrées de tension, par exemple la répartition de charge (connexion de circuit intermédiaire CC) et le raccordement du moteur en cas de sauvegarde cinétique. Avant de toucher une pièce électrique, patienter au moins le temps indiqué dans le Tableau 2.1. Un délai plus court est autorisé uniquement s'il est indiqué sur la plaque signalétique de l'unité spécifique.**

Si la quantité d'énergie cinétique transférée à la résistance à chaque période de freinage est inconnue, la puissance moyenne peut être calculée à partir du temps de cycle et du temps de freinage également appelé cycle d'utilisation intermittent. Le cycle d'utilisation intermittent de la résistance indique le cycle d'utilisation pendant lequel la résistance est active. L'Illustration 5.8 représente un cycle de freinage typique.

**AVIS!**

**Les fournisseurs de moteurs utilisent souvent S5 pour indiquer la charge autorisée qui correspond au cycle d'utilisation intermittent.**

Le cycle d'utilisation intermittent de la résistance est calculé comme suit :

Cycle d'utilisation = tb/T

T = temps de cycle en secondes tb est le temps de freinage en secondes (du temps de cycle)

<span id="page-63"></span>

![](_img/p0063-03.png){width=306px}

**Illustration 5.8 Cycle de freinage type**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th></th><th><strong>Durée du cycle (s)</strong></th><th><strong>Cycle d'utili-sation du freinage au couple de 100 %</strong></th><th><strong>Cycle d'utili-sation du freinage en surcouple (150/160 %)</strong></th></tr>
<tr><td colspan="4"><strong>200-240 V</strong></td></tr>
<tr><td>PK25-P11K</td><td>120</td><td>Continu</td><td>40%</td></tr>
<tr><td>P15K-P37K</td><td>300</td><td>10%</td><td>10%</td></tr>
<tr><td colspan="4"><strong>380-500 V</strong></td></tr>
<tr><td>PK37-P75K</td><td>120</td><td>Continu</td><td>40%</td></tr>
<tr><td>P90K-P160</td><td>600</td><td>Continu</td><td>10%</td></tr>
<tr><td>P200-P800</td><td>600</td><td>40%</td><td>10%</td></tr>
<tr><td colspan="4"><strong>525-600 V</strong></td></tr>
<tr><td>PK75-P75K</td><td>120</td><td>Continu</td><td>40%</td></tr>
<tr><td colspan="4"><strong>525-690 V</strong></td></tr>
<tr><td>P37K-P400</td><td>600</td><td>40%</td><td>10%</td></tr>
<tr><td>P500-P560</td><td>600</td><td>40% <sup>1)</sup></td><td>10% <sup>2)</sup></td></tr>
<tr><td>P630-P1M0</td><td>600</td><td>40%</td><td>10%</td></tr>
</table>
</div>

La charge maximale autorisée pour la résistance de freinage est indiquée comme une puissance de pointe à un cycle d'utilisation intermittent donné et peut être calculée comme suit :

###### tb ED cycle d'utilisation = cycle T

où tb correspond au temps de freinage en secondes et Tcycle au temps total du cycle.

La valeur de la résistance de freinage est calculée comme suit :

2 Ucc Rfr Ω = Ppointe où

Ppointe = Pmoteur x Mbr [%] x ηmoteur x ηVLT[W]

La résistance de freinage dépend de la tension du circuit intermédiaire (Ucc).

La fonction de freinage des FC 301 et FC 302 est définie dans 4 zones de secteur.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Taille</strong></th><th><strong>Frein activé</strong></th><th><strong>Avertis-sement avant coupure</strong></th><th><strong>Coupure (arrêt verrouillé)</strong></th></tr>
<tr><td>FC 301/FC 302 200-240 V</td><td>390 V</td><td>405 V</td><td>410 V</td></tr>
<tr><td>FC 301 380-480 V</td><td>778 V</td><td>810 V</td><td>820 V</td></tr>
<tr><td>FC 302 380-500 V</td><td>810 V</td><td>840 V</td><td>850 V</td></tr>
<tr><td>FC 302 525-600 V</td><td>943 V</td><td>965 V</td><td>975 V</td></tr>
<tr><td>FC 302 525-690 V</td><td>1084 V</td><td>1 109 V</td><td>1 130 V</td></tr>
</table>
</div>

**Tableau 5.10 Limites de freinage [UCC]**

**Tableau 5.9 Freinage à un niveau de surcouple élevé**

1) 500 kW au couple de freinage de 86 %/560 kW au couple de freinage de 76 %

2) 500 kW au couple de freinage de 130 %/560 kW au couple de freinage de 115 %

Danfoss propose des résistances de freinage avec des cycles d'utilisation de 5 %, 10 % et 40 %. Si un cycle d'utilisation de 10 % est appliqué, les résistances de freinage sont capables d'absorber la puissance de freinage pendant 10 % du temps du cycle. Les 90 % restants du temps de cycle sont utilisés pour évacuer la chaleur excédentaire.

**AVIS!**

**Vérifier que la résistance est conçue pour gérer le temps de freinage requis.**

**AVIS!**

**Vérifier que la résistance de freinage peut supporter une tension de 410 V, 820 V, 850 V, 975 V ou 1 130 V - à moins que des résistances de freinage Danfoss soient utilisées.**

Rrec est la résistance de freinage recommandée par Danfoss, en d'autres termes celle qui garantit que le variateur de fréquence peut freiner au couple de freinage le plus élevé (Mfr(%)) de 160 %. La formule suivante peut être écrite :

![](_img/p0063-25.png){width=178px}

La valeur typique de ηmoteur est de 0,90 La valeur typique de ηVARIATEUR est de 0,98

<span id="page-64"></span>

Pour les variateurs de fréquence 200 V, 480 V, 500 V et 600 V, Rrec à un couple de freinage de 160 % s'écrit comme suit :

107780 200V : Rrec = Ω Ple moteur 375300 480V : Rrec = Ω<sup>1</sup> Ple moteur 428914 480V : Rrec = Ω<sup>2</sup> Ple moteur 464923 500V : Rrec = Ω Ple moteur 630137 600V : Rrec = Ω Ple moteur 832664 690V : Rrec = Ω Ple moteur

1) Pour les variateurs de fréquence ≤ 7,5 kW à la sortie d'arbre 2) Pour les variateurs de fréquence de 11-75 kW à la sortie d'arbre

**AVIS!**

**La résistance du circuit de freinage choisie ne doit pas être supérieure à celle recommandée par Danfoss. En sélectionnant une résistance de valeur ohmique supérieure, il est possible que l'on n'obtienne pas un couple de freinage de 160 % puisque le variateur de fréquence risque de disjoncter par mesure de sécurité.**

**AVIS!**

**En cas de court-circuit dans le transistor de freinage, on empêche la dissipation de puissance dans la résistance uniquement en utilisant un interrupteur de secteur ou un contacteur afin de déconnecter le variateur de fréquence du secteur. (Le contacteur peut être commandé par le variateur de fréquence.)**

**ATTENTION**

**La résistance de freinage chauffe pendant et après le freinage.**

- **Pour éviter toute blessure, ne pas toucher la résistance de freinage.**

- **Placer la résistance de freinage dans un environnement sûr pour éviter tout risque d'incendie.**

**ATTENTION**

**Les variateurs de fréquence de types D-F contiennent plusieurs hacheurs de freinage. Utiliser par conséquent une résistance de freinage par hacheur de freinage pour ces types de protection.**

### 5.5.2 Câblage de la résistance de freinage

##### CEM (câbles torsadés/blindage)

Pour répondre aux normes de performance CEM spécifiées du variateur de fréquence, utiliser des câbles/fils blindés. Si des fils non blindés sont utilisés, il est recommandé de torsader les fils pour réduire le bruit électrique émis par ces derniers entre la résistance de freinage et le variateur de fréquence.

Pour une performance CEM améliorée, utiliser un blindage métallique.

### 5.5.3 Contrôle avec la fonction de freinage

Le frein est protégé contre les courts-circuits de la résistance de freinage. D'autre part, le transistor de freinage est contrôlé de manière à garantir la détection du court-circuit du transistor. Il est possible d'utiliser une sortie relais/digitale pour protéger la résistance de freinage contre la surcharge en relation avec une panne du variateur de fréquence.

Le frein permet également d'afficher la puissance instantanée et la puissance moyenne des 120 dernières secondes et de veiller à ce que la puissance dégagée ne dépasse pas la limite fixée par l'intermédiaire du par. 2-12 P. kW Frein Res.Au par. 2-13 Frein Res Therm, sélectionner la fonction à exécuter lorsque la puissance transmise à la résistance de freinage dépasse la limite définie au par. 2-12 P. kW Frein Res.

**AVIS!**

**La surveillance de la puissance de freinage n'est pas une fonction de sécurité, cette dernière nécessitant un thermocontact. La résistance de freinage n'est pas protégée contre les fuites à la terre.**

Le contrôle de surtension (OVC) (à l'exclusion de la résistance de freinage) peut être sélectionné comme fonction de freinage de remplacement au par. 2-17 Contrôle Surtension. Cette fonction est active pour toutes les unités et permet d'éviter un arrêt si la tension du circuit intermédiaire augmente. Elle génère une augmentation de la fréquence de sortie pour limiter la tension du circuit intermédiaire. Cette fonction est utile car elle évite l'arrêt du variateur de fréquence, si la durée de descente de rampe est trop courte par exemple. Dans cette situation, la rampe de décélération est prolongée.

**AVIS!**

**L'OVC ne peut pas être activé lors du fonctionnement d'un moteur PM (si le par. 1-10 Construction moteur est réglé sur [1] PM, SPM non saillant).**

<span id="page-65"></span>
