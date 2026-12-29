# 6.3.4 1-1* VVC+ PM/Syn RM

Les paramètres de commande par défaut du noyau de contrôle du moteur à magnétisation permanente VVC+ sont optimisés pour les applications et les charges d’inertie dans une plage de 50>Jl/Jm>5, où Jl est l’inertie de la charge de l’application et Jm l’inertie de la machine. Pour les applications à faible inertie (Jl/Jm<5), il est recommandé d’augmenter le paramètre 1-17 Const. temps de filtre tension d’un facteur de 5 à 10. Pour améliorer les performances et la stabilité, il est parfois nécessaire de réduire le paramètre 14-08 Damping Gain Factor. Pour les applications à forte inertie (Jl/Jm>50), augmenter le paramètre 1-15 Const. temps de filtre faible vitesse et le paramètre 1-16 Const. temps de filtre vitesse élevée pour améliorer les performances et la stabilité. Pour une charge élevée à faible vitesse (< 30 % de la vitesse nominale), augmenter le paramètre 1-17 Const. temps de filtre tension en raison de la non-linéarité de l’onduleur à basse vitesse.

### 1-14 Gain d’amortissemen

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>120 %</td><td>Type de paramètre :</td><td>Plage, 0 à 250 %</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Int16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Le gain d’amortissement stabilise le moteur PM afin qu’il fonctionne de manière souple et stable. La valeur du gain d’amortissement contrôle la performance dynamique du moteur PM. Un gain d’amortissement élevé se traduit par une performance dynamique importante et un gain bas par une faible performance dynamique. La performance dynamique est liée aux données de la machine et au type de la charge. Si le gain d’amortissement est trop important ou trop faible, la commande devient irrégulière.

### 1-15 Const. temps de filtre faible vitesse

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0,01 à 20 s</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

La constante de temps est utilisée en dessous de 10 % de la vitesse nominale. Une constante de temps d’atténuation de courte durée se traduit par une régulation rapide. Cependant, si cette valeur est trop courte, la régulation devient instable.

<span id="page-88"></span>

### 1-16 Const. temps de filtre vitesse élevée

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0,01 à 20 s</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

La constante de temps est utilisée au-dessus de 10 % de la vitesse nominale. Une constante de temps d’atténuation de courte durée se traduit par une régulation rapide. Cependant, si cette valeur est trop courte, la régulation devient instable.

### 1-17 Const. temps de filtre tension

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0,001 à 2 s</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Réduit l’influence de l’ondulation haute fréquence et de la résonance du système dans le calcul de la tension d’alimentation. Sans ce filtre, les ondulations présentes dans les courants peuvent déformer la tension calculée et nuire à la stabilité du système.
