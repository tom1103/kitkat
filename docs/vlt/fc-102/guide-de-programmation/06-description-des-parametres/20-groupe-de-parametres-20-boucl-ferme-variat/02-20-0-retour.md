# 6.20.2 20-0* Retour

Ce groupe de paramètres permet de configurer le signal de retour du contrôleur de boucle fermée du PID du variateur. Que le variateur se trouve en mode boucle fermée ou boucle ouverte, les signaux de retour peuvent également être affichés sur le variateur, utilisés pour contrôler une sortie analogique du variateur et transmis sur plusieurs protocoles de communication série.

![](../../_img/p0439-03.png){width=682px}

**Illustration 79: Schéma fonctionnel illustrant le traitement du signal de retour**

### 20-00 Source retour 1

|Valeur par défaut :|[2] Entrée ANA 54|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

**REMARQUE**

Si le signal de retour n’est pas utilisé, régler sa source sur [0] Pas de fonction. Le paramètre 20-20 Fonction de retour détermine comment le contrôleur du PID utilise les 3 retours possibles.

Il est possible d’utiliser jusqu’à trois signaux de retour différents pour fournir le signal au contrôleur du PID du variateur. Ce paramètre définit l’entrée à utiliser comme source du premier signal de retour. Les entrées analogiques X30/11 et X30/12 font référence aux entrées du VLT® General Purpose I/O MCB 101.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Pas de fonction|Utiliser cette sélection si le retour n’est pas utilisé.|
|[1]|Entrée ANA 53||
|[2]*|Entrée ANA 54||
|[3]|Entrée impulsions 29||
|[4]|Entrée impulsions 33||

![](../../_img/p0439-11.png){width=720px}

<span id="page-440"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[7]|Entrée ANA X30/11||
|[8]|Entrée ANA X30/12||
|[9]|Entrée ANA X42/1||
|[10]|Entrée ANA X42/3||
|[11]|Entrée ANA X42/5||
|[15]|Entrée ANA X48/2||
|[16]|Entrée ANA X49/1||
|[17]|Entrée ANA X49/3||
|[18]|Entrée ANA X49/5||
|[19]|Pressure 3||
|[20]|Pressure 4||
|[21]|Pressure 1||
|[22]|Pressure 2||
|[99]|Normal feedback||
|[100]|Retour du bus 1||
|[101]|Retour du bus 2||
|[102]|Retour bus 3||
|[104]|Sensorless flow|Nécessite une configuration à l’aide du VLT® Motion Control Tool<br>MCT 10 avec module sans capteur.|
|[105]|Sensorless pressure|Nécessite une configuration à l’aide du VLT® Motion Control Tool<br>MCT 10 avec module sans capteur.|
|[110]|Air Pres. to Flow||

### 20-01 Conversion retour 1

|Valeur par défaut :|[0] Linéaire|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :|Faux|

Ce paramètre permet d’appliquer une fonction de conversion à Retour 1.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Linéaire|Pas d’effet sur le signal de retour.|
|[1]|Racine carrée|Généralement utilisée lorsqu’un capteur de pression fournit un|
|||signal de retour de débit.|

<span id="page-441"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[2]|Pression à température|Utilisée dans les applications de compresseurs pour fournir un<br>signal de retour de température via un capteur de pression. La<br>température du réfrigérant est calculée à l’aide de la formule<br>suivante :|
|||où A1, A2 et A3 sont des constantes spécifiques au réfrigérant.<br>Sélectionner le réfrigérant auparamètre 20-30 Agent réfrigérant.<br>Lesparamètres 20-21 Consigne 1à20-23 Consigne 3permettent<br>de saisir les valeurs A1, A2 et A3 pour un réfrigérant non répertorié<br>dans leparamètre 20-30 Agent réfrigérant.|
|[3]|Pression en débit|Utilisée dans les applications où le débit d’air dans un conduit doit<br>être contrôlé. Le signal de retour est représenté par une mesure de<br>pression dynamique (tube de Pitot).|
|||Voir également lesparamètres 20-34 Surface conduit 1 [m2]à<br>20-38 Facteur densité air [%]pour le réglage de la surface de<br>conduit et de la densité d’air.|
|[4]|Vitesse en débit|Utilisée dans les applications où le débit d’air dans un conduit doit<br>être contrôlé. Le signal de retour est représenté par une mesure de<br>la vitesse de l’air.<br>Débit = surface de conduit x vitesse d’air<br>Voir également leparamètre 20-34 Surface conduit 1 [m2]au<br>paramètre 20-37 Surface conduit 2 [in2]pour le réglage de la<br>surface de conduit.|
|20-02 Unité source|retour 1||
|Valeur par défaut :|–|Type de paramètre :<br>Option|
|Process :|Tous les process|Indice de conversion :<br>–|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :<br>Vrai|

**REMARQUE**

Ce paramètre n’est disponible qu’en cas d’utilisation de la conversion du retour Pression à température. Si l’option [0] Linéaire est sélectionnée au paramètre 20-01 Conversion retour 1, le réglage d’une option quelconque au paramètre 20-02 Unité source retour 1 n’a pas d’importance, puisque la conversion est de 1 à 1.

Ce paramètre détermine l’unité utilisée pour cette source du retour avant application de la conversion du signal de retour du paramètre 20-01 Conversion retour 1. Cette unité n’est pas utilisée par le contrôleur du PID.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Aucun||
|[1]|%||
|[5]|PPM||

![](../../_img/p0441-06.png){width=720px}

<span id="page-442"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[10]|1/min||
|[11]|tr/min||
|[12]|Imp/s||
|[20]|l/s||
|[21]|l/min||
|[22]|l/h||
|[23]|m<sup>3</sup>/s||
|[24]|m<sup>3</sup>/min||
|[25]|m<sup>3</sup>/h||
|[30]|kg/s||
|[31]|kg/min||
|[32]|kg/h||
|[33]|t/min||
|[34]|t/h||
|[40]|m/s||
|[41]|m/min||
|[45]|m||
|[60]|°C||
|[70]|mbar||
|[71]|bar||
|[72]|Pa||
|[73]|kPa||
|[74]|m WG||
|[75]|mm Hg||
|[80]|kW||
|[120]|GPM||
|[121]|gal/s||
|[122]|gal/min||
|[123]|gal/h||
|[124]|CFM||
|[125]|ft<sup>3</sup>/s||
|[126]|ft<sup>3</sup>/min||
|[127]|ft<sup>3</sup>/h||
|[130]|lb/s||
|[131]|lb/min||
|[132]|lb/h||

![](../../_img/p0442-02.png){width=701px}

<span id="page-443"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[140]|pi/s||
|[141]|pi/min||
|[145]|pi||
|[160]|°F||
|[170]|psi||
|[171]|lb/po<sup>2</sup>||
|[172]|po WG||
|[173]|pi WG||
|[174]|po Hg||
|[180]|CV||

### 20-03 Source retour 2

|Valeur par défaut :|[0] Pas de fonction|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

**REMARQUE**

Si le signal de retour n’est pas utilisé, régler sa source sur [0] Pas de fonction. Le paramètre 20-20 Fonction de retour détermine comment le contrôleur du PID utilise les 3 retours possibles.

Il est possible d’utiliser jusqu’à trois signaux de retour différents pour fournir le signal au contrôleur du PID du variateur. Ce paramètre définit l’entrée à utiliser comme source du deuxième signal de retour. Les entrées analogiques X30/11 et X30/12 font référence aux entrées du VLT® General Purpose I/O MCB 101.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Pas de fonction|Utiliser cette sélection si le retour n’est pas utilisé.|
|[1]|Entrée ANA 53||
|[2]|Entrée ANA 54||
|[3]|Entrée impulsions 29||
|[4]|Entrée impulsions 33||
|[7]|Entrée ANA X30/11||
|[8]|Entrée ANA X30/12||
|[9]|Entrée ANA X42/1||
|[10]|Entrée ANA X42/3||
|[11]|Entrée ANA X42/5||
|[15]|Entrée ANA X48/2||
|[16]|Entrée ANA X49/1||
|[17]|Entrée ANA X49/3||

![](../../_img/p0443-08.png){width=720px}

<span id="page-444"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[18]|Entrée ANA X49/5||
|[19]|Pressure 3||
|[20]|Pressure 4||
|[21]|Pressure 1||
|[22]|Pressure 2||
|[99]|Normal feedback||
|[100]|Retour du bus 1||
|[101]|Retour du bus 2||
|[102]|Retour bus 3||
|[104]|Sensorless flow|Nécessite une configuration à l’aide du VLT® Motion Control Tool<br>MCT 10 avec module sans capteur.|
|[105]|Sensorless pressure|Nécessite une configuration à l’aide du VLT® Motion Control Tool<br>MCT 10 avec module sans capteur.|
|[110]<br>0-04 Conversion re|Air Pres. to Flow<br>tour 2||
|Valeur par défaut :|[0] Linéaire|Type de paramètre :<br>Option|
|Process :|Tous les process|Indice de conversion :<br>–|
|Type de données :|Uint8|Changement pendant<br>Faux|
|||l’exploitation :|

### 20-04 Conversion retour 2

Ce paramètre permet d’appliquer une fonction de conversion au retour 2.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Linéaire|Pas d’effet sur le signal de retour.|
|[1]|Racine carrée|Généralement utilisée lorsqu’un capteur de pression fournit un<br>signal de retour de débit.|
|[2]|Pression à température|Utilisée dans les applications de compresseurs pour fournir un<br>signal de retour de température via un capteur de pression. La<br>température du réfrigérant est calculée à l’aide de la formule<br>suivante :|
|||où A1, A2 et A3 sont des constantes spécifiques au réfrigérant.<br>Sélectionner le réfrigérant auparamètre 20-30 Agent réfrigérant.<br>Lesparamètres 20-21 Consigne 1à20-23 Consigne 3permettent<br>de saisir les valeurs A1, A2 et A3 pour un réfrigérant non répertorié<br>dans leparamètre 20-30 Agent réfrigérant.|

<span id="page-445"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[3]|Pression en débit|Utilisée dans les applications où le débit d’air dans un conduit doit<br>être contrôlé. Le signal de retour est représenté par une mesure de<br>pression dynamique (tube de Pitot).|
|||Voir également lesparamètres 20-34 Surface conduit 1 [m2]à<br>20-38 Facteur densité air [%]pour le réglage de la surface de<br>conduit et de la densité d’air.|
|[4]|Vitesse en débit|Utilisée dans les applications où le débit d’air dans un conduit doit<br>être contrôlé. Le signal de retour est représenté par une mesure de<br>la vitesse de l’air.|
|||Débit = surface de conduit x vitesse d’air|
|||Voir également leparamètre 20-34 Surface conduit 1 [m2]au<br>paramètre 20-37 Surface conduit 2 [in2]pour le réglage de la<br>surface de conduit.|

### 20-05 Unité source retour 2

|Valeur par défaut :|–|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

**REMARQUE**

Ce paramètre n’est disponible qu’en cas d’utilisation de la conversion du retour Pression à température. Si l’option [0] Linéaire est sélectionnée au paramètre 20-04 Conversion retour 2, le réglage d’une option quelconque dans le paramètre 20-05 Unité source retour 2 n’a pas d’importance, puisque la conversion est de 1 à 1.

Ce paramètre détermine l’unité utilisée pour cette source du retour avant application de la conversion du signal de retour du paramètre 20-04 Conversion retour 2. Cette unité n’est pas utilisée par le contrôleur du PID.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Aucun||
|[1]|%||
|[5]|PPM||
|[10]|1/min||
|[11]|tr/min||
|[12]|Imp/s||
|[20]|l/s||
|[21]|l/min||
|[22]|l/h||
|[23]|m<sup>3</sup>/s||
|[24]|m<sup>3</sup>/min||

![](../../_img/p0445-08.png){width=720px}

<span id="page-446"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[25]|m<sup>3</sup>/h||
|[30]|kg/s||
|[31]|kg/min||
|[32]|kg/h||
|[33]|t/min||
|[34]|t/h||
|[40]|m/s||
|[41]|m/min||
|[45]|m||
|[60]|°C||
|[70]|mbar||
|[71]|bar||
|[72]|Pa||
|[73]|kPa||
|[74]|m WG||
|[75]|mm Hg||
|[80]|kW||
|[120]|GPM||
|[121]|gal/s||
|[122]|gal/min||
|[123]|gal/h||
|[124]|CFM||
|[125]|ft<sup>3</sup>/s||
|[126]|ft<sup>3</sup>/min||
|[127]|ft<sup>3</sup>/h||
|[130]|lb/s||
|[131]|lb/min||
|[132]|lb/h||
|[140]|pi/s||
|[141]|pi/min||
|[145]|pi||
|[160]|°F||
|[170]|psi||
|[171]|lb/po<sup>2</sup>||
|[172]|po WG||
|[173]|pi WG||

![](../../_img/p0446-02.png){width=701px}

<span id="page-447"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[174]|po Hg||
|[180]|CV||

### 20-06 Source retour 3

|Valeur par défaut :|[0] Pas de fonction|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

**REMARQUE**

Si le signal de retour n’est pas utilisé, régler sa source sur [0] Pas de fonction. Le paramètre 20-20 Fonction de retour détermine comment le contrôleur du PID utilise les 3 retours possibles.

Il est possible d’utiliser jusqu’à trois signaux de retour différents pour fournir le signal au contrôleur du PID du variateur. Ce paramètre définit l’entrée à utiliser comme source du troisième signal de retour. Les entrées analogiques X30/11 et X30/12 font référence aux entrées du VLT® General Purpose I/O MCB 101.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Pas de fonction|Utiliser cette sélection si le retour n’est pas utilisé.|
|[1]|Entrée ANA 53||
|[2]|Entrée ANA 54||
|[3]|Entrée impulsions 29||
|[4]|Entrée impulsions 33||
|[7]|Entrée ANA X30/11||
|[8]|Entrée ANA X30/12||
|[9]|Entrée ANA X42/1||
|[10]|Entrée ANA X42/3||
|[11]|Entrée ANA X42/5||
|[15]|Entrée ANA X48/2||
|[16]|Entrée ANA X49/1||
|[17]|Entrée ANA X49/3||
|[18]|Entrée ANA X49/5||
|[19]|Pressure 3||
|[20]|Pressure 4||
|[21]|Pressure 1||
|[22]|Pressure 2||
|[99]|Normal feedback||
|[100]|Retour du bus 1||
|[101]|Retour du bus 2||

![](../../_img/p0447-08.png){width=720px}

<span id="page-448"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[102]|Retour bus 3||
|[104]|Sensorless flow|Nécessite une configuration à l’aide du VLT® Motion Control Tool<br>MCT 10 avec module sans capteur.|
|[105]|Sensorless pressure|Nécessite une configuration à l’aide du VLT® Motion Control Tool<br>MCT 10 avec module sans capteur.|
|[110]<br>0-07 Conversion re|Air Pres. to Flow<br>tour 3||
|Valeur par défaut :|[0] Linéaire|Type de paramètre :<br>Option|
|Process :|Tous les process|Indice de conversion :<br>–|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :<br>Faux|

20-07 Conversion retour 3

Ce paramètre permet d’appliquer une fonction de conversion au retour 3.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Linéaire|Pas d’effet sur le signal de retour.|
|[1]|Racine carrée|Généralement utilisée lorsqu’un capteur de pression fournit un<br>signal de retour de débit.|
|[2]|Pression à température|Utilisée dans les applications de compresseurs pour fournir un<br>signal de retour de température via un capteur de pression. La<br>température du réfrigérant est calculée à l’aide de la formule<br>suivante :|
|||où A1, A2 et A3 sont des constantes spécifiques au réfrigérant.<br>Sélectionner le réfrigérant auparamètre 20-30 Agent réfrigérant.<br>Lesparamètres 20-21 Consigne 1à20-23 Consigne 3permettent<br>de saisir les valeurs A1, A2 et A3 pour un réfrigérant non répertorié<br>dans leparamètre 20-30 Agent réfrigérant.|

<span id="page-449"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[3]|Pression en débit|Utilisée dans les applications où le débit d’air dans un conduit doit<br>être contrôlé. Le signal de retour est représenté par une mesure de<br>pression dynamique (tube de Pitot).|
|||Voir également lesparamètres 20-34 Surface conduit 1 [m2]à<br>20-38 Facteur densité air [%]pour le réglage de la surface de<br>conduit et de la densité d’air.|
|[4]|Vitesse en débit|Utilisée dans les applications où le débit d’air dans un conduit doit<br>être contrôlé. Le signal de retour est représenté par une mesure de<br>la vitesse de l’air.|
|||Débit = surface de conduit x vitesse d’air|
|||Voir également leparamètre 20-34 Surface conduit 1 [m2]au<br>paramètre 20-37 Surface conduit 2 [in2]pour le réglage de la<br>surface de conduit.|

### 20-08 Unité source retour 3

|Valeur par défaut :|–|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

**REMARQUE**

Ce paramètre n’est disponible qu’en cas d’utilisation de la conversion du retour Pression à température. Si l’option [0] Linéaire est sélectionnée au paramètre 20-07 Conversion retour 3, le réglage d’une option quelconque au paramètre 20-08 Unité source retour 3 n’a pas d’importance, puisque le rapport de conversion est 1:1.

Ce paramètre détermine l’unité utilisée pour cette source du retour avant application de la conversion du signal de retour du paramètre 20-07 Conversion retour 3. Cette unité n’est pas utilisée par le contrôleur du PID.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Aucun||
|[1]|%||
|[5]|PPM||
|[10]|1/min||
|[11]|tr/min||
|[12]|Imp/s||
|[20]|l/s||
|[21]|l/min||
|[22]|l/h||
|[23]|m<sup>3</sup>/s||
|[24]|m<sup>3</sup>/min||

![](../../_img/p0449-08.png){width=720px}

<span id="page-450"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[25]|m<sup>3</sup>/h||
|[30]|kg/s||
|[31]|kg/min||
|[32]|kg/h||
|[33]|t/min||
|[34]|t/h||
|[40]|m/s||
|[41]|m/min||
|[45]|m||
|[60]|°C||
|[70]|mbar||
|[71]|bar||
|[72]|Pa||
|[73]|kPa||
|[74]|m WG||
|[75]|mm Hg||
|[80]|kW||
|[120]|GPM||
|[121]|gal/s||
|[122]|gal/min||
|[123]|gal/h||
|[124]|CFM||
|[125]|ft<sup>3</sup>/s||
|[126]|ft<sup>3</sup>/min||
|[127]|ft<sup>3</sup>/h||
|[130]|lb/s||
|[131]|lb/min||
|[132]|lb/h||
|[140]|pi/s||
|[141]|pi/min||
|[145]|pi||
|[160]|°F||
|[170]|psi||
|[171]|lb/po<sup>2</sup>||
|[172]|po WG||
|[173]|pi WG||

![](../../_img/p0450-02.png){width=701px}

<span id="page-451"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[174]|po Hg||
|[180]|CV||

### 20-12 Unité référence/retour

|Valeur par défaut :|–|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Ce paramètre détermine l’unité utilisée pour les références et le retour en fonctionnement en boucle fermée.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Aucun||
|[1]|%||
|[5]|PPM||
|[10]|1/min||
|[11]|tr/min||
|[12]|Imp/s||
|[20]|l/s||
|[21]|l/min||
|[22]|l/h||
|[23]|m<sup>3</sup>/s||
|[24]|m<sup>3</sup>/min||
|[25]|m<sup>3</sup>/h||
|[30]|kg/s||
|[31]|kg/min||
|[32]|kg/h||
|[33]|t/min||
|[34]|t/h||
|[40]|m/s||
|[41]|m/min||
|[45]|m||
|[60]|°C||
|[70]|mbar||
|[71]|bar||
|[72]|Pa||
|[73]|kPa||
|[74]|m WG||

![](../../_img/p0451-06.png){width=720px}

<span id="page-452"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[75]|mm Hg||
|[80]|kW||
|[120]|GPM||
|[121]|gal/s||
|[122]|gal/min||
|[123]|gal/h||
|[124]|CFM||
|[125]|ft<sup>3</sup>/s||
|[126]|ft<sup>3</sup>/min||
|[127]|ft<sup>3</sup>/h||
|[130]|lb/s||
|[131]|lb/min||
|[132]|lb/h||
|[140]|pi/s||
|[141]|pi/min||
|[145]|pi||
|[160]|°F||
|[170]|psi||
|[171]|lb/po<sup>2</sup>||
|[172]|po WG||
|[173]|pi WG||
|[174]|po Hg||
|[180]|CV||

### 20-13 Réf./retour minimum

|Valeur par défaut :|0 ProcessCtrlUnit|Type de paramètre :|Plage, -999999,999 à<br>999999,999 ProcessCtrlUnit|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-3|
|Type de données :|Int32|Changement pendant<br>l’exploitation :|Vrai|

Saisir la valeur minimale souhaitée pour la référence distante lorsque le paramètre 1-00 Mode Config. est réglé sur [3] Boucle fermée. Les unités sont sélectionnées au paramètre 20-12 Unité référence/retour. Le retour minimal est de -200 % de la valeur définie dans le paramètre 20-13 Réf./retour minimum ou le paramètre 20-14 Réf./retour maximum, la valeur numérique la plus élevée étant retenue.

### 20-14 Réf./retour maximum

|Valeur par défaut :|100 ProcessCtrlUnit|Type de paramètre :|Plage, -999999,999 à|
|---|---|---|---|
||||999999,999 ProcessCtrlUnit|
|Process :|Tous les process|Indice de conversion :|-3|

<span id="page-453"></span>

Type de données : Int32 Changement pendant l’exploitation :

Vrai

**REMARQUE**

En cas de fonctionnement avec le paramètre 1-00 Mode Config. réglé sur [0] Boucle ouverte, utiliser le paramètre 3-03 Réf. max.

**REMARQUE**

La dynamique du contrôleur du PID dépend de la valeur définie dans ce paramètre. Voir également le paramètre 20-93 Gain proportionnel PID. Le paramètre 20-13 Réf./retour minimum et le paramètre 20-13 Réf./retour maximum déterminent également la plage de retour en cas d’utilisation du signal de retour pour la lecture d’affichage avec le paramètre 1-00 Mode Config. réglé sur [0] Boucle ouverte.

Saisir la réf. max./retour pour le fonctionnement en boucle fermée. Le réglage détermine la valeur la plus haute qu’il est possible d’obtenir en additionnant toutes les sources de référence pour un fonctionnement en boucle fermée. Le réglage détermine un retour de 100 % en boucles ouverte et fermée (plage totale de retour : -200 % à +200 %).
