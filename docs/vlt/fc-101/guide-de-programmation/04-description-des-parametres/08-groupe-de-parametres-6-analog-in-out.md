# 4.8 Groupe de paramètres 6- Analog In/Out

## 4.8.1 Présentation du groupe de paramètres 6- Analog In/Out

Groupe de paramètres permettant de configurer les E/S analogiques et la sortie digitale.

Le variateur fournit deux entrées analogiques :

- borne 53 ;

- borne 54.

Les entrées analogiques peuvent être librement attribuées à la tension (0–10 V) ou à l’entrée de courant (0/4–20 mA).

## 4.8.2 6-0* Analog I/O Mode

#### 6-00 Live Zero Timeout Time

|**Valeur par défaut :**|10 s|**Type de paramètre :**|Plage (1–99 s)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|0|
|**Type de données :**|Uint8|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Saisir la durée de la temporisation.

#### 6-01 Live Zero Timeout Function

|**Valeur par défaut :**|[0] Off|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Sélectionner la fonction de temporisation. La fonction définie au paramètre 6-01 Live Zero Timeout Function est activée si le signal d’entrée sur la borne 53 ou 54 est deux fois moins important que la valeur du paramètre 6-10 Terminal 53 Low Voltage, du paramètre 6-12 Terminal 53 Low Current, du paramètre 6-20 Terminal 54 Low Voltage, ou du paramètre 6-22 Terminal 54 Low Current pendant une durée définie au paramètre 6-00 Live Zero Timeout Time.

|**Option**|**Nom**|
|---|---|
|[0]*|Off|
|[1]|Freeze output|
|[2]|Stop|
|[3]|Jogging|
|[4]|Max. speed|
|[5]|Stop and trip|

<span id="page-102"></span>

#### 6-02 Fire Mode Live Zero Timeout Function

|**Valeur par défaut :**|[0] Off|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Sélectionner la fonction de temporisation quand le mode incendie est actif. La fonction définie dans ce paramètre est activée si le signal d’entrée sur les entrées analogiques est inférieur à 50 % de la valeur basse pendant une durée définie au paramètre 6-00 Live Zero Timeout Time.

|**Option**|**Nom**|
|---|---|
|[0]*|Off|
|[1]|Freeze output|
|[2]|Stop|
|[3]|Jogging|
|[4]|Max. speed|

## 4.8.3 6-1* Analog Input 53

Paramètres de configuration de la mise à l’échelle et des limites de l’entrée analogique 53 (borne 53).

#### 6-10 Terminal 53 Low Voltage

|**Valeur par défaut :**|0.07 V|**Type de paramètre :**|Plage (0.00–10.00 V)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|-2|
|**Type de données :**|Uint16|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Saisir la tension (V) correspondant au paramètre 6-14 Terminal 53 Low Ref./Feedb. Value. Pour activer le paramètre 6-01 Live Zero Timeout Function, régler la valeur à >1 V.

#### 6-11 Terminal 53 High Voltage

|**Valeur par défaut :**|10.00 V|**Type de paramètre :**|Plage (0.00–10.00 V)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|-2|
|**Type de données :**|Uint16|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Saisir la tension (V) correspondant à la valeur de référence haute (définie au paramètre 6-15 Terminal 53 High Ref./Feedb. Value).

#### 6-12 Terminal 53 Low Current

|**Valeur par défaut :**|4.00 mA|**Type de paramètre :**|Plage (0.00–20.00 mA)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|-2|
|**Type de données :**|Uint16|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Saisir la valeur de courant faible. Ce signal de référence correspond à la valeur de référence/retour basse définie au paramètre 6-14 Terminal 53 Low Ref./Feedb. Value. Pour activer le paramètre 6-01 Live Zero Timeout Function, régler la valeur à >2 mA.

<span id="page-103"></span>

#### 6-13 Terminal 53 High Current

|**Valeur par défaut :**|20.00 mA|**Type de paramètre :**|Plage (0.00–20.00 mA)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|-2|
|**Type de données :**|Uint16|**Changement pendant**<br>**l’exploitation :**|Vrai|

Saisir la valeur de courant haut correspondant à la valeur de référence/signal de retour haut définie au paramètre 6-15 Terminal 53 High Ref./Feedb. Value.

#### 6-14 Terminal 53 Low Ref./Feedb. Value

|**Valeur par défaut :**|0.000|**Type de paramètre :**|Plage (-4999.000–4999.000)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|-3|
|**Type de données :**|Int32|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Saisir la valeur de référence ou de signal de retour correspondant à la tension ou au courant défini du paramètre 6-10 Terminal 53 Low Voltage au paramètre 6-12 Terminal 53 Low Current.

#### 6-15 Terminal 53 High Ref./Feedb. Value

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (-4999.000–4999.000)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|-3|
|**Type de données :**|Int32|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Saisir la valeur de référence ou de signal de retour correspondant à la tension ou au courant défini du paramètre 6-11 Terminal 53 High Voltage au paramètre 6-13 Terminal 53 High Current.

#### 6-16 Terminal 53 Filter Time Constant

|**Valeur par défaut :**|0.01 s|**Type de paramètre :**|Plage (0.01–10.00 s)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|-2|
|**Type de données :**|Uint16|**Changement pendant**<br>**l’exploitation :**|Vrai|

Saisir la constante de temps. Constante de temps du filtre passe-bas digital de 1er ordre pour la suppression du bruit électrique sur la borne 53. Une valeur élevée améliore l’atténuation mais accroît le retard via le filtre.

#### 6-19 Terminal 53 mode

|**Valeur par défaut :**|[1] Voltage mode|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Sélectionner si la borne 53 est utilisée pour l’entrée de courant ou de tension.

<span id="page-104"></span>

|**Option**<br>**Nom**|
|---|
|[0]<br>Current mode|
|[1]*<br>Voltage mode|

## 4.8.4 6-2* Analog Input 54

Paramètres de configuration de la mise à l’échelle et des limites de l’entrée analogique 54 (borne 54).

#### 6-20 Terminal 54 Low Voltage

|**Valeur par défaut :**|0.07 V|**Type de paramètre :**|Plage (0.00–10.00 V)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|-2|
|**Type de données :**|Uint16|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Saisir la tension (V) correspondant au paramètre 6-24 Terminal 54 Low Ref./Feedb. Value. Pour activer le paramètre 6-01 Live Zero Timeout Function, régler la valeur à >1 V.

#### 6-21 Terminal 54 High Voltage

|**Valeur par défaut :**|10.00 V|**Type de paramètre :**|Plage (0.00–10.00 V)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|-2|
|**Type de données :**|Uint16|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Saisir la tension (V) correspondant à la valeur de référence haute (définie au paramètre 6-25 Terminal 54 High Ref./Feedb. Value).

#### 6-22 Terminal 54 Low Current

|**Valeur par défaut :**|4.00 mA|**Type de paramètre :**|Plage (0.00–20.00 mA)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|-2|
|**Type de données :**|Uint16|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Saisir la valeur de courant faible. Ce signal de référence correspond à la valeur de référence/retour basse définie au paramètre 6-24 Terminal 54 Low Ref./Feedb. Value. Pour activer le paramètre 6-01 Live Zero Timeout Function, régler la valeur à >2 mA.

#### 6-23 Terminal 54 High Current

|**Valeur par défaut :**|20.00 mA|**Type de paramètre :**|Plage (0.00–20.00 mA)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|-2|
|**Type de données :**|Uint16|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Saisir la valeur de courant haut correspondant à la valeur de référence/signal de retour haut définie au paramètre 6-25 Terminal 54 High Ref./Feedb. Value.

#### 6-24 Terminal 54 Low Ref./Feedb. Value

|**Valeur par défaut :**|0.000|**Type de paramètre :**|Plage (-4999.000–4999.000)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|-3|

<span id="page-105"></span>

|**Type de données :**|Int32|**Changement pendant**<br>**l’exploitation :**|Vrai|
|---|---|---|---|

Saisir la valeur de référence ou de signal de retour correspondant à la tension ou au courant défini du paramètre 6-20 Terminal 54 Low Voltage au paramètre 6-22 Terminal 54 Low Current.

#### 6-25 Terminal 54 High Ref./Feedb. Value

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (-4999.000–4999.000)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|-3|
|**Type de données :**|Int32|**Changement pendant**<br>**l’exploitation :**|Vrai|

Saisir la valeur de référence ou de signal de retour correspondant à la tension ou au courant défini du paramètre 6-21 Terminal 53 High Voltage au paramètre 6-23 Terminal 53 High Current.

#### 6-26 Terminal 54 Filter Time Constant

|**Valeur par défaut :**|0.01 s|**Type de paramètre :**|Plage (0.01–10.00 s)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|-2|
|**Type de données :**|Uint16|**Changement pendant**<br>**l’exploitation :**|Vrai|

Saisir la constante de temps de filtrage. Constante de temps du filtre passe-bas digital de 1er ordre pour la suppression du bruit électrique sur la borne 54. Une valeur élevée améliore l’atténuation mais accroît le retard via le filtre.

#### 6-29 Terminal 54 Mode

|**Valeur par défaut :**|[1] Voltage mode|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**<br>**l’exploitation :**|Vrai|

Sélectionner si la borne 54 est utilisée pour l’entrée de courant ou de tension.

|**Option**<br>**Nom**|
|---|
|[0]<br>Current mode|
|[1]*<br>Voltage mode|

## 4.8.5 6-7* Analog/Digital Output 45

Paramètres de configuration de la mise à l’échelle et des limites de sortie analogique/digitale de la borne 45. Les sorties analogiques sont des sorties de courant : 0/4-20 mA. La résolution sur la sortie analogique est de 12 bits. Les bornes de sortie analogique peuvent être réglées en tant que sortie digitale.

#### 6-70 Terminal 45 Mode

|**Valeur par défaut :**|[0] 0-20 mA|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**|Vrai|
|||**l’exploitation :**||

![](../_img/p0105-16.png){width=703px}

<span id="page-106"></span>

Régler la borne 45 comme une sortie analogique ou digitale.

|**Option**<br>**Nom**|
|---|
|[0]*<br>0-20 mA|
|[1]<br>4-20 mA|
|[2]<br>Digital Output|

![](../_img/p0106-03.png){width=364px}

#### 6-71 Terminal 45 Analog Output

|**Valeur par défaut :**|[0] No operation|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Sélectionner la fonction de la borne 45 comme sortie de courant analogique. Voir également le paramètre 6-70 Terminal 45 Mode.

|**Option**<br>**Nom**|
|---|
|[0]*<br>No operation|
|[100]<br>Output frequency|
|[101]<br>Reference|
|[102]<br>Feedback|
|[103]<br>Motor Current|
|[106]<br>Power|
|[107]<br>Speed|
|[139]<br>Bus Control|
|[254]<br>DC Link Voltage|

![](../_img/p0106-08.png){width=364px}

#### 6-72 Terminal 45 Digital Output

|**Valeur par défaut :**|[0] No operation|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Sélectionner la fonction de la borne 45 comme sortie de courant digitale. Voir également le paramètre 6-70 Terminal 45 Mode. Voir le paramètre 5-40 Function Relay pour obtenir une description des options.

|**Option**|**Nom**|
|---|---|
|[0]*|No operation|
|[1]|Control ready|
|[2]|Drive ready|
|[3]|Drive ready/remote control|
|[4]|Standby/no warning|
|[5]|Drive running|
|[6]|Running/no warning|

![](../_img/p0106-13.png){width=703px}

<span id="page-107"></span>

|**Option**|**Nom**|
|---|---|
|[7]|Run in range/no warning|
|[8]|Run on ref/no warning|
|[9]|Alarm|
|[10]|Alarm or warning|
|[12]|Out of current range|
|[13]|Below current, low|
|[14]|Above current, high|
|[16]|Below speed, low|
|[17]|Above speed, high|
|[19]|Below feedback, low|
|[20]|Above feedback, high|
|[21]|Thermal warning|
|[22]|Ready, no thermal warning|
|[23]|Remote, ready, no thermal warning|
|[24]|Ready, voltage OK|
|[25]|Reverse|
|[26]|Bus OK|
|[35]|External interlock|
|[36]|Control word bit 11|
|[37]|Control word bit 12|
|[41]|Below reference, low|
|[42]|Above ref, high|
|[45]|Bus control|
|[60]|Comparator 0|
|[61]|Comparator 1|
|[62]|Comparator 2|
|[63]|Comparator 3|
|[64]|Comparator 4|
|[65]|Comparator 5|
|[70]|Logic rule 0|
|[71]|Logic rule 1|
|[72]|Logic rule 2|
|[73]|Logic rule 3|
|[74]|Logic rule 4|
|[75]|Logic rule 5|
|[80]|SL digital output A|
|[81]|SL digital output B|

<span id="page-108"></span>

|**Option**|**Nom**|
|---|---|
|[82]|SL digital output C|
|[83]|SL digital output D|
|[97]|Check valve monitor|
|[160]|No alarm|
|[161]|Running reverse|
|[165]|Local ref. active|
|[166]|Remote ref. active|
|[167]|Start command activ|
|[168]|Drive in hand mode|
|[169]|Drive in auto mode|
|[188]|AHF capacitor connect|
|[190]|No-flow|
|[191]|Dry pump|
|[192]|End of curve|
|[193]|Sleep mode|
|[194]|Broken belt function|
|[196]|Fire mode|
|[198]|Drive bypass|

#### 6-73 Terminal 45 Output Min Scale

|**Valeur par défaut :**|0.00%|**Type de paramètre :**|Plage (0.00–200.00%)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|-2|
|**Type de données :**|Uint16|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Mettre à l’échelle la valeur minimale de sortie (0 ou 4 mA) du signal analogique à la borne 45. Régler la valeur de façon à ce qu’elle corresponde au pourcentage de la plage entière des variables sélectionnées dans le paramètre 6-71 Terminal 45 Analog Output.

#### 6-74 Terminal 45 Output Max Scale

|**Valeur par défaut :**|100.00%|**Type de paramètre :**|Plage (0.00–200.00%)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|-2|
|**Type de données :**|Uint16|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Mettre à l’échelle la valeur maximale de sortie (20 mA) du signal analogique à la borne 45. Régler la valeur de façon à ce qu’elle corresponde au pourcentage de la plage entière des variables sélectionnées dans le paramètre 6-71 Terminal 45 Analog Output.

#### 6-76 Terminal 45 Output Bus Control

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0–16384)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|0|

<span id="page-109"></span>

|**Type de données :**<br>Uint16|**Changement pendant**<br>**l’exploitation :**|Vrai|
|---|---|---|

Maintient le niveau de la sortie analogique si contrôlée par le bus.

## 4.8.6 6-9* Analog/Digital Output 42

Paramètres de configuration des limites pour la sortie analogique/digitale à la borne 42. Les sorties analogiques sont des sorties de courant : 0/4-20 mA. La résolution sur les sorties analogiques est de 12 bits. Les bornes de sortie analogique peuvent être réglées en tant que sortie digitale.

#### 6-90 Terminal 42 Mode

|**Valeur par défaut :**|[0] 0-20 mA|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**|Vrai|
|||**l’exploitation :**||

![](../_img/p0109-07.png){width=366px}

Régler la borne 45 comme une sortie analogique ou digitale.

|**Option**|**Nom**|
|---|---|
|[0]*|0-20 mA|
|[1]|4-20 mA|
|[2]|Digital output|

![](../_img/p0109-10.png){width=364px}

#### 6-91 Terminal 42 Analog Output

|**Valeur par défaut :**|[0] No operation|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**<br>**l’exploitation :**|Vrai|

Sélectionner la fonction de la borne 42 comme sortie de courant analogique. Voir également le paramètre 6-90 Terminal 42 Mode.

|**Option**<br>**Nom**|
|---|
|[0]*<br>No operation|
|[100]<br>Output frequency|
|[101]<br>Reference|
|[102]<br>Feedback|
|[103]<br>Motor Current|
|[106]<br>Power|
|[107]<br>Speed|
|[139]<br>Bus control|
|[184]<br>Mirror AI53 mA|
|[185]<br>Mirror AI54 mA|
|[254]<br>DC link voltage|

<span id="page-110"></span>

#### 6-92 Terminal 42 Digital Output

|**Valeur par défaut :**|[0] No operation|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Sélectionner la fonction de la borne 42 comme sortie de courant digitale. Voir également le paramètre 6-90 Terminal 42 Mode. Voir le paramètre 5-40 Function Relay pour obtenir une description des options.

|**Option**|**Nom**|
|---|---|
|[0]*|No operation|
|[1]|Control ready|
|[2]|Drive ready|
|[3]|Drive ready/remote control|
|[4]|Standby/no warning|
|[5]|Drive running|
|[6]|Running/no warning|
|[7]|Run in range/no warning|
|[8]|Run on ref/no warning|
|[9]|Alarm|
|[10]|Alarm or warning|
|[12]|Out of current range|
|[13]|Below current, low|
|[14]|Above current, high|
|[16]|Below speed, low|
|[17]|Above speed, high|
|[19]|Below feedback, low|
|[20]|Above feedback, high|
|[21]|Thermal warning|
|[22]|Ready, no thermal warning|
|[23]|Remote, ready, no thermal warning|
|[24]|Ready, voltage OK|
|[25]|Reverse|
|[26]|Bus OK|
|[35]|External interlock|
|[36]|Control word bit 11|
|[37]|Control word bit 12|
|[41]|Below reference, low|
|[42]|Above ref, high|
|[45]|Bus control|

![](../_img/p0110-05.png){width=703px}

<span id="page-111"></span>

|**Option**|**Nom**||
|---|---|---|
|[60]|Comparator 0||
|[61]|Comparator 1||
|[62]|Comparator 2||
|[63]|Comparator 3||
|[64]|Comparator 4||
|[65]|Comparator 5||
|[70]|Logic rule 0||
|[71]|Logic rule 1||
|[72]|Logic rule 2||
|[73]|Logic rule 3||
|[74]|Logic rule 4||
|[75]|Logic rule 5||
|[80]|SL digital output A||
|[81]|SL digital output B||
|[82]|SL digital output C||
|[83]|SL digital output D||
|[97]|Check valve monitor||
|[160]|No alarm||
|[161]|Running reverse||
|[165]|Local ref. active||
|[166]|Remote ref. active||
|[167]|Start command activ||
|[168]|Drive in hand mode||
|[169]|Drive in auto mode||
|[188]|AHF capacitor connect||
|[190]|No-flow||
|[191]|Dry pump||
|[192]|End of curve||
|[193]|Sleep mode||
|[194]|Broken belt function||
|[196]|Fire mode||
|[198]|Drive bypass||
|**6-93 Terminal 42 Output Min Scale**|||
|**Valeur par défaut :**<br>0.00%|**Type de paramètre :**|Plage (0.00–200.00%)|
|**Process :**<br>Tous les process|**Indice de conversion :**|-2|

<span id="page-112"></span>

|**Type de données :**<br>Uint16|**Changement pendant**|Vrai|
|---|---|---|
||**l’exploitation :**||

Mettre à l’échelle la valeur minimale de sortie (0 ou 4 mA) du signal analogique à la borne 42. Régler la valeur de façon à ce qu’elle corresponde au pourcentage de la plage entière des variables sélectionnées dans le paramètre 6-91 Terminal 42 Analog Output.

#### 6-94 Terminal 42 Output Max Scale

|**Valeur par défaut :**|100.00%|**Type de paramètre :**|Plage (0.00–200.00%)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|-2|
|**Type de données :**|Uint16|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Mettre à l’échelle la valeur maximale de sortie (20 mA) du signal analogique à la borne 42. Régler la valeur de façon à ce qu’elle corresponde au pourcentage de la plage entière des variables sélectionnées dans le paramètre 6-91 Terminal 42 Analog Output.

#### 6-96 Terminal 42 Output Bus Control

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0–16384)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|0|
|**Type de données :**|Uint16|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Maintient le niveau de la sortie analogique si contrôlée par le bus.

#### 6-98 Drive Type

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0–0)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|0|
|**Type de données :**|Uint8|**Changement pendant**|False|
|||**l’exploitation :**||
