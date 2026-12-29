# 2.9 Fonctions de freinage

Voir la norme EN/CEI 61800-5-1 pour plus d'informations.

## 2.9.1 Frein de maintien mécanique

## Utilisation de RCD

Lorsque des relais de protection différentielle (RCD), aussi appelés disjoncteurs de mise à la terre (ELCB), sont utilisés, respecter les éléments suivants :

Le frein de maintien mécanique monté directement sur l'arbre du moteur effectue normalement un freinage statique.

- Utiliser les RCD de type B uniquement, car ils sont capables de détecter les courants CA et CC.

**AVIS!**

- Utiliser des RCD avec un retard du courant d'appel pour éviter les pannes dues aux courants à la terre transitoires.

**Lorsqu'un frein de maintien est compris dans une chaîne de sécurité, un variateur de fréquence ne peut pas fournir le contrôle de sécurité d'un frein mécanique. Prévoir un circuit de redondance pour la commande de frein dans l'installation complète.**

- Dimensionner les RCD selon la configuration du système et en tenant compte de l'environnement d'installation.

<span id="page-46"></span>

## 2.9.2 Freinage dynamique

Le freinage dynamique est effectué par :

- Freinage résistance : un frein IGBT maintient la surtension sous un certain seuil en dirigeant l'énergie du frein du moteur vers la résistance de freinage connectée (paramétre 2-10 Brake Function = [1] Freinage résistance).

   - Ajuster le seuil au paramétre 2-14 Brake voltage reduce avec la gamme 70 V pour 3 x 380-480 V.

- Freinage CA : l'énergie de freinage est répartie dans le moteur en modifiant les conditions de perte dans le moteur. La fonction de frein CA ne peut pas être utilisée dans les applications avec une fréquence de cycle élevée car cela entraîne une surchauffe du moteur (paramétre 2-10 Brake Function = [2] Frein CA).

- Freinage CC : un courant CC en surmodulation ajouté au courant CA fonctionne comme un frein magnétique (paramétre 2-02 DC Braking Time ≠ 0 s).

## 2.9.3 Sélection des résistances de freinage

Pour gérer des exigences plus élevées par freinage génératorique, une résistance de freinage est nécessaire. L'utilisation d'une résistance de freinage garantit que la chaleur est absorbée par celle-ci et non par le variateur de fréquence. Pour plus d'informations, consulter le Manuel de configuration de la résistance VLT<sup>®</sup> Brake Resistor MCE 101.

Si la quantité d'énergie cinétique transférée à la résistance à chaque période de freinage est inconnue, calculer la puissance moyenne à partir du temps de cycle et du temps de freinage. Le cycle d'utilisation intermittent de la résistance indique le cycle d'utilisation pendant lequel la résistance est active. L'Illustration 2.33 représente un cycle de freinage typique.

Le cycle d'utilisation intermittent de la résistance est calculé comme suit :

![](../_img/p0046-13.png){width=278px}

**Illustration 2.33 Cycle de freinage type**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Gamme de puissance :</strong><br><strong>0,37–22 kW (0,5–30 HP) 3 x 380–480 V</strong><br><strong>0,37–3,7 kW (0,5–5 HP) 3 x 200–240 V</strong></th></tr>
<tr><td>Durée du cycle (s)</td><td>120</td></tr>
<tr><td>Cycle d'utilisation du freinage au couple de 100 %</td><td>Continu</td></tr>
<tr><td>Cycle d'utilisation du freinage en surcouple (150/160 %)</td><td>40%</td></tr>
</table>
</div>

**Tableau 2.16 Freinage en surcouple Niveau de couple**

Danfoss propose des résistances de freinage avec des cycles d'utilisation de 10 % et 40 %. Si un cycle d'utilisation de 10 % est appliqué, les résistances de freinage sont capables d'absorber la puissance de freinage pendant 10 % du temps du cycle. Les 90 % restants du temps de cycle sont utilisés pour évacuer la chaleur excédentaire.

**AVIS!**

## Vérifier que la résistance est conçue pour gérer le temps de freinage requis.

La charge maximale autorisée pour la résistance de freinage est indiquée comme une puissance de pointe à un cycle d'utilisation intermittent donné et peut être calculée comme suit :

## Calcul de la résistance de freinage

Cycle d'utilisation = tb/T

tb = temps de freinage en secondes. T = temps de cycle en secondes.

![](../_img/p0046-24.png){width=189px}

## où

Ppointe = Pmoteur x Mfr [%] x ηmoteur x ηVLT[W]

Comme indiqué, la résistance de freinage dépend de la tension du circuit intermédiaire (Ucc).

<span id="page-47"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Taille</strong></th><th><strong>Frein activé Ucc,fr</strong></th><th><strong>Avertissement avant coupure</strong></th><th><strong>Coupure (arrêt)</strong></th></tr>
<tr><td>FC 280<br>3 x 380–480 V</td><td>770 V</td><td>800 V</td><td>800 V</td></tr>
<tr><td>FC 280<br>3 x 200–240 V</td><td>390 V</td><td>410 V</td><td>410 V</td></tr>
</table>
</div>

**Tableau 2.17 Seuil de la résistance de freinage**

Le seuil peut être réglé au paramétre 2-14 Brake voltage reduce, avec la gamme 70 V.

**AVIS!**

**Plus la valeur de réduction est importante, plus rapide est la réaction vers une surcharge du générateur. Ne doit être utilisé que s'il y a des problèmes de surtension dans le circuit intermédiaire.**

**AVIS!**

**Vérifier que la résistance de freinage peut supporter une tension de 410 V ou 800 V.**

Danfoss recommande de calculer la résistance de freinage Rrec à l'aide de la formule suivante. La résistance de freinage recommandée garantit que le variateur de fréquence peut freiner au couple de freinage le plus élevé (Mfr(%)) de 160 %.

![](../_img/p0047-11.png){width=296px}

ηmoteur est généralement égal à 0,80 (≤ 7,5 kW (10 HP)) ; 0,85 (11–22 kW (15–30 hp)) ηVLT est généralement égal à 0,97.

**AVIS!**

**En cas de court-circuit dans le transistor de freinage, empêcher la dissipation de puissance dans la résistance de freinage en utilisant un interrupteur de secteur ou un contacteur afin de déconnecter le variateur de fréquence du secteur. Le variateur de fréquence peut contrôler le contacteur.**

**AVIS!**

**Ne pas toucher la résistance de freinage car celle-ci peut devenir chaude pendant le freinage. Pour éviter tout risque d'incendie, placer la résistance de freinage dans un environnement sûr.**

## 2.9.4 Contrôle avec la fonction de freinage

Le frein est protégé contre les courts-circuits de la résistance de freinage. D'autre part, le transistor de freinage est contrôlé de manière à garantir la détection du court-circuit du transistor. Une sortie relais/digitale peut être utilisée pour protéger la résistance de freinage contre la surcharge causée par une panne du variateur de fréquence.

Le frein permet également d'afficher la puissance instantanée et la puissance moyenne des 120 dernières secondes, et de surveiller que la puissance dégagée ne dépasse pas une limite fixée au paramétre 2-12 Brake Power Limit (kW).

**AVIS!**

**La surveillance de la puissance de freinage n'est pas une fonction de sécurité, Un interrupteur thermique est nécessaire pour empêcher la puissance de freinage de dépasser la limite. Le circuit de la résistance de freinage n'est pas protégé contre les fuites à la terre.**

Pour FC 280, Rrec au couple de freinage de 160 % s'écrit :

![](../_img/p0047-23.png){width=300px}

1) Pour les variateurs de fréquence ≤ 7,5 kW (10 HP) à la sortie d'arbre

2) Pour les variateurs de fréquence 11-22 kW (15-30 HP) à la sortie d'arbre

**AVIS!**

**La valeur de la résistance de freinage ne doit pas être supérieure à celle recommandée par Danfoss. Pour les résistances de freinage de valeur ohmique supérieure, il est possible que l'on n'obtienne pas un couple de freinage de 160 % puisque le variateur de fréquence risque de disjoncter par mesure de sécurité. La résistance doit être supérieure à Rmin.**

Le contrôle de surtension (OVC) (à l'exclusion de la résistance de freinage) peut être sélectionné comme fonction de freinage de remplacement au paramétre 2-17 Over-voltage Control. Cette fonction est active pour toutes les unités et permet d'éviter un arrêt si la tension du circuit intermédiaire augmente. Elle génère une augmentation de la fréquence de sortie pour limiter la tension du circuit intermédiaire. Cette fonction est utile, par exemple si le temps de rampe de décélération est trop court pour éviter l'arrêt du variateur de fréquence. La rampe de décélération est alors rallongée.

**AVIS!**

**L'OVC ne peut pas être activé lors du fonctionnement d'un moteur PM (si le paramétre 1-10 Motor Construction est réglé sur [1] PM, SPM non saillant).**

<span id="page-48"></span>
