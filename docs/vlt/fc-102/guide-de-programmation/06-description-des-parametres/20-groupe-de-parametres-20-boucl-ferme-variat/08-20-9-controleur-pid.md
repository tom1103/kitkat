# 6.20.8 20-9* Contrôleur PID

Ce groupe de paramètres permet le réglage manuel du contrôleur du PID. En réglant les paramètres du contrôleur du PID, il est possible d’améliorer les performances de contrôle.

### 20-91 Anti-satur. PID

|Valeur par défaut :<br>[1] Actif|Type de paramètre :<br>Option|
|---|---|

<span id="page-467"></span>

|Process :|Tous les process|Indice de conversion :|–|
|---|---|---|---|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

**REMARQUE**

L’ option [1] Actif est activée automatiquement si l’une des options suivantes est sélectionnée dans le _groupe de paramètres 21-** Boucl.fermée ét._ : [0] Normal, _[X] PID étendu X activé_ .

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Inactif|L’intégrateur continue à changer de valeur, même après que la<br>sortie a atteint un des extrêmes. Cela peut par la suite entraîner un<br>retard de changement de la sortie du contrôleur.|
|[1]*|Actif|L’intégrateur est verrouillé si la sortie du contrôleur du PID intégré<br>a atteint l’un des extrêmes (valeur min. ou max.) et n’est donc pas<br>capable d’ajouter un autre changement à la valeur du paramètre<br>de process contrôlé. Cela permet au contrôleur de répondre plus<br>rapidement lorsqu’il peut à nouveau contrôler le système.|

### 20-93 Gain proportionnel PID

|Valeur par défaut :|0,50|Type de paramètre :|Plage, 0=Inactif à 10|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant|Vrai|
|||l’exploitation :||

**REMARQUE**

Toujours définir la valeur requise pour le paramètre 20-14 Réf./retour maximum avant de régler les valeurs pour le contrôleur du PID au _groupe de paramètres 20-9* Contrôleur PID_ .

Le gain proportionnel indique le facteur d’amplification de l’erreur entre le signal de retour et la consigne. Si (erreur x gain) se déclenche avec une valeur égale à celle définie dans le paramètre 20-14 Réf./retour maximum, le contrôleur du PID essaie de modifier la fréquence de sortie égale à celle définie dans le paramètre 4-13 Vit.mot., limite supér. [tr/min]/paramètre 4-14 Vitesse moteur limite haute [Hz]. La fréquence de sortie est toutefois limitée par ce réglage.

Calculer l’intervalle proportionnel (erreur entraînant une variation en sortie dans une plage de 0 à 100 %) à l’aide de cette formule :

![](../../_img/p0467-11.png){width=196px}

### 20-94 Tps intégral PID

|Valeur par défaut :|20 s|Type de paramètre :|Plage, 0,01 à 10000 s|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

<span id="page-468"></span>

L’intégrateur accumule un gain à la sortie du contrôleur du PID tant qu’il y a un écart entre la référence/la consigne et les signaux de retour. Le gain est proportionnel à l’ampleur de l’écart. Cela garantit que l’écart (erreur) est proche de zéro. Si le temps d’intégration est réglé sur une valeur faible, le système réagit rapidement à tout écart. Une valeur trop faible risque toutefois d’affecter la stabilité de contrôle. La valeur définie correspond au temps nécessaire à l’intégrateur pour ajouter un gain égal à la valeur proportionnelle d’un écart donné. Si la valeur est réglée sur 10000, le contrôleur agit comme un contrôleur proportionnel pur avec une bande P fondée sur la valeur définie au paramètre 20-93 Gain proportionnel PID. En l’absence d’écart, la sortie du contrôleur proportionnel est égale à 0.

### 20-95 Temps de dérivée du PID

|Valeur par défaut :|0 s|Type de paramètre :|Plage, 0=Inactif à 10 s|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant|Vrai|
|||l’exploitation :||

Le différenciateur surveille la vitesse de modification du signal de retour. Si le signal de retour change rapidement, il ajuste la sortie du contrôleur du PID pour réduire la vitesse de modification du signal. Le contrôleur du PID répond rapidement si cette valeur est élevée. Toutefois, en cas de valeur trop importante, la fréquence de sortie du variateur peut devenir instable. Le temps de dérivée est utile dans les situations où une réponse extrêmement rapide du variateur et une commande très précise de la vitesse sont requises. Ce temps peut être difficile à régler pour obtenir un contrôle système correct. Il n’est pas fréquemment employé dans les applications HVAC. Par conséquent, il est préférable de laisser ce paramètre réglé sur 0 ou Inactif.

### 20-96 PID limit gain diff.

|Valeur par défaut :|5|Type de paramètre :|Plage, 1 à 50|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-1|
|Type de données :|Uint16|Changement pendant|Vrai|
|||l’exploitation :||

La fonction différentielle d’un contrôleur du PID répond à la vitesse de modification du signal de retour. Résultat : un changement brusque du signal de retour peut entraîner une modification importante au niveau de la sortie du contrôleur du PID par la fonction différentielle. Ce paramètre limite l’effet maximum que la fonction différentielle du contrôleur du PID peut produire. Une valeur plus petite réduit l’effet maximum de la fonction différentielle. Ce paramètre est uniquement actif lorsque le paramètre 20-95 Temps de dérivée du PID n’est pas réglé sur Inactif (0 s).
