# 6.15.2 13-0* Réglages SLC

Utiliser les réglages SLC pour activer, désactiver et réinitialiser la séquence de contrôle logique avancé. Les fonctions logiques et les comparateurs fonctionnent toujours en arrière-plan, ce qui permet un contrôle séparé des entrées et sorties digitales.

### 13-00 Mode contr. log avancé

|Valeur par défaut :|–|Type de paramètre :|Option, tableau [4]|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Un tableau avec quatre éléments [0] à [3] s’affiche à l’écran.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Inactif|Désactive le contrôleur logique avancé.|
|[1]|Actif|Active le contrôleur logique avancé.|

### 13-01 Événement de démarrage

|Valeur par défaut :|–|Type de paramètre :|Option, tableau [4]|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Sélectionner l’entrée booléenne (vrai ou faux) pour activer le contrôleur logique avancé.

<span id="page-294"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Faux|Sélectionner l’entrée booléenne (vrai ou faux) pour activer le<br>contrôleur logique avancé. Saisit la valeur fixe_Faux_.|
|[1]|Vrai|Saisit la valeur fixe_Vrai_.|
|[2]|Fonctionne|Le moteur fonctionne.|
|[3]|Dans la gamme|Le moteur fonctionne dans les plages de courant et de vitesse<br>programmées, définies duparamètre 4-50 Avertis. courant basau<br>paramètre 4-53 Avertis. vitesse haute.|
|[4]|Sur référence|Le moteur fonctionne à la vitesse de référence.|
|[5]|Limite couple|La limite de couple définie auparamètre 4-16 Mode moteur limite<br>coupleou auparamètre 4-17 Mode générateur limite coupleest<br>dépassée.|
|[6]|Limite courant|La limite de courant du moteur définie auparamètre 4-18 Limite<br>courantest dépassée.|
|[7]|Hors gamme courant|Le courant du moteur n’est pas dans la plage définie dans le<br>paramètre 4-18 Limite courant.|
|[8]|Iinf.basse|Le courant du moteur est inférieur à celui défini auparamètre 4-50<br>Avertis. courant bas.|
|[9]|Isup.haute|Le courant du moteur est supérieur à celui défini auparamètre<br>4-51 Avertis. courant haut.|
|[10]|Hors plage de vitesse|La vitesse n’est pas dans la plage définie auparamètre 4-52<br>Avertis. vitesse basseet auparamètre 4-53 Avertis. vitesse haute.|
|[11]|Vitesse inf. basse|La fréquence de sortie est inférieure au réglage défini au<br>paramètre 4-52 Avertis. vitesse basse.|
|[12]|Vitesse sup. haute|La fréquence de sortie est supérieure à la valeur définie au<br>paramètre 4-53 Avertis. vitesse haute.|
|[13]|Hors gamme retour|Le signal de retour n’est pas dans la plage définie auparamètre<br>4-56 Avertis.retour baset auparamètre 4-57 Avertis.retour haut.|
|[14]|Inf.retour bas|Le signal de retour est en dessous de la limite définie au<br>paramètre 4-56 Avertis.retour bas.|
|[15]|Sup.retour haut|Le signal de retour est au-dessus de la limite définie auparamètre<br>4-57 Avertis.retour haut.|
|[16]|Avertis.thermiq.|L’avertissement thermique s’allume lorsque la limite de<br>température est dépassée dans le moteur, le variateur, la<br>résistance de freinage ou la thermistance.|
|[17]|Tens.sect.horsplage|La tension réseau n’est pas dans la plage de tension spécifiée.|
|[18]|Inversion|La sortie est haute dès lors que le variateur fonctionne dans le<br>sens antihoraire (produit logique des bits d’état Fonctionne ET<br>Inverse).|
|[19]|Avertissement|Un avertissement est actif.|
|[20]|Alarme (arrêt)|Une alarme (arrêt) est active.|
|[21]|Alarme (verrouillée)|Une alarme (verrouillée) est active.|
|[22]|Comparateur 0|Utiliser le résultat du comparateur 0.|

![](../../_img/p0294-02.png){width=701px}

<span id="page-295"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[23]|Comparateur 1|Utiliser le résultat du comparateur 1.|
|[24]|Comparateur 2|Utiliser le résultat du comparateur 2.|
|[25]|Comparateur 3|Utiliser le résultat du comparateur 3.|
|[26]|Règle logique 0|Utiliser le résultat de la règle logique 0.|
|[27]|Règle logique 1|Utiliser le résultat de la règle logique 1.|
|[28]|Règle logique 2|Utiliser le résultat de la règle logique 2.|
|[29]|Règle logique 3|Utiliser le résultat de la règle logique 3.|
|[33]|Entrée dig. DI18|Utiliser le résultat de l’entrée digitale 18.|
|[34]|Entrée dig. DI19|Utiliser le résultat de l’entrée digitale 19.|
|[35]|Entrée dig. DI27|Utiliser le résultat de l’entrée digitale 27.|
|[36]|Entrée dig. DI29|Utiliser le résultat de l’entrée digitale 29.|
|[37]|Entrée dig. DI32|Utiliser le résultat de l’entrée digitale 32.|
|[38]|Entrée dig. DI33|Utiliser le résultat de l’entrée digitale 33.|
|[39]|Commande de démarrage|Une commande d’arrêt est émise. C’est l’option par défaut.|
|[40]|Variateur arrêté|Une commande d’arrêt (jogging, arrêt, arrêt rapide, roue libre) est<br>émise. Elle ne provient pas du SLC lui-même.|
|[41]|Reset arrêt|Un reset a été émis.|
|[42]|Arrêt reset auto|Un auto-reset est effectué.|
|[43]|Touche OK|La touche_[OK]_est actionnée. Uniquement disponible sur le LCP<br>graphique.|
|[44]|Touche Reset|La touche_[Reset]_est actionnée. Uniquement disponible sur le LCP<br>graphique.|
|[45]|Touche gauche|La touche [◄] est actionnée. Uniquement disponible sur le LCP<br>graphique.|
|[46]|Touche droite|La touche [►] est actionnée. Uniquement disponible sur le LCP<br>graphique.|
|[47]|Touche haut|La touche [▲] est actionnée. Uniquement disponible sur le LCP<br>graphique.|
|[48]|Touche bas|La touche [▼] est actionnée. Uniquement disponible sur le LCP<br>graphique.|
|[50]|Comparateur 4|Utiliser le résultat du comparateur 4.|
|[51]|Comparateur 5|Utiliser le résultat du comparateur 5.|
|[60]|Règle logique 4|Utiliser le résultat de la règle logique 4.|
|[61]|Règle logique 5|Utiliser le résultat de la règle logique 5.|
|[76]|Entrée digit. X30/2|Utiliser la valeur de X30/2 (VLT® General Purpose I/O MCB 101).|
|[77]|Entrée digit. X30/3|Utiliser la valeur de X30/3 (VLT® General Purpose I/O MCB 101).|
|[78]|Entrée digit. X30/4|Utiliser la valeur de X30/4 (VLT® General Purpose I/O MCB 101).|
|[90]|Mode variateur ECB||
|[91]|Mode bipasse ECB||

<span id="page-296"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[92]|Mode test ECB||
|[93]|Mode incendie||
|[94]|RS Flipflop 0|Voir le_groupe de paramètres 13-1* Comparateurs_.|
|[95]|RS Flipflop 1|Voir le_groupe de paramètres 13-1* Comparateurs_.|
|[96]|RS Flipflop 2|Voir le_groupe de paramètres 13-1* Comparateurs_.|
|[97]|RS Flipflop 3|Voir le_groupe de paramètres 13-1* Comparateurs_.|
|[98]|RS Flipflop 4|Voir le_groupe de paramètres 13-1* Comparateurs_.|
|[99]|RS Flipflop 5|Voir le_groupe de paramètres 13-1* Comparateurs_.|
|[100]|RS Flipflop 6|Voir le_groupe de paramètres 13-1* Comparateurs_.|
|[101]|RS Flipflop 7|Voir le_groupe de paramètres 13-1* Comparateurs_.|
|[228]|Comparator 6|Utiliser le résultat du comparateur 6.|
|[229]|Comparator 7|Utiliser le résultat du comparateur 7.|
|[230]|Comparator 8|Utiliser le résultat du comparateur 8.|
|[231]|Comparator 9|Utiliser le résultat du comparateur 9.|
|[232]|Logic Rule 6|Utiliser le résultat de la règle logique 6.|
|[233]|Logic Rule 7|Utiliser le résultat de la règle logique 7.|
|[234]|Logic Rule 8|Utiliser le résultat de la règle logique 8.|
|[235]|Logic Rule 9|Utiliser le résultat de la règle logique 9.|
|[238]|RS Flipflop 8|Voir le_groupe de paramètres 13-1* Comparateurs_.|
|[239]|RS Flipflop 9|Voir le_groupe de paramètres 13-1* Comparateurs_.|

### 13-02 Événement d’arrêt

|Valeur par défaut :|–|Type de paramètre :|Option, tableau [4]|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Sélectionner l’entrée booléenne (vrai ou faux) pour désactiver le contrôleur logique avancé.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Faux|Saisir la valeur fixe faux dans la règle logique.|
|[1]|Vrai|Saisir la valeur fixe vrai dans la règle logique.|
|[2]|Fonctionne|Voir le_groupe de paramètres 5-3* Sorties digitales_pour plus<br>d’informations.|
|[3]|Dans la gamme|Voir le_groupe de paramètres 5-3* Sorties digitales_pour plus<br>d’informations.|
|[4]|Sur référence|Voir le_groupe de paramètres 5-3* Sorties digitales_pour plus<br>d’informations.|
|[5]|Limite couple|Voir le_groupe de paramètres 5-3* Sorties digitales_pour plus<br>d’informations.|

<span id="page-297"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[6]|Limite courant|Voir le_groupe de paramètres 5-3* Sorties digitales_pour plus<br>d’informations.|
|[7]|Hors gamme courant|Voir le_groupe de paramètres 5-3* Sorties digitales_pour plus<br>d’informations.|
|[8]|Iinf.basse|Voir le_groupe de paramètres 5-3* Sorties digitales_pour plus<br>d’informations.|
|[9]|Isup.haute|Voir le_groupe de paramètres 5-3* Sorties digitales_pour plus<br>d’informations.|
|[10]|Hors plage de vitesse||
|[11]|Vitesse inf. basse|Voir le_groupe de paramètres 5-3* Sorties digitales_pour plus<br>d’informations.|
|[12]|Vitesse sup. haute|Voir le_groupe de paramètres 5-3* Sorties digitales_pour plus<br>d’informations.|
|[13]|Hors gamme retour|Voir le_groupe de paramètres 5-3* Sorties digitales_pour plus<br>d’informations.|
|[14]|Inf.retour bas|Voir le_groupe de paramètres 5-3* Sorties digitales_pour plus<br>d’informations.|
|[15]|Sup.retour haut|Voir le_groupe de paramètres 5-3* Sorties digitales_pour plus<br>d’informations.|
|[16]|Avertis.thermiq.|Voir le_groupe de paramètres 5-3* Sorties digitales_pour plus<br>d’informations.|
|[17]|Tens.sect.horsplage|Voir le_groupe de paramètres 5-3* Sorties digitales_pour plus<br>d’informations.|
|[18]|Inversion|Voir le_groupe de paramètres 5-3* Sorties digitales_pour plus<br>d’informations.|
|[19]|Avertissement|Voir le_groupe de paramètres 5-3* Sorties digitales_pour plus<br>d’informations.|
|[20]|Alarme (arrêt)|Voir le_groupe de paramètres 5-3* Sorties digitales_pour plus<br>d’informations.|
|[21]|Alarme (verrouillée)|Voir le_groupe de paramètres 5-3* Sorties digitales_pour plus<br>d’informations.|
|[22]|Comparateur 0|Utiliser le résultat du comparateur 0 dans la règle logique.|
|[23]|Comparateur 1|Utiliser le résultat du comparateur 1 dans la règle logique.|
|[24]|Comparateur 2|Utiliser le résultat du comparateur 2 dans la règle logique.|
|[25]|Comparateur 3|Utiliser le résultat du comparateur 3 dans la règle logique.|
|[26]|Règle logique 0|Utiliser le résultat de la règle logique 0 dans la règle logique.|
|[27]|Règle logique 1|Utiliser le résultat de la règle logique 1 dans la règle logique.|
|[28]|Règle logique 2|Utiliser le résultat de la règle logique 2 dans la règle logique.|
|[29]|Règle logique 3|Utiliser le résultat de la règle logique 3 dans la règle logique.|
|[30]|Temporisation 0|Utiliser le résultat de la temporisation 0 dans la règle logique.|
|[31]|Temporisation 1|Utiliser le résultat de la temporisation 1 dans la règle logique.|

![](../../_img/p0297-02.png){width=720px}

<span id="page-298"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[32]|Temporisation 2|Utiliser le résultat de la temporisation 2 dans la règle logique.|
|[33]|Entrée dig. DI18|Utiliser la valeur de DI18 dans la règle logique (haut = vrai).|
|[34]|Entrée dig. DI19|Utiliser la valeur de DI19 dans la règle logique (haut = vrai).|
|[35]|Entrée dig. DI27|Utiliser la valeur de DI27 dans la règle logique (haut = vrai).|
|[36]|Entrée dig. DI29|Utiliser la valeur de DI29 dans la règle logique (haut = vrai).|
|[37]|Entrée dig. DI32|Utiliser la valeur de DI32 dans la règle logique (haut = vrai).|
|[38]|Entrée dig. DI33|Utiliser la valeur de DI33 dans la règle logique (haut = vrai).|
|[39]|Commande de démarrage|Cet événement est vrai si le variateur est démarré (via une entrée<br>digitale, un bus de terrain ou autre).|
|[40]|Variateur arrêté|Cet événement est vrai si le variateur est arrêté ou mis en roue<br>libre (via une entrée digitale, un bus de terrain ou autre).|
|[41]|Reset arrêt|Cet événement est vrai si le variateur est arrêté (mais non<br>verrouillé) et si la touche [Reset] est actionnée.|
|[42]|Arrêt reset auto|Cet événement est vrai si le variateur est arrêté (mais non<br>verrouillé) et si une réinitialisation automatique est émise.|
|[43]|Touche OK|Cet événement est vrai si la touche_[OK]_est actionnée.|
|[44]|Touche Reset|Cet événement est vrai si la touche [Reset] est actionnée.|
|[45]|Touche gauche|Cet événement est vrai [◄]|
|[46]|Touche droite|[►]|
|[47]|Touche haut|[▲]|
|[48]|Touche bas|[▼]|
|[50]|Comparateur 4|Utiliser le résultat du comparateur 4 dans la règle logique.|
|[51]|Comparateur 5|Utiliser le résultat du comparateur 5 dans la règle logique.|
|[60]|Règle logique 4|Utiliser le résultat de la règle logique 4 dans la règle logique.|
|[61]|Règle logique 5|Utiliser le résultat de la règle logique 5 dans la règle logique.|
|[70]|Temporisation 3|La temporisation 3 du contrôleur logique avancé est dépassée.|
|[71]|Temporisation 4|La temporisation 4 du contrôleur logique avancé est dépassée.|
|[72]|Temporisation 5|La temporisation 5 du contrôleur logique avancé est dépassée.|
|[73]|Temporisation 6|La temporisation 6 du contrôleur logique avancé est dépassée.|
|[74]|Temporisation 7|La temporisation 7 du contrôleur logique avancé est dépassée.|
|[76]|Entrée digit. X30/2||
|[77]|Entrée digit. X30/3||
|[78]|Entrée digit. X30/4||
|[80]|Abs. de débit||
|[81]|Pompe à sec||
|[82]|Fin de courbe||
|[83]|Courroie cassée||
|[90]|Mode variateur ECB||

![](../../_img/p0298-02.png){width=701px}

<span id="page-299"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[91]|Mode bipasse ECB||
|[92]|Mode test ECB||
|[93]|Mode incendie||
|[94]|RS Flipflop 0|Voir le_groupe de paramètres 13-1* Comparateurs_.|
|[95]|RS Flipflop 1|Voir le_groupe de paramètres 13-1* Comparateurs_.|
|[96]|RS Flipflop 2|Voir le_groupe de paramètres 13-1* Comparateurs_.|
|[97]|RS Flipflop 3|Voir le_groupe de paramètres 13-1* Comparateurs_.|
|[98]|RS Flipflop 4|Voir le_groupe de paramètres 13-1* Comparateurs_.|
|[99]|RS Flipflop 5|Voir le_groupe de paramètres 13-1* Comparateurs_.|
|[100]|RS Flipflop 6|Voir le_groupe de paramètres 13-1* Comparateurs_.|
|[101]|RS Flipflop 7|Voir le_groupe de paramètres 13-1* Comparateurs_.|
|[103]|Relais 1||
|[104]|Relais 2||
|[109]|Relais 7|X34/VLT® Relay Card MCB 105.|
|[110]|Relais 8|X34/VLT® Relay Card MCB 105.|
|[111]|Relais 9|X34/VLT® Relay Card MCB 105.|
|[140]|ATEX ETR cur. warning|Disponible si leparamètre 1-90 Protect. thermique mot.est réglé<br>sur[20] ATEX ETRou[21] Advanced ETR. Si l’alarme 164, ATEX ETR<br>cur.lim.alarmest active, la sortie est 1.|
|[141]|ATEX ETR cur. alarm|Disponible si leparamètre 1-90 Protect. thermique mot.est réglé<br>sur[20] ATEX ETRou[21] Advanced ETR. Si l’alarme 166, ATEX ETR<br>freq.lim.alarmest active, la sortie est 1.|
|[142]|ATEX ETR freq. warning|Disponible si leparamètre 1-90 Protect. thermique mot.est réglé<br>sur[20] ATEX ETRou[21] Advanced ETR. Si l’alarme 163, ATEX ETR<br>cur.lim.warningest active, la sortie est 1.|
|[143]|ATEX ETR freq. alarm|Disponible si leparamètre 1-90 Protect. thermique mot.est réglé<br>sur[20] ATEX ETRou[21] Advanced ETR. Si l’avertissement 165<br>ATEX ETR freq.lim.warningest actif, la sortie est 1.|
|[144]|Pressure 1 low||
|[145]|Pressure 2 low||
|[146]|Pressure 3 low||
|[147]|Pressure 4 low||
|[148]|Pressure 1 high||
|[149]|Pressure 2 high||
|[150]|Pressure 3 high||
|[151]|Pressure 4 high||
|[228]|Comparator 6|Utiliser le résultat du comparateur 6 dans la règle logique.|
|[229]|Comparator 7|Utiliser le résultat du comparateur 7 dans la règle logique.|
|[230]|Comparator 8|Utiliser le résultat du comparateur 8 dans la règle logique.|

![](../../_img/p0299-02.png){width=720px}

<span id="page-300"></span>

|**Option**|**Nom**|**Description**||
|---|---|---|---|
|[231]|Comparator 9|Utiliser le résultat du comparateur 9 dans la règle logique.||
|[232]|Logic Rule 6|Utiliser le résultat de la règle logique 6 dans la règle logique.||
|[233]|Logic Rule 7|Utiliser le résultat de la règle logique 7 dans la règle logique.||
|[234]|Logic Rule 8|Utiliser le résultat de la règle logique 8 dans la règle logique.||
|[235]|Logic Rule 9|Utiliser le résultat de la règle logique 9 dans la règle logique.||
|[236]|SL time-out 8|La temporisation 8 du contrôleur logique avancé est dépassée.||
|[237]|SL time-out 9|La temporisation 9 du contrôleur logique avancé est dépassée.||
|[238]|RS Flipflop 8|Voir le groupe de paramètres 13-1* Comparateurs .||
|[239]|RS Flipflop 9|Voir le groupe de paramètres 13-1* Comparateurs .||
|[240]|Sortie digitale A|||
|[241]|Sortie digitale B|||
|[242]|Sortie digitale contr. logique avancé C|||
|[243]|Sortie digitale contr. logique avancé D|||
|[244]|Sortie digitale contr. logique avancé E|||
|[245]|Sortie digitale contr. logique avancé F|||

### 13-03 Reset SLC

|Valeur par défaut :|[0] Pas de reset SLC|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :|Vrai|
|**Option**|**Nom**|**Description**||
|[0]*|Pas de reset SLC|Conserver les réglages du groupe de paramètres 13-** Logique<br>avancée .||
|[1]|Reset SLC|Réinitialiser tous les paramètres du groupe de paramètres 13-**<br>Logique avancée .||
