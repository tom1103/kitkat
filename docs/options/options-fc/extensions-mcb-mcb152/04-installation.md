# 4 Installation

## 4.1 Consignes de sécurité

## A V E R T I S S E M E N T

#### RISQUE DE DÉCÈS OU DE BLESSURES

Le variateur de fréquence contient des tensions élevées lorsqu’il est relié à l’alimentation réseau CA, à l’alimentation CC ou à la répartition de la charge. Le non-respect des consignes figurant dans cet avertissement est susceptible d’entraîner la mort ou des blessures graves.

- Avant l’installation, couper la tension d’alimentation du variateur.

- Couper toutes les tensions dangereuses reliant des circuits de commande externes aux entrées et sorties du variateur.

- Ne jamais installer une carte d’option sur un variateur en marche.

- En complément des outils d’installation classiques, garder les manuels d’utilisation du VLT® AutomationDrive FC 301/FC 302 ou du VLT® Decentral Drive FCD 302 et du VLT® Motion Control Tool MCT 10 à disposition, car ils contiennent des informations importantes non fournies dans ce manuel.

## A V E R T I S S E M E N T

#### DANGER ÉLECTRIQUE

L’activation de STO ne garantit pas la sécurité électrique. Le dispositif de sécurité relié à l’entrée bipolaire de l’option de sécurité doit remplir le niveau de sécurité requis pour l’application en ce qui concerne l’interruption de la tension/du courant alimentant l’option de sécurité. C’est aussi valable pour les raccordements entre la sortie de sécurité S37 de l’option de sécurité et la borne 37 du variateur.

- Pour raccorder correctement le dispositif de sécurité à l’option de sécurité, lire et suivre les instructions figurant dans ce manuel.

## R E M A R Q U E

L’option de sécurité doit exclusivement être utilisée dans l’emplacement d’option B.

## 4.2 Vue d’ensemble de l’installation

Cette section donne une vue d’ensemble générale des processus d’installation et de mise en service.

## R E M A R Q U E

Il n’est pas possible d’installer le VLT® Safety OptionMCB 152 dans un VLT® Decentral Drive FCD 302. Il est mis dans le variateur en usine. Pour le VLT® Decentral Drive FCD 302, ignorer les chapitres 4.2 à 4.4.

<span id="page-23"></span>

![](_img/p0023-02.png){width=68px}

### Installation

![](_img/p0023-04.png){width=297px}

**Illustration 7: Vue d’ensemble de l’installation et de la mise en service**

![](_img/p0023-06.png){width=454px}

## 4.3 Installation de l’option

## R E M A R Q U E

Placer le VLT® AutomationDrive FC 302 avec option de sécurité (y compris la connexion entre la sortie S37 (Y30/12 ou Y31/12) sur le VLT® Safety Option MCB 152 et la borne X44/12 sur la carte de commande) dans une protection IP54 conformément à la norme CEI 60529.

<span id="page-24"></span>

![](_img/p0024-03.png){width=68px}

![](_img/p0024-04.png){width=247px}

![](_img/p0024-05.png){width=67px}

**Illustration 8: Comment installer l’option de sécurité**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>A Emplacement d’option A<br>B Emplacement d’option B</td><td>D Emplacement d’option D<br>1 Châssis du LCP</td></tr>
</table>
</div>

#### Procédure

**1.** Mettre le variateur hors tension.

**2.** Retirer le LCP, la protection borniers et le châssis du LCP du variateur.

**3.** Noter le numéro de série et le numéro de commande de l’option de sécurité, pour les utiliser au cours de la mise en service.

**4.** Installer l’option de sécurité dans l’emplacement B.

## 4.4 Installation électrique

Afin de garantir la conformité CEM de l’installation et du câblage, lire et suivre les instructions figurant dans :

- manuel d’utilisation du VLT® AutomationDrive FC 301/FC 302 ;

- manuel d’utilisation du VLT® Decentral Drive FCD 302 ;

- guide d’installation du VLT® PROFINET MCA 120.

### 4.4.1 Exigences en matière de câblage

## A T T E N T I O N

En cas de court-circuit, il n’est plus possible de mettre le variateur hors tension avec la borne 37.

**R E M A R Q U E** Tous les signaux envoyés à l’option de sécurité doivent être fournis par une PELV et conformes à la norme EN CEI 60204.

Respecter ces directives afin de garantir un câblage correct :

<span id="page-25"></span>

![](_img/p0025-02.png){width=68px}

### Guide d'installation

- Utiliser le câblage approprié pour éviter les courts-circuits entre les entrées ou avec la ligne d’alimentation.

- Utiliser un câble multi-âmes pour la tension d’alimentation afin d’éviter les courts-circuits entre le câble de la sortie (S37) et la ligne d’alimentation 24 V CC.

- Raccorder les blindages à chaque extrémité des protections mises à la terre à l’aide d’un bon raccordement électrique et par une large surface.

- Raccorder les blindages de câble le plus près possible de l’entrée du câble de l’armoire.

- Si possible, les bornes intermédiaires ne doivent pas interrompre les blindages de câble.

- Retenir les blindages des câbles de puissance et des câbles de données à l’aide des brides CEM adaptées. S’assurer que la connexion du blindage des câbles de commande présente une faible induction.

## R E M A R Q U E

Si des courts-circuits et des courts-circuits transversaux peuvent accompagner les signaux liés à la sécurité et s’ils ne sont pas détectés par des dispositifs en amont, il est nécessaire d’installer des câbles protégés comme le requiert la norme EN ISO 13849-2.

### 4.4.2 Attribution des broches du connecteur

**Tableau 4: Attribution des broches du connecteur, VLT® Safety Option MCB 152**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th></th><th><strong>Broche</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td rowspan="10">1 2 3 4 5 6 7 8 9 10 11 12 e30bc315.11</td><td>1</td><td>DI1 A</td><td>Voie A de l’entrée digitale 1</td></tr>
<tr><td>2</td><td>GND</td><td>Terre</td></tr>
<tr><td>3</td><td>DI1 B</td><td>Voie B de l’entrée digitale 1</td></tr>
<tr><td>5</td><td>DI2 A</td><td>Voie A de l’entrée digitale 2</td></tr>
<tr><td>6</td><td>GND</td><td>Terre</td></tr>
<tr><td>8</td><td>DI2 B</td><td>Voie B de l’entrée digitale 2</td></tr>
<tr><td>9</td><td>GND</td><td>Terre</td></tr>
<tr><td>10</td><td>24 V</td><td>Sortie d’alimentation</td></tr>
<tr><td>11</td><td>GND</td><td>Terre</td></tr>
<tr><td>12</td><td>S37</td><td>Sortie de sécurité</td></tr>
</table>
</div>

<span id="page-26"></span>

![](_img/p0026-03.png){width=68px}

### 4.4.3 Procédures de câblage

#### Procédure

**1.** Retirer le fil cavalier entre les bornes de commande 37 et 12/13 (24 V).

![](_img/p0026-07.png){width=620px}

*Illustration 9: Cavalier entre les bornes 12/13 et 37 (VLT® AutomationDrive FC 302)*

*Illustration 10: Cavalier entre les bornes 12/13 (24 V) et 37, VLT® Decentral Drive FCD 302*

**2.** Raccorder la sortie de sécurité S37 de l’option de sécurité à la borne 37 de la carte de commande (longueur de câble maximale : 100 mm (3,9 po)).

<span id="page-27"></span>

![](_img/p0027-01.png){width=68px}

### Guide d'installation

### Installation

![](_img/p0027-04.png){width=307px}

**Illustration 11: Raccordement du câblage de commande, exemple montrant le FC 302**

**3.** Brancher les câbles de commande sur l’option de sécurité et les placer sur les étriers fournis. Suivre les directives figurant dans 4.4.1 Exigences en matière de câblage.

![](_img/p0027-07.png){width=316px}

![](_img/p0027-08.png){width=345px}

*Illustration 12: Raccordement du câble blindé, exemple montrant le FC 302*

**4.** Enlever la débouchure sur le châssis étendu du LCP de manière à monter l’option sous le châssis.

**5.** Remonter le châssis du LCP et la protection borniers.

<span id="page-28"></span>

![](_img/p0028-03.png){width=68px}

**6.** Remonter le LCP ou le couvercle aveugle du châssis du LCP.

**7.** Remettre le variateur sous tension.

   - Lors de la première mise sous tension, l’option de sécurité est à l’état vierge initial et tous les paramètres de sécurité sont définis à leurs valeurs par défaut.

### 4.4.4 Liste de contrôle avant l’installation

Avant de terminer l’installation de l’unité, inspecter l’ensemble de l’installation en procédant comme indiqué dans :

- manuel d’utilisation du VLT® AutomationDrive FC 301/FC 302 ;

- manuel d’utilisation du VLT® Decentral Drive FCD 302 ;

<span id="page-29"></span>

![](_img/p0029-03.png){width=68px}
