# 6.15.3 13-1* Comparateurs

Les comparateurs sont utilisés pour comparer des variables continues, comme la fréquence de sortie, le courant de sortie et l’entrée analogique, à des valeurs prédéfinies fixes.

|Par. 13-10<br>Opérande comparateur|Par. 13-11<br>Opérateur comparateur<br>=|e30bb672.10|
|---|---|---|
|Par. 13-12|VRAI plus long que.||
|Valeur comparateur|. . .<br>. . .||

**Illustration 64: Comparateurs**

<span id="page-301"></span>

Les valeurs digitales sont comparées à des valeurs de temps fixes. Voir l’explication au paramètre 13-10 Opérande comparateur. Les comparateurs sont évalués une fois par intervalle de balayage. Utiliser le résultat (vrai ou faux) directement. Tous les paramètres de ce groupe sont des paramètres de tableau avec un indice de 0 à 9. Choisir l’indice 0 pour programmer le comparateur 0, l’indice 1 pour programmer le comparateur 1, etc.

## 13-10 Opérande comparateur

|Valeur par défaut :|–|Type de paramètre :|Option, tableau [10]|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Les options [1] Référence % à [31] Compteur B sont des variables qui sont comparées en fonction de leurs valeurs. Les options [50] FAUX à [186] Var.en mode auto. sont des valeurs digitales (vrai/faux) dont la comparaison s’appuie sur le temps pendant lequel elles sont réglées sur vrai ou faux. Voir le paramètre 13-11 Opérateur comparateur.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|DÉSACTIVÉ|Le comparateur est désactivé.|
|[1]|Référence %|Référence distante résultante en %.|
|[2]|Retour|[Tr/min] ou [Hz], comme défini auparamètre 0-02 Unité vit. mot.|
|[3]|Vitesse du moteur|[Tr/min] ou [Hz], comme défini auparamètre 0-02 Unité vit. mot.|
|[4]|Courant du moteur||
|[5]|Couple moteur||
|[6]|Puissance moteur||
|[7]|Tension du moteur||
|[8]|Tension du bus CC||
|[9]|Thermique moteur|La valeur est indiquée en %.|
|[10]|Thermique VLT|La valeur est indiquée en %.|
|[11]|Tempér. radiateur|La valeur est indiquée en %.|
|[12]|Entrée ANA AI53|La valeur est indiquée en %.|
|[13]|Entrée ANA AI54|La valeur est indiquée en %.|
|[14]|Entrée ANA AIF B10|AIF B10 correspond à une alimenation 10 V interne.|
|[15]|Entrée ANA AIS 24V|AIS 24V correspond à une alimentation en mode de commutation<br>24 V.|
|[17]|Entrée ANA AICCT|La valeur est en [°]. AICCT correspond à la température de la carte<br>de commande.|
|[18]|Entrée impuls FI29|La valeur est indiquée en %.|
|[19]|Entrée impuls FI33|La valeur est indiquée en %.|

<span id="page-302"></span>

- **Option Nom Description** [20] Numéro alarme Affiche le numéro de l’alarme actuelle. **REMARQUE**

- Avec cette sélection, il est impossible d’utiliser < et > comme opérateurs de comparateur. **REMARQUE**

- Plusieurs alarmes/avertissements peuvent être présents en même temps. Étant donné que les numéros d’alarme/ d’avertissement ne sont pas regroupés dans un ordre prédéfini, la définition d’une plage n’est pas pertinente.

- [21] N° avertiss. Affiche le numéro de l’avertissement actuel. **REMARQUE**

- Avec cette sélection, il est impossible d’utiliser < et > comme opérateurs de comparateur. **REMARQUE**

- Plusieurs alarmes/avertissements peuvent être présents en même temps. Étant donné que les numéros d’alarme/ d’avertissement ne sont pas regroupés dans un ordre prédéfini, la définition d’une plage n’est pas pertinente.

- [22] Entrée ANA X30/11 [23] Entrée ANA X30/12 [24] Sensorless flow [25] Sensorless pressure [29] Number of pump running [30] Compteur A [31] Compteur B [34] Entrée ANA X48/2 [35] Temp input X48/4 [36] Temp input X48/7 [37] Temp input X48/10 [40] Entrée ANA X42/1 [41] Entrée ANA X42/3 [42] Entrée ANA X42/5 [43] Entrée ANA X49/1 [44] Entrée ANA X49/3 [45] Entrée ANA X49/5

![](../../_img/p0302-02.png){width=701px}

<span id="page-303"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[50]|FAUX|À utiliser pour saisir la valeur fixe_Faux_dans le comparateur.|
|[51]|VRAI|À utiliser pour saisir_Vrai_dans le comparateur.|
|[52]|Comm.prete|La carte de commande reçoit la tension d’alimentation.|
|[53]|Variateur prêt|Le variateur est prêt à fonctionner et applique un signal à la carte<br>de commande.|
|[54]|Fonctionne|Le moteur fonctionne.|
|[55]|Inversion|La sortie est active lorsque le variateur fonctionne dans le sens<br>antihoraire (produit logique des bits d’état fonct. ET inversé).|
|[56]|Dans la gamme|Le moteur fonctionne dans les plages de courant et de vitesse<br>programmées, définies duparamètre 4-50 Avertis. courant basau<br>paramètre 4-53 Avertis. vitesse haute.|
|[60]|Sur référence|Le moteur fonctionne à la vitesse de référence.|
|[61]|Inf. réf., bas|Le moteur fonctionne à une référence inférieure à la valeur du<br>paramètre 4-54 Avertis. référence basse.|
|[62]|Sup. réf., haut|Le moteur fonctionne à une référence supérieure à la valeur du<br>paramètre 4-55 Avertis. référence haute.|
|[65]|Limite couple|Le couple dépasse la valeur duparamètre 4-16 Mode moteur<br>limite coupleou duparamètre 4-17 Mode générateur limite<br>couple.|
|[66]|Limite courant|Le courant du moteur est supérieur à la valeur duparamètre 4-18<br>Limite courant.|
|[67]|Hors gamme courant|Le courant du moteur n’est pas dans la plage définie dans le<br>paramètre 4-18 Limite courant.|
|[68]|I inf. basse|Le courant du moteur est inférieur à la valeur définie auparamètre<br>4-50 Avertis. courant bas.|
|[69]|I sup. haute|Le courant du moteur est supérieur à la valeur définie au<br>paramètre 4-51 Avertis. courant haut.|
|[70]|Hors plage de vitesse|La vitesse n’est pas dans la plage définie auparamètre 4-52<br>Avertis. vitesse basseet auparamètre 4-53 Avertis. vitesse haute.|
|[71]|Vitesse inf. basse|La fréquence de sortie est inférieure à la valeur définie au<br>paramètre 4-52 Avertis. vitesse basse.|
|[72]|Vitesse sup. haute|La fréquence de sortie est supérieure à la valeur définie au<br>paramètre 4-53 Avertis. vitesse haute.|
|[75]|Hors gamme retour|Le signal de retour n’est pas dans la plage définie auparamètre<br>4-56 Avertis.retour baset auparamètre 4-57 Avertis.retour haut.|
|[76]|Inf.retour bas|Le signal de retour est inférieur à la limite définie auparamètre<br>4-56 Avertis.retour bas.|
|[77]|Sup.retour haut|Le signal de retour dépasse la limite définie auparamètre 4-57<br>Avertis.retour haut.|
|[80]|Avertis.thermiq.|Cet opérande devient vrai lorsque le variateur détecte un<br>avertissement thermique, par exemple lorsque la limite de<br>température est dépassée dans le moteur, le variateur, la<br>résistance de freinage ou la thermistance.|

<span id="page-304"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[82]|Tens.sect.horsplage|La tension réseau n’est pas dans la plage de tension spécifiée.|
|[85]|Avertissement|Si un avertissement est déclenché, cet opérande obtient le<br>numéro d’avertissement.|
|[86]|Alarme (arrêt)|Une alarme d’arrêt est active.|
|[87]|Alarme (verrouillée)|Une alarme verrouillée est active.|
|[90]|Bus OK|Active un échange de données au niveau du port de<br>communication série (absence de temporisation).|
|[91]|Limite couple & arrêt|Le signal a le niveau logique 0 si le variateur, en limite de couple, a<br>reçu un signal d’arrêt.|
|[92]|Défaut frein. (IGBT)|L’IGBT de freinage est court-circuité.|
|[93]|Ctrl frein mécanique|Le frein mécanique est actif.|
|[94]|Arrêt sécurité actif||
|[100]|Comparateur 0|Résultat du comparateur 0.|
|[101]|Comparateur 1|Résultat du comparateur 1.|
|[102]|Comparateur 2|Résultat du comparateur 2.|
|[103]|Comparateur 3|Résultat du comparateur 3.|
|[104]|Comparateur 4|Résultat du comparateur 4.|
|[105]|Comparateur 5|Résultat du comparateur 5.|
|[106]|Comparator 6|Résultat du comparateur 6.|
|[107]|Comparator 7|Résultat du comparateur 7.|
|[108]|Comparator 8|Résultat du comparateur 8.|
|[109]|Comparator 9|Résultat du comparateur 9.|
|[110]|Règle logique 0|Résultat de la règle logique 0.|
|[111]|Règle logique 1|Résultat de la règle logique 1.|
|[112]|Règle logique 2|Résultat de la règle logique 2.|
|[113]|Règle logique 3|Résultat de la règle logique 3.|
|[114]|Règle logique 4|Résultat de la règle logique 4.|
|[115]|Règle logique 5|Résultat de la règle logique 5.|
|[116]|Logic Rule 6|Résultat de la règle logique 6.|
|[117]|Logic Rule 7|Résultat de la règle logique 7.|
|[118]|Logic Rule 8|Résultat de la règle logique 8.|
|[119]|Logic Rule 9|Résultat de la règle logique 9.|
|[120]|Temporisation 0|Résultat de la temporisation SLC 0.|
|[121]|Temporisation 1|Résultat de la temporisation SLC 1.|
|[122]|Temporisation 2|Résultat de la temporisation SLC 2.|
|[123]|Temporisation 3|Résultat de la temporisation SLC 3.|
|[124]|Temporisation 4|Résultat de la temporisation SLC 4.|
|[125]|Temporisation 5|Résultat de la temporisation SLC 5.|

<span id="page-305"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[126]|Temporisation 6|Résultat de la temporisation SLC 6.|
|[127]|Temporisation 7|Résultat de la temporisation SLC 7.|
|[128]|SL time-out 8|Résultat de la temporisation SLC 8.|
|[129]|SL time-out 9|Résultat de la temporisation SLC 9.|
|[130]|Entrée dig. DI18|Entrée digitale 18 (haut = vrai).|
|[131]|Entrée dig. DI19|Entrée digitale 19 (haut = vrai).|
|[132]|Entrée dig. DI27|Entrée digitale 27 (haut = vrai).|
|[133]|Entrée dig. DI29|Entrée digitale 29 (haut = vrai).|
|[134]|Entrée dig. DI32|Entrée digitale 32 (haut = vrai).|
|[135]|Entrée dig. DI33|Entrée digitale 33 (haut = vrai).|
|[136]|RS Flipflop 0||
|[137]|RS Flipflop 1||
|[138]|RS Flipflop 2||
|[139]|RS Flipflop 3||
|[140]|RS Flipflop 4||
|[141]|RS Flipflop 5||
|[142]|RS Flipflop 6||
|[143]|RS Flipflop 7||
|[144]|RS Flipflop 8||
|[145]|RS Flipflop 9||
|[150]|Sortie digitale A|Utiliser le résultat de la sortie A du SLC.|
|[151]|Sortie digitale B|Utiliser le résultat de la sortie B du SLC.|
|[152]|Sortie digitale contr. logique avancé C|Utiliser le résultat de la sortie C du SLC.|
|[153]|Sortie digitale contr. logique avancé D|Utiliser le résultat de la sortie D du SLC.|
|[154]|Sortie digitale contr. logique avancé E|Utiliser le résultat de la sortie E du SLC.|
|[155]|Sortie digitale contr. logique avancé F|Utiliser le résultat de la sortie F du SLC.|
|[160]|Relais 1|Le relais 1 est actif.|
|[161]|Relais 2|Le relais 2 est actif.|
|[180]|Référence locale act.|Actif lorsque leparamètre 3-13 Type référenceest réglé sur[2]<br>Localou lorsque leparamètre 3-13 Type référenceest réglé sur[0]<br>Mode hand/autoalors que le LCP est en mode Hand on.|
|[181]|Réf.dist.active|Actif lorsque leparamètre 3-13 Type référenceest réglé sur[1]<br>A distanceou[0] Mode hand/autoalors que le LCP est en mode<br>Auto on.|
|[182]|Commande de démarrage|Active lorsqu’il existe une commande de démarrage active et<br>qu’aucune commande d’arrêt n’est active.|
|[183]|Variateur arrêté|Une commande d’arrêt (jogging, arrêt, arrêt rapide, roue libre) est<br>émise. Elle ne provient pas du SLC lui-même.|

![](../../_img/p0305-02.png){width=720px}

<span id="page-306"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[185]|Var.en mode manu.|Actif lorsque le variateur est en mode Hand on.|
|[186]|Var.en mode auto.|Actif lorsque le variateur est en mode Auto on.|
|[187]|Ordre démar. émis||
|[190]|Entrée digit. X30/2||
|[191]|Entrée digit. X30/3||
|[192]|Entrée digit. X30/4||
|[205]|Abs. de débit||
|[206]|Pompe à sec||
|[207]|Fin de courbe||
|[208]|Courroie cassée||
|[209]|Mode variateur ECB||
|[210]|Mode bipasse ECB||
|[211]|Mode test ECB||
|[212]|Mode incendie||
|[249]|Therm. sensor temp.||
|[250]|Pressure 3||
|[251]|Pressure 4||
|[252]|Pressure 1||
|[253]|Pressure 2||

## 13-11 Opérateur comparateur

|Valeur par défaut :|–|Type de paramètre :|Option, tableau [10]|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Sélectionner l’opérateur à utiliser dans la comparaison. C’est un paramètre sous forme de tableau contenant les opérateurs des comparateurs 0 à 5.

<span id="page-307"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|<|**REMARQUE**|
|||Si[20] Numéro alarmeou[21] N° avertiss.est sélectionné<br>auparamètre 3-10 Comparator Operand,[0] <ne peut pas<br>être sélectionné dans ce paramètre.|
|||Le résultat de l’évaluation est vrai si la variable sélectionnée<br>auparamètre 13-10 Opérande comparateurest inférieure à la<br>valeur fixe duparamètre 13-12 Valeur comparateur. Le résultat<br>de l’évaluation est faux si la variable sélectionnée auparamètre<br>13-10 Opérande comparateurest supérieure à la valeur fixe du<br>paramètre 13-12 Valeur comparateur.|
|[1]|≈ (égal)|Le résultat de l’évaluation est vrai si la variable sélectionnée au<br>paramètre 13-10 Opérande comparateurest environ égale à la<br>valeur fixe duparamètre 13-12 Valeur comparateur.|
|[2]|>|**REMARQUE**|
|||Si[20] Numéro alarmeou[21] N° avertiss.est sélectionné<br>auparamètre 3-10 Comparator Operand,[2] >ne peut pas<br>être sélectionné dans ce paramètre.|
|||Logique inversée de l’option[0] <.|
|[5]|VRAI plus long que..||
|[6]|FAUX plus long que..||
|[7]|VRAI plus court que..||
|[8]|FAUX plus court que..||

## 13-12 Valeur comparateur

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, -10000,000 à 100000,<br>tableau [10]|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|-3|
|Type de données :|Int32|Changement pendant<br>l’exploitation :|Vrai|

Saisir le « niveau de déclenchement » de la variable surveillée par ce comparateur. C’est un paramètre de tableau qui contient les valeurs de comparateur 0 à 9.
