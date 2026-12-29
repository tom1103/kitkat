# 2.12 Fonction de freinage

## 2.12.1 Sélection de la résistance de freinage

Dans certaines applications, p. ex. sur les systèmes de ventilation des tunnels ou des stations de métro, il convient de pouvoir stopper le moteur plus rapidement que par un contrôle via une décélération de rampe ou une mise en roue libre. Dans ces applications, il est possible d'utiliser le freinage dynamique avec une résistance de freinage. L'utilisation d'une résistance de freinage garantit que l'énergie est absorbée par celle-ci et non par le variateur de fréquence.

Si la quantité d'énergie cinétique transférée à la résistance à chaque période de freinage n'est pas connue, la puissance moyenne peut être calculée à partir du temps de cycle et du temps de freinage également appelé cycle d'utilisation intermittent. Le cycle d'utilisation intermittent de la résistance indique le cycle d'utilisation pendant lequel la résistance est active. L'Illustration 2.39 représente un cycle de freinage typique.

<span id="page-56"></span>

Le cycle d'utilisation intermittent de la résistance est calculé comme suit :

## Cycle d'utilisation = tb/T

T = temps de cycle en secondes

tb correspond au temps de freinage en secondes (qui fait partie du temps de cycle total)

![](../_img/p0056-07.png){width=306px}

**Illustration 2.39 Cycle d'utilisation intermittent de la résistance**

Danfoss propose des résistances de freinage avec des cycles d'utilisation de 5 %, 10 % et 40 % destinées à être utilisées avec la gamme de variateurs de fréquence VLT<sup>®</sup> HVAC Drive. Si une résistance avec un cycle d'utilisation de 10 % est appliquée, cela permet d'absorber la puissance de freinage pendant un maximum de 10 % du temps de cycle, les 90 % restants étant utilisés pour dissiper la chaleur de la résistance.

Pour plus de conseils sur le choix des résistances, merci de contacter Danfoss.

## 2.12.2 Calcul de la résistance de freinage

La valeur de la résistance de freinage est calculée comme suit :

![](../_img/p0056-13.png){width=311px}

On voit que la résistance de freinage dépend de la tension du circuit intermédiaire (UCC).

La fonction de freinage du variateur de fréquence est réglée sur trois aspects du secteur :

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Taille [V]</strong></th><th><strong>Frein activé [V]</strong></th><th><strong>Avertis-sement avant coupure [V]</strong></th><th><strong>Coupure (arrêt verrouillé) [V]</strong></th></tr>
<tr><td>3 x 200-240</td><td>390 (UCC)</td><td>405</td><td>410</td></tr>
<tr><td>3 x 380-480</td><td>778</td><td>810</td><td>820</td></tr>
<tr><td>3 x 525-600</td><td>943</td><td>965</td><td>975</td></tr>
<tr><td>3 x 525-690</td><td>1084</td><td>1109</td><td>1130</td></tr>
</table>
</div>

**Tableau 2.25 Fonction de freinage dans trois zones de l'alimentation secteur**

**AVIS!**

**Vérifier que la résistance peut supporter une tension de 410 V, 820 V ou 975 V, sauf si des résistances de freinage Danfoss sont utilisées.**

Rrec est la résistance de freinage recommandée par Danfoss, en d'autres termes celle qui garantit que le peut freiner au couple de freinage le plus élevé (Mfr(%)) de 110 %. La formule peut s'écrire :

Ucc2 x 100 Rrec Ω = Pmoteur x Mfr % x x<sup>moteur</sup> La valeur typique de ηmoteur est de 0,90. La valeur typique de η est de 0,98.

Pour les variateurs de fréquence de respectivement 200 V, 480 V et 600 V, Rrec au couple de freinage de 160 % s'écrit :

107780 200V : Rrec = Ω Pmoteur 480V : Rrec = 375300 Ω 1 Pmoteur 480V : Rrec = 428914 Ω 2 Pmoteur 630137 600V : Rrec = Ω Pmoteur 832664 690V : Rrec = Ω Pmoteur

1) Pour les variateurs de fréquence ≤ 7,5 kW à la sortie d'arbre

2) Pour les variateurs de fréquence > 7,5 kW à la sortie d'arbre

**Tableau 2.24 Calcul de la résistance de freinage**

**AVIS!**

**La résistance du circuit de freinage choisie ne doit pas être supérieure à celle recommandée par Danfoss. En sélectionnant une résistance de valeur ohmique supérieure, il est possible que l'on n'obtienne pas le couple de freinage puisque le variateur de fréquence risque de disjoncter par mesure de sécurité.**

<span id="page-57"></span>

**AVIS!**

**En cas de court-circuit dans le transistor de freinage, on empêche la dissipation de puissance dans la résistance uniquement en utilisant un interrupteur de secteur ou un contacteur afin de déconnecter le variateur de fréquence du secteur. (Le contacteur peut être commandé par le variateur de fréquence.)**

**AVERTISSEMENT**

**Ne pas toucher la résistance de freinage car celle-ci peut devenir très chaude pendant ou après le freinage.**

## 2.12.3 Contrôle avec la fonction de freinage

Le frein est protégé contre les courts-circuits de la résistance de freinage. D'autre part, le transistor de freinage est contrôlé de manière à garantir la détection du court-circuit du transistor. On peut utiliser une sortie relais/ digitale pour protéger la résistance de freinage contre la surcharge associée à une panne du variateur de fréquence. Le frein permet également d'afficher la puissance instantanée et la puissance moyenne des 120 dernières secondes et de veiller à ce que la puissance dégagée ne dépasse pas une limite fixée par l'intermédiaire du par. 2-12 P. kW Frein Res.Au par. 2-13 Frein Res Therm, sélectionner la fonction à exécuter lorsque la puissance transmise à la résistance de freinage dépasse la limite définie au par. 2-12 P. kW Frein Res.

**AVIS!**

**La surveillance de la puissance de freinage n'est pas une fonction de sécurité, cette dernière nécessitant un thermocontact. La résistance de freinage n'est pas protégée contre les fuites à la terre.**

Le contrôle de surtension (OVC) (à l'exclusion de la résistance de freinage) peut être sélectionné comme fonction de freinage de remplacement au par. 2-17 Contrôle Surtension. Cette fonction est active pour toutes les unités et permet d'éviter un arrêt si la tension du circuit intermédiaire augmente. Elle génère une augmentation de la fréquence de sortie pour limiter la tension du circuit intermédiaire. Cette fonction est utile car elle évite l'arrêt du variateur de fréquence, si la durée de descente de rampe est trop courte par exemple. La durée de descente de rampe est alors rallongée.

## 2.12.4 Câblage de la résistance de freinage

## CEM (câbles torsadés/blindage)

Torsader les fils pour réduire le bruit électrique émis par ces derniers entre la résistance de freinage et le variateur de fréquence.

Pour une performance CEM améliorée, utiliser un blindage métallique.
