# 6.15.6 13-4* Règles de Logique

Associer jusqu’à trois entrées booléennes (vrai ou faux) à partir des temporisations, comparateurs, entrées digitales, bits d’état et événements à l’aide des opérateurs logiques ET, OU, PAS. Sélectionner les entrées booléennes pour le calcul au paramètre 13-40 Règle de Logique Booléenne 1, au paramètre 13-42 Règle de Logique Booléenne 2 et au paramètre 13-44 Règle de Logique Booléenne 3. Définir les opérateurs utilisés pour associer de manière logique les entrées sélectionnées au paramètre 13-41 Opérateur de Règle Logique 1 et au paramètre 13-43 Opérateur de Règle Logique 2.

![](../../_img/p0317-08.png){width=682px}

### Illustration 67: Règles de Logique

## Priorité de calcul

Les résultats du paramètre 13-40 Règle de Logique Booléenne 1, du paramètre 13-41 Opérateur de Règle Logique 1 et du paramètre 13-42 Règle de Logique Booléenne 2 sont calculés en premier. Le résultat (vrai/faux) de ce calcul est associé aux réglages du paramètre 13-43 Logic Rule Operator 1 et du paramètre 13-44 Règle de Logique Booléenne 3. Cette combinaison de résultat et de paramètres donne le résultat final (vrai/faux) de la règle logique.

## 13-40 Règle de Logique Booléenne 1

|Valeur par défaut :|–|Type de paramètre :|Option, tableau [10]|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Sélectionner la première entrée booléenne (VRAI ou FAUX) pour la règle logique sélectionnée. Voir le paramètre 13-01 Événement de démarrage et le paramètre 13-02 Événement d’arrêt pour plus d’informations.

<span id="page-318"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Faux||
|[1]|Vrai||
|[2]|Fonctionne||
|[3]|Dans la gamme||
|[4]|Sur référence||
|[5]|Limite couple||
|[6]|Limite courant||
|[7]|Hors gamme courant||
|[8]|I inf. basse||
|[9]|I sup. haute||
|[10]|Hors plage de vitesse||
|[11]|Vitesse inf. basse||
|[12]|Vitesse sup. haute||
|[13]|Hors gamme retour||
|[14]|Inf.retour bas||
|[15]|Sup.retour haut||
|[16]|Avertis.thermiq.||
|[17]|Tens.sect.horsplage||
|[18]|Inversion||
|[19]|Avertissement||
|[20]|Alarme (arrêt)||
|[21]|Alarme (verrouillée)||
|[22]|Comparateur 0||
|[23]|Comparateur 1||
|[24]|Comparateur 2||
|[25]|Comparateur 3||
|[26]|Règle logique 0||
|[27]|Règle logique 1||
|[28]|Règle logique 2||
|[29]|Règle logique 3||
|[30]|Temporisation 0||
|[31]|Temporisation 1||
|[32]|Temporisation 2||
|[33]|Entrée dig. DI18||
|[34]|Entrée dig. DI19||
|[35]|Entrée dig. DI27||
|[36]|Entrée dig. DI29||

<span id="page-319"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[37]|Entrée dig. DI32||
|[38]|Entrée dig. DI33||
|[39]|Commande de démarrage||
|[40]|Variateur arrêté||
|[41]|Reset arrêt||
|[42]|Arrêt reset auto||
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
|[70]|Temporisation 3||
|[71]|Temporisation 4||
|[72]|Temporisation 5||
|[73]|Temporisation 6||
|[74]|Temporisation 7||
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

![](../../_img/p0319-02.png){width=720px}

<span id="page-320"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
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
|[228]|Comparator 6||
|[229]|Comparator 7||
|[230]|Comparator 8||
|[231]|Comparator 9||
|[232]|Logic Rule 6||
|[233]|Logic Rule 7||

![](../../_img/p0320-02.png){width=701px}

<span id="page-321"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[234]|Logic Rule 8||
|[235]|Logic Rule 9||
|[236]|SL time-out 8||
|[237]|SL time-out 9||
|[238]|RS Flipflop 8||
|[239]|RS Flipflop 9||
|[240]|Sortie digitale A||
|[241]|Sortie digitale B||
|[242]|Sortie digitale contr. logique avancé C||
|[243]|Sortie digitale contr. logique avancé D||
|[244]|Sortie digitale contr. logique avancé E||
|[245]|Sortie digitale contr. logique avancé F||

## 13-41 Opérateur de Règle Logique 1

|Valeur par défaut :|–|Type de paramètre :|Option, tableau [10]|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Sélectionner le premier opérateur logique à utiliser sur les entrées booléennes à partir du paramètre 13-40 Règle de Logique Booléenne 1 et du paramètre 13-42 Règle de Logique Booléenne 2. Les numéros de paramètres entre crochets correspondent aux entrées booléennes des paramètres du _groupe de paramètres 13-** Logique avancée_ .

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|DÉSACTIVÉ|Ignore le|
|||l<br>Paramètre 13-42 Règle de Logique Booléenne 2.|
|||l<br>Paramètre 13-43 Opérateur de Règle Logique 2.<br>l<br>Paramètre 13-44 Règle de Logique Booléenne 3.|
|[1]|ET|Évalue l’expression [13-40] ET [13-42].|
|[2]|OU|Évalue l’expression [13-40] OU [13-42].|
|[3]|ET NON|Évalue l’expression [13-40] ET PAS [13-42].|
|[4]|OU NON|Évalue l’expression [13-40] OU PAS [13-42].|
|[5]|NON ET|Évalue l’expression NON [13-40] ET [13-42].|
|[6]|NON OU|Évalue l’expression NON [13-40] OU [13-42].|
|[7]|NON ET NON|Évalue l’expression PAS [13-40] ET PAS [13-42].|
|[8]|NON OU NON|Évalue l’expression PAS [13-40] OU PAS [13-42].|

## 13-42 Règle de Logique Booléenne 2

|Valeur par défaut :<br>–|Type de paramètre :|Option, tableau [10]|
|---|---|---|
|Process :<br>2 process|Indice de conversion :|–|

<span id="page-322"></span>

|Type de données :<br>Uint8|Changement pendant|Vrai|
|---|---|---|
||l’exploitation :||

Sélectionner la deuxième entrée booléenne (vrai ou faux) pour la règle logique sélectionnée. Voir le paramètre 13-01 Événement de démarrage et le paramètre 13-02 Événement d’arrêt pour plus d’informations.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Faux||
|[1]|Vrai||
|[2]|Fonctionne||
|[3]|Dans la gamme||
|[4]|Sur référence||
|[5]|Limite couple||
|[6]|Limite courant||
|[7]|Hors gamme courant||
|[8]|I inf. basse||
|[9]|I sup. haute||
|[10]|Hors plage de vitesse||
|[11]|Vitesse inf. basse||
|[12]|Vitesse sup. haute||
|[13]|Hors gamme retour||
|[14]|Inf.retour bas||
|[15]|Sup.retour haut||
|[16]|Avertis.thermiq.||
|[17]|Tens.sect.horsplage||
|[18]|Inversion||
|[19]|Avertissement||
|[20]|Alarme (arrêt)||
|[21]|Alarme (verrouillée)||
|[22]|Comparateur 0||
|[23]|Comparateur 1||
|[24]|Comparateur 2||
|[25]|Comparateur 3||
|[26]|Règle logique 0||
|[27]|Règle logique 1||
|[28]|Règle logique 2||
|[29]|Règle logique 3||
|[30]|Temporisation 0||
|[31]|Temporisation 1||

![](../../_img/p0322-04.png){width=701px}

<span id="page-323"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[32]|Temporisation 2||
|[33]|Entrée dig. DI18||
|[34]|Entrée dig. DI19||
|[35]|Entrée dig. DI27||
|[36]|Entrée dig. DI29||
|[37]|Entrée dig. DI32||
|[38]|Entrée dig. DI33||
|[39]|Commande de démarrage||
|[40]|Variateur arrêté||
|[41]|Reset arrêt||
|[42]|Arrêt reset auto||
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
|[70]|Temporisation 3||
|[71]|Temporisation 4||
|[72]|Temporisation 5||
|[73]|Temporisation 6||
|[74]|Temporisation 7||
|[76]|Entrée digit. X30/2||
|[77]|Entrée digit. X30/3||
|[78]|Entrée digit. X30/4||
|[80]|Abs. de débit||
|[81]|Pompe à sec||
|[82]|Fin de courbe||

![](../../_img/p0323-02.png){width=720px}

<span id="page-324"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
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
|[228]|Comparator 6||

![](../../_img/p0324-02.png){width=701px}

<span id="page-325"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[229]|Comparator 7||
|[230]|Comparator 8||
|[231]|Comparator 9||
|[232]|Logic Rule 6||
|[233]|Logic Rule 7||
|[234]|Logic Rule 8||
|[235]|Logic Rule 9||
|[236]|SL time-out 8||
|[237]|SL time-out 9||
|[238]|RS Flipflop 8||
|[239]|RS Flipflop 9||
|[240]|Sortie digitale A||
|[241]|Sortie digitale B||
|[242]|Sortie digitale contr. logique avancé C||
|[243]|Sortie digitale contr. logique avancé D||
|[244]|Sortie digitale contr. logique avancé E||
|[245]|Sortie digitale contr. logique avancé F||

## 13-43 Opérateur de Règle Logique 2

|Valeur par défaut :|–|Type de paramètre :|Option, tableau [10]|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Sélectionner le deuxième opérateur logique à utiliser sur l’entrée booléenne calculée aux :

- Paramètre 13-40 Règle de Logique Booléenne 1.

- Paramètre 13-41 Opérateur de Règle Logique 1.

- Paramètre 13-42 Règle de Logique Booléenne 2.

[13-44] indique l’entrée booléenne du paramètre 13-44 Règle de Logique Booléenne 3. [13-40/13-42] indique l’entrée booléenne calculée aux :

- Paramètre 13-40 Règle de Logique Booléenne 1.

- Paramètre 13-41 Opérateur de Règle Logique 1.

- Paramètre 13-42 Règle de Logique Booléenne 2.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|DÉSACTIVÉ||
|[1]|ET||
|[2]|OU||
|[3]|ET NON||

![](../../_img/p0325-13.png){width=720px}

<span id="page-326"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[4]|OU NON||
|[5]|NON ET||
|[6]|NON OU||
|[7]|NON ET NON||
|[8]|NON OU NON||

## 13-44 Règle de Logique Booléenne 3

|Valeur par défaut :|–|Type de paramètre :|Option, tableau [10]|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Sélectionner la troisième entrée booléenne (vrai ou faux) pour la règle logique sélectionnée. Voir le paramètre 13-01 Événement de démarrage  et le paramètre 13-02 Événement d’arrêt pour plus d’informations.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Faux||
|[1]|Vrai||
|[2]|Fonctionne||
|[3]|Dans la gamme||
|[4]|Sur référence||
|[5]|Limite couple||
|[6]|Limite courant||
|[7]|Hors gamme courant||
|[8]|I inf. basse||
|[9]|I sup. haute||
|[10]|Hors plage de vitesse||
|[11]|Vitesse inf. basse||
|[12]|Vitesse sup. haute||
|[13]|Hors gamme retour||
|[14]|Inf.retour bas||
|[15]|Sup.retour haut||
|[16]|Avertis.thermiq.||
|[17]|Tens.sect.horsplage||
|[18]|Inversion||
|[19]|Avertissement||
|[20]|Alarme (arrêt)||
|[21]|Alarme (verrouillée)||
|[22]|Comparateur 0||

<span id="page-327"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[23]|Comparateur 1||
|[24]|Comparateur 2||
|[25]|Comparateur 3||
|[26]|Règle logique 0||
|[27]|Règle logique 1||
|[28]|Règle logique 2||
|[29]|Règle logique 3||
|[30]|Temporisation 0||
|[31]|Temporisation 1||
|[32]|Temporisation 2||
|[33]|Entrée dig. DI18||
|[34]|Entrée dig. DI19||
|[35]|Entrée dig. DI27||
|[36]|Entrée dig. DI29||
|[37]|Entrée dig. DI32||
|[38]|Entrée dig. DI33||
|[39]|Commande de démarrage||
|[40]|Variateur arrêté||
|[41]|Reset arrêt||
|[42]|Arrêt reset auto||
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
|[70]|Temporisation 3||
|[71]|Temporisation 4||

![](../../_img/p0327-02.png){width=720px}

<span id="page-328"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[72]|Temporisation 5||
|[73]|Temporisation 6||
|[74]|Temporisation 7||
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
|[141]|ATEX ETR cur. alarm|Disponible si leparamètre 1-90 Protect. thermique mot.est réglé<br>sur[20] ATEX ETRou[21] Advanced ETR. Si l’alarme 166, ATEX ETR<br>freq.lim.alarmest active, la sortie est 1.|
|[142]|ATEX ETR freq. warning|Disponible si leparamètre 1-90 Protect. thermique mot.est réglé<br>sur[20] ATEX ETRou[21] Advanced ETR. Si l’avertissement 163<br>ATEX ETR cur.lim.warningest actif, la sortie est 1.|
|[143]|ATEX ETR freq. alarm|Disponible si leparamètre 1-90 Protect. thermique mot.est réglé<br>sur[20] ATEX ETRou[21] Advanced ETR. Si l’avertissement 165<br>ATEX ETR freq.lim.warningest actif, la sortie est 1.|

![](../../_img/p0328-02.png){width=701px}

<span id="page-329"></span>

|**Option**|**Nom**<br>**Description**|
|---|---|
|[144]|Pressure 1 low|
|[145]|Pressure 2 low|
|[146]|Pressure 3 low|
|[147]|Pressure 4 low|
|[148]|Pressure 1 high|
|[149]|Pressure 2 high|
|[150]|Pressure 3 high|
|[151]|Pressure 4 high|
|[228]|Comparator 6|
|[229]|Comparator 7|
|[230]|Comparator 8|
|[231]|Comparator 9|
|[232]|Logic Rule 6|
|[233]|Logic Rule 7|
|[234]|Logic Rule 8|
|[235]|Logic Rule 9|
|[236]|SL time-out 8|
|[237]|SL time-out 9|
|[238]|RS Flipflop 8|
|[239]|RS Flipflop 9|
|[240]|Sortie digitale A|
|[241]|Sortie digitale B|
|[242]|Sortie digitale contr. logique avancé C|
|[243]|Sortie digitale contr. logique avancé D|
|[244]|Sortie digitale contr. logique avancé E|
|[245]|Sortie digitale contr. logique avancé F|
