# 10.6 Moteur

Tous les moteurs asynchrones triphasés standard peuvent être utilisés avec un variateur.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Borne</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td>96</td><td>U/T1</td></tr>
<tr><td>97</td><td>V/T2</td></tr>
<tr><td>98</td><td>W/T3</td></tr>
<tr><td>99</td><td>Terre</td></tr>
</table>
</div>

**Tableau 10.17 Bornes du câble du moteur assurant une rotation dans le sens horaire (réglage d’usine par défaut)**

Le sens de rotation peut être modifié en inversant deux phases côté moteur ou en changeant le réglage du paramétre 4-10 Motor Speed Direction.

Le contrôle de la rotation du moteur peut être effectué à l’aide du paramétre 1-28 Motor Rotation Check et en suivant les étapes indiquées dans l’Illustration 10.9.

![](../_img/p0168-09.png){width=308px}

**Illustration 10.9 Changement de la rotation du moteur**

## 10.6.1 Protection thermique du moteur

Le relais thermique électronique du variateur a reçu une certification UL pour la protection unique du moteur contre la surcharge, lorsque le paramétre 1-90 Motor Thermal Protection est réglé sur ETR Alarme et le paramétre 1-24 Motor Current est réglé sur le courant nominal du moteur (voir la plaque signalétique du moteur).

Pour la protection thermique du moteur, il est également possible d’utiliser l’option VLT<sup>®</sup> PTC Thermistor Card MCB 112. Cette carte offre une garantie ATEX pour protéger les moteurs dans les zones potentiellement explosives Zone 1/21 et Zone 2/22. Lorsque le paramétre 1-90 Motor Thermal Protection réglé sur [20] ATEX ETR est combiné avec l’option MCB 112, il est alors possible de contrôler un moteur Ex-e dans des zones potentiellement explosives. Consulter le guide de programmation pour obtenir un complément d’informations sur la configuration du variateur pour un fonctionnement en toute sécurité des moteurs Ex-e.

## 10.6.2 Montage des moteurs en parallèle

Le variateur est capable de contrôler plusieurs moteurs connectés en parallèle. Pour connaître les différentes configurations de moteurs connectés en parallèle, voir l'Illustration 10.10.

Il convient de noter les points suivants en cas d'utilisation d'un raccordement en parallèle des moteurs :

- Faire fonctionner des applications avec moteurs parallèles en mode U/F (Volt par Hertz).

- Le mode VVC<sup>+</sup> peut être utilisé dans certaines applications.

- La consommation totale de courant des moteurs ne peut pas excéder le courant nominal de sortie IINV pour le variateur.

- Des problèmes peuvent survenir au démarrage et à vitesse réduite, si les dimensions des moteurs sont très différentes, parce que la résistance ohmique relativement grande dans le stator des petits moteurs entraîne une tension supérieure au démarrage et à vitesse réduite.

- Le relais thermique électronique (ETR) du variateur ne peut pas être utilisé comme protection du moteur contre la surcharge. Une protection additionnelle du moteur contre la surcharge doit être prévue en intégrant des thermistances dans chaque moteur ou dans les relais thermiques individuels.

- Quand les moteurs sont connectés en parallèle, le paramétre 1-02 Flux Motor Feedback Source ne peut pas être utilisé et le paramétre 1-01 Motor Control Principle doit être réglé sur [0] U/f.

<span id="page-169"></span>

![](../_img/p0169-02.png){width=515px}

**10 10**

![](../_img/p0169-04.png){width=649px}

**Illustration 10.10 Divers raccordements en parallèle des moteurs**

<span id="page-170"></span>

## 10.6.3 Isolation du moteur

Pour des longueurs de câble du moteur inférieures ou égales à la longueur de câble maximale répertoriée dans le chapitre 7.6 Spécifications du câble, utiliser l'isolation de moteur nominale indiquée dans le Tableau 10.18. Si un moteur présente une valeur d'isolation nominale inférieure, Danfoss recommande d'utiliser un filtre dU/dt ou sinus.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Tension secteur nominale</strong></th><th><strong>Isolation du moteur</strong></th></tr>
<tr><td>UN≤420 V</td><td>ULL standard = 1 300 V</td></tr>
<tr><td>420 V &lt; UN ≤ 500 V</td><td>ULL renforcée = 1 600 V</td></tr>
<tr><td>500 V &lt; UN ≤ 600 V</td><td>ULL renforcée = 1 800 V</td></tr>
<tr><td>600 V &lt; UN ≤ 690 V</td><td>ULL renforcée = 2 000 V</td></tr>
</table>
</div>

**Tableau 10.18 Caractéristiques de l'isolation du moteur**

## 10.6.4 Courants des paliers de moteur

Pour éliminer les courants de palier circulant dans tous les moteurs installés avec le variateur, installer des paliers isolés côté opposé à l'accouplement. Pour minimiser les courants de paliers et d'arbre, veiller à une mise à la terre correcte du variateur, du moteur, de la machine entraînée et du moteur à la machine entraînée.

### Stratégies d'atténuation standard :

- Utiliser un palier isolé.

- Suivre les procédures d'installation adéquates.

   - Veiller à ce que le moteur et la charge moteur soient alignés.

   - Respecter la réglementation CEM.

   - Renforcer le PE de façon à ce que l'impédance haute fréquence soit inférieure dans le PE aux fils d'alimentation d'entrée.

   - Veiller à la bonne connexion haute fréquence entre le moteur et le variateur. Utiliser un câble blindé muni d'un raccord à 360° dans le moteur et le variateur.

   - Veiller à ce que l'impédance entre le variateur et la mise à la terre soit inférieure à l'impédance de la mise à la terre de la machine. Cela peut s'avérer difficile pour les pompes.

- Installer un système de mise à la terre de l'arbre ou utiliser un accouplement isolant.

- Appliquer un lubrifiant conducteur.

- Utiliser si possible des réglages minimum de la vitesse.

- Veiller à ce que la tension secteur soit équilibrée par rapport à la terre. Cela peut s'avérer difficile pour les réseaux IT, TT, TN-CS ou les systèmes de colonne mis à la terre.

- Utiliser un filtre dU/dt ou sinus.
