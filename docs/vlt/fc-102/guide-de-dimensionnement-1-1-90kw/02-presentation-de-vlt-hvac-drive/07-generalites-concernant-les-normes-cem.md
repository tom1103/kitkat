# 2.9 Généralités concernant les normes CEM

Les interférences électriques sont généralement produites par conduction à des fréquences comprises entre 150 kHz et 30 MHz. Des interférences en suspension dans l'air émanant du système du variateur de fréquence (30 MHz-1 GHz) sont notamment générées par l'onduleur, le câble du moteur et le moteur.

Comme le montre l'Illustration 2.32, les courants de fuite sont imputables à la capacitance dans le câble moteur et au rapport dU/dt élevé de la tension du moteur.

La mise en œuvre d'un câble moteur blindé augmente le courant de fuite (voir l'Illustration 2.32) car les câbles blindés ont une capacité par rapport à la terre supérieure à celle des câbles non blindés. L'absence de filtrage du courant de fuite se traduit par une perturbation accentuée du réseau dans la plage d'interférence radioélectrique inférieure à 5 MHz environ. Étant donné que le courant de fuite (I1) est renvoyé vers l'unité via le blindage (I3), en principe, le champ électromagnétique (I4) émis par le câble blindé du moteur est donc faible, conformément à l'Illustration 2.32.

Le blindage réduit l'interférence rayonnée mais augmente les perturbations basses fréquences sur le secteur. Relier le blindage du câble moteur à la fois au côté moteur et au côté variateur de fréquence. Pour cela, il convient d'utiliser les brides pour blindage intégrées afin d'éviter des extrémités blindées torsadées (queues de cochon). Les queues de cochon augmentent l'impédance du blindage à des fréquences élevées, ce qui réduit l'effet du blindage et accroît le courant de fuite (I4).

En cas d'utilisation d'un câble blindé pour le relais, le câble de commande, l'interface signal et le frein, raccorder le blindage à la protection, aux deux extrémités. Dans certaines situations, il peut s'avérer nécessaire d'interrompre le blindage pour éviter les boucles de courant.

![](../_img/p0048-09.png){width=628px}

**Illustration 2.32 Situation à l'origine de courants de fuite**

|1|Fil de terre|4|Variateur de fréquence|
|---|---|---|---|
|2|Écran|5|Câble moteur blindé|
|3|Alimentation secteur CA|6|Moteur|

**Tableau 2.16 Légende de l'Illustration 2.32**

En cas de raccordement du blindage sur une plaque destinée au montage du variateur de fréquence, cette plaque doit être métallique afin de pouvoir renvoyer les courants de blindage vers l'appareil. Il importe également d'assurer un bon contact électrique à partir de la plaque de montage à travers les vis de montage et jusqu'au châssis du variateur de fréquence.

En cas d'utilisation de câbles non blindés, certaines exigences en matière d'émission ne sont pas respectées mais les exigences d'immunité sont respectées.

<span id="page-49"></span>

Utiliser les câbles de moteur et de la résistance de freinage les plus courts possibles pour réduire le niveau d'interférences émises par le système dans son ensemble (unité et installation). Éviter de placer les câbles du moteur et du frein à côté de câbles sensibles aux perturbations. Les interférences radioélectriques supérieures à 50 MHz (rayonnées) sont générées en particulier par les électroniques de commande. Consulter pour plus d'informations sur la CEM.

## 2.9.1 Conditions d'émission

Conformément à la norme produit CEM EN/CEI 61800-3:2004 pour les variateurs de fréquence à vitesse variable, les conditions CEM dépendent de l'usage prévu du variateur de fréquence. Quatre catégories sont définies dans la norme produit CEM. Ces définitions, ainsi que les conditions des émissions transmises sur l'alimentation secteur, sont présentées dans le Tableau 2.17.

|**Catégorie**|**Définition**|**Condition d'émission transmise**<br>**selon les limites indiquées dans**<br>**EN 55011**|
|---|---|---|
|C1|Variateurs de fréquence installés dans un environnement premier (habitat et<br>commerce) avec une tension d'alimentation inférieure à 1 000 V.|Classe B|
|C2|Variateurs de fréquence installés dans un environnement premier (habitat et<br>commerce) avec une tension d'alimentation inférieure à 1 000 V, qui ne sont<br>ni enfichables ni amovibles et prévus pour être installés et mis en service par<br>unprofessionnel.|Classe A groupe 1|
|C3|Variateurs de fréquence installés dans un environnement second (industriel)<br>avec une tension d'alimentation inférieure à 1 000 V.|Classe A groupe 2|
|C4|Variateurs de fréquence installés dans un environnement second avec une<br>tension d'alimentation égale ou supérieure à 1 000 V ou un courant nominal<br>égal ou supérieur à 400 A ou prévus pour un usage dans des systèmes<br>complexes.|Aucune limite.<br>Un plan CEM doit être effectué.|

**Tableau 2.17 Conditions d'émission**

Lorsque les normes d'émissions génériques (transmises) sont utilisées, les variateurs de fréquence doivent être conformes aux limites suivantes :

|**Environnement**|**Norme générique**|**Condition d'émission transmise**<br>**selon les limites indiquées dans EN**|
|---|---|---|
|||**55011**|
|Environnement premier|Norme EN/CEI 61000-6-3 concernant les émissions dans les|Classe B|
|(habitat et commerce)|environnements résidentiels, commerciaux et de l'industrie<br>légère.||
|Environnement second|Norme EN/CEI 61000-6-4 concernant les émissions dans les|Classe A groupe 1|
|(environnement industriel)|environnements industriels.||

**Tableau 2.18 Limites des normes d'émission génériques**

<span id="page-50"></span>

## 2.9.2 Résultats des essais CEM

Les résultats des essais suivants ont été obtenus sur un système regroupant un variateur de fréquence, un câble de commande blindé, un boîtier de commande doté d'un potentiomètre ainsi qu'un moteur et un câble moteur blindé à une fréquence de commutation nominale. Dans le Tableau 2.19, les longueurs maximum de câble pour obtenir la conformité sont indiquées.

|**Filtre de**||**Émission tra**|**nsmise**||**Émission par r**|**ayonnement**||
|---|---|---|---|---|---|---|---|
|**type RFI**||||||||
|||**Longueur de**|**câble [m]**||**Longueur de c**|**âble [m]**||
|**Normes et**<br>**exigences**|**EN 55011**|**Classe B**<br>Habitat,<br>commerce<br>et industrie<br>légère|**Classe A**<br>**groupe 1**<br>Environ-<br>nement<br>industriel|**Classe A**<br>**groupe 2**<br>Environ-<br>nement<br>industriel|**Classe B**<br>Habitat,<br>commerce et<br>industrie<br>légère|**Classe A**<br>**groupe 1**<br>Environnement<br>industriel|**Classe A**<br>**groupe 2**<br>Environnement<br>industriel|
||**EN/CEI 61800-3**|**Catégorie**<br>**C1**<br>Environ-<br>nement<br>premier,<br>habitat et|**Catégorie**<br>**C2**<br>Environ-<br>nement<br>premier,<br>habitat et|**Catégorie**<br>**C3**<br>Environ-<br>nement<br>second,<br>industriel|**Catégorie C1**<br>Environ-<br>nement<br>premier,<br>habitat et<br>commerce|**Catégorie C2**<br>Environnement<br>premier, habitat<br>et commerce|**Catégorie C3**<br>Environnement<br>second, industriel|
|||commerce|commerce|||||
|**H1**||||||||
|FC 102|1,1-45 kW 200-240 V|50|150|150|Non|Oui|Oui|
||1,1-90 kW 380-480 V|50|150|150|Non|Oui|Oui|
|**H2**||||||||
|FC 102|1,1-3,7 kW 200-240 V|Non|Non|5|Non|Non|Non|
||5,5-45 kW 200-240 V|Non|Non|25|Non|Non|Non|
||1,1-7,5 kW 380-500 V|Non|Non|5|Non|Non|Non|
||11-90 kW 380-500 V<sup>4)</sup>|Non|Non|25|Non|Non|Non|
||11-22 kW 525-690 V<sup>1, 4)</sup>|Non|Non|25|Non|Non|Non|
||30-90 kW 525-690 V<sup>2, 4)</sup>|Non|Non|25|Non|Non|Non|
|**H3**||||||||
|FC 102|1,1-45 kW 200-240 V|10|50|75|Non|Oui|Oui|
||1,1-90 kW 380-480 V|10|50|75|Non|Oui|Oui|
|**H4**||||||||
|FC 102|11-30 kW 525-690 V<sup>1)</sup>|Non|100|100|Non|Oui|Oui|
||37-90 kW 525-690 V<sup>2)</sup>|Non|150|150|Non|Oui|Oui|
|**Hx**<sup>3)</sup>||||||||
|FC 102|1,1-90 kW 525-600 V|Non|Non|Non|Non|Non|Non|

**Tableau 2.19  Résultats des essais CEM (émission)**

1) Protection de type B

- 2) Protection de type C

3) Les versions Hx peuvent être utilisées conformément à la norme EN/CEI 61800-3 catégorie C4.

- 4) T7, 37-90 kW conforme à la classe A groupe 1 avec un câble moteur de 25 m. Certaines restrictions s'appliquent à l'installation (contacter Danfoss pour plus de détails).

HX, H1, H2, H3, H4 ou H5 est défini dans le code de type en pos. 16-17 pour les filtres CEM

HX - aucun filtre CEM intégré dans le variateur de fréquence (unités de 600 V uniquement)

H1 - filtre CEM intégré. Conforme à la norme EN 55011 classe A1/B et EN/CEI 61800-3 catégorie 1/2

- H2 - pas de filtre CEM supplémentaire. Conforme à EN 55011 classe A2 et EN/CEI 61800-3 catégorie 3

- H3 - filtre CEM intégré. Conforme à la norme EN 55011 classe A1/B et EN/CEI 61800-3 catégorie 1/2

H4 - filtre CEM intégré. Conforme à EN 55011 classe A1 et EN/CEI 61800-3 catégorie 2

H5 - Versions marines. Conformes aux mêmes niveaux d'émissions que les versions H2

<span id="page-51"></span>

## 2.9.3 Généralités concernant les émissions d'harmoniques

## 2.9.4 Conditions d'émission harmonique

**Équipements raccordés au réseau public d'alimentation**

Un variateur de fréquence consomme un courant non sinusoïdal qui accroît le courant d'entrée IRMS. Un courant non sinusoïdal peut être transformé à l'aide d'une analyse de Fourier en une somme de courants sinusoïdaux de fréquences différentes, c'est-à-dire en harmoniques de courant In différents dont la fréquence de base est égale à 50 Hz :

||**I1**|**I5**|**I7**|
|---|---|---|---|
|Hz|50|250|350|

**Tableau 2.20 Harmoniques de courant**

Les harmoniques de courant ne contribuent pas directement à la consommation de puissance mais ils augmentent les pertes de chaleur de l'installation (transformateurs, câbles). Dans les installations caractérisées par un pourcentage élevé de charges redressées, maintenir les harmoniques de courant à un niveau faible afin d'éviter la surcharge du transformateur et la surchauffe des câbles.

![](../_img/p0051-10.png){width=291px}

**Illustration 2.33 Harmoniques de courant**

**AVIS!**

**Certains harmoniques de courant sont susceptibles de perturber les équipements de communication reliés au même transformateur ou de provoquer des résonances dans les connexions avec les batteries de correction du facteur de puissance.**

Pour produire des harmoniques de courant bas, le variateur de fréquence est doté en standard de bobines de circuit intermédiaire. Ceci permet habituellement de réduire le courant d'entrée IRMS de 40 %.

La distorsion de la tension d'alimentation secteur dépend de la taille des harmoniques de courant multipliée par l'impédance secteur à la fréquence concernée. La distorsion de tension totale THD est calculée à partir de chacun des harmoniques de courant selon la formule :

2 2 2 THD % = ~~U~~ 5<sup>+</sup><sup>~~U~~</sup> 7<sup>+ ... +</sup><sup>~~U~~</sup> N

(UN% de U)

|**Options**|**Définition**|
|---|---|
|1|CEI/EN 61000-3-2 Classe A pour équipement<br>triphasé équilibré (pour équipement professionnel<br>uniquementjusqu'à unepuissance totale de 1 kW).|
|2|CEI/EN 61000-3-12 Équipement 16 A-75 A et|
||équipement professionnel depuis 1 kW jusqu'à un|
||courant dephase de 16 A.|

**Tableau 2.21 Équipement raccordé**

## 2.9.5 Résultats des essais harmoniques (émission)

Les puissances allant jusqu'à PK75 en T2 et T4 sont conformes à la norme CEI/EN 61000-3-2 Classe A. Les puissances de P1K1 à P18K en T2 et jusqu'à P90K en T4 sont conformes à la norme CEI/EN 61000-3-12, tableau 4. Les puissances P110 - P450 en T4 respectent également la norme CEI/EN 61000-3-12 même si cela n'est pas obligatoire car les courants sont supérieurs à 75 A.

||**Harmoniques de c**|**ourant indiv**|**iduels In/I1 (%)**|
|---|---|---|---|
||**I5**<br>**I7**|**I11**|**I13**|
|**Réel**<br>**(typique)**|40<br>20|10|8|
|**Limite**||||
|**pour**|40<br>25|15|10|
|**Rsce≥120**||||
||**Taux de distorsion d**|**es harmoni**<br>**(%)**|**ques de courant**|
||**THD**||**PWHD**|
|**Réel**<br>**(typique)**|46||45|
|**Limite**||||
|**pour**|48||46|
|**Rsce≥120**||||

**Tableau 2.22 Résultats des essais harmoniques (émission)**

Si la puissance de court-circuit de l'alimentation Ssc est supérieure ou égale à :

SSC = 3 × RSCE × Usecteur × Iéqu = 3 × 120 × 400 × Iéqu au point d'interface entre l'alimentation de l'utilisateur et le système public (Rsce).

Il est de la responsabilité de l'installateur ou de l'utilisateur de l'équipement de s'assurer que l'équipement est raccordé uniquement à une alimentation avec une puissance de court-circuit Ssc supérieure ou égale à celle spécifiée ci-dessus. Consulter si nécessaire l'opérateur du réseau de distribution.

<span id="page-52"></span>

Les autres puissances peuvent être raccordées au réseau public d'alimentation après consultation de l'opérateur du réseau de distribution.

Conformité avec les directives des différents niveaux de système :

Les données des harmoniques de courant dans le Tableau 2.22 sont proposées en conformité avec la norme CEI/EN 61000-3-12 en rapport avec la norme produit concernant les Systèmes d'entraînement motorisés. Ces données peuvent être utilisées pour calculer l'influence des harmoniques de courant sur le système d'alimentation et pour documenter la conformité aux directives régionales concernées : IEEE 519 -1992 ; G5/4.

## 2.9.6 Conditions d'immunité

Les conditions d'immunité des variateurs de fréquence dépendent de l'environnement dans lequel ils sont installés. Les exigences sont plus strictes pour l'environnement industriel que pour les environnements résidentiels et commerciaux. Tous les variateurs de fréquence Danfoss sont conformes aux exigences pour l'environnement industriel et par conséquent aux exigences moindres des environnements résidentiels et commerciaux, offrant ainsi une importante marge de sécurité.

Afin de pouvoir documenter l'immunité à l'égard d'interférences provenant de phénomènes de commutation électrique, les essais suivants d'immunité ont été réalisés conformément aux normes de base suivantes :

- **EN 61000-4-2 (CEI 61000-4-2) :** décharges électrostatiques (DES). Simulation de l'influence des décharges électrostatiques générées par le corps humain.

- **EN 61000-4-3 (CEI 61000-4-3) :** champ électromagnétique rayonné à modulation d'amplitude : simulation de l'influence des radars, matériels de radiodiffusion et appareils de communication mobiles.

- **EN 61000-4-4 (CEI 61000-4-4) :** rafales. Simulation d'interférences provoquées par un contacteur en ouverture, un relais ou un dispositif analogue.

- **EN 61000-4-5 (CEI 61000-4-5) :** transitoires. Simulation de transitoires provoqués, par exemple, par la foudre dans des installations situées à proximité.

- **EN 61000-4-6 (CEI 61000-4-6) :** mode commun RF. Simulation de l'effet d'équipement de transmission connecté par des câbles de raccordement.

<span id="page-53"></span>

#### Voir le Tableau 2.23.

|**Norme de base**|**Rafale**<br>**CEI 61000-4-4**|**Surtension**<br>**CEI 61000-4-5**|**Décharge**<br>**électro-**<br>**statique**<br>**CEI**<br>**61000-4-2**|**Champ électromagnétique**<br>**rayonné**<br>**CEI 61000-4-3**|**Tension mode**<br>**commun RF**<br>**CEI 61000-4-6**|
|---|---|---|---|---|---|
|**Critère d'acceptation**|**B**|**B**|**B**|**A**|**A**|
|**Plage de tension : 200-240 V,**|**380-500 V, 525-60**|**0 V, 525-690 V**||||
|Ligne|4 kV CM|2 kV/2 Ω DM<br>4 kV/12 Ω CM|—|—|10 VRMS|
|Moteur|4 kV CM|4 kV/2 Ω<sup>1)</sup>|—|—|10 VRMS|
|Frein|4 kV CM|4 kV/2 Ω<sup>1)</sup>|—|—|10 VRMS|
|Répartition de la charge|4 kV CM|4 kV/2 Ω<sup>1)</sup>|—|—|10 VRMS|
|Fils de commande|2 kV CM|2 kV/2 Ω<sup>1)</sup>|—|—|10 VRMS|
|Bus standard|2 kV CM|2 kV/2 Ω<sup>1)</sup>|—|—|10 VRMS|
|Fils du relais|2 kV CM|2 kV/2 Ω<sup>1)</sup>|—|—|10 VRMS|
|Options d'application et bus|2 kV CM|2 kV/2 Ω<sup>1)</sup>|—|—|10 VRMS|
|Câble LCP|2 kV CM|2 kV/2 Ω<sup>1)</sup>|—|—|10 VRMS|
|Alimentation externe 24 V<br>CC|2 V CM|0,5 kV/2 Ω DM<br>1 kV/12 Ω CM|—|—|10 VRMS|
|Protection|—|—|8 kV AD<br>6 kV CD|10 V/m|—|

**Tableau 2.23 Schéma d'immunité CEM**

1) Injection sur blindage de câble AD : rejet d'air CD : décharge de contact CM : mode commun DM : mode différentiel

<span id="page-54"></span>
