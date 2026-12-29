# 10.3 Connexions

## 10.3.1 Connexions de l'alimentation

**AVIS!**

**L'ensemble du câblage doit être conforme aux réglementations nationales et locales en matière de sections de câble et de température ambiante. Les applications UL exigent des conducteurs en cuivre 75** ° **C (167** ° **F). Les applications non conformes à UL peuvent utiliser des conducteurs en cuivre 75** ° **C (167** ° **F) et 90** ° **C (194** ° **F).**

Les connexions du câble de puissance sont placées comme sur l'Illustration 10.2. Voir le chapitre 7 Spécifications pour obtenir le dimensionnement correct des sections et longueurs des câbles de moteur.

À des fins de protection du variateur, utiliser les fusibles recommandés sauf si l'unité contient des fusibles intégrés. Les fusibles recommandés sont répertoriés dans le chapitre 10.5 Fusibles et disjoncteurs. S'assurer que les fusibles installés répondent aux réglementations locales.

Les câbles d'alimentation réseau se montent directement sur le sectionneur si celui-ci est inclus.

![](../_img/p0150-10.png){width=307px}

**Illustration 10.2 Connexions des câbles de puissance**

**AVIS!**

**Le câble du moteur doit être blindé/armé. L'utilisation d'un câble non blindé/non armé n'est pas conforme à certaines exigences CEM. Utiliser un câble du moteur blindé/armé pour se conformer aux spécifications d'émissions CEM. Voir le chapitre 10.15 Installation selon critères CEM pour plus d'informations.**

### Blindage des câbles

Éviter les extrémités blindées torsadées (queues de cochon), car elles détériorent l'effet de blindage à des fréquences élevées. Si l'installation d'un isolateur ou d'un contacteur de moteur impose de rompre le blindage, poursuivre ce dernier à l'impédance HF la plus faible possible.

Relier le blindage de câble du moteur à la plaque de connexion à la terre du variateur et au boîtier métallique du moteur.

Réaliser les connexions du blindage avec la plus grande surface possible (étrier de serrage) en utilisant les dispositifs d'installation fournis dans le variateur.

### Longueur et section des câbles

La CEM du variateur a été testée avec un câble d'une longueur donnée. Raccourcir au maximum le câble du moteur pour réduire le niveau sonore et les courants de fuite.

### Fréquence de commutation

Lorsque des variateurs sont utilisés avec des filtres sinus pour réduire le bruit acoustique d'un moteur, la fréquence de commutation doit être réglée conformément aux instructions du paramétre 14-01 Fréq. commut..

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="5"><strong>Borne</strong></th><th><strong>96</strong></th><th><strong>97</strong></th><th><strong>98</strong></th><th><strong>99</strong></th><th><strong>Description</strong></th></tr>
<tr><td>U</td><td>V</td><td>W</td><td>PE<sup>1)</sup></td><td>Tension du moteur 0 à<br>100 % de la tension secteur. 3 ﬁls hors du moteur.</td></tr>
<tr><td>U1</td><td>V1</td><td>W1</td><td>PE<sup>1)</sup></td><td>Raccordement en triangle.</td></tr>
<tr><td>W2</td><td>U2</td><td>V2</td><td>PE<sup>1)</sup></td><td>6 ﬁls hors du moteur.</td></tr>
<tr><td>U1</td><td>V1</td><td>W1</td><td>PE<sup>1)</sup></td><td>Raccordement en étoile U2, V2, W2<br>U2, V2 et W2 à intercon-necter séparément.</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td colspan="4">U2 V2 W2 U1 V1 W1</td></tr>
<tr><td>FC</td><td></td><td></td><td></td></tr>
<tr><td colspan="4">96 97 98</td></tr>
</table>
</div>

**Tableau 10.1 Raccordement du câble du moteur**

1) Mise à la terre protégée

**AVIS!**

**Sur les moteurs sans isolation de phase, papier ou autre renforcement d'isolation convenant à un fonctionnement avec alimentation de tension, utiliser un filtre sinus à la sortie du variateur.**

![](../_img/p0150-27.png){width=302px}

**Illustration 10.3 Raccordement du câble du moteur**

<span id="page-151"></span>

## 10.3.2 Raccordement du bus CC

Pour plus d'informations, consulter le manuel de configuration du VLT<sup>®</sup> Brake Resistor MCE 101.

La connexion du circuit intermédiaire est utilisée pour une alimentation CC de secours, le circuit intermédiaire étant fourni par une source externe.

**AVIS!**

**En cas de court-circuit dans le module de freinage, empêcher la dissipation excessive de puissance dans la Borne Fonction résistance de freinage en utilisant un interrupteur de** 88, 89 Bus CC **secteur ou un contacteur afin de déconnecter le variateur du secteur.**

**Tableau 10.2 Bornes du bus CC**

## 10.3.5 Connexion à un ordinateur personnel

## 10.3.3 Connexion de la répartition de la charge

Pour contrôler le variateur à partir d'un PC, installer le logiciel de programmation MCT 10. Le PC est connecté via un câble USB standard (hôte/dispositif) ou via l'interface RS485. Pour plus d'informations sur le RS485, consulter la section Installation et configuration de l'interface RS485 du manuel de configuration du VLT<sup>®</sup> AutomationDrive FC 302 315-1 200 kW.

La répartition de la charge relie les circuits intermédiaires CC de plusieurs variateurs. Pour une vue d'ensemble, voir le chapitre 5.5 Vue d'ensemble de la répartition de la charge.

La fonction de répartition de la charge nécessite un équipement supplémentaire et implique certaines précautions en matière de sécurité. Consulter Danfoss pour passer une commande et connaître les recommandations en matière d'installation.

L'USB est un bus série universel utilisant quatre fils blindés en matière d'installation. dont la broche 4 (terre) est reliée au blindage du port USB du PC. Tous les PC standard sont fabriqués sans isolation **Borne Fonction** galvanique au niveau du port USB. 88, 89 Répartition de la charge Pour éviter d'endommager le contrôleur hôte USB à travers

Pour éviter d'endommager le contrôleur hôte USB à travers le blindage du câble USB, suivre les recommandations **10 10** relatives à la mise à la terre formulées dans le manuel d'utilisation.

**Tableau 10.3 Bornes de répartition de la charge**

Le câble de raccordement doit être blindé et la longueur maximale entre le variateur et la barre CC est limitée à 25 m (82 pi).

Lors de la connexion du PC au variateur par un câble USB, Danfoss recommande d'utiliser un isolateur USB avec isolation galvanique pour protéger le contrôleur hôte USB du PC contre les différences de potentiel à la terre. Il est également déconseillé d'utiliser un câble de puissance PC avec une fiche de terre lorsque le PC est connecté au variateur via un câble USB. Ces recommandations permettent de réduire la différence de potentiel à la terre, mais pas de supprimer toutes les différences liées à la connexion de la terre et du blindage au port USB du PC.

## 10.3.4 Raccordement du câble de la résistance de freinage

Le câble de raccordement à la résistance de freinage doit être blindé et la longueur maximale entre le variateur et la barre de courant continu est limitée à 25 m (82 pi).
