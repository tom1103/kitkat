# 10.3 Connexions

## 10.3.1 Connexions de l'alimentation

**AVIS!**

**L'ensemble du câblage doit être conforme aux réglementations nationales et locales en matière de sections de câble et de température ambiante. Les applications UL exigent des conducteurs en cuivre 75** ° **C (167** ° **F). Les applications non conformes à UL peuvent utiliser des conducteurs en cuivre 75** ° **C (167** ° **F) et 90** ° **C (194** ° **F).**

Les connexions du câble de puissance sont placées comme sur l'Illustration 10.2. Voir chapitre 7.6 Spécifications du câble pour le dimensionnement correct des sections et longueurs des câbles du moteur.

À des fins de protection du variateur, utiliser les fusibles recommandés sauf si l'unité contient des fusibles intégrés. Les fusibles recommandés sont répertoriés dans le chapitre 10.5 Fusibles et disjoncteurs. S'assurer que les fusibles installés répondent aux réglementations locales.

Les câbles d'alimentation réseau se montent directement sur le sectionneur si celui-ci est inclus.

![](../_img/p0161-10.png){width=307px}

**Illustration 10.2 Raccordement du secteur, boîtiers E1-E2 et F1F4**

![](../_img/p0161-12.png){width=302px}

**Illustration 10.3 Raccordement du secteur, boîtiers F8-F13**

<span id="page-162"></span>

![](../_img/p0162-03.png){width=649px}

**Illustration 10.4 Options de raccordement du secteur pour les variateurs à 12 impulsions**

- 1) Connexion parallèle indiquée. Il est possible d'utiliser un seul câble triphasé ayant une capacité de transport suffisante. Installer des barres omnibus de court-circuit.

- 2) Une connexion à 6 impulsions supprime les avantages de la réduction des harmoniques apportés par le redresseur à 12 impulsions.

- 3) Convient à la connexion des réseaux IT et TN.

- 4) Si l'un des redresseurs modulaires à 6 impulsions devient inexploitable, il est possible de faire fonctionner le variateur à charge réduite avec un seul redresseur à 6 impulsions. Contacter Danfoss pour les détails de reconnexion.

- 5) Aucune mise en parallèle du câblage secteur n'est indiquée ici. Un variateur à 12 impulsions utilisé comme un variateur à

- 6 impulsions doit avoir le même nombre de câbles secteur et de longueurs identiques.

<span id="page-163"></span>

## Blindage des câblesAVIS!

**Le câble du moteur doit être blindé. L'utilisation d'un câble non blindé n'est pas conforme à certaines exigences CEM. Utiliser un câble de moteur blindé pour se conformer aux spécifications d'émissions CEM. Voir le chapitre 10.16 Installation selon critères CEM pour plus d'informations.**

Éviter les extrémités blindées torsadées (queues de cochon), car elles détériorent l'effet de blindage à des fréquences élevées. S'il est nécessaire de rompre le blindage, maintenir celui-ci à l'impédance HF la plus basse possible.

Relier le blindage de câble du moteur à la plaque de connexion à la terre du variateur et au boîtier métallique du moteur. Réaliser les connexions du blindage avec la plus grande surface possible (étrier de serrage) en utilisant les dispositifs d'installation fournis dans le variateur.

### Longueur et section des câbles

La CEM du variateur a été testée avec un câble d'une longueur donnée. Raccourcir au maximum le câble du moteur pour réduire le niveau sonore et les courants de fuite.

### Fréquence de commutation

Lorsque des variateurs sont utilisés avec des filtres sinus pour réduire le bruit acoustique d'un moteur, la fréquence de commutation doit être réglée conformément aux instructions du paramétre 14-01 Fréq. commut..

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="4"><strong>Bornes</strong></th><th><strong>Type de connexion</strong></th></tr>
<tr><td><strong>96</strong></td><td><strong>97</strong></td><td><strong>98</strong></td><td><strong>99</strong></td><td></td></tr>
<tr><td>U</td><td>V</td><td>W</td><td>PE<sup>1)</sup></td><td>Tension du moteur 0 à 100 % de la tension secteur.<br>Trois ﬁls hors du moteur.</td></tr>
<tr><td>U1</td><td>V1</td><td>W1</td><td rowspan="2">PE<sup>1)</sup></td><td>Raccordement en triangle.</td></tr>
<tr><td>W2</td><td>U2</td><td>V2</td><td>Six ﬁls hors du moteur.</td></tr>
<tr><td>U1</td><td>V1</td><td>W1</td><td>PE<sup>1)</sup></td><td>Raccordement en étoile U2, V2, W2.<br>U2, V2 et W2 à interconnecter séparément.</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td colspan="4">U2 V2 W2 U1 V1 W1</td></tr>
<tr><td>FC</td><td></td><td></td><td></td></tr>
<tr><td colspan="4">96 97 98</td></tr>
</table>
</div>

**Tableau 10.1 Connexions du câble du moteur, boîtiers E1-E2 et F1-F4**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td colspan="4">U2 V2 W2</td></tr>
<tr><td>U1</td><td>V1</td><td colspan="2">W1</td></tr>
<tr><td>FC</td><td></td><td></td><td></td></tr>
<tr><td colspan="4">96 97 98</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="4"><strong>Bornes</strong></th><th><strong>Type de connexion</strong></th></tr>
<tr><td><strong>96</strong></td><td><strong>97</strong></td><td><strong>98</strong></td><td><strong>99</strong></td><td></td></tr>
<tr><td>U</td><td>V</td><td>W</td><td>PE<sup>1)</sup></td><td>Tension du moteur 0 à 100 % de la tension secteur. Trois ﬁls hors du moteur.</td></tr>
<tr><td>U1</td><td>V1</td><td>W1</td><td rowspan="2">PE<sup>1)</sup></td><td>Raccordement en triangle.</td></tr>
<tr><td>W2</td><td>U2</td><td>V2</td><td>Six ﬁls hors du moteur.</td></tr>
<tr><td>U1</td><td>V1</td><td>W1</td><td>PE<sup>1)</sup></td><td>Raccordement en étoile U2, V2, W2.<br>U2, V2 et W2 à interconnecter séparément.</td></tr>
</table>
</div>

**Tableau 10.2 Connexions du câble du moteur, boîtiers F8-F13**

1) Protection par mise à la terre

**AVIS!**

**Sur les moteurs sans isolation de phase, papier ou autre renforcement d'isolation convenant à un fonctionnement avec alimentation de tension, utiliser un filtre sinus à la sortie du variateur.**

![](../_img/p0163-19.png){width=273px}

**Illustration 10.5 Raccordement du câble du moteur**

## 10.3.2 Raccordement du bus CC

La connexion du circuit intermédiaire est utilisée pour une alimentation CC de secours, le circuit intermédiaire étant fourni par une source externe.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Borne</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td>88, 89</td><td>Bus CC</td></tr>
</table>
</div>

**Tableau 10.3 Bornes du bus CC**

1) Mise à la terre protégée

<span id="page-164"></span>

## 10.3.3 Connexion de la répartition de la charge

La répartition de la charge relie les circuits intermédiaires CC de plusieurs variateurs. Pour une vue d'ensemble, voir le chapitre 5.5 Vue d'ensemble de la répartition de la charge.

La fonction de répartition de la charge nécessite un équipement supplémentaire et implique certaines précautions en matière de sécurité. Consulter Danfoss pour passer une commande et connaître les recommandations en matière d'installation.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Borne</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td>88, 89</td><td>Répartition de la charge</td></tr>
</table>
</div>

**Tableau 10.4 Bornes de répartition de la charge**

Le câble de raccordement doit être blindé et la longueur maximale entre le variateur et la barre CC est limitée à 25 m (82 pi).

## 10.3.4 Raccordement du câble de la résistance de freinage

Le câble de raccordement à la résistance de freinage doit être blindé et la longueur maximale entre le variateur et la barre de courant continu est limitée à 25 m (82 pi).

- Utiliser des étriers de serrage pour relier le blindage à la plaque arrière conductrice du variateur et à l'armoire métallique de la résistance de freinage.

- Dimensionner la section du câble de la résistance de freinage en fonction du couple de freinage.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Borne</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td>81, 82</td><td>Bornes de résistance de freinage</td></tr>
</table>
</div>

**Tableau 10.5 Bornes de résistance de freinage**

Pour plus d'informations, consulter le manuel de configuration du VLT<sup>®</sup> Brake Resistor MCE 101.

**AVIS!**

**En cas de court-circuit dans le module de freinage, empêcher la dissipation excessive de puissance dans la résistance de freinage en utilisant un interrupteur de secteur ou un contacteur afin de déconnecter le variateur du secteur.**

## 10.3.5 Connexion du transformateur

Les transformateurs utilisés avec des variateurs à 12 impulsions (F8-F13) doivent être conformes aux spécifications suivantes :

Le chargement est calculé pour un transformateur K-4 à 12 impulsions avec un déséquilibre de tension et d'impédance de 0,5 % entre les enroulements secondaires. Les fils allant du transformateur aux bornes d'entrée sur le variateur doivent être d'égale longueur au sein d'une plage de 10 %.

|Connexion<br>Dy11 d0 ou Dyn 11d0|
|---|
|Déphasage entre secondaires<br>30°|
|Différence de tension entre secondaires<br>< 0,5 %|
|Impédance de court-circuit des secondaires<br>>5%|
|Différence d'impédance de court-circuit entre secondaires<br>< 5 % de l'impédance de court-circuit|
|Autres<br>Aucune mise à la terre des secondaires autorisée. Blindage statique recommandé|

<span id="page-165"></span>

## 10.3.6 Raccordement de l'alimentation externe du ventilateur

![](../_img/p0165-04.png){width=5px}

Dans les cas où le variateur est alimenté par un courant continu ou si le ventilateur doit fonctionner indépendamment de l'alimentation secteur, une alimentation externe peut être connectée via la carte de puissance.

![](../_img/p0165-06.png){width=151px}

*Illustration 10.6 Connexion USB*

Le connecteur, situé sur la carte de puissance, permet la connexion de la tension secteur des ventilateurs de refroidissement. Les ventilateurs sont configurés à l'usine pour être reliés à une alimentation CA commune. Utiliser des cavaliers entre les bornes 100-102 et 101-103. Si une alimentation externe est nécessaire, les cavaliers sont enlevés et l'alimentation est raccordée aux bornes 100 et 101. Utiliser un fusible de 5 A pour la protection. Dans les applications UL, utiliser un fusible KLK-5 de LittelFuse ou équivalent.
