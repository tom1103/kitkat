# 2.9 Généralités concernant les normes CEM

Les interférences électriques sont généralement produites par conduction à des fréquences comprises entre 150 kHz et 30 MHz. Des interférences en suspension dans l'air émanant du système du variateur de fréquence (30 MHz-1 GHz) sont notamment générées par l'onduleur, le câble du moteur et le moteur.

Comme le montre l'Illustration 2.32, les courants de fuite sont imputables à la capacitance dans le câble moteur et au rapport dU/dt élevé de la tension du moteur.

La mise en œuvre d'un câble moteur blindé augmente le courant de fuite (voir l'Illustration 2.32) car les câbles blindés ont une capacité par rapport à la terre supérieure à celle des câbles non blindés. L'absence de filtrage du courant de fuite se traduit par une perturbation accentuée du réseau dans la plage d'interférence radioélectrique inférieure à 5 MHz environ. Étant donné que le courant de fuite (I1) est renvoyé vers l'unité via le blindage (I3), en principe, le champ électromagnétique (I4) émis par le câble blindé du moteur est donc faible, conformément à l'Illustration 2.32.

Le blindage réduit l'interférence rayonnée mais augmente les perturbations basses fréquences sur le secteur. Relier le blindage du câble moteur à la fois au côté moteur et au côté variateur de fréquence. Pour cela, il convient d'utiliser les brides pour blindage intégrées afin d'éviter des extrémités blindées torsadées (queues de cochon). Les queues de cochon augmentent l'impédance du blindage à des fréquences élevées, ce qui réduit l'effet du blindage et accroît le courant de fuite (I4).

En cas d'utilisation d'un câble blindé pour le relais, le câble de commande, l'interface signal et le frein, raccorder le blindage à la protection, aux deux extrémités. Dans certaines situations, il peut s'avérer nécessaire d'interrompre le blindage pour éviter les boucles de courant.

![](../_img/p0048-09.png){width=628px}

**Illustration 2.32 Situation à l'origine de courants de fuite**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>1</td><td>Fil de terre</td><td>4</td><td>Variateur de fréquence</td></tr>
<tr><td>2</td><td>Écran</td><td>5</td><td>Câble moteur blindé</td></tr>
<tr><td>3</td><td>Alimentation secteur CA</td><td>6</td><td>Moteur</td></tr>
</table>
</div>

**Tableau 2.16 Légende de l'Illustration 2.32**

En cas de raccordement du blindage sur une plaque destinée au montage du variateur de fréquence, cette plaque doit être métallique afin de pouvoir renvoyer les courants de blindage vers l'appareil. Il importe également d'assurer un bon contact électrique à partir de la plaque de montage à travers les vis de montage et jusqu'au châssis du variateur de fréquence.

En cas d'utilisation de câbles non blindés, certaines exigences en matière d'émission ne sont pas respectées mais les exigences d'immunité sont respectées.

<span id="page-49"></span>

Utiliser les câbles de moteur et de la résistance de freinage les plus courts possibles pour réduire le niveau d'interférences émises par le système dans son ensemble (unité et installation). Éviter de placer les câbles du moteur et du frein à côté de câbles sensibles aux perturbations. Les interférences radioélectriques supérieures à 50 MHz (rayonnées) sont générées en particulier par les électroniques de commande. Consulter pour plus d'informations sur la CEM.

## 2.9.1 Conditions d'émission

Conformément à la norme produit CEM EN/CEI 61800-3:2004 pour les variateurs de fréquence à vitesse variable, les conditions CEM dépendent de l'usage prévu du variateur de fréquence. Quatre catégories sont définies dans la norme produit CEM. Ces définitions, ainsi que les conditions des émissions transmises sur l'alimentation secteur, sont présentées dans le Tableau 2.17.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Catégorie</strong></th><th><strong>Définition</strong></th><th><strong>Condition d'émission transmise selon les limites indiquées dans EN 55011</strong></th></tr>
<tr><td>C1</td><td>Variateurs de fréquence installés dans un environnement premier (habitat et commerce) avec une tension d'alimentation inférieure à 1 000 V.</td><td>Classe B</td></tr>
<tr><td>C2</td><td>Variateurs de fréquence installés dans un environnement premier (habitat et commerce) avec une tension d'alimentation inférieure à 1 000 V, qui ne sont ni enfichables ni amovibles et prévus pour être installés et mis en service par un professionnel.</td><td>Classe A groupe 1</td></tr>
<tr><td>C3</td><td>Variateurs de fréquence installés dans un environnement second (industriel) avec une tension d'alimentation inférieure à 1 000 V.</td><td>Classe A groupe 2</td></tr>
<tr><td>C4</td><td>Variateurs de fréquence installés dans un environnement second avec une tension d'alimentation égale ou supérieure à 1 000 V ou un courant nominal égal ou supérieur à 400 A ou prévus pour un usage dans des systèmes complexes.</td><td>Aucune limite.<br>Un plan CEM doit être effectué.</td></tr>
</table>
</div>

**Tableau 2.17 Conditions d'émission**

Lorsque les normes d'émissions génériques (transmises) sont utilisées, les variateurs de fréquence doivent être conformes aux limites suivantes :

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Environnement</strong></th><th><strong>Norme générique</strong></th><th><strong>Condition d'émission transmise selon les limites indiquées dans EN 55011</strong></th></tr>
<tr><td>Environnement premier<br>(habitat et commerce)</td><td>Norme EN/CEI 61000-6-3 concernant les émissions dans les environnements résidentiels, commerciaux et de l'industrie légère.</td><td>Classe B</td></tr>
<tr><td>Environnement second (environnement industriel)</td><td>Norme EN/CEI 61000-6-4 concernant les émissions dans les environnements industriels.</td><td>Classe A groupe 1</td></tr>
</table>
</div>

**Tableau 2.18 Limites des normes d'émission génériques**

<span id="page-50"></span>

## 2.9.2 Résultats des essais CEM

Les résultats des essais suivants ont été obtenus sur un système regroupant un variateur de fréquence, un câble de commande blindé, un boîtier de commande doté d'un potentiomètre ainsi qu'un moteur et un câble moteur blindé à une fréquence de commutation nominale. Dans le Tableau 2.19, les longueurs maximum de câble pour obtenir la conformité sont indiquées.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Filtre de type RFI</strong></th><th></th><th colspan="3"><strong>Émission transmise</strong></th><th colspan="3"><strong>Émission par rayonnement</strong></th></tr>
<tr><td></td><td></td><td colspan="3"><strong>Longueur de câble [m]</strong></td><td colspan="3"><strong>Longueur de câble [m]</strong></td></tr>
<tr><td rowspan="2"><strong>Normes et exigences</strong></td><td><strong>EN 55011</strong></td><td><strong>Classe B</strong> Habitat, commerce et industrie légère</td><td><strong>Classe A groupe 1</strong> Environ-nement industriel</td><td><strong>Classe A groupe 2</strong> Environ-nement industriel</td><td><strong>Classe B</strong> Habitat, commerce et industrie légère</td><td><strong>Classe A</strong><br><strong>groupe 1</strong> Environnement industriel</td><td><strong>Classe A</strong><br><strong>groupe 2</strong> Environnement industriel</td></tr>
<tr><td><strong>EN/CEI 61800-3</strong></td><td><strong>Catégorie C1</strong><br>Environ-nement premier, habitat et commerce</td><td><strong>Catégorie C2</strong> Environ-nement premier, habitat et commerce</td><td><strong>Catégorie C3</strong><br>Environ-nement second, industriel</td><td><strong>Catégorie C1</strong> Environ-nement premier, habitat et commerce</td><td><strong>Catégorie C2</strong> Environnement premier, habitat et commerce</td><td><strong>Catégorie C3</strong> Environnement second, industriel</td></tr>
<tr><td colspan="8"><strong>H1</strong></td></tr>
<tr><td>FC 102</td><td>1,1-45 kW 200-240 V</td><td>50</td><td>150</td><td>150</td><td>Non</td><td>Oui</td><td>Oui</td></tr>
<tr><td></td><td>1,1-90 kW 380-480 V</td><td>50</td><td>150</td><td>150</td><td>Non</td><td>Oui</td><td>Oui</td></tr>
<tr><td colspan="7"><strong>H2</strong></td><td></td></tr>
<tr><td>FC 102</td><td>1,1-3,7 kW 200-240 V</td><td>Non</td><td>Non</td><td>5</td><td>Non</td><td>Non</td><td>Non</td></tr>
<tr><td></td><td>5,5-45 kW 200-240 V</td><td>Non</td><td>Non</td><td>25</td><td>Non</td><td>Non</td><td>Non</td></tr>
<tr><td></td><td>1,1-7,5 kW 380-500 V</td><td>Non</td><td>Non</td><td>5</td><td>Non</td><td>Non</td><td>Non</td></tr>
<tr><td></td><td>11-90 kW 380-500 V<sup>4)</sup></td><td>Non</td><td>Non</td><td>25</td><td>Non</td><td>Non</td><td>Non</td></tr>
<tr><td></td><td>11-22 kW 525-690 V <sup>1, 4)</sup></td><td>Non</td><td>Non</td><td>25</td><td>Non</td><td>Non</td><td>Non</td></tr>
<tr><td></td><td>30-90 kW 525-690 V <sup>2, 4)</sup></td><td>Non</td><td>Non</td><td>25</td><td>Non</td><td>Non</td><td>Non</td></tr>
<tr><td colspan="8"><strong>H3</strong></td></tr>
<tr><td>FC 102</td><td>1,1-45 kW 200-240 V</td><td>10</td><td>50</td><td>75</td><td>Non</td><td>Oui</td><td>Oui</td></tr>
<tr><td></td><td>1,1-90 kW 380-480 V</td><td>10</td><td>50</td><td>75</td><td>Non</td><td>Oui</td><td>Oui</td></tr>
<tr><td colspan="8"><strong>H4</strong></td></tr>
<tr><td>FC 102</td><td>11-30 kW 525-690 V <sup>1)</sup></td><td>Non</td><td>100</td><td>100</td><td>Non</td><td>Oui</td><td>Oui</td></tr>
<tr><td></td><td>37-90 kW 525-690 V<sup>2)</sup></td><td>Non</td><td>150</td><td>150</td><td>Non</td><td>Oui</td><td>Oui</td></tr>
<tr><td colspan="8"><strong>Hx</strong><sup>3)</sup></td></tr>
<tr><td>FC 102</td><td>1,1-90 kW 525-600 V</td><td>Non</td><td>Non</td><td>Non</td><td>Non</td><td>Non</td><td>Non</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th></th><th><strong>I1</strong></th><th><strong>I5</strong></th><th><strong>I7</strong></th></tr>
<tr><td>Hz</td><td>50</td><td>250</td><td>350</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Options</strong></th><th><strong>Définition</strong></th></tr>
<tr><td>1</td><td>CEI/EN 61000-3-2 Classe A pour équipement triphasé équilibré (pour équipement professionnel uniquement jusqu'à une puissance totale de 1 kW).</td></tr>
<tr><td>2</td><td>CEI/EN 61000-3-12 Équipement 16 A-75 A et équipement professionnel depuis 1 kW jusqu'à un courant de phase de 16 A.</td></tr>
</table>
</div>

**Tableau 2.21 Équipement raccordé**

## 2.9.5 Résultats des essais harmoniques (émission)

Les puissances allant jusqu'à PK75 en T2 et T4 sont conformes à la norme CEI/EN 61000-3-2 Classe A. Les puissances de P1K1 à P18K en T2 et jusqu'à P90K en T4 sont conformes à la norme CEI/EN 61000-3-12, tableau 4. Les puissances P110 - P450 en T4 respectent également la norme CEI/EN 61000-3-12 même si cela n'est pas obligatoire car les courants sont supérieurs à 75 A.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"></th><th colspan="4"><strong>Harmoniques de courant individuels In/I1 (%)</strong></th></tr>
<tr><td><strong>I5</strong></td><td><strong>I7</strong></td><td><strong>I11</strong></td><td><strong>I13</strong></td></tr>
<tr><td><strong>Réel (typique)</strong></td><td>40</td><td>20</td><td>10</td><td>8</td></tr>
<tr><td><strong>Limite pour Rsce≥120</strong></td><td>40</td><td>25</td><td>15</td><td>10</td></tr>
<tr><td rowspan="2"></td><td colspan="4"><strong>Taux de distorsion des harmoniques de courant (%)</strong></td></tr>
<tr><td colspan="2"><strong>THD</strong></td><td colspan="2"><strong>PWHD</strong></td></tr>
<tr><td><strong>Réel (typique)</strong></td><td colspan="2">46</td><td colspan="2">45</td></tr>
<tr><td><strong>Limite pour Rsce≥120</strong></td><td colspan="2">48</td><td colspan="2">46</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Norme de base</strong></th><th><strong>Rafale</strong><br><strong>CEI 61000-4-4</strong></th><th><strong>Surtension CEI 61000-4-5</strong></th><th><strong>Décharge électro-statique CEI 61000-4-2</strong></th><th><strong>Champ électromagnétique rayonné</strong><br><strong>CEI 61000-4-3</strong></th><th><strong>Tension mode commun RF CEI 61000-4-6</strong></th></tr>
<tr><td><strong>Critère d'acceptation</strong></td><td><strong>B</strong></td><td><strong>B</strong></td><td><strong>B</strong></td><td><strong>A</strong></td><td><strong>A</strong></td></tr>
<tr><td colspan="6"><strong>Plage de tension : 200-240 V, 380-500 V, 525-600 V, 525-690 V</strong></td></tr>
<tr><td>Ligne</td><td>4 kV CM</td><td>2 kV/2 Ω DM<br>4 kV/12 Ω CM</td><td>—</td><td>—</td><td>10 VRMS</td></tr>
<tr><td>Moteur</td><td>4 kV CM</td><td>4 kV/2 Ω <sup>1)</sup></td><td>—</td><td>—</td><td>10 VRMS</td></tr>
<tr><td>Frein</td><td>4 kV CM</td><td>4 kV/2 Ω<sup>1)</sup></td><td>—</td><td>—</td><td>10 VRMS</td></tr>
<tr><td>Répartition de la charge</td><td>4 kV CM</td><td>4 kV/2 Ω <sup>1)</sup></td><td>—</td><td>—</td><td>10 VRMS</td></tr>
<tr><td>Fils de commande</td><td>2 kV CM</td><td>2 kV/2 Ω<sup>1)</sup></td><td>—</td><td>—</td><td>10 VRMS</td></tr>
<tr><td>Bus standard</td><td>2 kV CM</td><td>2 kV/2 Ω<sup>1)</sup></td><td>—</td><td>—</td><td>10 VRMS</td></tr>
<tr><td>Fils du relais</td><td>2 kV CM</td><td>2 kV/2 Ω <sup>1)</sup></td><td>—</td><td>—</td><td>10 VRMS</td></tr>
<tr><td>Options d'application et bus</td><td>2 kV CM</td><td>2 kV/2 Ω <sup>1)</sup></td><td>—</td><td>—</td><td>10 VRMS</td></tr>
<tr><td>Câble LCP</td><td>2 kV CM</td><td>2 kV/2 Ω <sup>1)</sup></td><td>—</td><td>—</td><td>10 VRMS</td></tr>
<tr><td>Alimentation externe 24 V CC</td><td>2 V CM</td><td>0,5 kV/2 Ω DM 1 kV/12 Ω CM</td><td>—</td><td>—</td><td>10 VRMS</td></tr>
<tr><td>Protection</td><td>—</td><td>—</td><td>8 kV AD 6 kV CD</td><td>10 V/m</td><td>—</td></tr>
</table>
</div>

**Tableau 2.23 Schéma d'immunité CEM**

1) Injection sur blindage de câble AD : rejet d'air CD : décharge de contact CM : mode commun DM : mode différentiel

<span id="page-54"></span>
