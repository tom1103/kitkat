# 2.4 Utilisation des références

## Référence locale

La référence locale est active lorsque le variateur de fréquence fonctionne avec la touche [Hand On] activée. Ajuster la référence à l'aide des touches [▲]/[▼] et [◄/[►].

## Référence distante

Le système de gestion des références permettant de calculer la référence distante est présenté sur l'Illustration 2.14.

![](../_img/p0024-09.png){width=622px}

**Illustration 2.14 Référence distante**

<span id="page-25"></span>

## La référence distante est calculée à chaque intervalle de balayage et comporte initialement deux types d'entrée de référence :

1. X (consigne externe) : addition (voir paramétre 3-04 Reference Function) de quatre références maximum sélectionnées en externe, comprenant toute combinaison (déterminée par le réglage des paramétre 3-15 Reference 1 Source, paramétre 3-16 Reference 2 Source et paramétre 3-17 Reference 3 Source) d'une référence prédéfinie fixe (paramétre 3-10 Preset Reference), de références analogiques variables, de références d'impulsions digitales variables et de diverses références de bus de terrain en toute unité que le variateur de fréquence contrôle ([Hz], [tr/min], [Nm], etc.).

2. Y (référence relative) : addition d'une référence prédéfinie fixe (paramétre 3-14 Preset Relative Reference) et d'une référence analogique variable (paramétre 3-18 Relative Scaling Reference Resource) en [%].

Les deux types d'entrée de référence sont associés dans le calcul suivant :

Référence distante = X + X * Y/100 %.

Si la référence relative n'est pas utilisée, régler le paramétre 3-18 Relative Scaling Reference Resource sur [0] Pas de fonction et le paramétre 3-14 Preset Relative Reference sur 0 %. Les fonctions rattrapage/ralentissement et gel référence peuvent toutes deux être activées par les entrées digitales sur le variateur de fréquence. Les fonctions et les paramètres sont décrits dans le Guide de programmation du VLT<sup>®</sup> Midi Drive FC 280.

La mise à l'échelle des références analogiques est décrite dans les groupes de paramètres 6-1* Entrée ANA 53 et 6-2* Entrée ANA 54 et celle des références d'impulsions digitales est décrite dans le groupe de paramètres 5-5* Entrée impulsions.

![](../_img/p0025-10.png){width=308px}

**Illustration 2.15 Somme de toutes les références lorsque la plage de référence est réglée sur 0**

![](../_img/p0025-12.png){width=302px}

**Illustration 2.16 Somme de toutes les références lorsque la plage de référence est réglée sur 1**

Les limites et plages de référence sont définies dans le groupe de paramètres 3-0* Limites de réf.

## 2.4.1 Limites de réf.

Les Paramétre 3-00 Plage de réf., paramétre 3-02 Référence minimale et paramétre 3-03 Réf. max. définissent la plage autorisée de la somme de toutes les références. Cette dernière est verrouillée si nécessaire. La relation entre la référence résultante (après verrouillage) et la somme de toutes les références est représentée sur l'Illustration 2.15 et l'Illustration 2.16.

La valeur du paramétre 3-02 Référence minimale ne peut pas présenter une valeur inférieure à 0, à moins que le paramétre 1-00 Mode Config. ne soit réglé sur [3] Process. Dans ce cas, les relations entre la référence résultante (après verrouillage) et la somme de toutes les références sont telles que présentées sur l'Illustration 2.17.

<span id="page-26"></span>

![](../_img/p0026-04.png){width=157px}

![](../_img/p0026-05.png){width=296px}

**Illustration 2.17 Somme de toutes les références lorsque la référence minimum est réglée sur une valeur négative**

## 2.4.2 Mise à l'échelle des références prédéfinies et des références du bus

**Les références prédéfinies sont mises à l'échelle selon les règles suivantes :**

- Lorsque le paramétre 3-00 Reference Range est réglé sur [0] Min - Max, la référence 0 % est égale à 0 [unité] où « unité » peut être toute unité (à savoir tr/min, m/s, bar, etc.) et la référence 100 % est égale au maximum (valeur absolue du paramétre 3-03 Maximum Reference ou du paramétre 3-02 Référence minimale).

## 2.4.3 Mise à l'échelle des références analogiques et d'impulsions, et du signal de retour

Les références et le signal de retour sont mis à l'échelle à partir des entrées analogiques et d'impulsions de la même façon. La seule différence est que les références au-dessus ou en dessous des valeurs limites minimum et maximum spécifiées (P1 et P2 sur l'Illustration 2.18) sont verrouillées, contrairement aux signaux de retour au-dessus ou en dessous de ces limites.

![](../_img/p0026-12.png){width=300px}

![](../_img/p0026-13.png){width=259px}

*Illustration 2.18 Valeurs limites minimum et maximum*

- Lorsque le paramétre 3-00 Reference Range est réglé sur [1] -Max - +Max, la référence 0 % est égale à 0 [unité] et la référence 100 % est égale à la référence maximale.

## Les références de bus sont mises à l'échelle selon les règles suivantes :

- Lorsque le paramétre 3-00 Reference Range est réglé sur [0] Min - Max, la référence 0 % est égale à la référence minimale et la référence 100 % est égale à la référence maximale.

- Lorsque le paramétre 3-00 Reference Range est réglé sur [1] -Max - +Max, la référence -100 % est égale à -référence maximale et la référence 100 % est égale à la référence maximale.

<span id="page-27"></span>

Les valeurs limites P1 et P2 sont définies dans le Tableau 2.5 en fonction de l'entrée utilisée.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Entrée</strong></th><th><strong>Analogique 53 Mode tension</strong></th><th><strong>Analogique 54 Mode tension</strong></th><th><strong>Analogique 54 Mode courant</strong></th><th><strong>Entrée impulsions 29</strong></th><th><strong>Entrée impulsions 33</strong></th></tr>
<tr><td colspan="6">P1 = (valeur entrée minimum, valeur référence minimum)</td></tr>
<tr><td>Valeur référence minimum</td><td>Paramétre 6-14 V al.ret./Réf.bas.born.53</td><td>Paramétre 6-24 V al.ret./Réf.bas.born.54</td><td>Paramétre 6-24 Val.r et./Réf.bas.born.54</td><td>Paramétre 5-52 Val. ret./Réf.bas.born.29</td><td>Paramétre 5-57 Val.ret./Réf.bas.born.33</td></tr>
<tr><td>Valeur entrée minimum</td><td>Paramétre 6-10 Ec h.min.U/born.53 [V]</td><td>Paramétre 6-20 Ec h.min.U/born.54 [V]</td><td>Paramétre 6-22 Ech. min.I/born.54 [mA]</td><td>Paramétre 5-50 F.b as born.29 [Hz]</td><td>Paramétre 5-55 F.bas born.33 [Hz]</td></tr>
<tr><td colspan="6">P2 = (valeur d'entrée maximale, valeur de référence maximale)</td></tr>
<tr><td>Valeur de référence maximale</td><td>Paramétre 6-15 V al.ret./Réf.haut.born.53</td><td>Paramétre 6-25 V al.ret./Réf.haut.born.54</td><td>Paramétre 6-25 Val.r et./Réf.haut.born.54</td><td>Paramétre 5-53 Val. ret./Réf.haut.born. 29</td><td>Paramétre 5-58 Val.ret./Réf.haut.born.33</td></tr>
<tr><td>Valeur d'entrée maximale</td><td>Paramétre 6-11 Ec h.max.U/born.53 [V]</td><td>Paramétre 6-21 Ec h.max.U/born.54 [V]</td><td>Paramétre 6-23 Ech. max.I/born.54 [mA]</td><td>Paramétre 5-51 F.h aute born.29 [Hz]</td><td>Paramétre 5-56 F.haute born.33 [Hz]</td></tr>
</table>
</div>

**Tableau 2.5 Valeurs limites P1 et P2**

## 2.4.4 Zone morte autour de zéro

Parfois, la référence (dans de rares cas, le signal de retour aussi) doit présenter une zone morte autour de zéro pour assurer l'arrêt de la machine lorsque la référence est proche de zéro.

**Pour activer la zone morte et en définir la largeur, procéder comme suit :**

- Régler la valeur de la référence minimale (voir le Tableau 2.5 pour les paramètres concernés) ou de la référence maximale sur 0. En d'autres termes, P1 ou P2 doit se trouver sur l'axe X sur l'Illustration 2.19.

- S'assurer que les deux points définissant le graphique de mise à l'échelle se trouvent dans le même quadrant.

P1 ou P2 définit les dimensions de la zone morte comme indiqué sur l'Illustration 2.19.

![](../_img/p0027-12.png){width=468px}

*Illustration 2.19 Dimensions de la zone morte*

<span id="page-28"></span>

**Cas 1 : référence positive avec zone morte, entrée digitale pour déclencher inversion, partie I**

L'Illustration 2.20 indique comment l'entrée de référence, dont les limites sont comprises entre Min et Max, est verrouillée.

![](../_img/p0028-05.png){width=641px}

**Illustration 2.20 Verrouillage de l'entrée de référence avec des limites comprises entre Min et Max**

<span id="page-29"></span>

**Cas 2 : référence positive avec zone morte, entrée digitale pour déclencher inversion, partie II**

L'Illustration 2.21 indique comment l'entrée de référence, dont les limites ne sont pas comprises entre -Max et +Max, est verrouillée par rapport aux limites d'entrée haute et basse avant l'ajout à la consigne externe, ainsi que comment la consigne externe est verrouillée sur -Max à +Max par l'algorithme de référence.

![](../_img/p0029-06.png){width=563px}

**Illustration 2.21 Verrouillage de l'entrée de référence avec des limites en dehors de -Max à +Maximum**

<span id="page-30"></span>
