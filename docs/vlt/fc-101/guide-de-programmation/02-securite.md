# 2 Sécurité

## 2.1 Symboles de sécurité

Les symboles suivants sont utilisés dans la documentation Danfoss.

**DANGER**

Indique une situation dangereuse qui, si elle n’est pas évitée, entraînera des blessures graves, voire mortelles.

**AVERTISSEMENT**

Indique une situation dangereuse qui, si elle n’est pas évitée, peut entraîner des blessures graves, voire mortelles.

**ATTENTION**

Indique une situation dangereuse qui, si elle n’est pas évitée, peut entraîner des blessures superficielles à modérées.

**REMARQUE**

Donne des informations considérées comme importantes, mais ne présentant pas de danger (p. ex. messages concernant des dégâts matériels).

Le guide comprend également des symboles d’avertissement ISO relatifs aux surfaces chaudes et au risque de brûlure, à la haute tension et aux chocs électriques, ainsi que des références aux instructions.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td></td><td>Symbole d’avertissement ISO pour les surfaces chaudes et le risque de brûlure</td></tr>
<tr><td></td><td>Symbole d’avertissement ISO pour la haute tension et les chocs électriques</td></tr>
<tr><td></td><td>Symbole d’action ISO pour référence aux instructions</td></tr>
</table>
</div>

## 2.2 Personnel qualifié

Afin de garantir l’utilisation du produit sans problème et en toute sécurité, le transport, le stockage, l’installation, le fonctionnement et la maintenance doivent être assurés de manière adéquate et fiable. Seul le personnel qualifié est autorisé à installer et utiliser cet équipement.

Par définition, le personnel qualifié est un personnel formé, autorisé à installer, mettre en service et maintenir l’équipement, les systèmes et les circuits conformément aux lois et aux réglementations en vigueur. En outre, le personnel qualifié doit être familiarisé avec les instructions et les mesures de sécurité décrites dans ce guide.

## 2.3 Précautions de sécurité

**AVERTISSEMENT**

##### TENSION DANGEREUSE

Les variateurs de fréquence contiennent une tension dangereuse lorsqu’ils sont raccordés au réseau CA ou aux bornes CC. Le non-respect de la réalisation de l’installation, du démarrage et de la maintenance par du personnel qualifié peut entraîner la mort ou des blessures graves.

l L’installation, le démarrage et la maintenance ne doivent être effectués que par du personnel qualifié.

<span id="page-12"></span>

**AVERTISSEMENT**

##### DÉMARRAGE IMPRÉVU

Lorsque le variateur est connecté au réseau CA, à l’alimentation CC ou est en répartition de la charge, le moteur peut démarrer à tout moment. Un démarrage imprévu pendant la programmation, une opération d’entretien ou de réparation peut entraîner la mort, des blessures graves ou des dégâts matériels. Démarrer le moteur par un commutateur externe, un ordre de bus de terrain, un signal de référence d’entrée, à partir du panneau de commande local (LCP), par commande à distance à l’aide du logiciel MCT 10 ou suite à la suppression d’une condition de panne.

- Déconnecter le variateur du réseau.

- Appuyer sur la touche _[Off/Reset]_ sur le LCP avant de programmer les paramètres.

- Vérifier que le variateur est entièrement câblé et assemblé lorsqu’il est raccordé au réseau CA, à l’alimentation CC ou en répartition de la charge.

**AVERTISSEMENT**

##### TEMPS DE DÉCHARGE

Le variateur contient des condensateurs de bus CC qui peuvent rester chargés même lorsque le variateur n’est pas alimenté. Une haute tension peut être présente même lorsque les voyants d’avertissement sont éteints.

Le non-respect du temps d’attente spécifié après la mise hors tension avant un entretien ou une réparation peut entraîner des blessures graves, voire mortelles.

- Arrêter le moteur.

- Déconnecter le réseau CA, les moteurs à magnétisation permanente et les alimentations à distance du bus CC, y compris les batteries de secours, les alimentations sans interruption et les connexions du bus CC à d’autres variateurs.

- Attendre que les condensateurs soient complètement déchargés. Le temps d’attente minimal est spécifié dans le tableau _Temps de décharge_ et est également indiqué sur la plaque signalétique située sur le dessus du variateur.

- Avant une intervention d’entretien ou de réparation, utiliser un dispositif de mesure de tension approprié pour s’assurer que les condensateurs sont complètement déchargés.

**Tableau 2: Temps de décharge**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Tension [V]</strong></th><th><strong>Plage de puissance [kW (HP)]</strong></th><th><strong>Temps d’attente minimum (minutes)</strong></th></tr>
<tr><td>3x200</td><td>0.25–3.7 (0.33–5)</td><td>4</td></tr>
<tr><td>3x200</td><td>5.5–11 (7–15)</td><td>15</td></tr>
<tr><td>3x400</td><td>0.37–7.5 (0.5–10)</td><td>4</td></tr>
<tr><td>3x400</td><td>11–90 (15–125)</td><td>15</td></tr>
<tr><td>3x600</td><td>2.2–7.5 (3–10)</td><td>4</td></tr>
<tr><td>3x600</td><td>11–90 (15–125)</td><td>15</td></tr>
</table>
</div>

<span id="page-13"></span>

**AVERTISSEMENT**

##### RISQUE DE CHOC ÉLECTRIQUE – RISQUE DE COURANT DE FUITE

Les courants de fuite dépassent 3,5 mA. Si le variateur n’est pas correctement raccordé à la protection par mise à la terre (PE), cela peut entraîner des blessures graves, voire mortelles.

- Veiller à ce que le conducteur de protection par mise à la terre renforcée soit conforme à la norme CEI 60364-5-54 cl. 543.7 ou aux réglementations de sécurité locales pour les équipements à courant de contact élevé. La protection de mise à la terre renforcée du variateur peut être réalisée avec :

- un conducteur PE d’une section minimale de 10 mm<sup>2</sup> (8 AWG) Cu ou 16 mm<sup>2</sup> (6 AWG) Al.

- un conducteur PE supplémentaire de la même section que le conducteur PE d’origine spécifié par la norme CEI 60364-5-54, avec une section minimale de 2,5 mm<sup>2</sup> (14 AWG) (avec protection mécanique) ou 4 mm<sup>2</sup> (12 AWG) (sans protection mécanique).

- un conducteur PE entièrement enfermé dans une protection ou protégé sur toute sa longueur contre les dommages mécaniques.

- une partie de conducteur PE d’un câble de puissance multiconducteur avec une section de conducteur PE minimale de 2,5 mm<sup>2</sup> (14 AWG) (avec connexion à demeure ou enfichable au moyen d’un connecteur industriel. Le câble de puissance multiconducteur doit être installé avec un serre-câble approprié).

- REMARQUE : Dans la norme CEI/EN 60364-5-54 cl. 543.7 et certaines normes d’application (p. ex. CEI/ EN 60204-1), la limite pour l’exigence d’un conducteur de protection de mise à la terre renforcée est un courant de fuite de 10 mA.

**AVERTISSEMENT**

##### DANGERS LIÉS À L’ÉQUIPEMENT

Tout contact avec les arbres tournants et les matériels électriques peut entraîner des blessures graves voire mortelles.

- L’installation, le démarrage et la maintenance doivent être effectués par du personnel qualifié uniquement.

- Veiller à ce que tous les travaux électriques soient conformes aux réglementations électriques locales et nationales.

- Suivre les procédures décrites dans ce manuel.

**ATTENTION**

##### DANGER DE PANNE INTERNE

Une panne interne dans le variateur peut entraîner des blessures graves si le variateur n’est pas correctement fermé.

l Avant d’appliquer de la puissance, s’assurer que tous les caches de sécurité sont en place et fermement fixés.

<span id="page-14"></span>
