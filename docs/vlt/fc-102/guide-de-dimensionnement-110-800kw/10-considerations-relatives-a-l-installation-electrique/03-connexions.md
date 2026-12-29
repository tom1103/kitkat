# 10.3 Connexions

## 10.3.1 Connexions de l’alimentation

**AVIS!**

**L’ensemble du câblage doit être conforme aux réglementations nationales et locales en matière de sections de câble et de température ambiante. Les applications UL exigent des conducteurs en cuivre 75** ° **C (167** ° **F). Les applications non conformes à UL peuvent utiliser des conducteurs en cuivre 75** ° **C (167** ° **F) et 90** ° **C (194** ° **F).**

Les connexions du câble de puissance sont placées comme sur l’Illustration 10.2. Pour connaître le dimensionnement correct des sections et longueurs des câbles du moteur, voir le chapitre 7.1 Données électriques, 380–480 V et le chapitre 7.2 Données électriques, 525–690 V.

À des fins de protection du variateur, utiliser les fusibles recommandés sauf si l’unité contient des fusibles intégrés. Les fusibles recommandés sont répertoriés dans le chapitre 10.5 Fusibles et disjoncteurs. S’assurer que les fusibles installés répondent aux réglementations locales.

Les câbles d’alimentation réseau se montent directement sur le sectionneur si celui-ci est inclus.

![](../_img/p0161-10.png){width=307px}

**Illustration 10.2 Connexions des câbles de puissance**

**AVIS!**

**Le câble du moteur doit être blindé/armé. L’utilisation d’un câble non blindé/non armé n’est pas conforme à certaines exigences CEM. Utiliser un câble du moteur blindé/armé pour se conformer aux spécifications d’émissions CEM. Pour plus d’informations, voir le chapitre 10.15 Installation selon critères CEM.**

### Blindage des câbles

Relier le blindage de câble du moteur à la plaque de connexion à la terre du variateur et au boîtier métallique du moteur.

Réaliser les connexions du blindage avec la plus grande surface possible (étrier de serrage) en utilisant les dispositifs d’installation fournis dans le variateur.

### Longueur et section des câbles

La CEM du variateur a été testée avec un câble d’une longueur donnée. Raccourcir au maximum le câble du moteur pour réduire le niveau sonore et les courants de fuite.

### Fréquence de commutation

Lorsque des variateurs sont utilisés avec des filtres sinus pour réduire le bruit acoustique d’un moteur, la fréquence de commutation doit être réglée conformément aux instructions du paramétre 14-01 Switching Frequency.

![](../_img/p0161-21.png){width=313px}

**Tableau 10.1**

1) Mise à la terre protégée

**AVIS!**

**Sur les moteurs sans isolation de phase, papier ou autre renforcement d’isolation convenant à un fonctionnement avec alimentation de tension, utiliser un filtre sinus à la sortie du variateur.**

![](../_img/p0161-26.png){width=302px}

**Illustration 10.3 Raccordement du câble du moteur**

Éviter les extrémités blindées torsadées (queues de cochon), car elles détériorent l’effet de blindage à des fréquences élevées. Si l’installation d’un isolateur ou d’un contacteur de moteur impose de rompre le blindage, poursuivre ce dernier à l’impédance HF la plus faible possible.

<span id="page-162"></span>

## 10.3.2 Raccordement du bus CC

La connexion du circuit intermédiaire est utilisée pour une alimentation CC de secours, le circuit intermédiaire étant fourni par une source externe.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Borne</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td>88, 89</td><td>Bus CC</td></tr>
</table>
</div>

**Tableau 10.2 Bornes du bus CC**

## 10.3.3 Répartition de la charge

La répartition de la charge relie les circuits intermédiaires CC de plusieurs variateurs. Pour une vue d’ensemble, voir le chapitre 5.6 Vue d'ensemble de la répartition de la charge.

La fonction de répartition de la charge nécessite un équipement supplémentaire et implique certaines précautions en matière de sécurité. Consulter Danfoss pour passer une commande et connaître les recommandations en matière d’installation.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Borne</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td>88, 89</td><td>Répartition de la charge</td></tr>
</table>
</div>

**Tableau 10.3 Bornes de répartition de la charge**

Le câble de raccordement doit être blindé et la longueur maximale entre le variateur et la barre CC est limitée à 25 m (82 pi).

## 10.3.4 Raccordement du câble de la résistance de freinage

Le câble de raccordement à la résistance de freinage doit être blindé et la longueur maximale entre le variateur et la barre de courant continu est limitée à 25 m (82 pi).

**AVIS!**

**En cas de court-circuit dans le module de freinage, empêcher la dissipation excessive de puissance dans la résistance de freinage en utilisant un interrupteur de secteur ou un contacteur afin de déconnecter le variateur du secteur.**

## 10.3.5 Raccordement à un ordinateur personnel

Pour contrôler le variateur à partir d’un PC, installer le logiciel de programmation MCT 10. Le PC est connecté via un câble USB standard (hôte/dispositif) ou via l’interface RS485. Pour plus d’informations sur RS485, consulter la section Installation et configuration de l’interface RS485 du manuel de configuration du VLT<sup>®</sup> HVAC Drive FC 102, 355– 1 400 kW.

USB est un bus série universel utilisant 4 fils blindés dont la broche 4 (terre) est reliée au blindage du port USB du PC. Tous les PC standard sont fabriqués sans isolation galvanique au niveau du port USB. Pour éviter d’endommager le contrôleur hôte USB en traversant le blindage du câble USB, suivre les recommandations de mise à la terre décrites dans le manuel d’utilisation.

Lors de la connexion du PC au variateur par un câble USB, Danfoss recommande d’utiliser un isolateur USB avec isolation galvanique pour protéger le contrôleur hôte USB du PC contre les différences de potentiel à la terre. Il est également déconseillé d’utiliser un câble de puissance PC avec une fiche de terre lorsque le PC est connecté au variateur via un câble USB. Ces recommandations permettent de réduire la différence de potentiel à la terre, mais sans supprimer toutes les différences de potentiel liées à la connexion de la terre et du blindage au port USB du PC.

- Utiliser des étriers de serrage pour relier le blindage à la plaque arrière conductrice du variateur et à l'armoire métallique de la résistance de freinage.

- Dimensionner la section du câble de la résistance de freinage en fonction du couple de freinage.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Borne</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td>81, 82</td><td>Bornes de résistance de freinage</td></tr>
</table>
</div>

**Tableau 10.4 Bornes de résistance de freinage**

Pour plus d'informations, consulter le manuel de configuration du VLT<sup>®</sup> Brake Resistor MCE 101.

<span id="page-163"></span>
