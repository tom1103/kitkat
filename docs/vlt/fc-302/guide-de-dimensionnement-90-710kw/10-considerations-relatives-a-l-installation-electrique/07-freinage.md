# 10.7 Freinage

## 10.7.1 Sélection des résistances de freinage

Pour gérer les exigences plus élevées de freinage par résistance, une résistance de freinage est nécessaire. La résistance de freinage absorbe l'énergie à la place du variateur. Pour plus d'informations, consulter le manuel de configuration de la résistance VLT<sup>®</sup> Brake Resistor MCE 101.

Si la quantité d'énergie cinétique transférée à la résistance à chaque période de freinage est inconnue, la puissance moyenne peut être calculée à partir du temps de cycle et du temps de freinage (cycle d'utilisation intermittent). Le cycle d'utilisation intermittent de la résistance indique le cycle d'utilisation pendant lequel la résistance est active. **10 10** L'Illustration 10.11 représente un cycle de freinage typique.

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

![](../_img/p0159-31.png){width=278px}

**Illustration 10.11 Cycle de freinage type**

- Modifier la forme de l'onde de l'onduleur, 60° AVM au lieu de SFAVM.

<span id="page-160"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"></th><th colspan="6"><strong>Modèle</strong></th></tr>
<tr><td><strong>N90K</strong></td><td><strong>N110</strong></td><td><strong>N132</strong></td><td><strong>N160</strong></td><td><strong>N200</strong></td><td><strong>N250</strong></td></tr>
<tr><td>Temps de cycle (s)</td><td>600</td><td>600</td><td>600</td><td>600</td><td>600</td><td>600</td></tr>
<tr><td>Cycle d'utilisation du freinage au couple de<br>100 %</td><td>Continu</td><td>Continu</td><td>Continu</td><td>Continu</td><td>Continu</td><td>Continu</td></tr>
<tr><td>Cycle d'utilisation du freinage au couple de 150/160 %</td><td>10%</td><td>10%</td><td>10%</td><td>10%</td><td>10%</td><td>10%</td></tr>
</table>
</div>

**Tableau 10.19 Capacité de freinage D1h-D8h, 380-500 V**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2" colspan="2"></th><th colspan="5"><strong>Modèle</strong></th></tr>
<tr><td><strong>N315</strong></td><td><strong>N355</strong></td><td><strong>N400</strong></td><td><strong>N450</strong></td><td><strong>N500</strong></td></tr>
<tr><td rowspan="3">Freinage nominal<br>[45 °C (113 °F)]</td><td>Temps de cycle (s)</td><td>600</td><td>600</td><td>600</td><td>600</td><td>600</td></tr>
<tr><td>Courant (%)</td><td>100</td><td>70</td><td>62</td><td>56</td><td>80</td></tr>
<tr><td>Temps de freinage (s)</td><td>240</td><td>240</td><td>240</td><td>240</td><td>240</td></tr>
<tr><td rowspan="3">Freinage de surcharge [45 °C (113 °F)]</td><td>Temps de cycle (s)</td><td>300</td><td>300</td><td>300</td><td>300</td><td>300</td></tr>
<tr><td>Courant (%)</td><td>136</td><td>92</td><td>81</td><td>72</td><td>107</td></tr>
<tr><td>Temps de freinage (s)</td><td>30</td><td>30</td><td>30</td><td>30</td><td>30</td></tr>
<tr><td rowspan="3">Freinage nominal<br>[25 °C (77 °F)]</td><td>Temps de cycle (s)</td><td>600</td><td>600</td><td>600</td><td>600</td><td>600</td></tr>
<tr><td>Courant (%)</td><td>100</td><td>92</td><td>81</td><td>89</td><td>80</td></tr>
<tr><td>Temps de freinage (s)</td><td>240</td><td>240</td><td>240</td><td>240</td><td>240</td></tr>
<tr><td rowspan="3">Freinage de surcharge [25 °C (77 °F)]</td><td>Temps de cycle (s)</td><td>300</td><td>300</td><td>300</td><td>300</td><td>300</td></tr>
<tr><td>Courant (%)</td><td>136</td><td>113</td><td>100</td><td>72</td><td>107</td></tr>
<tr><td>Temps de freinage (s)</td><td>30</td><td>10</td><td>10</td><td>30</td><td>30</td></tr>
</table>
</div>

**Tableau 10.20 Capacité de freinage E1h-E4h, 380-500 V**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"></th><th colspan="9"><strong>Modèle</strong></th></tr>
<tr><td><strong>N55K</strong></td><td><strong>N75K</strong></td><td><strong>N90K</strong></td><td><strong>N110</strong></td><td><strong>N132</strong></td><td><strong>N160</strong></td><td><strong>N200</strong></td><td><strong>N250</strong></td><td><strong>N315</strong></td></tr>
<tr><td>Temps de cycle (s)</td><td>600</td><td>600</td><td>600</td><td>600</td><td>600</td><td>600</td><td>600</td><td>600</td><td>600</td></tr>
<tr><td>Cycle d'utili-sation du freinage au couple de 100 %</td><td>40</td><td>40</td><td>40</td><td>40</td><td>40</td><td>40</td><td>40</td><td>40</td><td>40</td></tr>
<tr><td>Cycle d'utili-sation du freinage au couple de 150/160 %</td><td>10</td><td>10</td><td>10</td><td>10</td><td>10</td><td>10</td><td>10</td><td>10</td><td>10</td></tr>
</table>
</div>

**Tableau 10.21 Capacité de freinage D1h-D8h, 525-690 V**

<span id="page-161"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2" colspan="2"></th><th colspan="6"><strong>Modèle</strong></th></tr>
<tr><td><strong>N355</strong></td><td><strong>N400</strong></td><td><strong>N500</strong></td><td><strong>N560</strong></td><td><strong>N630</strong></td><td><strong>N710</strong></td></tr>
<tr><td rowspan="3">Freinage nominal<br>[45 °C (113 °F)]</td><td>Temps de cycle (s)</td><td>600</td><td>600</td><td>600</td><td>600</td><td>600</td><td>600</td></tr>
<tr><td>Courant (%)</td><td>89</td><td>79</td><td>63</td><td>63</td><td>71</td><td>63</td></tr>
<tr><td>Temps de freinage (s)</td><td>240</td><td>240</td><td>240</td><td>240</td><td>240</td><td>240</td></tr>
<tr><td rowspan="3">Freinage de surcharge [45 °C (113 °F)]</td><td>Temps de cycle (s)</td><td>300</td><td>300</td><td>300</td><td>300</td><td>300</td><td>300</td></tr>
<tr><td>Courant (%)</td><td>113</td><td>100</td><td>80</td><td>80</td><td>94</td><td>84</td></tr>
<tr><td>Temps de freinage (s)</td><td>30</td><td>30</td><td>30</td><td>30</td><td>30</td><td>30</td></tr>
<tr><td rowspan="3">Freinage nominal<br>[25 °C (77 °F)]</td><td>Temps de cycle (s)</td><td>600</td><td>600</td><td>600</td><td>600</td><td>600</td><td>60</td></tr>
<tr><td>Courant (%)</td><td>89</td><td>79</td><td>63</td><td>63</td><td>71</td><td>63</td></tr>
<tr><td>Temps de freinage (s)</td><td>240</td><td>240</td><td>240</td><td>240</td><td>240</td><td>240</td></tr>
<tr><td rowspan="3">Freinage de surcharge [25 °C (77 °F)]</td><td>Temps de cycle (s)</td><td>300</td><td>300</td><td>300</td><td>300</td><td>300</td><td>300</td></tr>
<tr><td>Courant (%)</td><td>113</td><td>100</td><td>80</td><td>80</td><td>94</td><td>84</td></tr>
<tr><td>Temps de freinage (s)</td><td>30</td><td>30</td><td>30</td><td>30</td><td>30</td><td>30</td></tr>
</table>
</div>

**Tableau 10.22 Capacité de freinage E1h-E4h, 525-690 V**

Danfoss propose des résistances de freinage avec des cycles d'utilisation de 5 %, 10 % et 40 %. Si un cycle d'utilisation de 10 % est appliqué, les résistances de freinage sont capables d'absorber la puissance de freinage pendant 10 % du temps de cycle. Les 90 % restants du temps de cycle sont utilisés pour évacuer la chaleur excédentaire.

**AVIS!**

### Vérifier que la résistance est conçue pour gérer le temps de freinage requis.

**AVIS!**

**Vérifier que la résistance peut supporter une tension de 410 V, 820 V, 850 V, 975 V ou 1 130 V. Les résistances de freinage Danfoss sont adaptées à une utilisation sur tous les variateurs Danfoss.**

Danfoss recommande la résistance de freinage Rrec. Ce calcul garantit que le variateur peut freiner au couple de freinage le plus élevé (Mfr(%)) de 150 %. La formule peut s'écrire :

La charge maximale autorisée pour la résistance de freinage est indiquée comme une puissance de pointe à un cycle d'utilisation intermittent donné. La valeur de la résistance de freinage est calculée comme suit :

![](../_img/p0161-12.png){width=212px}

![](../_img/p0161-13.png){width=95px}

Ppointe = Pmoteur x Mfr [%] x ηmoteur x ηVLT [W]

Comme indiqué, la résistance de freinage dépend de la tension du circuit intermédiaire (Ucc).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Tension</strong></th><th><strong>Frein actif</strong></th><th><strong>Avertissement avant coupure</strong></th><th><strong>Déclen-chement</strong></th></tr>
<tr><td>380-500 V<sup>1)</sup></td><td>810 V</td><td>828 V</td><td>855 V</td></tr>
<tr><td>525-690 V</td><td>1 084 V</td><td>1 109 V</td><td>1 130 V</td></tr>
</table>
</div>

Pour les variateurs 200 V, 480 V, 500 V et 600 V, Rrec à un couple de freinage de 160 % s'écrit comme suit :

![](../_img/p0161-18.png){width=259px}

**AVIS!**

**Tableau 10.23 Limites de freinage FC 302**

1) Selon la puissance

**La résistance du circuit de freinage sélectionnée ne doit pas être supérieure à celle recommandée par Danfoss. Les boîtiers de tailles E1h-E4h contiennent 1 hacheur de freinage.**

<span id="page-162"></span>

**AVIS!**

**En cas d'apparition d'un court-circuit dans le transistor de freinage, ou si un défaut de mise à la terre survient dans le module ou le câblage de freinage, on n'empêche la dissipation de puissance dans la résistance de freinage qu'en utilisant un interrupteur de secteur ou un contacteur afin de déconnecter le variateur du secteur, ou un contact dans le circuit de freinage. Une dissipation de puissance ininterrompue dans la résistance de freinage peut causer une surchauffe, des dommages ou un incendie.**

**AVERTISSEMENT**

### RISQUE D'INCENDIE

**Les résistances de freinage s'échauffent pendant/après le freinage et doivent donc être correctement placées dans un environnement sûr pour éviter tout risque de blessure grave et tout dommage matériel.**

- **Placer la résistance de freinage dans un environnement sûr, loin de tout objet inflammable et de tout contact accidentel.**

## 10.7.2 Contrôle avec la fonction de freinage

On peut utiliser un relais/une sortie digitale pour protéger la résistance de freinage contre la surcharge ou la surchauffe en générant une panne du variateur. Si le hacheur de freinage (IGBT) est en surcharge ou en surchauffe, le signal de relais/digital allant du frein au variateur arrête le hacheur de freinage. Ce signal de relais/ digital ne protège pas contre un court-circuit du hacheur de freinage (IGBT) ou d'un défaut de mise à la terre dans le câblage ou le module de frein. Si un court-circuit se produit dans le hacheur de freinage (IGBT), Danfoss recommande un moyen de déconnecter le frein.

Le frein permet également d’afficher la puissance instantanée et la puissance moyenne des 120 dernières secondes et de surveiller que la puissance dégagée ne dépasse pas la limite définie au paramétre 2-12 Brake Power Limit (kW). Le Paramétre 2-13 Brake Power Monitoring sélectionne la fonction à exécuter lorsque la puissance transmise à la résistance de freinage dépasse la limite définie au paramétre 2-12 Brake Power Limit (kW).

Le contrôle de surtension (OVC) peut être sélectionné comme fonction de freinage de remplacement au paramétre 2-17 Over-voltage Control. Cette fonction est active pour toutes les unités et assure qu’en cas d’augmentation de la tension du circuit intermédiaire, la fréquence de sortie augmente également afin de limiter la tension du circuit intermédiaire, évitant ainsi un arrêt.

**AVIS!**

**OVC ne peut pas être activé lors du fonctionnement d’un moteur PM, si le paramétre 1-10 Motor Construction est réglé sur [1]PM, SPM non saillant.**
