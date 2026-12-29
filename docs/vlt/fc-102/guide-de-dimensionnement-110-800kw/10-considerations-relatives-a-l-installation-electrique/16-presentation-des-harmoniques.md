# 10.16 Présentation des harmoniques

Les charges non linéaires comme celles présentes avec les variateurs ne peuvent pas absorber le courant uniformément à partir de la ligne électrique. Ce courant non sinusoïdal présente des composants qui sont des multiples de la fréquence fondamentale du courant. Ces composants sont appelés harmoniques. Il est important de contrôler la distorsion harmonique totale de l'alimentation secteur. Même si les harmoniques de courant n'affectent pas directement la consommation d'énergie électrique, elles génèrent de la chaleur dans les câbles et les transformateurs, qui peut affecter d'autres dispositifs sur la même ligne électrique.

## 10.16.1 Analyse des harmoniques

Étant donné que les harmoniques accroissent les déperditions de chaleur, il est important de penser aux harmoniques lors de la conception des systèmes afin d'éviter toute surcharge du transformateur, des bobines d'induction et du câblage. Si nécessaire, analyser les harmoniques du système afin de déterminer les effets de l'équipement.

Un courant non sinusoïdal peut être transformé par la méthode de Fourier en courants sinusoïdaux de fréquences différentes, c'est-à-dire en harmoniques de courant IN différentes dont la fréquence fondamentale est égale à 50 ou 60 Hz.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Abréviation</strong></th><th><strong>Description</strong></th></tr>
<tr><td>f1</td><td>Fréquence fondamentale (50 ou 60 Hz)</td></tr>
<tr><td>I1</td><td>Courant à la fréquence fondamentale</td></tr>
<tr><td>U1</td><td>Tension à la fréquence fondamentale</td></tr>
<tr><td>In</td><td>Courant à la n<sup>e</sup> fréquence harmonique</td></tr>
<tr><td>Un</td><td>Tension à la n<sup>e</sup> fréquence harmonique</td></tr>
<tr><td>n</td><td>Ordre des harmoniques</td></tr>
</table>
</div>

La distorsion de la tension d'alimentation secteur dépend de la taille des harmoniques de courant multipliée par l'impédance secteur à la fréquence concernée. La distorsion de tension totale (THDi) est calculée à partir de chacun des harmoniques de courant selon la formule :

_U_ 25 + _U_ 27 + ... + _U_ 2n _THDi_ = U

## 10.16.2 Effet des harmoniques dans un système de distribution de puissance

Sur l'Illustration 10.28, un transformateur est connecté côté primaire à un point de couplage commun PCC1, sur l'alimentation en moyenne tension. Le transformateur présente une impédance Zxfr et alimente plusieurs charges. Le point de couplage commun où toutes les charges sont connectées est PCC2. Chaque charge se connecte via des câbles présentant une impédance Z1, Z2, Z3.

![](../_img/p0189-13.png){width=307px}

**Tableau 10.41 Abréviations associées aux harmoniques**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th></th><th><strong>Courant fondamental (I1)</strong></th><th colspan="3"><strong>Harmoniques de courant (In)</strong></th></tr>
<tr><td>Courant</td><td>I1</td><td>I5</td><td>I7</td><td>I11</td></tr>
<tr><td>Fréquence</td><td>50 Hz</td><td>250 Hz</td><td>350 Hz</td><td>550 Hz</td></tr>
</table>
</div>

**Tableau 10.42 Courants fondamentaux et harmoniques de courant**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>PCC</td><td>Point de couplage commun</td></tr>
<tr><td>MT</td><td>Moyenne tension</td></tr>
<tr><td>BT</td><td>Basse tension</td></tr>
<tr><td>Zxfr</td><td>Impédance du transformateur</td></tr>
<tr><td>Z#</td><td>Résistance et inductance de modélisation dans le câblage</td></tr>
</table>
</div>

**Illustration 10.28 Petit réseau de distribution**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Courant</strong></th><th colspan="5"><strong>Harmoniques de courant</strong></th></tr>
<tr><td></td><td>IRMS</td><td>I1</td><td>I5</td><td>I7</td><td>I11-49</td></tr>
<tr><td>Courant d'entrée</td><td>1,0</td><td>0,9</td><td>0,5</td><td>0,2</td><td>&lt;0,1</td></tr>
</table>
</div>

**Tableau 10.43 Comparaison entre les harmoniques de courant et le courant d'entrée RMS**

<span id="page-190"></span>

Les harmoniques de courant prélevées par des charges non linéaires provoquent une distorsion de la tension en raison de la baisse de cette dernière sur les impédances du réseau de distribution. Des impédances supérieures entraînent des niveaux plus élevés de distorsion de la tension.

La distorsion de courant est liée aux performances des appareils et à la charge individuelle. La distorsion de tension est quant à elle liée aux performances du système. Il est impossible de déterminer la distorsion de tension sur le PCC en ne connaissant que les performances d'harmoniques de la charge. Pour prévoir la distorsion sur le PCC, la configuration du système de distribution et les impédances associées doivent être identifiées.

Un terme couramment utilisé pour décrire l'impédance d'un réseau est le rapport de court-circuit Rsce, défini comme le rapport entre la puissance apparente de court-circuit de l'alimentation au point PCC (Ssc) et la puissance apparente nominale _Ssc_ de la charge (Séqu). _Rsce_ = _Séqu_

_U_<sup>2</sup> où _Ssc_ = et _Séqu_ = _U_ × _Iéqu Zalimentation_

**Effets négatifs des harmoniques**

- Les harmoniques de courant contribuent à des pertes système (dans le câblage, le transformateur).

- La distorsion de tension des harmoniques entraîne des perturbations sur les autres charges et augmente leurs pertes.

## 10.16.3 Normes CEI sur les harmoniques

Dans la plupart des pays européens, la base de l'estimation objective de la qualité du secteur est la loi sur la compatibilité électromagnétique des dispositifs (EMVG). La conformité à ces réglementations garantit que tous les dispositifs et réseaux connectés aux systèmes de distribution électrique répondent à l'usage prévu sans générer de problèmes.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Standard</strong></th><th><strong>Déﬁnition</strong></th></tr>
<tr><td>EN 61000-2-2, EN 61000-2-4, EN 50160</td><td>Déﬁnissent les limites de tension secteur requises par les réseaux d'alimentation industriels et publics.</td></tr>
<tr><td>EN 61000-3-2, 61000-3-12</td><td>Régulent la perturbation secteur générée par les dispositifs connectés dans des produits à courant plus faible.</td></tr>
<tr><td>EN 50178</td><td>Surveille les équipements électroniques utilisés sur les installations électriques.</td></tr>
</table>
</div>

**Tableau 10.44 Normes de conception EN pour la qualité de la puissance du secteur**

Deux normes européennes traitent des harmoniques sur la plage de fréquences 0-9 kHz :

**EN 61000-2-2 (Niveaux de compatibilité pour les perturbations conduites à basse fréquence et la transmission des signaux sur les réseaux publics d'alimentation à basse tension)**

La norme EN 61000-2-2 définit les exigences des niveaux de compatibilité du point de couplage commun (PCC) des systèmes CA basse tension sur un réseau d'alimentation public. Les limites sont spécifiées uniquement pour la tension des harmoniques et la distorsion harmonique totale de la tension. La norme EN 61000-2-2 ne définit pas les limites pour les harmoniques de courant. Dans les cas où la distorsion harmonique totale THD(V) = 8 %, les limites du PCC sont identiques à celles spécifiées dans la norme EN 61000-2-4 pour la classe 2.

<span id="page-191"></span>

### EN 61000-2-4 (Niveaux de compatibilité dans les installations industrielles pour les perturbations conduites à basse fréquence)

La norme EN 61000-2-4 définit les exigences des niveaux de compatibilité sur les réseaux industriels et privés. Cette norme définit également les trois classes suivantes d'environnements électromagnétiques :

- La classe 1 concerne les niveaux de compatibilité inférieurs au réseau d'alimentation public qui affectent les équipements sensibles aux interférences (équipement de laboratoire, quelques appareils d'automatisation et certains dispositifs de protection).

- La classe 2 concerne les niveaux de compatibilité égaux au réseau d'alimentation public. Elle s'applique aux PCC sur le réseau d'alimentation public et aux points de couplage internes (IPC) sur les réseaux d'alimentation industriels ou privés. Tout équipement conçu pour fonctionner sur un réseau d'alimentation public est autorisé dans cette classe.

- La classe 3 concerne les niveaux de compatibilité supérieurs au réseau d'alimentation public. Cette classe s'applique uniquement aux IPC dans les environnements industriels. Utiliser cette classe quand les équipements suivants sont présents :

   - grands variateurs .

   - machines à souder .

   - grands moteurs démarrant fréquemment .

   - charges variant rapidement.

Généralement, une classe ne peut pas être définie au préalable sans tenir compte de l'équipement prévu et des procédés destinés à être utilisés dans l'environnement. Les variateurs VLT<sup>®</sup> High-Power Drives respectent les limites de la classe 3 dans des conditions de système d'alimentation typique (RSC > 10 ou Vk Line < 10 %).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Ordre des harmoniques (h)</strong></th><th><strong>Classe 1 (Vh%)</strong></th><th><strong>Classe 2 (Vh%)</strong></th><th><strong>Classe 3 (Vh%)</strong></th></tr>
<tr><td>5</td><td>3</td><td>6</td><td>8</td></tr>
<tr><td>7</td><td>3</td><td>5</td><td>7</td></tr>
<tr><td>11</td><td>3</td><td>3,5</td><td>5</td></tr>
<tr><td>13</td><td>3</td><td>3</td><td>4,5</td></tr>
<tr><td>17</td><td>2</td><td>2</td><td>4</td></tr>
<tr><td>17˂h ≤ 49</td><td>2,27 x (17/h) - 0,27</td><td>2,27 x (17/h) - 0,27</td><td>4,5 x (17/h) - 0,5</td></tr>
</table>
</div>

**Tableau 10.45 Niveaux de compatibilité des harmoniques**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th></th><th><strong>Classe 1</strong></th><th><strong>Classe 2</strong></th><th><strong>Classe 3</strong></th></tr>
<tr><td>THDv</td><td>5%</td><td>8%</td><td>10%</td></tr>
</table>
</div>

**Tableau 10.46 Niveaux de compatibilité pour la distorsion harmonique totale THDv**

## 10.16.4 Compatibilité harmonique

Les variateurs Danfoss sont conformes aux normes suivantes :

- IEC61000-2-4

- IEC61000-3-4

- G5/4

<span id="page-192"></span>

## 10.16.5 Atténuation des harmoniques

Dans les situations où une suppression supplémentaire des harmoniques est nécessaire, Danfoss propose le matériel d'atténuation suivant :

- VLT<sup>®</sup> 12-pulse Drives

- VLT<sup>®</sup> Low Harmonic Drives

- VLT<sup>®</sup> Advanced Harmonic Filters

- VLT<sup>®</sup> Advanced Active Filters

Le choix de la solution appropriée dépend de plusieurs facteurs :

- réseau (distorsion de fond, déséquilibre du réseau, résonance et type d'alimentation (transformateur/générateur)) .

- application (profil, nombre et taille des charges) .

- exigences/réglementations locales/nationales (comme IEEE 519, CEI et G5/4) .

- coût total de propriété (coûts initiaux, rendement et maintenance).

## 10.16.6 Calcul d'harmoniques

Utiliser le logiciel gratuit Danfoss MCT 31 afin de déterminer le degré de pollution en termes de tension sur le réseau, ainsi que les mesures à prendre. Le VLT<sup>®</sup> [Harmonic Calculation MCT 31 est disponible sur www.danfoss.com.](http://www.danfoss.com)

<span id="page-193"></span>
