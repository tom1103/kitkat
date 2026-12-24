# 4.3 Groupe de paramètres 1- Load and Motor

## 4.3.1 Présentation du groupe de paramètres 1- Load and Motor

Par. liés à la plaque signalétique du moteur, aux compensations de charge et à l’application.

## 4.3.2 1-0* General Settings

Définir si le variateur fonctionne en mode vitesse ou en mode couple et si le régulateur PID interne doit être actif ou non.

#### 1-00 Configuration Mode

|**Valeur par défaut :**|[0] Open Loop|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Sélectionner principe de ctrl d’applicat° à utiliser.

<span id="page-47"></span>

|**Option**|**Nom**|**Description**||||
|---|---|---|---|---|---|
|[0]*|Open Loop|La vitesse du moteur est déterminée par l’application d’une<br>référence de vitesse ou par le réglage de la vitesse souhaitée<br>en mode Hand on. La boucle ouverte est également utilisée<br>si le variateur fait partie d’un système de contrôle en boucle<br>fermée basé sur un régulateur PI externe fournissant un signal de<br>référence de vitesse comme sortie.||||
|[3]|Process Closed Loop|Une référence provenant du régulateur PI intégré détermine la<br>vitesse du moteur. Le régulateur PI intégré varie la vitesse du<br>moteur comme un process de contrôle en boucle fermée (par<br>exemple, pression ou débit constant). Configurer le régulateur PI<br>dans le groupe de paramètres 20-** Drive Closed Loop .|Lorsque ce paramètre est réglé sur boucle fermée, les<br>commandes Reversing et Start Reversing n’inversent pas le<br>sens du moteur.|**REMARQUE**||

#### 1-01 Motor Control Principle

|**Valeur par défaut :**|[1] VVC+|**Type de paramètre :**|||Option|
|---|---|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|||–|
|**Type de données :**|Uint8|**Changement pendant**<br>**l’exploitation :**|||False|

Sélectionner le mode U/f ou VVC+ comme principe de contrôle du moteur.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|U/f|**REMARQUE**|
|||En cas de fonctionnement U/f, les compensations de<br>charge et de glissement ne sont pas incluses.|
|||Utilisé pour les moteurs connectés en parallèle et les applications<br>moteur spéciales. Définir les réglages U/f auparamètre 1-55 U/f<br>Characteristic - Uet auparamètre 1-56 U/f Characteristic - F.|
|[1]*|VVC+|**REMARQUE**|
|||Lorsque leparamètre 1-10 Motor Constructionest réglé sur<br>les options PM activé, seule l’option VVC+ est disponible.|
|||Mode de fonctionnement normal, incluant les compensations de<br>glissement et de charge.|

#### 1-03 Torque Characteristics

|**Valeur par défaut :**|[1] Variable Torque|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**<br>**l’exploitation :**|False|

![](../_img/p0047-07.png){width=703px}

<span id="page-48"></span>

Sélectionner la caractéristique de couple. VT et AEO permettant de faire des économies d’énergie.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Compressor torque|Pour la commande de vitesse des compresseurs à vis et à spirale.<br>Fournit une tension optimisée pour une caractéristique de charge<br>de couple constant du moteur dans toute la plage s’étendant<br>jusqu’à 10 Hz.|
|[1]*|Variable Torque|Pour la commande de vitesse des pompes centrifuges et<br>des ventilateurs. À utiliser également en cas de commande<br>de plusieurs moteurs sur le même variateur (p. ex. multiples<br>ventilateurs de condenseur ou de tour de refroidissement). Fournit<br>une tension optimisée pour une caractéristique de charge au carré<br>du moteur.|
|[3]|Auto Energy Optim.|Pour une commande de vitesse avec efficacité énergétique<br>optimale des pompes centrifuges et ventilateurs, ce paramètre<br>fournit une tension optimisée pour une caractéristique de charge<br>au carré du moteur. La caractéristique d’optimisation automatique<br>de l’énergie (AEO) adapte aussi la tension à la situation exacte de<br>la charge de courant, réduisant ainsi la consommation et le bruit<br>du moteur.|

|**1-06 Clockwise Direction**|||
|---|---|---|
|**Valeur par défaut :**<br>[0] Normal|**Type de paramètre :**|Option|
|**Process :**<br>1 process|**Indice de conversion :**|–|
|**Type de données :**<br>Uint8|**Changement pendant**<br>**l’exploitation :**|False|

Ce paramètre définit le terme _sens horaire_ correspondant à la flèche de direction du LCP. Permet de changer facilement le sens de rotation de l’arbre sans intervertir les fils du moteur.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Normal|L’arbre moteur tourne dans le sens horaire lorsque le variateur est|
|||raccordé au moteur comme suit : U⇒U ; V⇒V ; et W⇒W.|
|[1]|Inverse|L’arbre moteur tourne dans le sens antihoraire lorsque le variateur|
|||est raccordé au moteur comme suit : U⇒U ; V⇒V ; et W⇒W.|

#### 1-08 Motor Control Bandwidth

|**Valeur par défaut :**|[1] Medium|**Type de paramètre :**<br>Option|
|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**<br>–|
|**Type de données :**|Uint8|**Changement pendant**<br>**l’exploitation :**<br>False|
|**Option**|**Nom**|**Description**|
|[0]|High|Convient à une réponse ultra-dynamique.|
|[1]*|Medium|Convient à un fonctionnement en état stable régulier.|
|[2]|Low|Convient à un fonctionnement en état stable régulier avec la<br>réponse dynamique la plus faible.|

<span id="page-49"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[3]|Adaptatif 1|Convient à un fonctionnement en état stable régulier avec une|
|||atténuation extra active.|
|[4]|Adaptatif 2|Solution de rechange à[3] Adaptive 1, axée sur les moteurs PM à|
|||faible inductance.|

## 4.3.3 1-1* Motor Selection

Groupe de par. pour réglage des données générales du mot. Ce groupe de paramètres ne peut pas être réglé quand le moteur est en marche.

#### 1-10 Motor Construction

|**Valeur par défaut :**|[0] Asynchron|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**<br>**l’exploitation :**|False|

Sélectionner le type de construction moteur.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Asynchron|Pour les moteurs à induction.|
|[1]|PM, non-salient SPM|Pour les moteurs à magnétisation permanente (PM) avec aimants|
|||montés en surface (non saillants). Voir leparamètre 1-14 Damping|
|||Gainauparamètre 1-17 Voltage filter time const.pour plus de|
|||détails sur l’optimisation du fonctionnement du moteur.|
|[3]|PM, salient IPM|Pour les moteurs à aimant permanent (PM) avec aimants intérieurs|
|||(saillants), avec contrôle de saturation de l’inductance.|

Les paramètres suivants sont actifs (x) en fonction du réglage du paramètre 1-10 Motor Construction.

**Tableau 10: Paramètres actifs**

|Paramètre 1-10 Motor Construction|[0] Asynchron|[1] PM, non-salient SPM|[3] PM, salient IPM|
|---|---|---|---|
|Paramètre 1-00 Configuration Mode|x|x|x|
|Paramètre 1-03 Torque Characteristics|x|||
|Paramètre 1-06 Clockwise Direction|x|x|x|
|Paramètre 1-08 Motor Control Bandwidth|x|x|x|
|Paramètre 1-14 Damping Gain||x|x|
|Paramètre 1-15 Low Speed Filter Time Const.||x|x|
|Paramètre 1-16 High Speed Filter Time Const.||x|x|
|Paramètre 1-17 Voltage filter time const.||x|x|
|Paramètre 1-20 Motor Power [kW]|x|||
|Paramètre 1-22 Motor Voltage|x|x|x|
|Paramètre 1-23 Motor Frequency|x|||
|Paramètre 1-24 Motor Current|x|x|x|
|Paramètre1-25 Motor Nominal Speed|x|x|x|

<span id="page-50"></span>

**Tableau 10: Paramètres actifs - (suite)**

|Paramètre 1-10 Motor Construction|[0] Asynchron|[1] PM, non-salient SPM|[3] PM, salient IPM|
|---|---|---|---|
|Paramètre 1-26 Motor Cont. Rated Torque||x|x|
|Paramètre 1-29 Automatic Motor Adaption (AMA)|x|x|x|
|Paramètre 1-30 Stator Resistance (Rs)|x|x|x|
|Paramètre 1-33 Stator Leakage Reactance (X1)|x|||
|Paramètre 1-35 Main Reactance (Xh)|x|||
|Paramètre 1-37 d-axis Inductance (Ld)||x|x|
|Paramètre 1-38 q-axis Inductance (Lq)|||x|
|Paramètre 1-39 Motor Poles|x|x|x|
|Paramètre 1-40 Back EMF at 1000 RPM||x|x|
|Paramètre 1-42 Motor Cable Length|x|x|x|
|Paramètre 1-43 Motor Cable Length Feet|x|x|x|
|Paramètre 1-44 d-axis Inductance Sat. (LdSat)|||x|
|Paramètre 1-45 q-axis Inductance Sat. (LqSat)|||x|
|Paramètre 1-46 Position Detection Gain||x|x|
|Paramètre 1-48 Current at Min Inductance for d-axis|||x|
|Paramètre 1-49 Current at Min Inductance for q-axis|||x|
|Paramètre 1-50 Motor Magnetization at Zero Speed|x|||
|Paramètre 1-52 Min Speed Normal Magnetizing [Hz]|x|||
|Paramètre 1-55 U/f Characteristic - U|x|||
|Paramètre 1-56 U/f Characteristic - F|x|||
|Paramètre 1-62 Slip Compensation|x|||
|Paramètre 1-63 Slip Compensation Time Constant|x|||
|Paramètre 1-64 Resonance Dampening|x|||
|Paramètre 1-65 Resonance Dampening Time Constant|x|||
|Paramètre 1-66 Min. Current at Low Speed||x|x|
|Paramètre 1-70 Start Mode||x|x|
|Paramètre 1-71 Start Delay|x|x|x|
|Paramètre 1-72 Start Function|x|x|x|
|Paramètre 1-73 Flying Start|x|x|x|
|Paramètre 1-80 Function at Stop|x|x|x|
|Paramètre 1-90 Motor Thermal Protection|x|x|x|
|Paramètre 2-00 DC Hold Current|x|x|x|
|Paramètre 2-01 DC Brake Current|x|x|x|
|Paramètre 2-02 DC Braking Time|x|x|x|
|Paramètre 2-04 DC Brake Cut In Speed [Hz]|x|x|x|
|Paramètre 2-06 Parking Current||x|x|
|Paramètre 2-07 Parking Time||x|x|

<span id="page-51"></span>

**Tableau 10: Paramètres actifs - (suite)**

|Paramètre 1-10 Motor Construction|[0] Asynchron|[1] PM, non-salient SPM|[3] PM, salient IPM|
|---|---|---|---|
|Paramètre 2-10 Brake Function|x|x|x|
|Paramètre 2-16 AC brake Max. Current|x|||
|Paramètre 2-17 Overvoltage Control|x|x|x|
|Paramètre 4-10 Motor Speed Direction|x|x|x|
|Paramètre 4-14 Motor Speed High Limit [Hz]|x|x|x|
|Paramètre 4-18 Current Limit|x|x|x|
|Paramètre 4-19 Max Output Frequency|x|x|x|
|Paramètre 4-58 Missing Motor Phase Function|x|x|x|
|Paramètre 14-01 Switching Frequency|x|x|x|
|Paramètre 14-03 Overmodulation|x|x|x|
|Paramètre 14-07 Dead Time Compensation Level|x|x|x|
|Paramètre 14-08 Damping Gain Factor|x|x|x|
|Paramètre 14-09 Dead Time Bias Current Level|x|x|x|
|Paramètre 14-10 Mains Failure|x|x|x|
|Paramètre 14-11 Mains Fault Voltage Level|x|x|x|
|Paramètre 14-12 Function at Mains Imbalance|x|x|x|
|Paramètre 14-27 Action At Inverter Fault|x|x|x|
|Paramètre 14-40 VT Level|x|x|x|
|Paramètre 14-41 AEO Minimum Magnetization|x|x|x|
|Paramètre 14-44 d-axis current optimization for IPM|||x|
|Paramètre 14-50 RFI Filter|x|||
|Paramètre 14-51 DC-Link Voltage Compensation|x|x|x|
|Paramètre 14-55 Output Filter|x|x|x|
|Paramètre 14-64 Dead Time Compensation Zero Current Level|x|x|x|
|Paramètre 14-65 Speed Derate Dead Time Compensation|x|x|x|
|Paramètre 30-22 Locked Rotor Protection||x|x|
|Paramètre 30-23 Locked Rotor Detection Time [s]||x|x|

### 1-14 à 1-17 VVC+ PM

Les paramètres de commande par défaut du noyau de contrôle du moteur PM VVC+ sont optimisés pour les applications ainsi que pour les charges d’inertie dans une plage de 50 > Jl/Jm > 5, où Jl est l’inertie de la charge de l’application et Jm l’inertie de la machine.

Pour les applications à faible inertie (Jl/Jm<5), il est recommandé d’augmenter le paramètre 1-17 Voltage filter time const. d’un facteur de 5 à 10. Dans certains cas, le paramètre 14-08 Damping Gain Factor doit également être réduit pour améliorer les performances et renforcer la stabilité.

Pour les applications à forte inertie (Jl/Jm>50), augmenter le paramètre 1-15 Low Speed Filter Time Const. et le paramètre 1-16 High Speed Filter Time Const. pour améliorer les performances et la stabilité.

Pour une charge élevée à faible vitesse (< 30 % de la vitesse nominale), il est recommandé d’augmenter le paramètre 1-17 Voltage filter time const. en raison de la non-linéarité de l’onduleur à basse vitesse.

<span id="page-52"></span>

### 1-14 Damping Gain

|**Valeur par défaut :**|120%|**Type de paramètre :**|Plage (0–500%)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|0|
|**Type de données :**|Int16|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Le paramètre stabilise le moteur PM pour garantir un fonctionnement fluide et stable. La valeur de gain d’amortissement contrôle la performance dynamique du moteur PM. Un gain d’amortissement faible se traduit par une performance dynamique élevée et une valeur haute par une performance dynamique faible. La performance dynamique est liée aux données du moteur et au type de la charge. Si le gain d’amortissement est trop important ou trop faible, la commande devient irrégulière.

### 1-15 Low Speed Filter Time Const.

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (0.01–20.00 s)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|-2|
|**Type de données :**|Uint16|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Une constante de temps d’amortissement du filtre passe-haut détermine le temps de réponse aux étapes de charge. Une constante de temps d’amortissement de courte durée se traduit par une régulation rapide. Cependant, si cette valeur est trop courte, la régulation devient instable. Cette constante de temps est utilisée en dessous de 10 % de la vitesse nominale.

### 1-16 High Speed Filter Time Const.

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (0.01–20 s)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|-2|
|**Type de données :**|Uint16|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Une constante de temps d’amortissement du filtre passe-haut détermine le temps de réponse aux étapes de charge. Une constante de temps d’amortissement de courte durée se traduit par une régulation rapide. Cependant, si cette valeur est trop courte, la régulation devient instable. Cette constante de temps est utilisée au-dessus de 10 % de la vitesse nominale.

### 1-17 Voltage Filter Time Const.

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (0.001–1.000 s)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|-3|
|**Type de données :**|Uint16|**Changement pendant**|Vrai|
|||**l’exploitation :**||

La constante de temps du filtre de tension d’alimentation de la machine permet de réduire l’influence des ondulations haute fréquence et des résonances du système dans le calcul de la tension d’alimentation de la machine. Sans ce filtre, les ondulations présentes dans les courants peuvent déformer la tension calculée et nuire à la stabilité du système.

## 4.3.4 1-2* Motor Data

Ce groupe de paramètres contient les données d’entrée de la plaque signalétique apposée sur le moteur raccordé.

**REMARQUE**

|Ces paramètres ne peuvent pas être réglés lorsque le moteur est en marche.|
|---|

<span id="page-53"></span>

|Un changement de|**REMARQUE**<br>valeur dans ces paramètres a un effet sur le réglage d’autres paramètres.||
|---|---|---|
|**1-20 Motor Power**|||
|**Valeur par défaut :**|Dépend de la taille<br>**Type de paramètre :**|Option|
|**Process :**|Tous les process<br>**Indice de conversion :**|–|
|**Type de données :**|Uint8<br>**Changement pendant**<br>**l’exploitation :**|False|

Saisir la puissance nominale du moteur en kW/HP conformément aux données de la plaque signalétique du moteur. La valeur par défaut correspond à la puissance nominale de sortie de l’unité.

|**Option**|**Nom**|
|---|---|
|[2]|0.12 kW - 0.16 hp|
|[3]|0.18 kW - 0.25 hp|
|[4]|0.25 kW - 0.33 hp|
|[5]|0.37 kW - 0.5 hp|
|[6]|0.55 kW - 0.75 hp|
|[7]*|0.75 kW - 1 hp|
|[8]|1.1 kW - 1.5 hp|
|[9]|1.5 kW - 2 hp|
|[10]|2.2 kW - 3 hp|
|[11]|3 kW - 4 hp|
|[12]|3.7 kW - 5 hp|
|[13]|4 kW - 5.4 hp|
|[14]|5.5 kW - 7.5 hp|
|[15]|7.5 kW - 10 hp|
|[16]|11 kW - 15 hp|
|[17]|15 kW - 20 hp|
|[18]|18.5 kW - 25 hp|
|[19]|22 kW - 30 hp|
|[20]|30 kW - 40 hp|
|[21]|37 kW - 50 hp|
|[22]|45 kW - 60 hp|
|[23]|55 kW - 75 hp|
|[24]|75 kW - 100 hp|
|[25]|90 kW - 120 hp|
|[26]|110 kW - 150 hp|

<span id="page-54"></span>

### 1-22 Motor Voltage

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (50–1000 V)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|0|
|**Type de données :**|Uint16|**Changement pendant**<br>**l’exploitation :**|False|

Saisir la tension nominale du moteur conformément aux données de la plaque signalétique du moteur. La valeur par défaut correspond à la puissance nominale de sortie de l’unité.

### 1-23 Motor Frequency

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (20–400 Hz)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|0|
|**Type de données :**|Uint16|**Changement pendant**<br>**l’exploitation :**|False|

Sélectionner la valeur de fréquence du moteur indiquée dans les données de la plaque signalétique du moteur.

### 1-24 Motor Current

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (0.01–1000.00 A)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|-2|
|**Type de données :**|Uint32|**Changement pendant**|False|
|||**l’exploitation :**||

Saisir le courant nominal du moteur indiqué sur la plaque signalétique du moteur. Ces données sont utilisées pour calculer le couple moteur, la protection thermique du moteur, etc.

### 1-25 Motor Nominal Speed

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (50–60000 RPM)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|0|
|**Type de données :**|Uint16|**Changement pendant**|False|
|||**l’exploitation :**||

Saisir la vitesse nominale du moteur en fonction des données de la plaque signalétique du moteur. Ces données sont utilisées pour calculer les compensations du moteur.

### 1-26 Motor Cont. Rated Torque

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (0.1–10000.0 Nm)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|-1|
|**Type de données :**|Uint32|**Changement pendant**<br>**l’exploitation :**|False|

Ce paramètre est disponible uniquement lorsque le paramètre 1-10 Motor Construction est réglé sur les options activant le mode de moteur permanent.

### 1-29 Automatic Motor Adaption (AMA)

|**Valeur par défaut :**<br>[0] Off|**Type de paramètre :**|Option|
|---|---|---|

<span id="page-55"></span>

|**Process :**|Tous les process|**Indice de conversion :**|–|
|---|---|---|---|
|**Type de données :**|Uint8|**Changement pendant**<br>**l’exploitation :**|False|

La fonction AMA maximise le rendement dynamique du moteur en optimisant automatiquement les paramètres avancés du moteur alors que le moteur est fixe.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Off|No function.|
|[1]|Enable Complete AMA|Lorsque leparamètre 1-10 Motor Constructionest réglé sur<br>[0] Asynchron, effectuer une AMA duparamètre 1-30 Stator|
|||Resistance (Rs)auparamètre 1-35 Main Reactance (Xh).|
|||Lorsque leparamètre 1-10 Motor Constructionest réglé sur des<br>options qui activent les moteurs permanents, effectuer une AMA|
|||duparamètre 1-30 Stator Resistance (Rs)et duparamètre 1-37|
|||d-axis Inductance (Ld)pour SPM, et duparamètre 1-30 Stator|
|||Resistance (Rs), duparamètre 1-37 d-axis Inductance (Ld), du|
|||paramètre 1-38 q-axis Inductance (Lq), duparamètre 1-44 d-axis|
|||Inductance Sat. (LdSat), et duparamètre 1-45 q-axis Inductance|
|||Sat. (LqSat)pour IPM.|
|[2]|Enable Reduced AMA|Effectue une AMA réduite de la résistance du stator Rs dans le<br>système uniquement. Sélectionner cette option si un filtre LC est<br>utilisé entre le variateur et le moteur.|

**REMARQUE**

Lorsque le paramètre 1-10 Motor Construction est réglé sur les options activant le mode de moteur permanent, la seule option disponible est [1] Enable Complete AMA.

Activer la fonction AMA en appuyant sur [ _Hand On_ ] après avoir sélectionné [1] Enable Complete AMA ou [2] Enable Reduced AMA. Après le parcours normal, l’écran affiche : Appuyer sur [ _OK_ ] pour terminer l’AMA. Une fois la touche [ _OK_ ] actionnée, le variateur est prêt à fonctionner.

- Réaliser l’AMA sur un moteur froid afin d’obtenir la meilleure adaptation du variateur.

- L’AMA ne peut pas être réalisée lorsque le moteur fonctionne.

- Il n’est pas possible d’exécuter une AMA sur un moteur ayant un dimensionnement puissance supérieur à celui du variateur, par exemple lorsqu’un moteur de 5,5 kW (7,4 HP) est raccordé à un variateur de 4 kW (5,4 HP).

**REMARQUE**

Éviter de générer un couple extérieur pendant l’AMA.

**REMARQUE**

Si l’un des réglages du groupe de paramètres 1-2* Motor Data est modifié, les paramètres avancés du moteur (paramètre 1-30 Stator Resistance (Rs) à paramètre 1-39 Motor Poles) reviennent à leur réglage par défaut.

**REMARQUE**

Effectuer une AMA complète sans filtre uniquement, tandis qu’une AMA réduite doit être effectuée avec un filtre.

<span id="page-56"></span>

## 4.3.5 1-3* Adv. Motor Data

Paramètres pour les données avancées du moteur. S’assurer que les données du moteur du paramètre 1-30 Stator Resistance (Rs) au paramètre 1-39 Motor Poles correspondent au moteur. Les réglages par défaut sont basés sur des valeurs de moteurs standard. Si les paramètres moteur sont mal configurés, le système pourrait connaître des dysfonctionnements. Si les données moteur sont inconnues, il est conseillé de réaliser une AMA (adaptation automatique au moteur). Voir le paramètre 1-29 Adaptation auto. au moteur (AMA).

### 1-30 Stator Resistance (Rs)

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (0.000–9999.000 ohm)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|-3|
|**Type de données :**|Uint32|**Changement pendant**|False|
|||**l’exploitation :**||

Définir la valeur de la résistance stator. Saisir la valeur de la fiche technique du moteur ou effectuer une AMA sur un moteur froid.

### 1-31 Rotor Resistance (Rr)

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (0.000–9999.000 ohm)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|-3|
|**Type de données :**|Uint32|**Changement pendant**|False|
|||**l’exploitation :**||

Régler la valeur de la résistance du rotor. Obtenir la valeur à l’aide de la fiche technique du moteur ou en réalisant une AMA sur moteur froid. Le réglage par défaut est calculé par le variateur à partir des données de la plaque signalétique du moteur.

### 1-33 Stator Leakage Reactance (X1)

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (0.000–9999.000 ohm)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|-3|
|**Type de données :**|Uint32|**Changement pendant**<br>**l’exploitation :**|False|

Régler la valeur de réactance de fuite du stator. Saisir la valeur de la fiche technique du moteur ou effectuer une AMA sur un moteur froid. Le réglage par défaut est calculé par le variateur à partir des données de la plaque signalétique du moteur.

### 1-35 Main Reactance (Xh)

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (0.00–9999.00 ohm)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|-2|
|**Type de données :**|Uint32|**Changement pendant**|False|
|||**l’exploitation :**||

Régler la valeur de la réactance principale. Saisir la valeur de la fiche technique du moteur ou effectuer une AMA sur un moteur froid. Le réglage par défaut est calculé par le variateur à partir des données de la plaque signalétique du moteur.

### 1-37 d-axis Inductance (Ld)

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (0.001–65535.000 mH)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|-3|
|**Type de données :**|Int32|**Changement pendant**|False|
|||**l’exploitation :**||

<span id="page-57"></span>

Saisir la valeur d’inductance de l’axe d. Obtenir la valeur à l’aide de la fiche technique du moteur à magnétisation permanente ou réaliser une AMA sur moteur froid.

### 1-38 q-axis Inductance (Lq)

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (0.001–65535 mH)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|-3|
|**Type de données :**|Int32|**Changement pendant**|False|
|||**l’exploitation :**||

Saisir la valeur d’inductance de l’axe q. Obtenir la valeur à l’aide de la fiche technique du moteur à magnétisation permanente ou réaliser une AMA sur moteur froid.

### 1-39 Motor Poles

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (2-100)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|0|
|**Type de données :**|Uint8|**Changement pendant**<br>**l’exploitation :**|False|

Saisir le nombre de pôles du moteur. La valeur des pôles de moteur doit toujours être paire puisqu’elle fait référence au nombre total de pôles du moteur (et non des paires).

## 4.3.6 1-4* Adv. Motor Data II

Ce groupe de paramètres contient les données d’entrée de l’étiquette du produit apposée sur le moteur raccordé.

### 1-40 Back EMF at 1000 RPM

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (1–9000 V)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|0|
|**Type de données :**|Uint16|**Changement pendant**|Faux|
|||**l’exploitation :**||

Tension FCEM efficace phase à phase à 1 000 tr/min.

### 1-42 Motor Cable Length

|**Valeur par défaut :**|50 m|**Type de paramètre :**|Plage (0–100 m)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|0|
|**Type de données :**|Uint8|**Changement pendant**|False|
|||**l’exploitation :**||

Régler la longueur du câble moteur en mètres pendant la mise en service.

### 1-43 Motor Cable Length Feet

|**Valeur par défaut :**|164 ft|**Type de paramètre :**|Plage (0–328 ft)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|0|
|**Type de données :**|Uint16|**Changement pendant**<br>**l’exploitation :**|False|

Régler la longueur du câble moteur en pieds pendant la mise en service.

<span id="page-58"></span>

### 1-44 d-axis Inductance Sat. (LdSat)

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (0.001–65535.000 mH)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|-3|
|**Type de données :**|Int32|**Changement pendant**|False|
|||**l’exploitation :**||

Ce paramètre correspond à la saturation de l’inductance de Ld. Idéalement, ce paramètre a la même valeur que le paramètre 1-37 d-axis Inductance (Ld). Cependant, si le fabricant du moteur fournit une courbe d’induction, saisir la valeur d’induction ici, c’est-à-dire 200 % du courant nominal.

### 1-45 q-axis Inductance Sat. (LqSat)

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (0.001–65535.000 mH)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|-3|
|**Type de données :**|Int32|**Changement pendant**|False|
|||**l’exploitation :**||

Ce paramètre correspond à la saturation de l’inductance de Lq. Idéalement, ce paramètre a la même valeur que le paramètre 1-38 q-axis Inductance (Lq). Cependant, si le fabricant du moteur fournit une courbe d’induction, saisir la valeur d’induction ici, c’est-à-dire 200 % du courant nominal.

### 1-46 Position Detection Gain

|**Valeur par défaut :**|100%|**Type de paramètre :**|Plage (20–200%)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|0|
|**Type de données :**|Uint16|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Règle l’amplitude de l’impulsion d’essai pendant la détection de position au début. Régler ce paramètre pour améliorer la mesure de position.

### 1-48 Current at Min Inductance for d-axis

|**Valeur par défaut :**|100%|**Type de paramètre :**|Plage (20–200%)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|0|
|**Type de données :**|Int16|**Changement pendant**|False|
|||**l’exploitation :**||

Utiliser ce paramètre pour définir le point de saturation de l’inductance.

### 1-49 Current at Min Inductance for q-axis

|**Valeur par défaut :**|100%|**Type de paramètre :**|Plage (20–200%)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|0|
|**Type de données :**|Uint16|**Changement pendant**|False|
|||**l’exploitation :**||

Spécifier la courbe de saturation des valeurs d’inductance de l’axe q. La valeur d’inductance de l’axe q Lq est proche linéairement du paramètre 1-38 q-axis Inductance (Lq) et du paramètre 1-45 q-axis Inductance Sat. (LqSat).

<span id="page-59"></span>

## 4.3.7 1-5* Load Indep. Setting

Paramètres de définition des réglages indépendants de la charge du moteur.

### 1-50 Motor Magnetization at Zero Speed

|**Valeur par défaut :**|100%|**Type de paramètre :**|Plage (0–300%)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|0|
|**Type de données :**|Uint16|**Changement pendant**<br>**l’exploitation :**|Vrai|

Utiliser ce paramètre avec le paramètre 1-52 Min Speed Normal Magnetizing [Hz] pour obtenir une charge thermique différente sur le moteur lorsque celui-ci tourne à faible vitesse. Saisir une valeur en pourcentage du courant nominal de magnétisation. Si le réglage est trop bas, le couple sur l’arbre moteur peut être réduit.

Courant magnétisant 90% Par. 1-50 Par. 1-52 Hz

**Illustration 7: Magnétisation du moteur**

### 1-52 Min Speed Normal Magnetizing [Hz]

|**Valeur par défaut :**|1.0 Hz|**Type de paramètre :**|Plage (0.1–10.0 Hz)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|-1|
|**Type de données :**|Uint16|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Définir la fréquence requise pour un courant de magnétisation normal. Utiliser ce paramètre avec le paramètre 1-50 Motor Magnetization at Zero Speed.

### 1-55 U/f Characteristic - U

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (0–999 V), tableau [6]|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|0|
|**Type de données :**|Uint16|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Saisir une tension à chaque point de fréquence pour former une caractéristique U/f correspondant au moteur. Les points de fréquence sont définis au paramètre 1-56 U/f Characteristic - F.

### 1-56 U/f Characteristic - F

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (0–400 Hz), tableau [6]|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|0|
|**Type de données :**|Uint16|**Changement pendant**<br>**l’exploitation :**|Vrai|

Saisir les points de fréquence pour former une caractéristique U/f correspondant au moteur. La tension de chaque point est définie au paramètre 1-55 U/f Characteristic - U.

<span id="page-60"></span>

Obtenir une caractéristique U/f à partir de six tensions et fréquences définissables, voir l’Illustration 8. Simplifier la courbe caractéristique U/f en fusionnant deux points ou plus (tensions et fréquences). Définir les points à des valeurs égales.

![](../_img/p0060-02.png){width=684px}

**Illustration 8: Caractéristique U/f**

## 4.3.8 1-6* Load Depen. Setting

Paramètres de définition des réglages du moteur dépendant de la charge.

### 1-60 Low Speed Load Compensation

|**Valeur par défaut :**|100%|**Type de paramètre :**|Plage (0–300%)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|0|
|**Type de données :**|Int16|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Saisir la valeur en pourcentage de compensation de tension à faible vitesse. Ce paramètre sert à optimiser la performance de charge à faible vitesse. Ce paramètre est uniquement actif si le paramètre 1-10 Motor Construction = [0] Asynchron.

### 1-61 High Speed Load Compensation

|**Valeur par défaut :**|100%|**Type de paramètre :**|Plage (0–300%)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|0|
|**Type de données :**|Int16|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Saisir la valeur en pourcentage de compensation de tension de à vitesse élevée. Ce paramètre sert à optimiser la performance de charge à vitesse élevée. Ce paramètre est uniquement actif si le paramètre 1-10 Motor Construction = [0] Asynchron.

### 1-62 Slip Compensation

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (-400–400%)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|0|
|**Type de données :**|Int16|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Saisir la valeur en % de la compensation du glissement pour corriger les tolérances inhérentes à la valeur nM, N. La compensation du glissement se calcule automatiquement en se basant sur la vitesse nominale du moteur nM, N.

<span id="page-61"></span>

### 1-63 Slip Compensation Time Constant

|**Valeur par défaut :**|0.10 s|**Type de paramètre :**|Plage (0.05–5.00 s)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|-2|
|**Type de données :**|Uint16|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Saisir le temps de réaction de la compensation du glissement. Une valeur élevée se traduit par une réaction lente, une valeur basse par une réaction rapide. Allonger ce temps si des résonances interviennent à basses fréquences.

### 1-64 Resonance Dampening

|**Valeur par défaut :**|100%|**Type de paramètre :**|Plage (0–500%)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|0|
|**Type de données :**|Uint16|**Changement pendant**<br>**l’exploitation :**|Vrai|

Saisir la valeur d’atténuation des résonances. Régler le paramètre 1-64 Resonance Dampening et le paramètre 1-65 Resonance Dampening Time Constant pour éliminer les problèmes de résonance à haute fréquence. Pour réduire l’oscillation des résonances, augmenter la valeur du paramètre 1-64 Resonance Dampening.

### 1-65 Resonance Dampening Time Constant

|**Valeur par défaut :**|0.005 s|**Type de paramètre :**|Plage (0.001–0.050 s)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|-3|
|**Type de données :**|Uint16|**Changement pendant**<br>**l’exploitation :**|Vrai|

Régler le paramètre 1-64 Resonance Dampening et le paramètre 1-65 Resonance Dampening Time Constant pour éliminer les problèmes de résonance à haute fréquence. Saisir la constante de temps permettant une atténuation maximale.

### 1-66 Min. Current at Low Speed

|**Valeur par défaut :**|50%|**Type de paramètre :**|Plage (0–120%)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|0|
|**Type de données :**|Uint32|**Changement pendant**<br>**l’exploitation :**|Vrai|

Saisir le courant moteur min. à faible vitesse. L’augmentation de ce courant améliore le couple du moteur à basse vitesse. Le paramètre 1-66 Min. Current at Low Speed est activé uniquement pour les moteurs PM..

## 4.3.9 1-7* Start Adjustments

Paramètres de réglage des fonctions de démarrage spéciales du moteur.

### 1-70 Start Mode

|**Valeur par défaut :**|[1] Parking|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**<br>**l’exploitation :**|Vrai|

<span id="page-62"></span>

Utiliser ce paramètre pour sélectionner le mode de démarrage du moteur PM qui consiste à initialiser la commande VVC+ pour des moteurs PM fonctionnant librement précédemment. Ce paramètre est actif pour les moteurs PM en mode VVC+ uniquement si le moteur est arrêté (ou tourne à faible vitesse).

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Rotor Detection|La fonction de détection du rotor estime l’angle électrique du<br>rotor et s’en sert comme point de départ. Cette option est la<br>sélection standard pour les applications Automation Drive. Si la<br>fonction de démarrage à la volée détecte que le moteur tourne à<br>faible vitesse ou est arrêté, le variateur peut détecter la position du<br>rotor (l’angle). Le variateur démarre ensuite le moteur à partir de<br>cet angle.|
|[1]*|Parking|La fonction Parking applique un courant CC dans l’enroulement<br>du stator et fait tourner le rotor jusqu’à sa position de zéro<br>électrique. Cette fonction est généralement sélectionnée pour les<br>applications HVAC. Si la fonction de démarrage à la volée détecte<br>que le moteur tourne à faible vitesse ou est arrêté, le variateur<br>envoie un courant CC pour stationner le moteur à un angle. Le<br>variateur démarre ensuite le moteur à partir de cet angle.|
|[3]|Rotor Last Position|Cette option exploite la dernière position du rotor à l’arrêt pour<br>permettre un démarrage rapide. Elle enregistre la dernière<br>position du rotor à l’arrêt. La fonction de vitesse d’enclenchement<br>du frein CC peut être utilisée pour garantir un arrêt précis et stable<br>du rotor à la dernière position. Pour un démarrage juste après la<br>mise sous tension et la mise en roue libre, le démarrage à la volée<br>ou la détection du rotor doit être effectué(e) en fonction de la<br>vitesse du rotor.|

### 1-71 Start Delay

|**Valeur par défaut :**|0.0 s|**Type de paramètre :**|Plage (0.0–25.5 s)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|-1|
|**Type de données :**|Uint8|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Ce paramètre permet de temporiser le démarrage. Ce paramètre se rapporte à la fonction au démarrage sélectionnée au paramètre 1-72 Start Function. Régler la temporisation du démarrage précédant le début de l’accélération.

### 1-72 Start Function

|**Valeur par défaut :**|[2] Coast/delay time|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Sélectionner la fonction au démarrage pendant la temporisation du démarrage lorsqu’une valeur non nulle est définie au paramètre 1-71 Start Delay.

<span id="page-63"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|DC Hold/delay time|Le moteur est mis sous tension avec leparamètre 2-00 DC Hold/<br>Motor Preheat Currentpendant la temporisation du démarrage.|
|[2]*|Coast/delay time|Une résistance dépendant de la température est mise en roue<br>libre pendant la temporisation du démarrage (variateur hors<br>tension).|
|**1-73 Flying Start**|||
|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**<br>Option|
|**Process :**|Tous les process|**Indice de conversion :**<br>–|
|**Type de données :**|Uint8|**Changement pendant**<br>**l’exploitation :**<br>Vrai|

Cette fonction permet de rattraper un moteur à la volée, p. ex. à cause d’une panne de courant. Le démarrage à la volée effectue la recherche dans le sens horaire uniquement. En cas d’échec, un arrêt CC est activé. Lorsque les options PM activé sont sélectionnées, le parking est effectué si la vitesse est inférieure à 2,5-5 % de la vitesse nominale dans la période définie au paramètre 2-07 Parking Time.

Si l’estimation de la vitesse est inférieure à 2,5-5 % de la vitesse nominale, la fonction de parking est enclenchée (voir le paramètre 2-06 Parking Current et le paramètre 2-07 Parking Time). Sinon, le variateur rattrape le moteur à cette vitesse et reprend un fonctionnement normal.

La fonction de démarrage à la volée utilisée pour les moteurs PM repose sur une estimation de vitesse initiale. La vitesse est toujours estimée en premier après un signal de démarrage actif.

Limites de courant du principe de démarrage à la volée utilisé pour les moteurs PM :

- La plage de vitesses s’étend jusqu’à 100 % de la vitesse nominale ou de la vitesse d’affaiblissement de champ (la plus basse des deux).

- Pour les applications à inertie élevée (c.-à-d. lorsque l’inertie de la charge est plus de 30 fois supérieure à celle du moteur).

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Disabled|Désactiver la fonction.|
|[1]|Enabled|Activer la fonction.|

### 1-78 Compressor Start Max Speed [Hz]

|**Valeur par défaut :**|0.0 Hz|**Type de paramètre :**|Plage (0.0–500.0 Hz)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|-1|
|**Type de données :**|Uint16|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Ce paramètre active un couple de démarrage élevé. Le temps qui s’écoule depuis le signal de démarrage jusqu’à ce que la vitesse dépasse la vitesse définie dans ce paramètre devient une période de démarrage. Pendant la période de démarrage, la limite de courant et la limite de couple moteur sont réglées à leur valeur maximale possible pour la combinaison variateur/moteur. Définir la valeur de paramètre sur 0 pour désactiver la fonction.

### 1-79 Compressor Start Max Time to Trip

|**Valeur par défaut :**|5.0 s|**Type de paramètre :**|Plage (0.0–10.0 s)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|-1|

<span id="page-64"></span>

**Type de données :** Uint8 **Changement pendant** Vrai **l’exploitation :**

Le temps qui s’écoule entre le signal de démarrage et le moment où la vitesse dépasse la vitesse définie au paramètre 1-78 Compressor Start Max Speed [Hz] ne doit pas dépasser le temps défini dans ce paramètre. Sinon, le variateur s’arrête avec l’alarme 18, Start Failed.

## 4.3.10 1-8* Stop Adjustments

Paramètres de configuration des fonctions spéciales d’arrêt du moteur.

### 1-80 Function at Stop

|**Valeur par défaut :**|[0] Coast|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Sélectionner cette fonction après une commande d’arrêt ou après une rampe de décélération jusqu’aux réglages du paramètre 1-82 Min Speed for Function at Stop [Hz].

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Coast|Laisser le moteur en fonctionnement libre.|
|[1]|DC hold/Motor Preheat|Applique un courant de maintien CC au moteur (voir leparamètre|
|||2-00 DC Hold/Motor Preheat Current).|

### 1-82 Min Speed for Function at Stop [Hz]

|**Valeur par défaut :**|0.0 Hz|**Type de paramètre :**|Plage (0.0–500.0 Hz)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|-1|
|**Type de données :**|Uint16|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Régler la fréquence de sortie à laquelle le paramètre 1-80 Function at Stop est activé.

### 1-87 Trip Speed Low [Hz]

|**Valeur par défaut :**|33.3 Hz|**Type de paramètre :**|Plage (0.0–200.0 Hz)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|-1|
|**Type de données :**|Uint16|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Saisir la vitesse d’arrêt. Le variateur s’arrête quand la vitesse du moteur chute en dessous de la vitesse définie.

### 1-88 AC Brake Gain

|**Valeur par défaut :**|1.4|**Type de paramètre :**|Plage (1.0–2.0)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|-1|
|**Type de données :**|Uint16|**Changement pendant**|Vrai|
|||**l’exploitation :**||

<span id="page-65"></span>

Ce paramètre sert à définir la capacité de puissance de freinage CA (définir la rampe de décélération lorsque l’inertie est constante). À condition que la tension du bus CC soit inférieure à sa valeur d’avertissement, le couple du générateur peut être ajusté à l’aide de ce paramètre.

## 4.3.11 1-9* Motor Temperature

Paramètres de configuration des fonctions de protection thermique du moteur.

### 1-90 Motor Thermal Protection

|**Valeur par défaut :**|[4] ETR trip 1|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**<br>**l’exploitation :**|Vrai|

La protection thermique du moteur peut être appliquée par l’intermédiaire d’un capteur PTC placé dans les bobines du moteur et raccordé à l’une des entrées analogiques ou digitales (paramètre 1-93 Thermistor Source) ou en calculant la charge thermique (ETR = relais thermique électronique) en fonction de la charge réelle et du temps. La charge thermique calculée est comparée au courant nominal du moteur IM, N et à la fréquence nominale du moteur fM, N. Il est possible d’activer un avertissement ou une alarme Surchauffe.

**REMARQUE**

Le calcul de l’ETR s’appuie sur les données du moteur du groupe de paramètres 1-2* Motor Data.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|No protection|Désactiver la surveillance de la température.|
|[1]|Thermistor warning|Une thermistance émet un avertissement lorsque la limite<br>supérieure de la plage de températures du moteur est dépassée.|
|[2]|Thermistor trip|Si la limite supérieure de la plage de températures du moteur est<br>dépassée, une thermistance émet une alarme et provoque l’arrêt<br>du variateur.|
|[3]|ETR warning 1|Si la limite supérieure calculée de la plage de températures du<br>moteur est dépassée, un avertissement apparaît.|
|[4]*|ETR trip 1|Commencer le calcul de la charge thermique du moteur en<br>fonction de la charge et du temps réels, ainsi que de la fréquence<br>du moteur uniquement lorsque le courant du moteur est<br>supérieur à 110 % du courant nominal du moteur.|
|[22]|ETR Trip – Extended Detection|Commencer le calcul de la charge thermique du moteur en<br>fonction de la charge et du temps réels, ainsi que de la fréquence<br>du moteur lorsque le courant du moteur est supérieur à 110 %<br>du courant nominal du moteur. Il est également possible de<br>commencer le calcul de la charge thermique du moteur lorsque<br>le courant du moteur est inférieur à 110 % du courant nominal du<br>moteur et de déclencher la limite de courant.|

### 1-93 Thermistor Source

|**Valeur par défaut :**|[0] None|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**|False|
|||**l’exploitation :**||

<span id="page-66"></span>

**REMARQUE**

Régler l’entrée digitale sur [0] PNP - Active at 24 V au paramètre 5-03 Digital Input 29 Mode.

Choisir l’entrée de raccordement à la thermistance (capteur PTC). En cas d’utilisation d’une entrée analogique, la même entrée analogique ne peut pas être utilisée comme référence du paramètre 3-15 Reference Resource 1 au paramètre 3-17 Reference Resource 3, au paramètre 20-00 Feedback 1 Source, au paramètre 20-03 Feedback 2 Source, au paramètre 24-06 Fire Mode Reference Source, et au paramètre 24-07 Fire Mode Feedback Source.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|None|Ne pas définir la source thermistance.|
|[1]|Analog input AI53|Utiliser l’entrée analogique 53 comme source thermistance.|
|[6]|Digital input 29|Utiliser l’entrée digitale 29 comme source thermistance.|
