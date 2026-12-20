# 6.7.6 5-6* Sortie impulsions

**REMARQUE**

Les paramètres de ce groupe ne peuvent pas être réglés lorsque le moteur est en marche.

Ces paramètres servent à configurer les sorties impulsions avec les fonctions et mises à l’échelle correspondantes. Les bornes 27 et 29 sont attribuées à la sortie impulsions via le paramètre 5-01 Mode born.27 et le paramètre 5-02 Mode born.29, respectivement.

<span id="page-189"></span>

![](../../_img/p0189-01.png){width=682px}

**Illustration 52: Configuration des sorties impulsions**

**Tableau 32: Options d’affichage des variables de sortie**

|**Option**|**Nom**|**Description**|
|---|---|---|
|||Des paramètres de configuration de la mise à l’échelle et des fonc-<br>tions de sortie des sorties impulsions sont affectés aux bornes<br>27 ou 29. Sélectionner la sortie de la borne 27 auparamètre 5-01<br>Mode born.27et la sortie de la borne 29 auparamètre 5-02 Mode<br>born.29.|
|[0]|Inactif||
|[45]|Ctrl bus||
|[48]|Ctrl bus, tempo.||
|[51]|Contrôle par MCO||
|[86]|Capteur de pression 1||
|[88]|Capteur de pression 2||
|[93]|Capteur de pression 3||
|[100]|Fréquence de sortie||
|[101]|Référence||
|[102]|Retour||
|[103]|Courant du moteur||
|[104]|Couple rel./limit||
|[105]|Couple rel./Evaluer||
|[106]|Puissance||
|[107]|Vitesse||
|[113]|Boucle fermée ét. 1||
|[114]|Boucle fermée ét. 2||
|[115]|Boucle fermée ét. 3||
|[186]|Capteur de pression 4||

<span id="page-190"></span>

### 5-60 Fréq.puls./S.born.27

|Valeur par défaut :|[0] Inactif|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :|Vrai|
|**Option**|**Nom**|**Description**||
|[0]*|Inactif|Sélectionner la sortie d’affic|hage pour la borne 27.|
|[45]|Ctrl bus|||
|[48]|Ctrl bus, tempo.|||
|[51]|Contrôle par MCO|||
|[86]|Capteur de pression 1|||
|[88]|Capteur de pression 2|||
|[93]|Capteur de pression 3|||
|[100]|Fréqu. sortie 0-100|||
|[101]|Référence min-max|||
|[102]|Retour, +/-200%|||
|[103]|Courant moteur 0-IMAX|||
|[104]|Couple 0-Tlim|||
|[105]|Couple 0-Tnom|||
|[106]|Puissance (0–Pnom)|||
|[107]|Vitesse|||
|[113]|Boucle fermée ét. 1|||
|[114]|Boucle fermée ét. 2|||
|[115]|Boucle fermée ét. 3|||
|[186]|Capteur de pression 4|||

### 5-62 Fréq. max. sortie impulsions 27

|Valeur par défaut :|5000 Hz|Type de paramètre :|Plage, 0 à 32000 Hz|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint32|Changement pendant<br>l’exploitation :|Vrai|

Régler la fréquence maximale de la borne 27 correspondant à la variable de sortie sélectionnée au paramètre 5-60 Fréq.puls./S.born.27.

### 5-63 Fréq.puls./S.born.29

|Valeur par défaut :|[0] Inactif|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :|Vrai|

![](../../_img/p0190-08.png){width=701px}

<span id="page-191"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Inactif|Sélectionner la sortie d’affichage pour la borne 27.|
|[45]|Ctrl bus||
|[48]|Ctrl bus, tempo.||
|[51]|Contrôle par MCO||
|[86]|Capteur de pression 1||
|[88]|Capteur de pression 2||
|[93]|Capteur de pression 3||
|[100]|Fréqu. sortie 0-100||
|[101]|Référence min-max||
|[102]|Retour, +/-200%||
|[103]|Courant moteur 0-IMAX||
|[104]|Couple 0-Tlim||
|[105]|Couple 0-Tnom||
|[106]|Puissance (0–Pnom)||
|[107]|Vitesse||
|[113]|Boucle fermée ét. 1||
|[114]|Boucle fermée ét. 2||
|[115]|Boucle fermée ét. 3||
|[186]|Capteur de pression 4||

### 5-65 Fréq. max. sortie impulsions 29

|Valeur par défaut :|5000 Hz|Type de paramètre :|Plage, 0 à 32000 Hz|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint32|Changement pendant<br>l’exploitation :|Vrai|

Régler la fréquence maximale de la borne 27 correspondant à la variable de sortie sélectionnée au paramètre 5-60 Fréq.puls./S.born.27.

### 5-66 Fréq.puls./S.born.X30/6

|Valeur par défaut :|[0] Inactif|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :|Vrai|
|**Option**|**Nom**|**Description**||
|[0]*|Inactif|Sélectionner la sortie d’affich|age pour la borne 27.|
|[45]|Ctrl bus|||
|[48]|Ctrl bus, tempo.|||

![](../../_img/p0191-07.png){width=720px}

<span id="page-192"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[51]|Contrôle par MCO||
|[86]|Capteur de pression 1||
|[88]|Capteur de pression 2||
|[93]|Capteur de pression 3||
|[100]|Fréqu. sortie 0-100||
|[101]|Référence min-max||
|[102]|Retour, +/-200%||
|[103]|Courant moteur 0-IMAX||
|[104]|Couple 0-Tlim||
|[105]|Couple 0-Tnom||
|[106]|Puissance (0–Pnom)||
|[107]|Vitesse||
|[113]|Boucle fermée ét. 1||
|[114]|Boucle fermée ét. 2||
|[115]|Boucle fermée ét. 3||
|[186]|Capteur de pression 4||

### 5-68 Fréq. max. sortie impulsions X30/6

|Valeur par défaut :|5000 Hz|Type de paramètre :|Plage, 0 à 32000 Hz|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint32|Changement pendant<br>l’exploitation :|Vrai|

Régler la fréquence maximale de la borne 27 correspondant à la variable de sortie sélectionnée au paramètre 5-60 Fréq.puls./S.born.27.
