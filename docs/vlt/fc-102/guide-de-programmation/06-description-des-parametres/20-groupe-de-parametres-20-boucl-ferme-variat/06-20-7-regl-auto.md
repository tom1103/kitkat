# 6.20.6 20-7* Régl. auto

### Régl. auto PID

Le contrôleur de boucle fermée du variateur ( _groupe de paramètres 20-** Boucl.fermé.variat._ ) peut être réglé automatiquement, ce qui simplifie la mise en service et permet de gagner du temps, tout en garantissant un réglage précis du contrôle. Pour utiliser le réglage automatique, configurer le variateur en boucle fermée au paramètre 1-00 Mode Config.

Utiliser un panneau de commande local graphique (GLCP) afin de réagir aux messages pendant la séquence de réglage automatique.

La sélection du PID ou du SPC au paramètre 20-79 Régl. auto PID place le variateur en mode réglage automatique. Le LCP affiche ensuite des instructions à l’écran.

Pour démarrer le ventilateur/la pompe, appuyer sur [Auto On] et appliquer un signal de démarrage. Les réglages de commande par défaut garantissent que la consigne est finalement atteinte. Pour le réglage automatique PID, il est possible d’ajuster la vitesse manuellement en appuyant sur [▲] ou [▼] à un niveau où le retour correspond approximativement à la consigne du système.

**REMARQUE**

Si le signal de retour sort des limites spécifiées (2073 et 2074) définies pendant le process de réglage automatique, le réglage automatique est rejeté. Ces limites servent également à protéger l’application pendant l’exécution du réglage automatique.

**REMARQUE**

Il est impossible de faire fonctionner le moteur à vitesse maximale ou minimale lors du réglage manuel de la vitesse du moteur car il faut augmenter ou diminuer la vitesse du moteur pendant le réglage automatique.

<span id="page-463"></span>

Le réglage automatique introduit des modifications progressive tout en fonctionnant à un état stable, puis surveille le signal de retour. Pour le contrôle du PID, la réponse de retour du réglage automatique définit les valeurs requises pour le paramètre 20-93 Gain proportionnel PID, et le paramètre 20-94 Tps intégral PID est calculé. Le paramètre 20-95 Temps de dérivée du PID est défini sur 0. Le paramètre 20-81 Contrôle normal/inversé PID est déterminé lors du processus de réglage.

Ces valeurs calculées sont affichées sur le LCP et elles peuvent ensuite être acceptées ou rejetées. Une fois acceptées, les valeurs sont écrites dans les paramètres concernés et le mode de réglage automatique est désactivé au paramètre 20-79 Régl. auto PID. En fonction du système, le réglage automatique peut prendre plusieurs minutes.

Avant de réaliser le réglage automatique, régler les paramètres suivants selon l’inertie de la charge :

- Paramètre 3-41 Temps d’accél. rampe 1

- Paramètre 3-42 Temps décél. rampe 1

ou

- Paramètre 3-51 Temps d’accél. rampe 2

- Paramètre 3-52 Temps décél. rampe 2

Si le réglage automatique PID est réalisé avec des temps de rampe lents, les paramètres de réglage automatique entraînent généralement un contrôle lent. Avant d’activer le réglage automatique PID, éliminer le bruit excessif du capteur de signal de retour à l’aide du filtre d’entrée ( _groupes de paramètres 6-** E/S ana._ , _5-** Entrée impulsions_ et _26-** Option E/S ana. MCB 109_ , paramètre 6-16 Const.tps.fil.born.53, paramètre 6-26 Const.tps.fil.born.54, paramètre 5-54 Tps filtre pulses/29, paramètre 5-59 Tps filtre pulses/33). Pour obtenir les paramètres de contrôleur les plus précis possibles, effectuer le réglage automatique PID lorsque l’application fonctionne de manière typique avec une charge typique.

### Réglage automatique SPC

Le SPC lance un réglage du DRC. Si un signal de retour du système détermine que celui-ci est de 2e ordre, le réglage automatique passe automatiquement au réglage des paramètres PID. Si le SPC rejette le DRC, ceci est indiqué par la barre de progression qui passe à l’étape 4.

Le DRC suppose que les applications cibles du variateur peuvent être configurées de manière générique comme des systèmes de 1er ordre plus temps mort. Le réglage automatique du DRC fournit le signal de retour pour le calcul.

- τ = constante de temps du système du process Kp (gain du système du process).

- θ = retard entre l’entrée et la sortie. Le DRC ne peut être réglé qu’en utilisant le SPC.

### 20-70 Type boucle fermée

|Valeur par défaut :|[0] Auto|Type de paramètre :|Option|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Sélectionner la vitesse de réponse de l’application si elle est connue. Le réglage par défaut est suffisant pour la plupart des applications. Une valeur plus précise diminue le temps nécessaire pour effectuer l’adaptation PID. Le réglage n’a pas d’incidence sur la valeur des paramètres et n’affecte que la vitesse du réglage automatique.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Auto|Nécessite 30 à 120 s.|
|[1]|Pression rapide|Nécessite 10 à 60 s.|
|[2]|Pression lente|Nécessite 30 à 120 s.|

<span id="page-464"></span>

|**Option**|**Nom**|**Description**||
|---|---|---|---|
|[3]|Température rapide|Nécessite 10 à 20 minutes.||
|[4]|Température lente|Nécessite 30 à 60 minutes.||
|0-71 Mode réglage<br>Valeur par défaut :|[0] Normal|Type de paramètre :|Option|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :|Vrai|

### 20-71 Mode réglage

Sélectionner la vitesse de réponse de l’application si elle est connue. Le réglage par défaut est suffisant pour la plupart des applications. Une valeur plus précise diminue le temps nécessaire pour effectuer l’adaptation PID. Le réglage n’a pas d’incidence sur la valeur des paramètres et n’affecte que la vitesse du réglage automatique.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Normal|Le réglage Normal de ce paramètre convient pour le contrôle de la<br>pression dans les systèmes de ventilateur.|
|[1]|Rapide|Le réglage rapide est utilisé dans les systèmes de pompage, où<br>une réponse de contrôle plus rapide est requise.|

### 20-72 Modif. sortie PID

|Valeur par défaut :|0,10|Type de paramètre :|Plage, 0,01 à 0,5|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant|Vrai|
|||l’exploitation :||

Ce paramètre règle l’amplitude du changement de pas lors du réglage automatique. La valeur correspond à un pourcentage de la vitesse maximale. En d’autres termes, si la fréquence de sortie maximale au paramètre 4-13 Vit.mot., limite supér. [tr/min]/paramètre 4-14 Vitesse moteur limite haute [Hz] est réglée sur 40 Hz, 0,10 correspond à 10 % de 50 Hz, soit 5 Hz. Régler ce paramètre sur une valeur entraînant des modifications de signal de retour comprises entre 10 et 20 % afin d’obtenir le réglage le plus précis possible.

### 20-73 Niveau de retour min.

|Valeur par défaut :|-999999 ProcessCtrlUnit|Type de paramètre :|Plage, -999999,999 à<br>999999,999 ProcessCtrlUnit|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|-2|
|Type de données :|Int32|Changement pendant<br>l’exploitation :|Vrai|

Saisir le niveau de retour minimum autorisé en unités utilisateur, tel que défini au paramètre 20-12 Unité référence/retour. Si le niveau descend en dessous du paramètre 20-73 Niveau de retour min., le réglage automatique est interrompu et un message d’erreur s’affiche sur le LCP.

### 20-74 Niveau de retour max.

|Valeur par défaut :|999999 ProcessCtrlUnit|Type de paramètre :|Plage, -999999,999 à|
|---|---|---|---|
||||999999,999 ProcessCtrlUnit|

![](../../_img/p0464-13.png){width=701px}

<span id="page-465"></span>

|Process :|2 process|Indice de conversion :|-3|
|---|---|---|---|
|Type de données :|Int32|Changement pendant|Vrai|
|||l’exploitation :||

Saisir le niveau de retour maximum autorisé en unités utilisateur, tel que défini au paramètre 20-12 Unité référence/retour. Si le niveau dépasse la valeur du paramètre 20-74 Niveau de retour max., le réglage automatique est interrompu et un message d’erreur s’affiche sur le LCP.

### 20-79 Régl. auto

|Valeur par défaut :|[0] Désactivé|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Sélectionner le contrôleur à régler automatiquement. Une fois le réglage automatique effectué et les paramètres acceptés ou rejetés en appuyant sur [ _OK_ ] ou [ _Cancel_ ] à la fin du réglage, ce paramètre est réinitialisé sur [0] Désactivé.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Désactivé|Le réglage automatique est désactivé.|
|[1]|Activé|Le réglage automatique est activé.|
