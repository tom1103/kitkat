# 6.15.4 13-1* RS Flip Flops

Les bascules Reset-Set maintiennent le signal jusqu’à la prochaine mise sous tension ou hors tension.

|Paramètre 13-15|11|
|---|---|
|Basc.RS Opérande S|959.|
|Paramètre 13-16|e30bb|
|Basc.RS Opérande R||

**Illustration 65: Bascules Reset-Set**

<span id="page-308"></span>

Deux paramètres sont utilisés et la sortie peut servir dans les règles logiques et en tant qu’événement.

![](../../_img/p0308-02.png){width=682px}

**Illustration 66: Sorties bascules**

Les deux opérateurs peuvent être sélectionnés parmi une longue liste. Dans ce cas particulier, la même entrée digitale peut servir pour Set et Reset, ainsi cette même entrée sert de démarrage/arrêt. Les réglages suivants peuvent être utilisés pour configurer la même entrée digitale (par exemple DI32) en tant que démarrage/arrêt.

**Tableau 40: Opérateurs**

|**Paramètre**|**Réglage**|**Remarques**|
|---|---|---|
|Paramètre 13-00 Mode contr. log avancé|[1] Actif|–|
|Paramètre 13-01 Événement de démarrage<br>[0]|Vrai|–|
|Paramètre 13-02 Événement d’arrêt[0]|Faux|–|
|Paramètre 13-40 Règle de Logique<br>Booléenne 1[0]|[37] Entrée dig. DI32|–|
|Paramètre 13-42 Règle de Logique<br>Booléenne 2[0]|[2] En fonction|–|
|Paramètre 13-41 Opérateur de Règle<br>Logique 1[0]|[3] ET PAS|–|
|Paramètre 13-40 Règle de Logique<br>Booléenne 1[1]|[37] Entrée dig. DI32|–|
|Paramètre 13-42 Règle de Logique<br>Booléenne 2[1]|[2] En fonction|–|
|Paramètre 13-41 Opérateur de Règle<br>Logique 1[1]|[1] ET|–|
|Paramètre 13-15 RS-FF Operand S[0]|[26] Règle logique 0|Sortie duparamètre 13-41 Opérateur de<br>Règle Logique 1[0]|
|Paramètre 13-16 RS-FF Operand R[0]|[27] Règle logique 1|Sortie duparamètre 13-41 Opérateur de<br>Règle Logique 1[1]|
|Paramètre 13-51 Événement contr. log<br>avancé[0]|[94] RS flip flop 0|Sortie duparamètre 13-15 RS-FF Operand S<br>et duparamètre 13-16 RS-FF Operand R|
|Paramètre 13-52 Action contr. logique<br>avancé[0]|[22] Fonctionne|–|

<span id="page-309"></span>

**Tableau 40: Opérateurs -** (suite)

|**Paramètre**|**Réglage**|**Remarques**|
|---|---|---|
|Paramètre 13-51 Événement contr. log|[27] Règle logique 1|–|
|avancé[1]|||
|Paramètre 13-52 Action contr. logique|[24] Arrêt|–|
|avancé[1]|||

## 13-15 RS-FF Operand S

|Valeur par défaut :|–|Type de paramètre :|Option, tableau [10]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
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
|[6]|Limite courant|Voir le_groupe de paramètres 5-3* Sorties digitales_pour plus<br>d’informations.|
|[7]|Hors gamme courant|Voir le_groupe de paramètres 5-3* Sorties digitales_pour plus<br>d’informations.|
|[8]|Iinf.basse|Voir le_groupe de paramètres 5-3* Sorties digitales_pour plus<br>d’informations.|
|[9]|Isup.haute|Voir le_groupe de paramètres 5-3* Sorties digitales_pour plus<br>d’informations.|
|[10]|Hors plage de vitesse||
|[11]|Vitesse inf. basse|Voir le_groupe de paramètres 5-3* Sorties digitales_pour plus<br>d’informations.|
|[12]|Vitesse sup. haute|Voir le_groupe de paramètres 5-3* Sorties digitales_pour plus<br>d’informations.|
|[13]|Hors gamme retour|Voir le_groupe de paramètres 5-3* Sorties digitales_pour plus<br>d’informations.|
|[14]|Inf.retour bas|Voir le_groupe de paramètres 5-3* Sorties digitales_pour plus<br>d’informations.|

<span id="page-310"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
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
|[42]|Arrêt reset auto|Cet événement est vrai si le variateur est arrêté (mais non|
|||verrouillé) et si une réinitialisation automatique est émise.|
|[43]|Touche OK|Cet événement est vrai si la touche_[OK]_est actionnée.|

![](../../_img/p0310-02.png){width=701px}

<span id="page-311"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[44]|Touche Reset|Cet événement est vrai si la touche_[Reset]_est actionnée.|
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

<span id="page-312"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[111]|Relais 9|X34/VLT® Relay Card MCB 105.|
|[140]|ATEX ETR cur. warning|Disponible si leparamètre 1-90 Protect. thermique mot.est réglé<br>sur[20] ATEX ETRou[21] Advanced ETR. Si l’alarme 164, ATEX ETR<br>cur.lim.alarmest active, la sortie est 1.|
|[141]|ATEX ETR cur. alarm|Disponible si leparamètre 1-90 Protect. thermique mot.est réglé<br>sur[20] ATEX ETRou[21] Advanced ETR. Si l’alarme 166, ATEX ETR<br>freq.lim.alarmest active, la sortie est 1.|
|[142]|ATEX ETR freq. warning|Disponible si leparamètre 1-90 Protect. thermique mot.est réglé<br>sur[20] ATEX ETRou[21] Advanced ETR. Si l’avertissement 163<br>ATEX ETR cur.lim.warningest actif, la sortie est 1.|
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
|[231]|Comparator 9|Utiliser le résultat du comparateur 9 dans la règle logique.|
|[232]|Logic Rule 6|Utiliser le résultat de la règle logique 6 dans la règle logique.|
|[233]|Logic Rule 7|Utiliser le résultat de la règle logique 7 dans la règle logique.|
|[234]|Logic Rule 8|Utiliser le résultat de la règle logique 8 dans la règle logique.|
|[235]|Logic Rule 9|Utiliser le résultat de la règle logique 9 dans la règle logique.|
|[236]|SL time-out 8|La temporisation 8 du contrôleur logique avancé est dépassée.|
|[237]|SL time-out 9|La temporisation 9 du contrôleur logique avancé est dépassée.|
|[238]|RS Flipflop 8|Voir le_groupe de paramètres 13-1* Comparateurs_.|
|[239]|RS Flipflop 9|Voir le_groupe de paramètres 13-1* Comparateurs_.|
|[240]|Sortie digitale A||
|[241]|Sortie digitale B||
|[242]|Sortie digitale contr. logique avancé C||
|[243]|Sortie digitale contr. logique avancé D||
|[244]|Sortie digitale contr. logique avancé E||
|[245]|Sortie digitale contr. logique avancé F||

![](../../_img/p0312-02.png){width=701px}

<span id="page-313"></span>

## 13-16 RS-FF Operand R

|Valeur par défaut :|–|Type de paramètre :|Option, tableau [10]|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Sélectionner l’entrée booléenne (vrai ou faux) pour désactiver le contrôleur logique avancé. Les entrées de l’opérande R ont priorité sur les entrées de l’opérande S.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Faux|Saisir la valeur fixe faux dans la règle logique.|
|[1]|Vrai|Saisir la valeur fixe vrai dans la règle logique.|
|[2]|Fonctionne|Voir le_groupe de paramètres 5-3* Sorties digitales_pour plus<br>d’informations.|
|[3]|Dans la gamme|Voir le_groupe de paramètres 5-3* Sorties digitales_pour plus<br>d’informations.|
|[4]|Sur référence|Voir le_groupe de paramètres 5-3* Sorties digitales_pour plus<br>d’informations.|
|[5]|Limite couple|Voir le_groupe de paramètres 5-3* Sorties digitales_pour plus<br>d’informations.|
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

<span id="page-314"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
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
|[32]|Temporisation 2|Utiliser le résultat de la temporisation 2 dans la règle logique.|
|[33]|Entrée dig. DI18|Utiliser la valeur de DI18 dans la règle logique (haut = vrai).|
|[34]|Entrée dig. DI19|Utiliser la valeur de DI19 dans la règle logique (haut = vrai).|
|[35]|Entrée dig. DI27|Utiliser la valeur de DI27 dans la règle logique (haut = vrai).|
|[36]|Entrée dig. DI29|Utiliser la valeur de DI29 dans la règle logique (haut = vrai).|
|[37]|Entrée dig. DI32|Utiliser la valeur de DI32 dans la règle logique (haut = vrai).|
|[38]|Entrée dig. DI33|Utiliser la valeur de DI33 dans la règle logique (haut = vrai).|
|[39]|Commande de démarrage|Cet événement est vrai si le variateur est démarré (via une entrée<br>digitale, un bus de terrain ou autre).|
|[40]|Variateur arrêté|Cet événement est vrai si le variateur est arrêté ou mis en roue<br>libre (via une entrée digitale, un bus de terrain ou autre).|
|[41]|Reset arrêt|Cet événement est vrai si le variateur est arrêté (mais non<br>verrouillé) et si la touche_[Reset]_est actionnée.|
|[42]|Arrêt reset auto|Cet événement est vrai si le variateur est arrêté (mais non<br>verrouillé) et si une réinitialisation automatique est émise.|
|[43]|Touche OK|Cet événement est vrai si la touche_[OK]_est actionnée.|
|[44]|Touche Reset|Cet événement est vrai si la touche_[Reset]_est actionnée.|
|[45]|Touche gauche|Cet événement est vrai [◄]|
|[46]|Touche droite|[►]|
|[47]|Touche haut|[▲]|
|[48]|Touche bas|[▼]|

![](../../_img/p0314-02.png){width=701px}

<span id="page-315"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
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

<span id="page-316"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[141]|ATEX ETR cur. alarm|Disponible si leparamètre 1-90 Protect. thermique mot.est réglé<br>sur[20] ATEX ETRou[21] Advanced ETR. Si l’alarme 166, ATEX ETR<br>freq.lim.alarmest active, la sortie est 1.|
|[142]|ATEX ETR freq. warning|Disponible si leparamètre 1-90 Protect. thermique mot.est réglé<br>sur[20] ATEX ETRou[21] Advanced ETR. Si l’avertissement 163<br>ATEX ETR cur.lim.warningest actif, la sortie est 1.|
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
|[231]|Comparator 9|Utiliser le résultat du comparateur 9 dans la règle logique.|
|[232]|Logic Rule 6|Utiliser le résultat de la règle logique 6 dans la règle logique.|
|[233]|Logic Rule 7|Utiliser le résultat de la règle logique 7 dans la règle logique.|
|[234]|Logic Rule 8|Utiliser le résultat de la règle logique 8 dans la règle logique.|
|[235]|Logic Rule 9|Utiliser le résultat de la règle logique 9 dans la règle logique.|
|[236]|SL time-out 8|La temporisation 8 du contrôleur logique avancé est dépassée.|
|[237]|SL time-out 9|La temporisation 9 du contrôleur logique avancé est dépassée.|
|[238]|RS Flipflop 8|Voir le_groupe de paramètres 13-1* Comparateurs_.|
|[239]|RS Flipflop 9|Voir le_groupe de paramètres 13-1* Comparateurs_.|
|[240]|Sortie digitale A||
|[241]|Sortie digitale B||
|[242]|Sortie digitale contr. logique avancé C||
|[243]|Sortie digitale contr. logique avancé D||
|[244]|Sortie digitale contr. logique avancé E||
|[245]|Sortie digitale contr. logique avancé F||

<span id="page-317"></span>
