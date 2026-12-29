# 6.4 Informations moteur supplémentaires

## 6.4.1 Câble moteur

- Borne U/T1/96 reliée à la phase U

- Borne V/T2/97 reliée à la phase V

- Borne W/T3/98 reliée à la phase W

Le moteur doit être raccordé aux bornes U/T1/96, V/T2/97, W/T3/98. Relier la terre à la borne 99. Le variateur de fréquence permet d'utiliser tous les types de moteurs asynchrones triphasés standard. Le réglage effectué en usine correspond à une rotation dans le sens horaire quand la sortie du variateur de fréquence est raccordée comme suit:

![](../_img/p0119-09.png){width=311px}

**Tableau 6.34 Fonctions des bornes**

![](../_img/p0119-11.png){width=308px}

Le sens de rotation peut être modifié en inversant deux phases côté moteur ou en changeant le réglage du par. 4-10 Direction vit. moteur.

Le contrôle de la rotation du moteur peut être effectué à l'aide du par. 1-28 Ctrl rotation moteur et en suivant les étapes indiquées sur l'affichage.

**AVIS!**

**Si une application de modifications en rattrapage exige une quantité inégale de fils par phase, consulter l'usine au sujet des exigences requises ainsi que la documentation ou utiliser l'option d'armoire latérale à entrée inférieure/supérieure.**

## 6.4.2 Protection thermique du moteur

Le relais thermique électronique du variateur de fréquence a reçu une certification UL pour la protection d'un moteur unique, lorsque le par. 1-90 Protect. thermique mot. est positionné sur ETR Alarme et le par. 1-24 Courant moteur est positionné sur le courant nominal du moteur (voir plaque signalétique du moteur).

Pour la protection thermique du moteur, il est également possible d'utiliser une option de carte thermistance PTC MCB 112. Cette carte offre une garantie ATEX pour protéger les moteurs dans les zones potentiellement explosives Zone 1/21 et Zone 2/22. Lorsque le par. 1-90 Protect. thermique mot. est réglé sur [20], la limite ATEX ETR est combinée avec l'option MCB 112, il est alors possible de contrôler un moteur Ex-e dans des zones potentiellement explosives. Consulter le Guide de programmation pour obtenir un complément d'informations sur la configuration du variateur de fréquence pour une exploitation en toute sécurité des moteurs Ex-e.

**Illustration 6.40 Connexions des bornes pour une rotation dans le sens horaire et dans le sens antihoraire**

<span id="page-120"></span>

## 6.4.3 Raccordement en parallèle des

## moteurs

Le variateur de fréquence peut commander plusieurs moteurs montés en parallèle. Il convient de noter les points suivants en cas d'utilisation d'un raccordement en parallèle des moteurs :

- Il est recommandé de faire fonctionner des applications avec moteurs parallèles en mode U/F au par. 1-01 Principe Contrôle Moteur. Régler le rapport U/f aux par. 1-55 Caract. V/f - V et 1-56 Caract. V/f - f.

- Le mode VCC<sup>+</sup> peut être utilisé dans certaines applications.

- La valeur du courant total consommé par les moteurs ne doit pas dépasser la valeur du courant de sortie nominal IINV du variateur de fréquence.

- Si les tailles de moteur sont largement différentes en matière de résistance d'enroulement, des problèmes de démarrage peuvent survenir en raison d'une tension du moteur trop basse à vitesse faible.

- Le relais thermique électronique (ETR) du variateur de fréquence n'est pas utilisable en tant que protection de chaque moteur. Une protection additionnelle du moteur doit être prévue, p. ex. des thermistances dans chaque moteur ou dans les relais thermiques individuels. (Les disjoncteurs ne représentent pas une protection appropriée.)

**AVIS!**

**Les installations avec câbles connectés en un point commun comme indiqué dans le premier exemple de l'illustration sont uniquement recommandées pour des longueurs de câble courtes.**

**AVIS!**

**Quand les moteurs sont connectés en parallèle, le par. 1-02 Source codeur arbre moteur ne peut pas être utilisé et le par. 1-01 Principe Contrôle Moteur doit être positionné sur Caractéristiques spéciales du moteur (U/f).**

<span id="page-121"></span>

![](../_img/p0121-01.png){width=547px}

**6 6**

**Illustration 6.41 Raccordement du moteur en parallèle**

c, d) La longueur de câble totale spécifiée dans le paragraphe 4.5, Spécifications générales, est valable dans la mesure où les câbles parallèles sont courts (moins de 10 m chacun).

d, e) Considérer la chute de tension sur les câbles du moteur.

e) Tenir compte de la longueur maximum de câble spécifiée dans le Tableau 6.35.

e) Utiliser le filtre LC pour les longs câbles parallèles.

<span id="page-122"></span>

## Installation électrique

## Manuel de configuration

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Type de protection</strong></th><th><strong>Puissance [kW]</strong></th><th><strong>Tension [V]</strong></th><th><strong>1 câble [m]</strong></th><th><strong>2 câbles [m]</strong></th><th><strong>3 câbles [m]</strong></th><th><strong>4 câbles [m]</strong></th></tr>
<tr><td>A5</td><td>5</td><td>400</td><td>150</td><td>45</td><td>8</td><td>6</td></tr>
<tr><td></td><td></td><td>500</td><td>150</td><td>7</td><td>4</td><td>3</td></tr>
<tr><td>A2, A5</td><td>1.1-1.5</td><td>400</td><td>150</td><td>45</td><td>20</td><td>8</td></tr>
<tr><td></td><td></td><td>500</td><td>150</td><td>45</td><td>5</td><td>4</td></tr>
<tr><td>A2, A5</td><td>2,2-4</td><td>400</td><td>150</td><td>45</td><td>20</td><td>11</td></tr>
<tr><td></td><td></td><td>500</td><td>150</td><td>45</td><td>20</td><td>6</td></tr>
<tr><td>A3, A5</td><td>5.5-7.5</td><td>400</td><td>150</td><td>45</td><td>20</td><td>11</td></tr>
<tr><td></td><td></td><td>500</td><td>150</td><td>45</td><td>20</td><td>11</td></tr>
<tr><td rowspan="2">B1, B2, B3, B4, C1, C2, C3, C4</td><td>11-90</td><td>400</td><td>150</td><td>75</td><td>50</td><td>37</td></tr>
<tr><td></td><td>500</td><td>150</td><td>75</td><td>50</td><td>37</td></tr>
</table>
</div>

**Tableau 6.35 Longueur de câble maximum pour chaque câble parallèle, en fonction de la quantité de câbles parallèles.**

Des problèmes peuvent survenir au démarrage et à vitesse réduite, si les dimensions des moteurs sont très différentes, parce que la résistance ohmique relativement grande dans le stator des petits moteurs entraîne une tension supérieure au démarrage et à vitesse réduite.

Dans les systèmes comportant des moteurs montés en parallèle, la protection thermique électronique interne (ETR) du variateur de fréquence n'est pas utilisable en tant que protection de chaque moteur. Une protection additionnelle du moteur doit être prévue, p. ex. des thermistances dans chaque moteur ou dans les relais thermiques individuels. (Les disjoncteurs ne représentent pas une protection appropriée).

## 6.4.4 Sens de rotation du moteur

Le réglage effectué en usine correspond à une rotation dans le sens horaire quand la sortie du variateur de vitesse est raccordée comme suit.

Borne 96 reliée à la phase U Borne 97 reliée à la phase V Borne 98 reliée à la phase W

Le sens de rotation du moteur peut être modifié par inversion de deux phases moteur.

Le contrôle de la rotation du moteur peut être effectué à l'aide du par. 1-28 Ctrl rotation moteur et en suivant les étapes indiquées sur l'affichage.

<span id="page-123"></span>

![](../_img/p0123-03.png){width=319px}

*Illustration 6.42 Procédure de contrôle de la rotation du*

## 6.4.5 Isolation du moteur

Pour les longueurs de câble du moteur ≤ à la longueur de câble répertoriée dans la section chapitre 9 Spécifications générales et dépannage, l'isolation du moteur recommandée est indiquée dans le Tableau 6.36. Si un moteur présente une valeur d'isolation nominale inférieure, il est conseillé d'utiliser un filtre du/dt ou sinus.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Tension secteur nominale [V]</strong></th><th><strong>Isolation du moteur [V]</strong></th></tr>
<tr><td>UN ≤ 420</td><td>ULL standard = 1 300</td></tr>
<tr><td>420 V &lt; UN ≤ 500</td><td>ULL renforcée = 1 600</td></tr>
<tr><td>500 V &lt; UN ≤ 600</td><td>ULL renforcée = 1 800</td></tr>
<tr><td>600 V &lt; UN ≤ 690</td><td>ULL renforcée = 2 000</td></tr>
</table>
</div>

**Tableau 6.36 Isolation du moteur**

## 6.4.6 Courants des paliers de moteur

Tous les moteurs installés avec des FC 102 de 90 kW minimum doivent présenter des paliers isolés avec des têtes non motrices afin d'éliminer les courants de paliers à circulation. Pour minimiser les courants d'entraînement des paliers et des arbres, une mise à la terre correcte du variateur de fréquence, du moteur, de la machine entraînée et du moteur de la machine entraînée est requise.

## Stratégies d'atténuation standard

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

<span id="page-124"></span>
