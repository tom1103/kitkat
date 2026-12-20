# 6.20.4 20-3* Conv. ret. avancée

Dans les applications de compresseur de climatisation, il est souvent utile de contrôler le système basé sur la température du réfrigérant. Cependant, la mesure directe de sa pression se révèle plus pratique. Ce groupe de paramètres permet au contrôleur du PID du variateur de convertir les mesures de pression du réfrigérant en valeurs de température.

### 20-30 Agent réfrigérant

|Valeur par défaut :|[0] R22|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Sélectionner le réfrigérant utilisé dans l’application de compresseur. Ce paramètre doit être spécifié correctement pour que la conversion de la pression en température soit précise. Si le réfrigérant utilisé n’est pas répertorié dans les options [0] à [6], sélectionner [7] Déf. par utilis. Utiliser ensuite le paramètre 20-31 Réfrigérant déf. par utilis. A1, le paramètre 20-32 Réfrigérant déf. par utilis. A2et le paramètre 20-33 Réfrigérant déf. par utilis. A3 pour obtenir A1, A2 et A3 pour la formule ci-dessous :

![](../../_img/p0457-16.png){width=696px}

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|R22||
|[1]|R134a||

![](../../_img/p0457-18.png){width=720px}

<span id="page-458"></span>

- **Option Nom Description** [2] R404A [3] R407C [4] R410A [5] R502 [6] R744 [7] User defined [8] 23 [9] R500 [10] R503 [11] R114 [12] R142b [14] R32 [15] R227 [16] R401A [17] R507 [18] R12 [19] R12 [20] R717 [21] R407A [22] R407B [23] R13 [24] R170 [25] R290 [26] R600 [27] R600a [28] R13b1 [29] R1270 [30] R417A [31] R422A [32] R413A [33] Isceon 29 [34] R427A [35] R438A [36] R513A/OpteonXP10 [37] R407F [38] R1234ze [39] R1234yf

<span id="page-459"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[40]|R448A||
|[41]|R449A||
|[42]|R452A||
|[43]|R450A||
|[44]|R452B||
|[45]|R454B||
|[46]|R1233zdE||
|[47]|R1234zeZ||
|[48]|R449B||
|[49]|R407H||
|[50]|R454A||
|[51]|R454C||
|[52]|R455A||
|[53]|R516A||
|[54]|R469A||

### 20-31 Réfrigérant déf. par utilis. A1

|Valeur par défaut :|10|Type de paramètre :|Plage, 8 à 13|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-4|
|Type de données :|Uint32|Changement pendant<br>l’exploitation :|Vrai|

Utiliser ce paramètre pour saisir la valeur du coefficient A1 lorsque le paramètre 20-30 Agent réfrigérant est défini sur [7] Déf. par utilis.

### 20-32 Réfrigérant déf. par utilis. A2

|Valeur par défaut :|-2250|Type de paramètre :|Plage, -3000 à -1500|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Int32|Changement pendant|Vrai|
|||l’exploitation :||

Utiliser ce paramètre pour saisir la valeur du coefficient A2 lorsque le paramètre 20-30 Agent réfrigérant est défini sur [7] Déf. par utilis.

### 20-33 Réfrigérant déf. par utilis. A3

|Valeur par défaut :|250|Type de paramètre :|Plage, -200 à 300|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-3|
|Type de données :|Uint32|Changement pendant|Vrai|
|||l’exploitation :||

Utiliser ce paramètre pour saisir la valeur du coefficient A3 lorsque le paramètre 20-30 Agent réfrigérant est défini sur [7] Déf. par utilis.

<span id="page-460"></span>

20-34 Surface conduit 1 [m<sup>2</sup> ]

|Valeur par défaut :|0,500 m<sup>2</sup>|Type de paramètre :|Plage, 0 à 10 m<sup>2</sup>|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-3|
|Type de données :|Uint32|Changement pendant|Vrai|
|||l’exploitation :||

Utilisé pour définir la surface des conduites d’air liées à la conversion du retour pression/vitesse à débit. L’unité (m<sup>2</sup> ) est déterminée par le réglage du paramètre 0-03 Réglages régionaux. Ventilateur 1 est utilisé avec le retour 1. Pour un contrôle de la différence de débit, régler le paramètre 20-20 Fonction de retour sur [1] Différence pour contrôler le débit du ventilateur 1-débit ventilateur 2.

### 20-35 Surface conduit 1 [in<sup>2</sup> ]

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 1 à 15500 in<sup>2</sup>|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint32|Changement pendant<br>l’exploitation :|Vrai|

Utilisé pour définir la surface des conduites d’air liées à la conversion du retour pression/vitesse à débit. L’unité (in<sup>2</sup> ) est déterminée par le réglage du paramètre 0-03 Réglages régionaux. Ventilateur 1 est utilisé avec le retour 1. Pour un contrôle de la différence de débit, régler le paramètre 20-20 Fonction de retour sur [1] Différence pour contrôler le débit du ventilateur 1-débit ventilateur 2.

20-36 Surface conduit 2 [m<sup>2</sup> ]

|Valeur par défaut :|0,500 m<sup>2</sup>|Type de paramètre :|Plage, 0 à 10 m<sup>2</sup>|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-3|
|Type de données :|Uint32|Changement pendant|Vrai|
|||l’exploitation :||

Utilisé pour définir la surface des conduites d’air liées à la conversion du retour pression/vitesse à débit. L’unité (m<sup>2</sup> ) est déterminée par le réglage du paramètre 0-03 Réglages régionaux. Ventilateur 2 est utilisé avec le retour 2. Pour un contrôle de la différence de débit, régler le paramètre 20-20 Fonction de retour sur [1] Différence pour contrôler le débit du ventilateur 1-débit ventilateur 2.

20-37 Surface conduit 2 [in<sup>2</sup> ]

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 1 à 15500 in<sup>2</sup>|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint32|Changement pendant<br>l’exploitation :|Vrai|

Utilisé pour définir la surface des conduites d’air liées à la conversion du retour pression/vitesse à débit. L’unité (in<sup>2</sup> ) est déterminée par le réglage du paramètre 0-03 Réglages régionaux. Ventilateur 2 est utilisé avec le retour 2. Pour un contrôle de la différence de débit, régler le paramètre 20-20 Fonction de retour sur [1] Différence pour contrôler le débit du ventilateur 1-débit ventilateur 2.

### 20-38 Facteur densité air [%]

|Valeur par défaut :|100 %|Type de paramètre :|Plage, 50 à 150 %|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|

<span id="page-461"></span>

|Type de données :|Uint32|Changement pendant|Vrai|
|---|---|---|---|
|||l’exploitation :||

Régler le facteur de densité de l’air pour la conversion de pression à débit en % relatif de la densité de l’air au niveau de la mer à 20 °C (68 °F) (100 % ~ 1 200 kg/m<sup>3</sup> (75 lb/pi<sup>3</sup> )).
