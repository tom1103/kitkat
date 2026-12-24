# 6.3.5 1-2* Données moteur

Ce groupe de paramètres contient les données d’entrée de la plaque signalétique apposée sur le moteur raccordé.

**REMARQUE**

Un changement de valeur dans ces paramètres a un effet sur le réglage d’autres paramètres.

**REMARQUE**

Les paramètres suivants n’ont aucun effet lorsque le paramètre 1-10 Construction moteur est réglé sur [1] PM, SPM non saillant, [2] PM, IPM saillant, [5] Sync. reluctance.

l Paramètre 1-20 Puissance moteur [kW]

l Paramètre 1-21 Puissance moteur [CV]

l Paramètre 1-22 Tension moteur

l Paramètre 1-23 Fréq. moteur

### 1-20 Puissance moteur [kW]

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 0,09 à 3000,00 kW|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|1|
|Type de données :|Uint32|Changement pendant<br>l’exploitation :|Faux|

**REMARQUE**

Saisir la puissance nominale du moteur en kW conformément aux données de la plaque signalétique du moteur. La valeur par défaut correspond à la sortie nominale du variateur. Ce paramètre est visible sur le LCP si le paramètre 0-03 Réglages régionaux est sur [0] International.

<span id="page-89"></span>

### 1-21 Puissance moteur [CV]

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 0,09 à 3000,00 CV|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint32|Changement pendant|Faux|
|||l’exploitation :||

Saisir la puissance nominale du moteur en CV en fonction des données de la plaque signalétique du moteur. La valeur par défaut correspond à la sortie nominale du variateur. Ce paramètre est visible sur le LCP si le paramètre 0-03 Réglages régionaux est réglé sur [1] Amérique du Nord.

### 1-22 Tension moteur

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 10 à 1000 V|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint16|Changement pendant|Faux|
|||l’exploitation :||

**REMARQUE**

Le réglage de ce paramètre définit les paramètres suivants sur leurs réglages par défaut :

- Paramètre 1-15 Const. temps de filtre faible vitesse

- Paramètre 1-16 Const. temps de filtre vitesse élevée

- Paramètre 1-17 Const. temps de filtre tension

- Paramètre 1-24 Courant moteur

- Paramètre 1-30 Résistance stator (Rs)

- Paramètre 1-31 Résistance rotor (Rr)

- Paramètre 1-33 Réactance fuite stator (X1)

- Paramètre 1-34 Réactance de fuite rotor (X2)

- Paramètre 1-35 Réactance principale (Xh)

- Paramètre 1-36 Résistance perte de fer (Rfe)

- Paramètre 4-18 Limite courant

- Paramètre 14-31 Ctrl.I limite, tps Intég.

- Paramètre 14-43 Cos phi moteur

- Paramètre 16-36 Inom frein CA

- Paramètre 16-37 ImaxVLT

- Paramètre 45-33 Alarm High

- Paramètre 45-62 Load Threshold

Saisir la tension nominale du moteur conformément aux données de la plaque signalétique du moteur. La valeur par défaut correspond à la puissance nominale de sortie de l’unité.

### 1-23 Fréq. moteur

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 5 à 1000 Hz|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|

<span id="page-90"></span>

Type de données : Uint16 Changement pendant Faux l’exploitation :

**REMARQUE**

Ce paramètre ne peut pas être réglé lorsque le moteur est en marche.

Sélectionner la valeur de fréquence du moteur indiquée dans les données de la plaque signalétique du moteur. Pour un fonctionnement à 87 Hz avec des moteurs à 230/400 V, définir les données de la plaque signalétique pour 230 V/50 Hz. Adapter le paramètre 4-13 Vit.mot., limite supér. [tr/min] et le paramètre 3-03 Réf. max. à l’application 87 Hz.

### 1-24 Courant moteur

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 0,1 à 10000,00 A|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint32|Changement pendant<br>l’exploitation :|Faux|

**REMARQUE**

Ce paramètre ne peut pas être réglé lorsque le moteur est en marche.

**REMARQUE**

Le réglage de ce paramètre définit les paramètres suivants sur leurs réglages par défaut :

- Paramètre 1-15 Const. temps de filtre faible vitesse

- Paramètre 1-16 Const. temps de filtre vitesse élevée

- Paramètre 1-17 Const. temps de filtre tension

- Paramètre 1-30 Résistance stator (Rs)

- Paramètre 1-31 Résistance rotor (Rr)

- Paramètre 1-33 Réactance fuite stator (X1)

- Paramètre 1-34 Réactance de fuite rotor (X2)

- Paramètre 1-35 Réactance principale (Xh)

- Paramètre 1-36 Résistance perte de fer (Rfe)

- Paramètre 4-18 Limite courant

- Paramètre 14-31 Ctrl.I limite, tps Intég.

- Paramètre 14-43 Cos phi moteur

- Paramètre 45-33 Alarm High

- Paramètre 45-62 Load Threshold

Saisir le courant nominal du moteur indiqué sur la plaque signalétique du moteur. Les données sont utilisées pour calculer le couple, la protection thermique du moteur, etc.

### 1-25 Vit.nom.moteur

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 100 à 60000 tr/min|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|67|

<span id="page-91"></span>

Type de données : Uint16 Changement pendant l’exploitation :

Faux

**REMARQUE**

Ce paramètre ne peut pas être réglé lorsque le moteur est en marche.

**REMARQUE**

Une modification de ce paramètre a un effet sur le réglage d’autres paramètres.

Saisir la vitesse nominale du moteur en fonction des données de la plaque signalétique du moteur. Les données sont utilisées pour calculer les compensations du moteur.

### 1-26 Couple nominal cont. moteur

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 0,1-10000,0 Nm|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-1|
|Type de données :|Uint32|Changement pendant<br>l’exploitation :|Faux|

**REMARQUE**

La modification de ce paramètre rétablit les réglages par défaut de certains autres paramètres.

Saisir la valeur selon les données de la plaque signalétique du moteur. La valeur par défaut correspond à la puissance nominale de sortie. Ce paramètre est disponible lorsque le paramètre 1-10 Construction moteur est réglé sur [1] PM, SPM non saillant, [2] PM, IPM saillant, [5] Sync. reluctance et [6] PMaSynRM.

### 1-28 Ctrl rotation moteur

|Valeur par défaut :|[0] Inactif|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion.|–|
|Type de données :|Uint8|Changement pendant|Faux|
|||l’exploitation :||

**AVERTISSEMENT**

### HAUTE TENSION

Les variateurs contiennent des tensions élevées lorsqu’ils sont reliés à l’entrée réseau AI, à l’alimentation CC ou à la répartition de la charge. Le fait de débrancher les câbles moteur alors que la puissance réseau est sous tension peut entraîner des blessures graves, voire mortelles.

l Couper l’alimentation réseau avant de débrancher les câbles de phase moteur.

<span id="page-92"></span>

**REMARQUE**

Une fois le contrôle de la rotation du moteur activé, l’affichage indique : _Remarque ! Le moteur peut tourner dans le mauvais sens._ Appuyer sur [OK], [Back] ou [Cancel] pour effacer le message et en afficher un nouveau : _Appuyer sur [Hand On] pour démarrer le moteur. Appuyer sur [Cancel] pour annuler_ . Appuyer sur [Hand On] pour démarrer le moteur à 5 Hz en marche avant, et l’affichage indique : _Le moteur tourne_ . Vérifier si le sens de rotation du moteur est correct. Appuyer sur [Off] pour arrêter le moteur. Appuyer sur [Off] pour arrêter le moteur et réinitialiser le paramètre 1-28 Ctrl rotation moteur. Si le sens de rotation du moteur est incorrect, intervertir 2 câbles de phase moteur.

Après avoir installé et raccordé le moteur, cette fonction permet de vérifier le sens de rotation correct du moteur. L’activation de cette fonction annule tout ordre de bus ou toute entrée digitale, sauf le verrouillage externe et la fonction STO (si inclus).

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Inactif|Le contrôle de la rotation du moteur n’est pas activé.|
|[1]|Activé|Le contrôle de la rotation du moteur est activé.|

### 1-29 Adaptation auto. au moteur (AMA)

|Valeur par défaut :|[0] Inactif|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Faux|
|||l’exploitation :||

**REMARQUE**

Ce paramètre ne peut pas être réglé lorsque le moteur est en marche.

La fonction AMA optimise la performance dynamique du moteur en optimisant automatiquement ses paramètres avancés (paramètre 1-30 Résistance stator (Rs) à paramètre 1-35 Réactance principale (Xh)) alors que le moteur est à l’arrêt. Activer la fonction AMA en appuyant sur [Hand On] après avoir sélectionné [1] AMA activée compl. ou [2] AMA activée réduite. Voir aussi la section _Adaptation automatique au moteur_ dans le manuel de configuration. Après le parcours normal, l’écran affiche : _Press.OK pour arrêt AMA_ . Une fois la touche [OK] actionnée, le variateur est prêt à fontionner.

**REMARQUE**

S’assurer qu’une valeur est définie au paramètre 14-43 Cos phi moteur avant d’exécuter l’AMA II.

<span id="page-93"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Inactif||
|[1]|AMA activée compl.|Réalise l’AMA de :|
|||l<br>la résistance stator Rs;<br>l<br>la résistance du rotor Rr;<br>l<br>la réactance de fuite stator X1;<br>l<br>la réactance du rotor à la fuite X2; et|
|||l<br>la réactance principale Xh.<br>**Ne pas**sélectionner cette option si un filtre LC est utilisé entre le<br>variateur et le moteur. Pour obtenir les meilleures performances,<br>il est recommandé d’obtenir les données avancées du moteur<br>du fabricant du moteur afin de le saisir dans lesparamètres 1-31<br>Résistance rotor (Rr)à1-36 Résistance perte de fer (Rfe). Une AMA<br>complète ne peut être effectuée sur des moteurs à magnétisation<br>permanente.|
|[2]|AMA activée réduite|Effectue une AMA réduite de la résistance stator Rsdans le<br>système uniquement. Cette option est disponible pour les<br>moteurs asynchrones standard et les moteurs PM non saillants.<br>Sélectionner cette option si un filtre LC est utilisé entre le variateur<br>et le moteur.|
|[3]|Enable reduced AMA II|Effectue une AMA de la résistance du stator Rs, de la résistance du<br>rotor Rr, de la réactance de fuite stator X1, de la réactance du rotor<br>à la fuite X21et de la réactance principale Xh.|
|[4]|Enable reduced AMA II|Effectue une AMA réduite de la résistance stator Rsdans le<br>système uniquement. Sélectionner cette option si un filtre LC est<br>utilisé entre le variateur et le moteur. L’AMA II est une variante de<br>l’AMA basée sur les principes de l’étalonnage du couple. Elle est<br>recommandée pour les moteurs spéciaux (par exemple S3) et les<br>moteurs haute puissance.|
|[5]|Enable rotating AMA II|Effectue la rotation à 60 % de la vitesse nominale en mode flux<br>sans capteur avec PID progressif, indépendamment de la sélection<br>auparamètre 1-01 Principe Contrôle Moteur. Mesure la FCEM<br>sur les moteurs PM et mesure à nouveau la réactance principale<br>(Xh) sur les moteurs à induction. S’assurer que les pôles moteur<br>spécifiés auparamètre 1-39 Pôles moteursont corrects pour une<br>mesure précise de la FCEM.|
|[7]|Enable inertia run|Utiliser cette option pour accélérer dans le mode comme spécifié<br>auparamètre 1-01 Principe Contrôle Moteur. L’inertie mesurée est<br>définie auparamètre 1-69 Inertie maximaleet leparamètre 7-08<br>Facteur d’anticipation PID vitesseest réglé sur 90 %.|
