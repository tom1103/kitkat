# 6.7.5 5-5* Entrée impulsions

Paramètres d’entrées impulsions servant à définir un intervalle adapté à la zone de référence des impulsions par configuration des réglages de filtre de mise à l’échelle pour les entrées impulsions. Les bornes d’entrée 29 ou 33 agissent comme des entrées de référence de fréquence. Régler la borne 29 (paramètre 5-13 E.digit.born.29) ou la borne 33 (paramètre 5-15 E.digit.born.33) sur [32] Entrée impulsions. Si la borne 29 est utilisée comme entrée, régler le paramètre 5-01 Mode born.27 sur [0] Entrée.

<span id="page-186"></span>

### 5-50 F.bas born.29

|Valeur par défaut :|100 Hz|Type de paramètre :|Plage, 0 à 110000 Hz|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint32|Changement pendant<br>l’exploitation :|Vrai|

Saisir la limite de fréquence basse correspondant à la vitesse basse de l’arbre moteur (c.-à-d. la valeur de référence basse) au _paramètre 5-52 Val.ret./Réf.bas.born.29_ . Voir l’illustration ci-dessous.

![](../../_img/p0186-04.png){width=682px}

![](../../_img/p0186-05.png){width=156px}

*Illustration 51: Entrée impulsions*

### 5-51 F.haute born.29

|Valeur par défaut :|100 Hz|Type de paramètre :|Plage, 0 à 110000 Hz|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint32|Changement pendant<br>l’exploitation :|Vrai|

Saisir la limite de fréquence haute correspondant à la vitesse élevée de l’arbre moteur (c.-à-d. la valeur de référence haute) au paramètre 5-53 Val.ret./Réf.haut.born.29 .

### 5-52 Val.ret./Réf.bas.born.29

|Valeur par défaut :|0 ReferenceFeedbackUnit|Type de paramètre :|Plage, -999999,999 à<br>999999,999 Reference-<br>FeedbackUnit|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-3|
|Type de données :|Int32|Changement pendant<br>l’exploitation :|Vrai|

Saisir la limite inférieure de la valeur de référence pour la vitesse de l’arbre moteur [tr/min]. Il s’agit également de la valeur de retour la plus basse, voir également le paramètre 5-57 Val.ret./Réf.bas.born.33 . Régler la borne 29 sur entrée digitale (paramètre 5-02 Mode born.29 = [0] Entrée (par défaut) et paramètre 5-13 E.digit.born.29 = valeur applicable).

<span id="page-187"></span>

### 5-53 Val.ret./Réf.haut.born.29

|Valeur par défaut :|100 ReferenceFeedbackUnit|Type de paramètre :|Plage, -999999,999 à<br>999999,999 Reference-<br>FeedbackUnit|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-3|
|Type de données :|Int32|Changement pendant<br>l’exploitation :|Vrai|

Saisir la valeur de référence haute [tr/min] pour la vitesse de l’arbre moteur et la valeur de retour haut. Voir également le paramètre 5-58 Val.ret./Réf.haut.born.33. Sélectionner la borne 29 comme entrée digitale (paramètre 5-02 Mode born.29 = [0] Entrée (par défaut) et paramètre 5-13 E.digit.born.29 = valeur applicable).

### 5-54 Tps filtre pulses/29

|Valeur par défaut :|100 ms|Type de paramètre :|Plage, 5 à 1000 ms|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-3|
|Type de données :|Uint16|Changement pendant|Faux|
|||l’exploitation :||

Saisir la constante du temps du filtre d’impulsions. Le filtre d’impulsions atténue les oscillations du signal de retour. Si le système est très bruyant, c’est un avantage. Une constante de temps élevée assure une meilleure atténuation, mais accroît également le retard via le filtre.

### 5-55 F.bas born.33

|Valeur par défaut :|100 Hz|Type de paramètre :|Plage, 0 à 110000 Hz|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint32|Changement pendant<br>l’exploitation :|Vrai|

Saisir la fréquence basse correspondant à la vitesse basse de l’arbre moteur (c.-à-d. la valeur de référence basse) au paramètre 5-57 Val.ret./Réf.bas.born.33 .

### 5-56 F.haute born.33

|Valeur par défaut :|100 Hz|Type de paramètre :|Plage, 0 à 110000 Hz|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint32|Changement pendant<br>l’exploitation :|Vrai|

Saisir la fréquence haute correspondant à la vitesse élevée de l’arbre moteur (c.-à-d. la valeur de référence haute) au paramètre 5-58 Val.ret./Réf.haut.born.33 .

### 5-57 Val.ret./Réf.bas.born.33

|Valeur par défaut :|0 ReferenceFeedbackUnit|Type de paramètre :|Plage, -999999,999|
|---|---|---|---|
||||à 999999,999|
||||ReferenceFeedbackUnit|
|Process :|Tous les process|Indice de conversion :|-3|

<span id="page-188"></span>

|Type de données :<br>Int32|Changement pendant|Vrai|
|---|---|---|
||l’exploitation :||

Saisir la valeur de référence basse [tr/min] pour la vitesse de l’arbre moteur. Il s’agit également de la valeur de retour basse, voir également le paramètre 5-52 Val.ret./Réf.bas.born.29 .

### 5-58 Val.ret./Réf.haut.born.33

|Valeur par défaut :|100 ReferenceFeedbackUnit|Type de paramètre :|Plage, -999999,999<br>à 999999,999<br>ReferenceFeedbackUnit|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-3|
|Type de données :|Int32|Changement pendant<br>l’exploitation :|Vrai|

Saisir la valeur de référence haute [tr/min] pour la vitesse de l’arbre moteur. Voir également le paramètre 5-53 Val.ret./Réf.haut.born.29.

### 5-59 Tps filtre pulses/33

|Valeur par défaut :|100 ms|Type de paramètre :|Plage, 5 à 1000 ms|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-3|
|Type de données :|Uint16|Changement pendant|Faux|
|||l’exploitation :||

**REMARQUE**

Ce paramètre ne peut pas être réglé lorsque le moteur est en marche.

Saisir la constante du temps du filtre d’impulsions. Le filtre passe-bas atténue les oscillations du signal de retour provenant de la commande et en réduit l’influence. Cela présente un avantage en cas de forte perturbation du signal.
