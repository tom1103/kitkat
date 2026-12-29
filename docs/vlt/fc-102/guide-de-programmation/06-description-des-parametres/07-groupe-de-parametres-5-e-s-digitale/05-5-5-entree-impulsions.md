# 6.7.5 5-5* Entrée impulsions

Paramètres d’entrées impulsions servant à définir un intervalle adapté à la zone de référence des impulsions par configuration des réglages de filtre de mise à l’échelle pour les entrées impulsions. Les bornes d’entrée 29 ou 33 agissent comme des entrées de référence de fréquence. Régler la borne 29 (paramètre 5-13 E.digit.born.29) ou la borne 33 (paramètre 5-15 E.digit.born.33) sur [32] Entrée impulsions. Si la borne 29 est utilisée comme entrée, régler le paramètre 5-01 Mode born.27 sur [0] Entrée.

<span id="page-186"></span>

### 5-50 F.bas born.29

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>100 Hz</td><td>Type de paramètre :</td><td>Plage, 0 à 110000 Hz</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir la limite de fréquence basse correspondant à la vitesse basse de l’arbre moteur (c.-à-d. la valeur de référence basse) au _paramètre 5-52 Val.ret./Réf.bas.born.29_ . Voir l’illustration ci-dessous.

![](../../_img/p0186-04.png){width=682px}

![](../../_img/p0186-05.png){width=156px}

*Illustration 51: Entrée impulsions*

### 5-51 F.haute born.29

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>100 Hz</td><td>Type de paramètre :</td><td>Plage, 0 à 110000 Hz</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir la limite de fréquence haute correspondant à la vitesse élevée de l’arbre moteur (c.-à-d. la valeur de référence haute) au paramètre 5-53 Val.ret./Réf.haut.born.29 .

### 5-52 Val.ret./Réf.bas.born.29

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 ReferenceFeedbackUnit</td><td>Type de paramètre :</td><td>Plage, -999999,999 à 999999,999 Reference-FeedbackUnit</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir la limite inférieure de la valeur de référence pour la vitesse de l’arbre moteur [tr/min]. Il s’agit également de la valeur de retour la plus basse, voir également le paramètre 5-57 Val.ret./Réf.bas.born.33 . Régler la borne 29 sur entrée digitale (paramètre 5-02 Mode born.29 = [0] Entrée (par défaut) et paramètre 5-13 E.digit.born.29 = valeur applicable).

<span id="page-187"></span>

### 5-53 Val.ret./Réf.haut.born.29

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>100 ReferenceFeedbackUnit</td><td>Type de paramètre :</td><td>Plage, -999999,999 à 999999,999 Reference-FeedbackUnit</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir la valeur de référence haute [tr/min] pour la vitesse de l’arbre moteur et la valeur de retour haut. Voir également le paramètre 5-58 Val.ret./Réf.haut.born.33. Sélectionner la borne 29 comme entrée digitale (paramètre 5-02 Mode born.29 = [0] Entrée (par défaut) et paramètre 5-13 E.digit.born.29 = valeur applicable).

### 5-54 Tps filtre pulses/29

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>100 ms</td><td>Type de paramètre :</td><td>Plage, 5 à 1000 ms</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Saisir la constante du temps du filtre d’impulsions. Le filtre d’impulsions atténue les oscillations du signal de retour. Si le système est très bruyant, c’est un avantage. Une constante de temps élevée assure une meilleure atténuation, mais accroît également le retard via le filtre.

### 5-55 F.bas born.33

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>100 Hz</td><td>Type de paramètre :</td><td>Plage, 0 à 110000 Hz</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir la fréquence basse correspondant à la vitesse basse de l’arbre moteur (c.-à-d. la valeur de référence basse) au paramètre 5-57 Val.ret./Réf.bas.born.33 .

### 5-56 F.haute born.33

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>100 Hz</td><td>Type de paramètre :</td><td>Plage, 0 à 110000 Hz</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir la fréquence haute correspondant à la vitesse élevée de l’arbre moteur (c.-à-d. la valeur de référence haute) au paramètre 5-58 Val.ret./Réf.haut.born.33 .

### 5-57 Val.ret./Réf.bas.born.33

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 ReferenceFeedbackUnit</td><td>Type de paramètre :</td><td>Plage, -999999,999<br>à 999999,999 ReferenceFeedbackUnit</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
</table>
</div>

<span id="page-188"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir la valeur de référence basse [tr/min] pour la vitesse de l’arbre moteur. Il s’agit également de la valeur de retour basse, voir également le paramètre 5-52 Val.ret./Réf.bas.born.29 .

### 5-58 Val.ret./Réf.haut.born.33

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>100 ReferenceFeedbackUnit</td><td>Type de paramètre :</td><td>Plage, -999999,999<br>à 999999,999 ReferenceFeedbackUnit</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir la valeur de référence haute [tr/min] pour la vitesse de l’arbre moteur. Voir également le paramètre 5-53 Val.ret./Réf.haut.born.29.

### 5-59 Tps filtre pulses/33

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>100 ms</td><td>Type de paramètre :</td><td>Plage, 5 à 1000 ms</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

**REMARQUE**

Ce paramètre ne peut pas être réglé lorsque le moteur est en marche.

Saisir la constante du temps du filtre d’impulsions. Le filtre passe-bas atténue les oscillations du signal de retour provenant de la commande et en réduit l’influence. Cela présente un avantage en cas de forte perturbation du signal.
