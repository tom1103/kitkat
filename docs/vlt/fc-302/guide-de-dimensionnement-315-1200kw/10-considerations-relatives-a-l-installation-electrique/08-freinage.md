# 10.8 Freinage

## 10.8.1 Sélection des résistances de freinage

Pour gérer les exigences plus élevées de freinage par résistance, une résistance de freinage est nécessaire. La résistance de freinage absorbe l'énergie à la place du variateur. Pour plus d'informations, consulter le manuel de configuration de la résistance VLT<sup>®</sup> Brake Resistor MCE 101.

Si la quantité d'énergie cinétique transférée à la résistance à chaque période de freinage est inconnue, la puissance moyenne peut être calculée à partir du temps de cycle et du temps de freinage (cycle d'utilisation intermittent). Le cycle d'utilisation intermittent de la résistance indique le cycle d'utilisation pendant lequel la résistance est active. **10 10** L'Illustration 10.21 représente un cycle de freinage typique.

- Suivre les procédures d'installation adéquates.

   - Veiller à ce que le moteur et la charge moteur soient alignés.

   - Respecter la réglementation CEM.

   - Renforcer le PE de façon à ce que l'impédance haute fréquence soit inférieure dans le PE aux fils d'alimentation d'entrée.

   - Veiller à la bonne connexion haute fréquence entre le moteur et le variateur. Utiliser un câble blindé muni d'un raccord à 360° dans le moteur et le variateur.

   - Veiller à ce que l'impédance entre le variateur et la mise à la terre soit inférieure à l'impédance de la mise à la terre de la machine. Cela peut s'avérer difficile pour les pompes.

   - Procéder à une mise à la terre directe entre le moteur et la charge moteur.

- Abaisser la fréquence de commutation du hacheur de freinage (IGBT).

Les fournisseurs de moteurs utilisent souvent S5 pour indiquer la charge autorisée qui correspond au cycle d'utilisation intermittent. Le cycle d'utilisation intermittent de la résistance est calculé comme suit :

### Cycle d'utilisation = tb/T

T = temps de cycle en secondes

tb est le temps de freinage en secondes (du temps de cycle)

![](../_img/p0181-31.png){width=278px}

**Illustration 10.21 Cycle de freinage type**

- Modifier la forme de l'onde de l'onduleur, 60° AVM au lieu de SFAVM.

<span id="page-182"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Modèle 380-500 V</strong></th><th><strong>Temps de cycle (s)</strong></th><th><strong>Cycle d'utilisation du freinage au couple de 100 %</strong></th><th><strong>Cycle d'utili-sation du freinage en surcouple (150/160 %)</strong></th></tr>
<tr><td>P315-P800</td><td>600</td><td>40%</td><td>10%</td></tr>
<tr><td><strong>Modèle 525-690</strong></td><td>Temps de cycle (s)</td><td>Cycle d'utilisation du freinage au couple de 100 %</td><td>Cycle d'utilisation du freinage en surcouple (150/160 %)</td></tr>
<tr><td>P500-P560</td><td>600</td><td>40%</td><td>10%</td></tr>
<tr><td>P630-P1M2</td><td>600</td><td>40%</td><td>10%</td></tr>
</table>
</div>

**Tableau 10.36 Freinage en surcouple Niveau de couple**

Danfoss propose des résistances de freinage avec des cycles d'utilisation de 5 %, 10 % et 40 %. Si un cycle d'utilisation de 10 % est appliqué, les résistances de freinage sont capables d'absorber la puissance de freinage pendant 10 % du temps de cycle. Les 90 % restants du temps de cycle sont utilisés pour évacuer la chaleur excédentaire.

**AVIS!**

**Vérifier que la résistance est conçue pour gérer le temps de freinage requis.**

La charge maximale autorisée pour la résistance de **0 10** freinage est indiquée comme une puissance de pointe à un cycle d'utilisation intermittent donné. La valeur de la résistance de freinage est calculée comme suit :

_R fr_ Ω = _U_ 2 _cc Ppointe_

où

Ppointe = Pmoteur x Mfr [%] x ηmoteur x ηVLT[W]

Comme indiqué, la résistance de freinage dépend de la tension du circuit intermédiaire (Ucc).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Taille</strong></th><th><strong>Frein actif</strong></th><th><strong>Avertissement avant coupure</strong></th><th><strong>Déclen-chement</strong></th></tr>
<tr><td>380-500 V<sup>1)</sup></td><td>810 V</td><td>828 V</td><td>855 V</td></tr>
<tr><td>525-690 V</td><td>1084 V</td><td>1109 V</td><td>1130 V</td></tr>
</table>
</div>

**Tableau 10.37 Limites de freinage FC 302**

1) Selon la puissance

**AVIS!**

**Vérifier que la résistance de freinage peut supporter une tension de 410 V, 820 V, 850 V, 975 V ou 1 130 V. Les résistances de freinage Danfoss sont adaptées à une utilisation sur tous les variateurs Danfoss.**

Danfoss recommande la résistance de freinage Rrec. Ce calcul garantit que le variateur peut freiner à la puissance

de freinage la plus élevée (Mfr(%)) de 150 %. La formule peut s'écrire :

_Rrec_ Ω = _U_ 2 _cc x_ 100 _Pmoteur x M fr_ ( % ) _x_ η _VLT x_ η _moteur_ La valeur typique de ηmoteur est de 0,90. La valeur typique de ηVLT est de 0,98.

Pour les variateurs 200 V, 480 V, 500 V et 600 V, Rrec à une puissance de freinage de 160 % s'écrit comme suit :

107780 200 _V_ : _Rrec_ = Ω _Pmoteur_ 464923 500 _V_ : _Rrec_ = Ω _Pmoteur_ 630137 600 _V_ : _Rrec_ = Ω _Pmoteur_ 832664 690 _V_ : _Rrec_ = Ω _Pmoteur_

**AVIS!**

**La résistance du circuit de freinage sélectionnée ne doit pas être supérieure à celle recommandée par Danfoss.**

**AVIS!**

**En cas d'apparition d'un court-circuit dans le transistor de freinage, on n'empêche la dissipation de puissance dans la résistance de freinage qu'en utilisant un interrupteur de secteur ou un contacteur afin de déconnecter le variateur du secteur, ou un contact dans le circuit de freinage. Une dissipation de puissance ininterrompue dans la résistance de freinage peut causer une surchauffe, des dommages ou un incendie.**

**AVERTISSEMENT**

## RISQUE D'INCENDIE

**Les résistances de freinage chauffent pendant et après le freinage. Elles doivent donc être placées dans un environnement sûr pour éviter tout risque de dommage matériel et/ou de blessure grave.**

- **S'assurer que la résistance de freinage est placée dans un environnement sûr pour éviter tout risque d'incendie.**

- **Ne pas toucher la résistance de freinage pendant ou après le freinage afin d'éviter de graves brûlures.**

## 10.8.2 Contrôle avec la fonction de freinage

On peut utiliser un relais/une sortie digitale pour protéger la résistance de freinage contre la surcharge ou la surchauffe en générant une panne du variateur. Si le hacheur de freinage (IGBT) est en surcharge ou en surchauffe, le signal de relais/digital allant du frein au variateur arrête le hacheur de freinage. Ce signal de relais/ digital ne protège pas contre un court-circuit du hacheur de freinage (IGBT) ou d'un défaut de mise à la terre dans

<span id="page-183"></span>

le câblage ou le module de frein. Si un court-circuit se produit dans le hacheur de freinage (IGBT), Danfoss recommande un moyen de déconnecter le frein.

Le frein permet également d’afficher la puissance instantanée et la puissance moyenne des 120 dernières secondes et de surveiller que la puissance dégagée ne dépasse pas la limite définie au paramétre 2-12 Brake Power Limit (kW). Le Paramétre 2-13 Brake Power Monitoring sélectionne la fonction à exécuter lorsque la puissance transmise à la résistance de freinage dépasse la limite définie au paramétre 2-12 Brake Power Limit (kW).

**AVIS!**

**La surveillance de la puissance de freinage n’est pas une fonction de sécurité, cette dernière nécessitant un thermocontact relié à un contacteur externe. Le circuit de la résistance de freinage n’est pas protégé contre les fuites à la terre.**

Le contrôle de surtension (OVC) peut être sélectionné comme fonction de freinage de remplacement au paramétre 2-17 Over-voltage Control. Cette fonction est active pour toutes les unités et assure qu’en cas d’augmentation de la tension du circuit intermédiaire, la fréquence de sortie augmente également afin de limiter la tension du circuit intermédiaire, évitant ainsi un arrêt.

**AVIS!**

**OVC ne peut pas être activé lors du fonctionnement d’un moteur PM, si le paramétre 1-10 Motor Construction est réglé sur [1]PM, SPM non saillant.**
