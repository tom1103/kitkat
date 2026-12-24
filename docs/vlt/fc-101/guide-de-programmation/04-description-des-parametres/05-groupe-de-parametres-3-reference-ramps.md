# 4.5 Groupe de paramètres 3- Reference/Ramps

## 4.5.1 3-0* Reference Limits

Paramètres de réglage de l’unité, des limites et des plages de référence. Voir également le groupe de paramètres 20-0* Feedback pour obtenir des informations sur les réglages en boucle fermée.

#### 3-02 Minimum Reference

|**Valeur par défaut :**|0.000 ReferenceFeedbackUnit|**Type de paramètre :**|Plage (-4999.000–4999.000<br>ReferenceFeedbackUnit)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|-3|
|**Type de données :**|Int32|**Changement pendant**<br>**l’exploitation :**|Vrai|

La référence minimale est la valeur minimum pouvant être obtenue en additionnant toutes les références.

#### 3-03 Maximum Reference

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (-4999.000–4999.000<br>ReferenceFeedbackUnit)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|-3|
|**Type de données :**|Int32|**Changement pendant**<br>**l’exploitation :**|Vrai|

La référence maximale est la valeur maximum pouvant être obtenue en additionnant toutes les références. L’unité de la référence maximale correspond à la configuration du paramètre 1-00 Configuration Mode.

#### 3-04 Reference Function

|**Valeur par défaut :**|[0] Sum|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Sélectionner la fonction référence.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Sum|Additionne les sources de référence prédéfinies et externes.|
|[2]|External reference selection|Utiliser leparamètre 3-15 Reference 1 Sourceou leparamètre 3-16<br>Reference 2 Sourceen tant que référence externe. Basculer entre|
|||la source de référence 1 et la source de référence 2 via une entrée<br>digitale.|

## 4.5.2 3-1* References

Par. de réglage des sources de référence.

<span id="page-70"></span>

![](../_img/p0070-01.png){width=684px}

**Illustration 9: Références**

#### 3-10 Preset Reference

|**Valeur par défaut :**|0.00%|**Type de paramètre :**|Plage (-100.00–100.00%),<br>tableau [8]|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|-2|
|**Type de données :**|Int16|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Saisir jusqu’à huit références prédéfinies (0 à 7) dans ce paramètre en utilisant une programmation de type tableau. Pour sélectionner les références dédiées, sélectionner le bit de référence prédéfinie 0/1/2 [16], [17], ou [18] pour les entrées digitales correspondantes dans le groupe de paramètres 5-1* Digital Inputs.

#### 3-11 Jog Speed [Hz]

|**Valeur par défaut :**|5.0 Hz|**Type de paramètre :**|Plage (0.0–500.0 Hz)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|-1|
|**Type de données :**|Uint16|**Changement pendant**|Vrai|
|||**l’exploitation :**||

La vitesse de jogging est une fréquence de sortie fixe à laquelle le variateur tourne lorsque la fonction Jogging est activée. Voir également le paramètre 3-80 Jog Ramp Time.

#### 3-13 Reference Site

|**Valeur par défaut :**|[0] Linked to Hand/Auto|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|–|

<span id="page-71"></span>

|**Type de données :**<br>Uint8|**Changement pendant**<br>**l’exploitation :**|Vrai|
|---|---|---|

Sélectionner le type de référence à activer.

**REMARQUE** Pendant le fonctionnement du variateur, la modification du paramètre 3-13 Reference Site peut entraîner des modifications de la valeur de référence locale.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Linked to Hand/Auto|Utiliser la référence locale en mode Hand on ou la référence à|
|||distance en mode Auto on.|
|[1]|Remote|Utiliser la référence distante dans les deux modes.|
|[2]|Local|Utiliser la référence locale en mode Hand on et Auto on.|

#### 3-14 Preset Relative Reference

|**Valeur par défaut :**|0.00%|**Type de paramètre :**|Plage (-100.00–100.00%)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|-2|
|**Type de données :**|Int16|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Définir la valeur fixe en % à ajouter à la valeur variable définie au paramètre 3-18 Relative Scaling Reference Resource.

La somme des valeurs fixe et variable (appelée Y sur l’Illustration 10) est multipliée par la référence réelle (appelée X sur l’Illustration 10). Ce produit est ajouté à la référence réelle :

|Y<br>X|Relatif<br>Z=X+X*Y/100|Z|Référence<br>réelle<br>résultante|e30ba059.13|
|---|---|---|---|---|

**Illustration 10: Preset Relative Reference**

#### 3-15 Reference 1 Source

|**Valeur par défaut :**|[1] Analog Input 53|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**<br>**l’exploitation :**|Vrai|

Sélectionner l’entrée à utiliser comme 1er signal de référence. Le paramètre 3-15 Reference 1 Source, le paramètre 3-16 Reference 2

Source, et le paramètre 3-17 Reference 3 Source définissent jusqu’à trois signaux de référence différents. La somme de ces signaux de référence définit la référence réelle.

|**Option**|**Nom**|
|---|---|
|[0]|No function|
|[1]*|Analog Input 53|
|[2]|Analog Input 54|

![](../_img/p0071-16.png){width=703px}

<span id="page-72"></span>

|**Option**|**Nom**|
|---|---|
|[7]|Pulse input 29|
|[11]|Local bus reference|

#### 3-16 Reference 2 Source

|**Valeur par défaut :**|[2] Analog Input 54|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Sélectionner l’entrée à utiliser comme 2<sup>e</sup> signal de référence. Le paramètre 3-15 Reference 1 Source, le paramètre 3-16 Reference 2 Source, et le paramètre 3-17 Reference 3 Source définissent jusqu’à trois signaux de référence différents. La somme de ces signaux de référence définit la référence réelle.

|**Option**|**Nom**|
|---|---|
|[0]|No function|
|[1]|Analog Input 53|
|[2]*|Analog Input 54|
|[7]|Pulse input 29|
|[11]|Local bus reference|

![](../_img/p0072-06.png){width=364px}

#### 3-17 Reference 3 Source

|**Valeur par défaut :**|[11] Local bus reference|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Sélectionner l’entrée à utiliser comme 3e signal de référence. Le paramètre 3-15 Reference 1 Source, le paramètre 3-16 Reference 2 Source, et le paramètre 3-17 Reference 3 Source définissent jusqu’à trois signaux de référence différents. La somme de ces signaux de référence définit la référence réelle.

|**Option**|**Nom**|
|---|---|
|[0]|No function|
|[1]|Analog Input 53|
|[2]|Analog Input 54|
|[7]|Pulse input 29|
|[11]*|Local bus reference|

## 4.5.3 3-4* Ramp 1

Configurer les paramètres de temps de rampe pour chacune des deux rampes (groupe de paramètres 3-4* Ramp 1 et groupe de paramètres 3-5* Ramp 2). Le temps de rampe est prédéfini sur la valeur minimale de 10 ms pour toutes les puissances.

<span id="page-73"></span>

![](../_img/p0073-01.png){width=684px}

![](../_img/p0073-02.png){width=110px}

*Illustration 11: Rampes*

#### 3-41 Ramp 1 Ramp Up Time

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (0.01–3600.00 s)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|-2|
|**Type de données :**|Uint32|**Changement pendant**<br>**l’exploitation :**|Vrai|

Saisir le temps d’accélération de 0 Hz à la valeur du paramètre 1-23 Motor Frequency si un moteur à induction est sélectionné. Saisir le temps d’accélération entre 0 tr/min et la valeur du paramètre 1-25 Motor Nominal Speed si un moteur à magnétisation permanente est sélectionné. Sélectionner une rampe d’accélération telle que le courant de sortie ne dépasse pas la limite de courant définie au paramètre 4-18 Current Limit au cours de la rampe. Voir la rampe de décélération au paramètre 3-42 Ramp 1 Ramp Down Time.

#### 3-42 Ramp 1 Ramp Down Time

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (0.01–3600.00 s)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|-2|
|**Type de données :**|Uint32|**Changement pendant**<br>**l’exploitation :**|Vrai|

Si un moteur à induction est sélectionné, saisir le temps de décélération de la valeur du paramètre 1-23 Motor Frequency à 0 Hz. Si le moteur à magnétisation permanente est sélectionné, saisir le temps de décélération entre la valeur du paramètre 1-25 Motor Nominal Speed et 0 tr/min. Sélectionner une rampe de décélération pour éviter un arrêt à cause d’une surtension dans le bus CC.

## 4.5.4 3-5* Ramp 2

Ce groupe de paramètres configure les paramètres de la rampe 2.

#### 3-51 Ramp 2 Ramp Up Time

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (0.01–3600.00 s)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|-2|
|**Type de données :**|Uint32|**Changement pendant**<br>**l’exploitation :**|Vrai|

<span id="page-74"></span>

Si un moteur à induction est sélectionné, saisir le temps d’accélération de 0 Hz à la valeur du paramètre 1-23 Motor Frequency. Si le moteur à magnétisation permanente est sélectionné, saisir le temps d’accélération entre 0 tr/min et la valeur du paramètre 1-25 Motor Nominal Speed. Sélectionner une rampe d’accélération telle que le courant de sortie ne dépasse pas la limite de courant définie au paramètre 4-18 Current Limit au cours de la rampe d’accélération.

#### 3-52 Ramp 2 Ramp Down Time

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (0.01–3600.00 s)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|-2|
|**Type de données :**|Uint32|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Saisir le temps de décélération entre la valeur du paramètre 1-25 Motor Nominal Speed et 0 tr/min. Sélectionner une rampe de décélération telle que le courant de sortie ne dépasse pas la limite de courant définie au paramètre 4-18 Current Limit au cours de la rampe de décélération.

## 4.5.5 3-8* Other Ramps

#### 3-80 Jog Ramp Time

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (0.01–3600.00 s)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|-2|
|**Type de données :**|Uint32|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Saisir le temps de la rampe de jogging, c.-à-d. le temps d’accélération/de décélération entre 0 Hz et la valeur du paramètre 1-23 Motor Frequency. S’assurer que le courant de sortie calculé, nécessaire pour le temps de la rampe de jogging donné, ne dépasse pas la limite de courant définie au paramètre 4-18 Current Limit. Le temps de rampe de jogging commence après l’activation d’un signal dédié au niveau du panneau de commande, d’une entrée digitale sélectionnée ou du port de communication série.

#### 3-81 Quick Stop Ramp Time

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (0.01–3600.00 s)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|-2|
|**Type de données :**|Uint32|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Saisir le temps de rampe d’arrêt rapide de la valeur du paramètre 1-23 Motor Frequency à 0 Hz. En cours de rampe, aucune surtension ne peut se produire dans l’onduleur et le courant généré ne peut pas dépasser la limite définie au paramètre 4-18 Current Limit. L’arrêt rapide est activé à l’aide d’un signal sur une entrée digitale sélectionnée ou via le port de communication série.

#### 3-82 Starting Ramp Up Time

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (0.01–3600.00 s)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|-2|
|**Type de données :**|Uint32|**Changement pendant**|Vrai|
|||**l’exploitation :**||

La rampe d’accélération est le temps d’accélération nécessaire pour passer de 0 tr/min à la vitesse nominale du moteur définie au paramètre 1-25 Motor Nominal Speed quand un couple de démarrage élevé est actif.

<span id="page-75"></span>
