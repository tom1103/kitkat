# Vue d’ensemble de la série MCD 200

## Description

La série de démarreurs progressifs MCD 200 de Danfoss comprend deux gammes séparées :

- MCD 201

- MCD 202

Les démarreurs MCD 201 et MCD 202 sont conçus de la même manière en termes de puissance et de mécanique mais offrent des niveaux de fonctionnalité différents. Les MCD 201 disposent d’une commande de démarrage et d’arrêt TVR (rampe de tension temporisée) et sont conçus pour être utilisés avec un dispositif de protection du moteur externe. Les MCD 202 disposent d’une commande de démarrage à limite de courant, d’un arrêt progressif TVR et d’une gamme de fonctions de protection du moteur.

## N.B. !

Ce manuel fait référence aux démarreurs progressifs MCD 200, MCD 201 et MCD 202. La désignation MCD 200 est utilisée pour faire référence à des caractéristiques communes aussi bien aux gammes MCD 201 que MCD 202. Dans tous les autres cas, le texte fait référence à la gamme spécifique MCD 201 ou MCD 202.

Les démarreurs progressifs MCD 200 incluent une fonction de bipasse intégrale qui contourne les SCR du démarreur progressif durant le fonctionnement. Ceci réduit la dissipation de chaleur pendant le fonctionnement et adapte le MCD 200 à une installation à l’intérieur de protections non ventilées sans avoir besoin de recourir à un commutateur de bipasse externe.

## Référence de commande

![](_img/p0004-12.png){width=299px}

<span id="page-5"></span>

## Manuel de configuration MCD 200

## Caractéristiques

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Modèle MCD 200</strong></th><th colspan="2"><strong>Caractéristiques continues (bipasse interne)</strong><br><strong>@ température ambiante de 40 °C, &lt; 1 000 mètres</strong></th></tr>
<tr><td><strong>Normal</strong></td><td><strong>Intensif</strong></td></tr>
<tr><td>007</td><td>18 A : AC53b 4-6:354</td><td>17 A : AC53b 4-20:340</td></tr>
<tr><td>015</td><td>34 A : AC53b 4-6:354</td><td>30 A : AC53b 4-20:340</td></tr>
<tr><td>018</td><td>42 A : AC53b 4-6:354</td><td>36 A : AC53b 4-20:340</td></tr>
<tr><td>022</td><td>48 A : AC53b 4-6:354</td><td>40 A : AC53b 4-20:340</td></tr>
<tr><td>030</td><td>60 A : AC53b 4-6:354</td><td>49 A : AC53b 4-20:340</td></tr>
<tr><td>037</td><td>75 A : AC53b 4-6:594</td><td>65 A : AC53b 4-20:580</td></tr>
<tr><td>045</td><td>85 A : AC53b 4-6:594</td><td>73 A : AC53b 4-20:580</td></tr>
<tr><td>055</td><td>100 A : AC53b 4-6:594</td><td>96 A : AC53b 4-20:580</td></tr>
<tr><td>075</td><td>140 A : AC53b 4-6:594</td><td>120 A : AC53b 4-20:580</td></tr>
<tr><td>090</td><td>170 A : AC53b 4-6:594</td><td>142 A : AC53b 4-20:580</td></tr>
<tr><td>110</td><td>200 A : AC53b 4-6:594</td><td>165 A : AC53b 4-20:580</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Modèle MCD 200</strong></th><th colspan="2"><strong>Caractéristiques continues (bipasse interne)</strong><br><strong>@ température ambiante de 50 °C, &lt; 1 000 mètres</strong></th></tr>
<tr><td><strong>Normal</strong></td><td><strong>Intensif</strong></td></tr>
<tr><td>007</td><td>17 A : AC53b 4-6:354</td><td>15 A : AC53b 4-20:340</td></tr>
<tr><td>015</td><td>32 A : AC53b 4-6:354</td><td>28 A : AC53b 4-20:340</td></tr>
<tr><td>018</td><td>40 A : AC53b 4-6:354</td><td>33 A : AC53b 4-20:340</td></tr>
<tr><td>022</td><td>44 A : AC53b 4-6:354</td><td>36 A : AC53b 4-20:340</td></tr>
<tr><td>030</td><td>55 A : AC53b 4-6:354</td><td>45 A : AC53b 4-20:340</td></tr>
<tr><td>037</td><td>68 A : AC53b 4-6:594</td><td>59 A : AC53b 4-20:580</td></tr>
<tr><td>045</td><td>78 A : AC53b 4-6:594</td><td>67 A : AC53b 4-20:580</td></tr>
<tr><td>055</td><td>100 A : AC53b 4-6:594</td><td>87 A : AC53b 4-20:580</td></tr>
<tr><td>075</td><td>133 A : AC53b 4-6:594</td><td>110 A : AC53b 4-20:580</td></tr>
<tr><td>090</td><td>157 A : AC53b 4-6:594</td><td>130 A : AC53b 4-20:580</td></tr>
<tr><td>110</td><td>186 A : AC53b 4-6:594</td><td>152 A : AC53b 4-20:580</td></tr>
</table>
</div>

Contacter Danfoss pour obtenir d’autres caractéristiques.

## Exemple

Pour le modèle 22 48 A : AC53b 4-6:354 kW : 48 A : Courant du démarreur. AC53b : Catégorie de charge des démarreurs progressifs avec bipasse des SCR durant le fonctionnement. 4-6 : Courant de démarrage de 400 % pendant 6 secondes. 354 : 354 secondes entre la fin d’un démarrage et le début du démarrage suivant (c.-à-d. 10 démarrages par heure).

<span id="page-6"></span>

## Manuel de configuration MCD 200

## Données techniques générales

## Alimentation secteur (L1, L2, L3) :

|MCD 200-xxx-T4-xxx .............................................................................. 3 x 200 VCA ~ 440 VCA (+10% / - 15%)|
|---|
|MCD 200-xxx-T6-xxx .............................................................................. 3 x 200 VCA ~ 575 VCA (+10% / - 15%)|
|Fréquence d’alimentation (au démarrage) ......................................................................................... 45 Hz - 66 Hz|

## Alimentation de commande (A1, A2, A3) :

|MCD 200-xxx-xx-CV1 .......................................................................................................... 24 VCA/VCC (± 20%)|
|---|
|MCD 200- xxx-xx-CV3 ........................................ 110-240 VCA (+10 %/- 15 %) ou 380-440 VCA (+10% / - 15%)|

## Entrées de commande

|Démarrage borne N1 ..................................................................................... Normalement ouvert, 300 VCA max.|
|---|
|Arrêt borne N2 ................................................................................................ Normalement fermé, 300 VCA max.|

## Sorties relais

|Contacteur principal (bornes 13 et 14) .................................................................................... Normalement ouvert|
|---|
|Contacteur principal (bornes 13 et 14) ................................................. 6 A, 30 VCC résistant/2 A, 400 VCA, AC11|
|Relais programmable (bornes 23 et 24) .................................................................................. Normalement ouvert|
|Relais programmable (bornes 23 et 24) ............................................... 6 A, 30 VCC résistant/2 A, 400 VCA, AC11|

## Environnement

|Degré de protection MCD 200-007 à MCD 200-055 ...................................................................................... IP20|
|---|
|Degré de protection MCD 200-075 à MCD 200-110 ...................................................................................... IP00|
|Températures de service ............................................................................................................... -10 °C / + 60 °C|
|Humidité ................................................................................................................. 5 % à 95 % d’humidité relative|
|Degré de pollution .................................................................................................................. Degré de pollution 3|
|Vibrations ................................................................................................................. IEC 60068 Test Fc Sinusoidal|
|Vibrations .............................................................................................. 4 Hz - 13,2 Hz : ± 1 mm de déplacement|
|Vibrations ..................................................................................................................... 13.2 Hz - 100 Hz : ± 0.7 g|

## Emission CEM

|Classe d’équipement (CEM) ...................................................................................................................... Classe A|
|---|
|Emission de radiofréquences par conduction ................................................... 0.15 MHz - 0.5 MHz : < 90 dB (µV)|
|Emission de radiofréquences par conduction ........................................................ 0.5 MHz - 5 MHz : < 76 dB (µV)|
|Emission de radiofréquences par conduction ....................................................... 5 MHz - 30 MHz : 80-60 dB (µV)|
|Emission de radiofréquences par rayonnement .............................................. 30 MHz - 230 MHz : < 30 dB (µV/m)|
|Emission de radiofréquences par rayonnement .......................................... 230 MHz - 1000 MHz : < 37 dB (µV/m)|

Ce produit a été conçu pour un équipement de classe A. L’utilisation du produit dans un environnement domestique peut entraîner des interférences radioélectriques auquel cas il peut être nécessaire pour l’utilisateur d’employer des méthodes supplémentaires d’atténuation.

## Immunité CEM

Décharge électrostatique ........................................................... 4 kV décharge de contact, 8 kV décharge par l’air Champ électromagnétique radioélectrique ..................................................... 0.15 MHz - 1000 MHz : 140 dB (µV) Surtension de maintien transitoire nominal (transitoires rapides 5/50 ns) ..................... 2 kV entre fil de ligne et terre Tension d’isolation nominale (rafales 1,2/50 µs - 8/20 ms) .................... 2 kV entre fil de ligne et terre, 1 kV entre fils Creux de tension et brève interruption ................................................... 100 ms (à une tension nominale de 40 %)

## Court-circuit

Courant de court-circuit nominal MCD 200-007 à MCD 200-037 ................................................................... 5 kA

<span id="page-7"></span>

## Manuel de configuration MCD 200

Courant de court-circuit nominal MCD 200-045 à MCD 200-110 ................................................................. 10 kA

## Dissipation de la chaleur

|Au démarrage ................................................................................................................................ 3 watts/ampère|
|---|
|En cours de fonctionnement .................................................................................................................... < 4 watts|
|Conformité aux normes|
|C<br>................................................................................................................................................. IEC 60947-4-2|
|UL/C-UL ...................................................................................................................................................... UL508|
|CE .................................................................................................................................................. IEC 60947-4-2|
|CCC ................................................................................................................................................... GB 14048.6|

<span id="page-8"></span>

## Manuel de configuration MCD 200

## Installation mécanique

![](_img/p0008-03.png){width=531px}

mm (pouce)

|**MCD 200**|**Rail DIN**|**Montage à pattes**|
|---|---|---|
|MCD 200-007 ~ MCD 200-030|30 mm|Oui|
|MCD 200-037 ~ MCD 200-110|Indisponible|Oui|

## Dimensions et poids

mm (pouce)

MCD 201-007 ~ MCD 201-030 (2,2 kg/4,8 lbs)

MCD 202-007 ~ MCD 202-030 (2,4 kg/5,3 lbs)

![](_img/p0008-10.png){width=310px}

<span id="page-9"></span>

## Manuel de configuration MCD 200

MCD 201-037 ~ MCD 201-055 (4,0 kg/8,8 lbs)

![](_img/p0009-02.png){width=260px}

![](_img/p0009-03.png){width=359px}

MCD 201-075 ~ MCD 201-110 (6,1 kg/13,5 lbs)

![](_img/p0009-05.png){width=267px}

![](_img/p0009-06.png){width=418px}

<span id="page-10"></span>

## Manuel de configuration MCD 200

## Taille des câbles

![](_img/p0010-03.png){width=597px}

Fil 75 ºC. N’utiliser que des conducteurs en cuivre.

## Fusibles semiconducteurs

Les fusibles semiconducteurs peuvent être utilisés avec les démarreurs progressifs MCD 200. L’usage de fusibles semiconducteurs fournira une coordination de type 2 et réduira la probabilité de dommages SCR par suite de courants de surcharge transitoires et de courts-circuits. Les démarreurs progressifs MCD

200 ont été testés pour atteindre une coordination de type 2 avec des fusibles semiconducteurs.

Le tableau suivant fournit une liste des fusibles Ferraz et Bussman qui conviennent. Si l’on choisit des marques différentes, il faut vérifier que le fusible ait une valeur I<sup>2</sup> t de déclenchement totale inférieure au thyristor au silicium et qu’il puisse supporter le courant de démarrage pendant toute la durée de celui-ci.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>MCD 200</strong></th><th><strong>SCR I<sup>2</sup>t (A<sup>2</sup>s)</strong></th><th><strong>Fusible Ferraz</strong> Variante européenne/IEC (variante nord-américaine)</th><th><strong>Fusible Bussman</strong> Corps carré (170M)</th><th><strong>Fusible Bussman</strong> Variante britannique (BS88)</th></tr>
<tr><td>MCD 200-007</td><td>1150</td><td>6.6URD30xxxA0063 (A070URD30xxx0063)</td><td>170M-1314</td><td>63 FE</td></tr>
<tr><td>MCD 200-015</td><td>8000</td><td>6.6URD30xxxA0125 (A070URD30xxx0125)</td><td>170M-1317</td><td>160 FEE</td></tr>
<tr><td>MCD 200-018</td><td>10500</td><td>6.6URD30xxxA0160 (A070URD30xxx0160)</td><td>170M-1318</td><td>160 FEE</td></tr>
<tr><td>MCD 200-022</td><td>15000</td><td>6.6URD30xxxA0160 (A070URD30xxx0160)</td><td>170M-1318</td><td>180 FM</td></tr>
<tr><td>MCD 200-030</td><td>18000</td><td>6.6URD30xxxA0160 (A070URD30xxx0160)</td><td>170M-1319</td><td>180 FM</td></tr>
<tr><td>MCD 200-037</td><td>51200</td><td>6.6URD30xxxA0250 (A070URD30xxx0250)</td><td>170M-1321</td><td>250 FM</td></tr>
<tr><td>MCD 200-045</td><td>80000</td><td>6.6URD30xxxA0315 (A070URD30xxx0315)</td><td>170M-1321</td><td>250 FM</td></tr>
<tr><td>MCD 200-055</td><td>97000</td><td>6.6URD30xxxA0315 (A070URD30xxx0315)</td><td>170M-1321</td><td>250 FM</td></tr>
<tr><td>MCD 200-075</td><td>168000</td><td>6.6URD31xxxA0450 (A070URD31xxx0450)</td><td>170M-1322</td><td>500 FMM</td></tr>
<tr><td>MCD 200-090</td><td>245000</td><td>6.6URD31xxxA0450 (A070URD31xxx0450)</td><td>170M-3022</td><td>500 FMM</td></tr>
<tr><td>MCD 200-110</td><td>320000</td><td>6.6URD31xxxA0450 (A070URD31xxx0450)</td><td>170M-3022</td><td>500 FMM</td></tr>
</table>
</div>

xxx = Type de lame. Pour les options,

s’adresser à Ferraz.

<span id="page-11"></span>

## Manuel de configuration MCD 200

## Questions fréquemment posées

- **_Quel est le courant minimum admissible du moteur lors de l’utilisation d’un démarreur progressif MCD 201 à boucle ouverte ?_** Il n’existe pas de courant minimum lors de l’utilisation d’un démarreur progressif MCD 201 à boucle ouverte.

- **_Quel est le courant minimum admissible du moteur lors de l’utilisation d’un démarreur progressif MCD 202 à boucle fermée ?_**

Le réglage du courant nominal minimum du moteur correspond à 50 % de la caractéristique mentionnée sur la plaque signalétique du MCD 202. Toutes les protections du moteur sont basées sur ce réglage. Il est possible de faire fonctionner un MCD 202 avec un moteur à faibles kilowatts à des fins de test. Dans ce cas, le moteur lancera effectivement DOL et le MCD 202 ne protégera pas le moteur. Le démarreur ne s’arrêtera pas, car il n’existe aucune protection à minimum de courant sur le MCD 202.

- **_De quel type de protection de moteur le MCD 202 dispose-t-il ?_**

Le MCD 202 présente une protection de surcharge moteur incorporée de type "modèle thermique" électronique. Le courant du moteur est surveillé en permanence et la température attendue est calculée en fonction de ce courant surveillé. La fréquence d’augmentation de la température du moteur calculée est déterminée par le réglage Classe d’arrêt du moteur. Plus ce réglage est bas, plus la fréquence d’augmentation de la température du moteur calculée est rapide. Un arrêt par surcourant (la LED Prêt clignote x 2) se produit lorsque la température calculée atteint 105 %. Le réglage du potentiomètre Classe d’arrêt du moteur est similaire au réglage de la classe d’arrêt du moteur sur un relais de surcharge thermique standard. Un dispositif de protection de moteur externe n’est pas requis lors de l’utilisation d’un démarreur progressif MCD 202. Le MCD 202 est certifié conforme à la norme IEC60947-4-2 pour les démarreurs progressifs électroniques. La fiabilité de la caractéristique de protection de moteur fait partie de cette norme.

- **_Comment puis-je sélectionner un démarreur progressif MCD 200 pour des cycles de service différents de ceux répertoriés dans le tableau des caractéristiques standard ?_** Le logiciel WinStart permet de sélectionner des démarreurs progressifs pour différents cycles de service.

- **_Quels sont les modèles MCD 200 portant le repère UL ?_**

Tous les modèles T6 portent le repère UL.

- **_Quelles sont les caractéristiques opérationnelles du MCD 200 qui peuvent être requises avant maintenance ?_**

Les caractéristiques opérationnelles du MCD 200 dépendent des dimensions et de la capacité des relais de bipasse interne :

Tailles 1 et 2 (7,5 ~ 55 kilowatts) : 1 000 000 d’exploitations

Taille 3 (75 ~ 110 kilowatts) : 100 000 exploitations.

- **_A quelle occasion utiliserai-je un contacteur de ligne ?_**

   - Un contacteur de ligne peut être obligatoire pour une installation spécifique. Cette exigence sera valable en cas d’utilisation d’un démarreur progressif biphasé ou d’un démarreur progressif triphasé (voir la Note de produit pour plus de détail).

## _Comment déterminer les fusibles adéquats pour le circuit de dérivation du moteur (type 1) lors de l’utilisation d’un démarreur progressif MCD 200 ?_

- Pour des réglages de "Limite de courant" ≤ 350 % et des temps de démarrage ≤ 15 secondes, la caractéristique nominale des fusibles d’alimentation secteur standard (gG) doit être 1,75 x le courant nominal du moteur. Si des fusibles adaptés au moteur (gM) sont utilisés, leur caractéristique nominale doit être 1,5 x le courant nominal du moteur.

Pour des réglages de "limite de courant" > 350 % et des temps de démarrage > 15 secondes, la caractéristique nominale des fusibles d’alimentation secteur standard (gG) doit être 2 x le courant nominal du moteur. Si des fusibles adaptés au moteur (gM) sont utilisés, leur caractéristique nominale doit être 1,75 x le courant nominal du moteur.

- **_A quelle occasion utiliserai-je des fusibles semiconducteurs ?_**

Lorsque l’installation le spécifie ou lorsqu’une coordination de type 2 est requise. Le MCD 200 est dérivé en interne, par conséquent les SCR sont utilisés uniquement lors du démarrage et d’un arrêt progressif.

## _Quelle est la consommation électrique de l’alimentation de commande du MCD 200 ?_

La consommation permanente de l’alimentation de commande est de 100 mA maximum, aussi bien pour les modèles CV1 que pour les modèles CV3. Cependant le courant d’appel de courte durée au niveau du commutateur d’activation de l’alimentation de commande peut atteindre 10 A pour les modèles CV3 et 2 A pour les modèles CV1 (en raison de l’alimentation SMPS).

- **_Comment le relais de sortie programmable du MCD 202 peut-il être utilisé ?_**

<span id="page-12"></span>

## Manuel de configuration MCD 200

Le relais de sortie programmable prévoit des contacts N/O qui peuvent être utilisés pour une sortie "Arrêt" ou "Fonctionnement". Sortie arrêt :

Le relais fonctionne lorsque le MCD 202 s’arrête en cas de panne. Il peut être utilisé pour faire fonctionner un mécanisme de déclenchement par bobine en dérivation d’un disjoncteur en amont pour isoler le circuit de dérivation du moteur. Il pourrait aussi être utilisé pour signaler l’état d’"arrêt" du MCD 202 à un système d’automatisation. Sortie de fonctionnement :

Le relais fonctionne à l’exécution de la rampe de démarrage. Il peut être utilisé pour faire fonctionner un contacteur pour des condensateurs de correction du facteur de puissance. Il peut aussi être utilisé pour signaler l’état de "fonctionnement" du MCD 202 à un système d’automatisation.

- **_Le MCD 202 est-il adapté à une application de démarrage à la volée ?_**

Oui. Il existe une temporisation intégrée de 2 secondes entre la fin d’un arrêt et le début du démarrage suivant. Cette temporisation permet de réduire le débit du moteur, en supprimant ainsi tout risque d’arrêt du MCD 202 en cas de panne du circuit de puissance (la LED Prêt clignote x 1) suite à la détection d’une force contre-électromotrice du moteur lorsque le signal de démarrage est appliqué. L’effet principal d’un démarrage à la volée agit sur le temps réel que met le MCD 202 à atteindre les "limites de courant". La rampe d’accélération sera réduite. Elle est déterminée par la vitesse du moteur lors de la nouvelle application du signal de démarrage.

Il existe une possibilité pour que le démarreur progressif parvienne sur site avec les relais de bipasse internes à l’état "fermé". Lors de la première application de tension de contrôle, les relais de bipasse sont commandés pour s’ouvrir. Si de la tension secteur est appliquée sans tension de contrôle, cette étape est omise, et le moteur peut lancer DOL sans avertissement (voir la Note de produit pour plus de détail).

- **_Quels sont les points d’arrêt de sur et sous-fréquence des démarreurs progressifs MCD 200 ?_**

Les points d’arrêt sont 40 Hz et 72 Hz. Si la fréquence tombe au-dessous de 40 Hz ou si elle s’élève au-dessus de 72 Hz, le démarreur progressif s’arrête (la LED Prêt clignote x 6). Ces points d’arrêt ne peuvent pas être réglés. Un arrêt de fréquence d’alimentation aura aussi lieu si les trois phases de l’alimentation secteur sont perdues ou si elles chutent au-dessous de 120 VAC environ alors que le démarreur progressif fonctionne. Un arrêt de fréquence d’alimentation aura lieu si le contacteur de ligne est coupé pendant le fonctionnement.

- **_Le moteur lancera-t-il DOL si la rampe de démarrage du démarreur progressif MCD 201 à boucle ouverte est réglée sur "tension maximale" ?_**

Non, le MCD 201 produira un démarrage progressif limité. La rampe d’augmentation de la tension passe de 0 à 100 % en 0,25 secondes environ.

- **_Quelle est l’impédance d’entrée d’un démarrage et d’un arrêt à distance ? Des précautions spéciales sont-elles nécessaires pendant l’installation ?_**

L’impédance d’entrée N1/N2 est d’environ 400 k @ 300 VCA et 5,6 k @ 24 VCA/VCC. Tout le câblage de commande, pour de longs fonctionnements, doit être réalisé à l’aide d’un câble à paire torsadée ou d’un câble blindé avec l’écran mis à la terre à une extrémité. Le câblage de commande doit être séparé des câbles de puissance par une distance minimum de 300 mm. Si les longues distances de câble ne peuvent pas être évitées, la meilleure garantie contre les parasites est d’installer un relais à proximité directe du démarreur progressif MCD 200.

- **_Pourquoi est -il nécessaire d’appliquer une tension de contrôle avant (ou pendant) la tension secteur ?_**

<span id="page-13"></span>

## Manuel de configuration MCD 200
