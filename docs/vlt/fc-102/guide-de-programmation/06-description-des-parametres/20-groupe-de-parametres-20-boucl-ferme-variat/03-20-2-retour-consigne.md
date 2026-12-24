# 6.20.3 20-2* Retour/consigne

Ce groupe de paramètres permet de définir le mode d’utilisation des 3 signaux de retour éventuels par le contrôleur du PID pour contrôler la fréquence de sortie du variateur. Ce groupe de paramètres permet également de mémoriser les 3 références de consigne internes.

### 20-20 Fonction de retour

|Valeur par défaut :|[3] Minimum|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :|Vrai|

Ce paramètre détermine le mode d’utilisation des trois formes possibles de signal de retour pour contrôler la fréquence de sortie du variateur.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Somme|Configure le contrôleur du PID pour qu’il utilise la somme de<br>retour 1, retour 2 et retour 3 comme signal de retour.|
|||REMARQUE :Régler les signaux de retour non utilisés sur[0] Pas<br>de fonctiondans :<br>l<br>Paramètre 20-00 Source retour 1<br>l<br>Paramètre 20-02 Feedback 2 Source<br>l<br>Paramètre 20-06 Source retour 3|
|||La somme de la consigne 1 et des autres références activées (voir<br>le_groupe de paramètres 3-1* Consignes_) est utilisée comme la<br>référence de consigne du contrôleur du PID.|
|[1]|Différence|Configure le contrôleur du PID pour qu’il utilise la différence entre<br>retour 1 et retour 2 comme signal de retour. Retour 3 n’est pas<br>utilisé avec cette sélection. Seule la consigne 1 est utilisée. La<br>somme de la consigne 1 et des autres références activées est<br>utilisée comme la référence de consigne du contrôleur du PID.|

<span id="page-454"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[2]|Moyenne|Configure le contrôleur du PID pour qu’il utilise la moyenne de<br>retour 1, retour 2 et retour 3 comme signal de retour.|
|||REMARQUE :Régler les signaux de retour non utilisés sur[0] Pas<br>de fonctiondans :<br>l<br>Paramètre 20-00 Source retour 1<br>l<br>Paramètre 20-02 Feedback 2 Source<br>l<br>Paramètre 20-06 Source retour 3|
|||La somme de la consigne 1 et des autres références activées est<br>utilisée comme la référence de consigne du contrôleur du PID.|
|[3]*|Minimum|Configure le contrôleur du PID pour qu’il compare retour 1, retour<br>2 et retour 3. Le contrôleur du PID utilise la valeur la plus basse<br>comme signal de retour.|
|||REMARQUE :Régler les signaux de retour non utilisés sur[0] Pas<br>de fonctiondans :<br>l<br>Paramètre 20-00 Source retour 1<br>l<br>Paramètre 20-02 Feedback 2 Source<br>l<br>Paramètre 20-06 Source retour 3|
|||Seule la consigne 1 est utilisée. La somme de la consigne 1 et<br>des autres références activées est utilisée comme la référence de<br>consigne du contrôleur du PID.|
|[4]|Maximum|Configure le contrôleur du PID pour qu’il compare retour 1, retour<br>2 et retour 3. Le contrôleur du PID utilise la valeur la plus haute<br>comme signal de retour.|
|||REMARQUE :Régler les signaux de retour non utilisés sur[0] Pas<br>de fonctiondans :<br>l<br>Paramètre 20-00 Source retour 1<br>l<br>Paramètre 20-02 Feedback 2 Source<br>l<br>Paramètre 20-06 Source retour 3|
|||Seule la consigne 1 est utilisée. La somme de la consigne 1 et<br>des autres références activées est utilisée comme la référence de<br>consigne du contrôleur du PID.|

<span id="page-455"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[5]|Min consigne multiple|Configure le contrôleur du PID pour qu’il calcule la différence<br>entre retour 1 et consigne 1, retour 2 et consigne 2 et retour 3<br>et consigne 3. Il utilise la paire retour/consigne dans laquelle<br>le retour est le plus bas par rapport à sa référence de consigne<br>correspondante. Si tous les signaux de retour sont supérieurs à<br>leurs consignes correspondantes, le contrôleur du PID utilise la<br>paire retour/consigne avec la différence la plus basse entre les<br>deux.|
|||REMARQUE :Régler les signaux de retour non utilisés sur[0] Pas<br>de fonctiondans :|
|||l<br>Paramètre 20-00 Source retour 1|
|||l<br>Paramètre 20-02 Feedback 2 Source<br>l<br>Paramètre 20-06 Source retour 3|
|||Chaque référence de consigne est la somme de sa valeur de<br>paramètre respective et des autres références activées.|
|[6]|Max consigne multiple|Configure le contrôleur du PID pour qu’il calcule la différence<br>entre retour 1 et consigne 1, retour 2 et consigne 2 et retour<br>3 et consigne 3. Il utilise le couple signal de retour/consigne<br>dans lequel le signal de retour est le plus élevé par rapport à<br>sa référence de consigne correspondante. Si tous les signaux<br>de retour sont inférieurs à leurs consignes correspondantes,<br>le contrôleur du PID utilise la paire retour/consigne avec la<br>différence la plus basse entre les deux.|
|||REMARQUE :Régler les signaux de retour non utilisés sur[0] Pas<br>de fonctiondans :<br>l<br>Paramètre 20-00 Source retour 1<br>l<br>Paramètre 20-02 Feedback 2 Source<br>l<br>Paramètre 20-06 Source retour 3|
|||Chaque référence de consigne est la somme de sa valeur de|
|||paramètre respective et des autres références activées.|

Le contrôleur du PID utilise le retour résultant de la fonction sélectionnée au paramètre 20-20 Fonction de retour pour contrôler la fréquence de sortie du variateur. Ce retour peut également être :

- Affiché sur l’écran du variateur.

- Utilisé pour contrôler une sortie analogique d’un variateur.

- Transmis sur plusieurs protocoles de communication série.

Le variateur peut être configuré pour gérer des applications multizones. Deux applications de ce type sont prises en charge :

- Multizones, une seule consigne

- Multizones, multiconsignes

Les exemples 1 et 2 montrent la différence entre les deux applications.

<span id="page-456"></span>

**Exemple 1 – Multizones, une seule consigne**

Dans un immeuble de bureaux, un système VLT® HVAC Drive à volume d’air variable (VAV) doit garantir une pression minimum dans les zones VAV sélectionnées. En raison de pertes de pression variables dans chaque conduit, la pression de chaque zone VAV ne peut pas être considérée comme identique. La pression minimum requise est cependant la même pour toutes les zones VAV. Cette méthode de commande peut être configurée en réglant le paramètre 20-20 Fonction de retour sur [3] Minimum et en saisissant la pression souhaitée au paramètre 20-21 Consigne 1. Si un retour est inférieur à la consigne, le contrôleur du PID augmente la vitesse du ventilateur. Si tous les retours sont supérieurs à la consigne, le contrôleur du PID réduit la vitesse du ventilateur.

![](../../_img/p0456-03.png){width=682px}

**Illustration 80: Exemple, multizones, une seule consigne**

**Exemple 2, multizones, multiconsignes**

L’exemple précédent illustre l’utilisation de la commande multizones, une seule consigne. Si les zones nécessitent des pressions différentes dans chaque zone VAV, chaque consigne peut être spécifiée aux

- paramètre 20-21 Consigne 1

- paramètre 20-22 Consigne 2

- paramètre 20-23 Consigne 3

En sélectionnant [5] Min consigne multiple au paramètre 20-20 Fonction de retour, le contrôleur du PID augmente la vitesse du ventilateur si l’un des retours est inférieur à sa consigne. Si tous les retours sont supérieurs à leurs consignes individuelles, le contrôleur du PID réduit la vitesse du ventilateur.

### 20-21 Consigne 1

|Valeur par défaut :|0 ProcessCtrlUnit|Type de paramètre :|Plage, -999999,999 à<br>999999,999 ProcessCtrlUnit|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-3|
|Type de données :|Int32|Changement pendant<br>l’exploitation :|Vrai|

**REMARQUE**

La consigne saisie dans ce paramètre est ajoutée à toutes les autres références activées.

La consigne 1 est utilisée en mode de boucle fermée pour saisir une référence de consigne utilisée par le contrôleur du PID du variateur.

<span id="page-457"></span>

### 20-22 Consigne 2

|Valeur par défaut :|0 ProcessCtrlUnit|Type de paramètre :|Plage, -999999,999 à<br>999999,999 ProcessCtrlUnit|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-3|
|Type de données :|Int32|Changement pendant<br>l’exploitation :|Vrai|

**REMARQUE**

La consigne saisie dans ce paramètre est ajoutée à toutes les autres références activées.

La consigne 2 est utilisée en mode de boucle fermée pour saisir une référence de consigne utilisée par le contrôleur du PID du variateur.

### 20-23 Consigne 3

|Valeur par défaut :|0 ProcessCtrlUnit|Type de paramètre :|Plage, -999999,999 à<br>999999,999 ProcessCtrlUnit|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-3|
|Type de données :|Int32|Changement pendant<br>l’exploitation :|Vrai|

**REMARQUE**

La consigne saisie dans ce paramètre est ajoutée à toutes les autres références activées.

La consigne 3 est utilisée en mode de boucle fermée pour saisir une référence de consigne utilisée par le contrôleur du PID du variateur.
