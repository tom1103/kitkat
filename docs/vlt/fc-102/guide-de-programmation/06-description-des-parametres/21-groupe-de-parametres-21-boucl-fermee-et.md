# 6.21 Groupe de paramètres 21- Boucl.fermée ét.

## 6.21.1 Présentation du groupe de paramètres 21- Boucl.fermée ét.

Outre le contrôleur du PID interne, le VLT® HVAC Drive propose trois contrôleurs du PID en boucle fermée étendue. Ceux-ci peuvent être configurés indépendamment pour contrôler des actionneurs externes (vannes, registres, etc.) ou pour être utilisés conjointement au contrôleur du PID interne afin d’améliorer les réponses dynamiques aux modifications de consigne ou perturbations de charge.

Les contrôleurs du PID en boucle fermée étendue peuvent être interconnectés ou connectés au contrôleur du PID en boucle fermée interne afin de constituer une configuration à double boucle.

Pour commander un dispositif modulant, comme un moteur de vanne, ce dispositif doit être un servo-moteur de position pourvu de composants électroniques intégrés acceptant un signal de commande de 0 à 10 V provenant du VLT® Analog I/O Option MCB 109 ou un signal de commande de 0/4 à 20 mA provenant du VLT® General Purpose I/O MCB 101. Cette fonction de sortie peut être programmée aux paramètres suivants :

- Carte de commande, borne 42 : paramètre 6-50 S.born. (réglages [113] ... [115] ou [149] ... [151], Boucle fermée ét. 1/2/3)

- VLT® General Purpose I/O MCB 101, borne X30/8 : paramètre 6-60 Sortie borne X30/8 (réglages [113] ... [115] ou [149] ... [151], Boucle fermée ét. 1/2/3)

<span id="page-469"></span>

- VLT® Analog I/O Option MCB 109, borne X42/7 (réglages [113] à [115], Boucle fermée ét. 1/2/3)

VLT® General Purpose I/O MCB 101 et VLT® Analog I/O Option MCB 109 sont des cartes en option.

## 6.21.2 21-0* Réglage auto PID ét.

Les contrôleurs du PID en boucle fermée étendue peuvent faire l’objet d’un réglage automatique individuel, ce qui simplifie la mise en service et permet alors de gagner du temps tout en garantissant un réglage précis du contrôleur du PID.

Pour utiliser le réglage automatique PID, configurer le contrôleur du PID étendu concerné pour l’application.

Utiliser un LCP graphique afin de réagir aux messages pendant la séquence de réglage automatique.

Lorsque le réglage automatique est activé, le paramètre 21-09 Régl. auto PID place le contrôleur du PID impliqué en mode de réglage automatique PID. Le LCP affiche ensuite des instructions à l’écran. Le réglage automatique PID introduit des modifications progressives et surveille le signal de retour. Selon la réponse du signal de retour, les valeurs requises suivantes sont calculées :

- Gain proportionnel

   - ¢ Paramètre 21-21 Gain proportionnel ext 1 pour EXT CL 1.

   - ¢ Paramètre 21-41 Gain proportionnel ext 2 pour EXT CL 2.

   - ¢ Paramètre 21-61 Gain proportionnel ext 3 pour EXT CL 3.

- Temps d’intégration

   - ¢ Paramètre 21-22 Tps intégral ext. 1 pour EXT CL 1.

   - ¢ Paramètre 21-42 Tps intégral ext. 2 pour EXT CL 2.

   - ¢ Paramètre 21-62 Tps intégral ext. 3 pour EXT CL 3.

Le temps de dérivée du PID est réglé sur 0 dans les paramètres suivants :

- Paramètre 21-23 Temps de dérivée ext. 1 pour EXT CL 1.

- Paramètre 21-43 Temps de dérivée ext. 2 pour EXT CL 2.

- Paramètre 21-63 Temps de dérivée ext. 3 pour EXT CL 3.

- Paramètre 21-20 Contrôle normal/inverse ext 1 pour EXT CL 1.

- Paramètre 21-40 Contrôle normal/inverse ext 2 pour EXT CL 2.

- Paramètre 21-60 Contrôle normal/inverse ext 3 pour EXT CL 3.

Ces valeurs calculées sont affichées sur le LCP et peuvent être acceptées ou rejetées. Une fois acceptées, les valeurs sont écrites dans les paramètres concernés et le mode de réglage automatique PID est désactivé au paramètre 21-09 Régl. auto PID.

En fonction du système contrôlé, le réglage automatique PID peut prendre plusieurs minutes. Avant d’activer le réglage automatique PID, éliminer tout bruit excessif du capteur de signal de retour à l’aide du filtre d’entrée (voir _groupes de paramètres 5-5* Entrée impulsions_ , _6-** E/S ana._ et _26-** Option E/S ana. MCB 109_ , constante de temps de filtre de la borne 53/54 et constante de temps du filtre d’impulsions #29/33).

#### 21-00 Type boucle fermée

|Valeur par défaut :|[0] Auto|Type de paramètre :|Option|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Ce paramètre définit la réponse de l’application. Le mode par défaut doit être suffisant pour répondre à la plupart des applications. Si la vitesse de l’application correspondante est connue, elle peut être sélectionnée dans ce paramètre. Cela diminue le temps nécessaire pour effectuer le réglage automatique PID.

<span id="page-470"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0*]|Auto||
|[1]|Pression rapide||
|[2]|Pression lente||
|[3]|Température rapide||
|[4]|Température lente||

#### 21-01 Mode réglage

|Valeur par défaut :|[0] Normal|Type de paramètre :|Option|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :|Vrai|
|**Option**|**Nom**|**Description**||
|[0*]|Normal|Le réglage Normal de ce par<br>pression dans les systèmes d|amètre convient pour le contrôle de la<br>e ventilateur.|
|[1]|Rapide|Le réglage Rapide est génér<br>pompage où une réponse d|alement utilisé dans les systèmes de<br>e contrôle plus rapide est requise.|

#### 21-02 Modif. sortie PID

|Valeur par défaut :|0,10|Type de paramètre :|Plage, 0,01 à 0,50|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant|Vrai|
|||l’exploitation :||

Ce paramètre règle l’amplitude du changement de pas lors du réglage automatique. La valeur correspond à un pourcentage de la plage de fonctionnement maximale. En d’autres termes, si la tension de sortie analogique maximale est réglée sur 10 V, 0,10 correspond à 10 % de 10 V, soit 1 V. Régler ce paramètre sur une valeur entraînant des modifications de signal de retour comprises entre 10 et 20 % afin d’obtenir le réglage le plus précis possible.

#### 21-03 Niveau de retour min.

|Valeur par défaut :|-999999,999|Type de paramètre :|Plage, -999999,999 à par. 21-04|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|-3|
|Type de données :|Int32|Changement pendant<br>l’exploitation :|Vrai|

Saisir le niveau de signal de retour minimum admissible en unités utilisateur, tel que défini aux :

- Paramètre 21-10 Unité réf/retour ext. 1 pour EXT CL 1.

- Paramètre 21-30 Unité réf/retour ext. 2 pour EXT CL 2.

- Paramètre 21-50 Unité Unité réf/retour ext. EXT CL.

Si le niveau descend en dessous du paramètre 21-03 Niveau de retour min., le réglage automatique PID est interrompu et un message d’erreur s’affiche sur l’écran.

<span id="page-471"></span>

#### 21-04 Niveau de retour max.

|Valeur par défaut :|999999,999|Type de paramètre :|Plage, par. 21-03 à 999999,999|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|-3|
|Type de données :|Int32|Changement pendant<br>l’exploitation :|Vrai|

Saisir le niveau de signal de retour maximum admissible en unités utilisateur, tel que défini aux :

- Paramètre 21-10 Unité réf/retour ext. 1 pour EXT CL 1.

- Paramètre 21-30 Unité réf/retour ext. 2 pour EXT CL 2.

- Paramètre 21-50 Unité Unité réf/retour ext. EXT CL.

Si le niveau dépasse la valeur du paramètre 21-04 Niveau de retour max., le réglage automatique PID est interrompu et un message d’erreur s’affiche sur l’écran.

#### 21-09 Régl. auto PID

|Valeur par défaut :|[0] Désactivé|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Ce paramètre permet de régler automatiquement la sélection du contrôleur du PID étendu et démarre le réglage automatique PID pour ce contrôleur. Une fois le réglage automatique effectué et les paramètres acceptés ou rejetés en appuyant sur [OK] ou [Cancel] à la fin du réglage, ce paramètre est réinitialisé sur [0] Désactivé.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0*]|Désactivé||
|[1]|PID étendu 1 activé||
|[2]|PID étendu 2 activé||
|[3]|PID étendu 3 activé||

<span id="page-472"></span>

## 6.21.3 21-1* Réf/ret PID ét. 1

![](../_img/p0472-02.png){width=682px}

**Illustration 81: Réf/ret PID ét. 1**

#### 21-10 Unité réf/retour ext. 1

|Valeur par défaut :|[1] %|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Sélectionner l’unité souhaitée pour la référence et le signal de retour.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Aucun||
|[1]*|%||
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

<span id="page-473"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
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
|[174]|po Hg||
|[180]|CV||

21-11 Référence min. ext. 1

|Valeur par défaut :<br>0 ExtPID1Unit|Type de paramètre :|Plage, -999999,999 à par. 21-12|
|---|---|---|
|||Ext.PID1Unit|

<span id="page-474"></span>

|Process :|Tous les process|Indice de conversion :|-3|
|---|---|---|---|
|Type de données :|Int32|Changement pendant|Vrai|
|||l’exploitation :||

Sélectionner la référence minimale du contrôleur de boucle fermée 1.

#### 21-12 Référence max. ext.

|Valeur par défaut :|100 ExtPID1Unit|Type de paramètre :|Plage, par. 21-11 à 999999,999<br>Ext.PID1Unit|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-3|
|Type de données :|Int32|Changement pendant<br>l’exploitation :|Vrai|

**REMARQUE**

Définir la valeur du paramètre 21-12 Référence max. ext. 1 avant de régler les valeurs pour le contrôleur du PID au _groupe de paramètres 20-9* Contrôleur PID_ .

Sélectionner la référence maximale pour le contrôleur de boucle fermée 1. La dynamique du contrôleur du PID dépend de la valeur définie dans ce paramètre. Voir aussi le paramètre 21-21 Gain proportionnel ext 1.

#### 21-13 Source référence ext. 1

|Valeur par défaut :|[0] Pas de fonction|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

**REMARQUE**

Si le signal de retour n’est pas utilisé, régler sa source sur [0] Pas de fonction. Le paramètre 20-20 Fonction de retour détermine comment le contrôleur du PID utilise les 3 retours possibles.

Ce paramètre définit l’entrée du variateur à traiter comme la source du signal de référence du contrôleur de boucle fermée 1. Les entrées analogiques X30/11 et X30/12 font référence aux entrées du VLT® General Purpose I/O Card MCB 101.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Pas de fonction|Utiliser cette sélection si le retour n’est pas utilisé.|
|[1]|Entrée ANA 53||
|[2]|Entrée ANA 54||
|[7]|Entrée ANA X30/11||
|[8]|Entrée ANA X30/12||
|[11]|Référence bus locale||
|[20]|Potentiomètre digital||
|[21]|Entrée ANA X30/11||
|[22]|Entrée ANA X30/12||

![](../_img/p0474-14.png){width=701px}

<span id="page-475"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[23]|Entrée ANA X42/1||
|[24]|Entrée ANA X42/3||
|[25]|Entrée ANA X42/5||
|[29]|Entrée ANA X48/2||
|[30]|Boucle fermée ét. 1||
|[31]|Boucle fermée ét. 2||
|[32]|Boucle fermée ét. 3||
|[35]|Digital input select||
|[37]|Entrée ANA X49/1||
|[38]|Entrée ANA X49/3||
|[39]|Entrée ANA X49/5||
|[133]|Fieldbus REF 1||

#### 21-14 Source retour ext. 1

|Valeur par défaut :|[0] Pas de fonction|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Ce paramètre définit l’entrée du variateur à traiter comme la source du signal de retour du contrôleur de boucle fermée 1. Les entrées analogiques X30/11 et X30/12 font référence aux entrées du VLT® General Purpose I/O Card MCB 101.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Pas de fonction||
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

<span id="page-476"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[21]|Pressure 1||
|[22]|Pressure 2||
|[99]|Normal feedback||
|[100]|Retour du bus 1||
|[101]|Retour du bus 2||
|[102]|Retour bus 3||
|[104]|Sensorless flow|Nécessite une configuration à l’aide du VLT® Motion Control Tool<br>MCT 10 avec module sans capteur.|
|[105]|Sensorless pressure|Nécessite une configuration à l’aide du VLT® Motion Control Tool<br>MCT 10 avec module sans capteur.|
|[110]|Air pres. to flow||
|1-15 Consigne ext.<br>Valeur par défaut :|1<br>0 ExtPID1Unit|Type de paramètre :<br>Plage, -999999,999 à<br>999999,999 Ext.PID1Unit|
|Process :|Tous les process|Indice de conversion :<br>-3|
|Type de données :|Int32|Changement pendant<br>l’exploitation :<br>Vrai|

#### 21-15 Consigne ext. 1

La référence de consigne est utilisée dans la boucle fermée étendue 1. La valeur Consigne ext. 1 est ajoutée à la valeur Source référence ext. 1 sélectionnée au paramètre 21-13 Source référence ext. 1.

#### 21-17 Réf. Réf. [unité]

|Valeur par défaut :|0 ExtPID1Unit|Type de paramètre :|Plage, -999999,999 à<br>999999,999 Ext.PID1Unit|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-3|
|Type de données :|Int32|Changement pendant<br>l’exploitation :|Vrai|

Affichage de la valeur de référence du contrôleur de boucle fermée 1.

#### 21-18 Retour ext. 1 [unité]

|Valeur par défaut :|0 ExtPID1Unit|Type de paramètre :|Plage, -999999,999 à<br>999999,999 Ext.PID1Unit|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-3|
|Type de données :|Int32|Changement pendant<br>l’exploitation :|Vrai|

Affichage de la valeur du signal de retour du contrôleur de boucle fermée 1.

#### 21-19 Sortie ext. 1 [%]

|Valeur par défaut :<br>0 %<br>Type de paramètre :|Plage, 0 à 100 %|
|---|---|

<span id="page-477"></span>

|Process :|Tous les process|Indice de conversion :|0|
|---|---|---|---|
|Type de données :|Int32|Changement pendant|Vrai|
|||l’exploitation :||

Affichage de la valeur de sortie du contrôleur de boucle fermée 1.

## 6.21.4 21-2* PID étendu 1

21-20 Contrôle normal/inverse ext 1

|Valeur par défaut :|[0] Normal|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :|Vrai|
|**Option**|**Nom**|**Description**||
|[0*]|Normal|Réduit la sortie lorsque le sig<br>référence.|nal de retour est supérieur à la|
|[1]|Inverse|Augmente la sortie lorsque l<br>référence.|e signal de retour est supérieur à la|

#### 21-21 Gain proportionnel ext 1

|Valeur par défaut :|0,01|Type de paramètre :|Plage, 0=Inactif à 10|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant|Vrai|
|||l’exploitation :||

Le gain proportionnel indique le facteur d’amplification de l’erreur entre le signal de retour et la consigne. Si (erreur x gain) se déclenche avec une valeur égale à celle définie dans le paramètre 20-14 Réf./retour maximum, le contrôleur du PID essaie de modifier la fréquence de sortie égale à celle définie dans le paramètre 4-13 Vit.mot., limite supér. [tr/min]/paramètre 4-14 Vitesse moteur limite haute [Hz]. La fréquence de sortie est toutefois limitée par ce réglage.

Calculer l’intervalle proportionnel (erreur entraînant une variation en sortie dans une plage de 0 à 100 %) à l’aide de cette formule :

![](../_img/p0477-10.png){width=196px}

21-22 Tps intégral ext. 1

|Valeur par défaut :|10000 s|Type de paramètre :|0,01-10000=Off s|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint32|Changement pendant|Vrai|
|||l’exploitation :||

Au fur et à mesure, l’intégrateur accumule un gain à la sortie du contrôleur du PID tant qu’il y a un écart entre la référence/la consigne et les signaux de retour. Le gain est proportionnel à l’ampleur de l’écart. Cela garantit que l’écart (erreur) est proche de zéro. Si le temps d’intégration est réglé sur une valeur faible, le système réagit rapidement à tout écart. Une valeur trop faible risque toutefois d’affecter la stabilité de contrôle. La valeur définie correspond au temps nécessaire à l’intégrateur pour ajouter un gain égal à la valeur

<span id="page-478"></span>

proportionnelle d’un écart donné. Si la valeur est réglée sur 10000, le contrôleur agit comme un contrôleur proportionnel pur avec une bande P fondée sur la valeur définie au paramètre 20-93 Gain proportionnel PID. En l’absence d’écart, la sortie du contrôleur proportionnel est égale à 0.

#### 21-23 Temps de dérivée ext. 1

|Valeur par défaut :|0 s|Type de paramètre :|Plage, 0=Inactif à 10 s|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant|Vrai|
|||l’exploitation :||

Le différenciateur ne réagit pas à une erreur constante. Il apporte un gain uniquement lorsque le signal de retour change. Plus le signal de retour change rapidement, plus le gain du différentiateur est important.

#### 21-24 Limit.gain.D ext 1 gain diff.

|Valeur par défaut :|5|Type de paramètre :|Plage, 1 à 50|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-1|
|Type de données :|Uint16|Changement pendant|Vrai|
|||l’exploitation :||

Régler la limite pour le gain différentiel (GD). Le GD augmente en cas de changements rapides. Limiter le GD pour obtenir un gain différentiel réel aux changements lents et un gain différentiel constant aux changements rapides.

#### 21-26 Ext. 1 On Reference Bandwidth

|Valeur par défaut :|5 %|Type de paramètre :|Plage, 0 à 200 %|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Saisir la largeur de bande sur référence. Lorsque l’erreur du régulateur PID (différence entre la référence et le retour) est inférieure à la valeur de ce paramètre, le bit d’état Sur réf. est haut.

## 6.21.5 21-3* Réf/ret PID ét. 2.

#### 21-30 Unité réf/retour ext. 2

|Valeur par défaut :|[1] %|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Sélectionner l’unité souhaitée pour la référence et le signal de retour.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Aucun||
|[1]*|%||
|[5]|PPM||

![](../_img/p0478-16.png){width=701px}

<span id="page-479"></span>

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

![](../_img/p0479-02.png){width=720px}

<span id="page-480"></span>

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

#### 21-31 Référence min. ext. 2

|Valeur par défaut :|0 ExtPID2Unit|Type de paramètre :|Plage, -999999,999 à par. 21-32<br>Ext.PID2Unit|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-3|
|Type de données :|Int32|Changement pendant<br>l’exploitation :|Vrai|

Sélectionner la référence minimale du contrôleur de boucle fermée 2.

#### 21-32 Référence max. ext. 2

|Valeur par défaut :|100 ExtPID2Unit|Type de paramètre :|Plage, par. 21-31 à 999999,999<br>Ext.PID1Unit|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-3|
|Type de données :|Int32|Changement pendant<br>l’exploitation :|Vrai|

**REMARQUE**

Définir la valeur du paramètre 21-32 Référence max. ext. 2 avant de régler les valeurs pour le contrôleur du PID au _groupe de paramètres 20-9* Contrôleur PID_ .

Sélectionner la référence maximale pour le contrôleur de boucle fermée 1. La dynamique du contrôleur du PID dépend de la valeur définie dans ce paramètre. Voir aussi le paramètre 21-41 Gain proportionnel ext 2.

#### 21-33 Source référence ext. 2

|Valeur par défaut :|[0] Pas de fonction|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

<span id="page-481"></span>

**REMARQUE**

Si le signal de retour n’est pas utilisé, régler sa source sur [0] Pas de fonction. Le paramètre 20-20 Fonction de retour détermine comment le contrôleur du PID utilise les 3 retours possibles.

Ce paramètre définit l’entrée du variateur à traiter comme la source du signal de référence du contrôleur de boucle fermée 2. Les entrées analogiques X30/11 et X30/12 font référence aux entrées du VLT® General Purpose I/O Card MCB 101.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Pas de fonction|Utiliser cette sélection si le retour n’est pas utilisé.|
|[1]|Entrée ANA 53||
|[2]|Entrée ANA 54||
|[7]|Entrée ANA X30/11||
|[8]|Entrée ANA X30/12||
|[11]|Référence bus locale||
|[20]|Potentiomètre digital||
|[21]|Entrée ANA X30/11||
|[22]|Entrée ANA X30/12||
|[23]|Entrée ANA X42/1||
|[24]|Entrée ANA X42/3||
|[25]|Entrée ANA X42/5||
|[29]|Entrée ANA X48/2||
|[30]|Boucle fermée ét. 1||
|[31]|Boucle fermée ét. 2||
|[32]|Boucle fermée ét. 3||
|[37]|Entrée ANA X49/1||
|[38]|Entrée ANA X49/3||
|[39]|Entrée ANA X49/5||
|[133]|Fieldbus REF 1||

#### 21-34 Source retour ext. 2

|Valeur par défaut :|[0] Pas de fonction|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Ce paramètre définit l’entrée du variateur à traiter comme la source du signal de retour du contrôleur de boucle fermée 2. Les entrées analogiques X30/11 et X30/12 font référence aux entrées du VLT® General Purpose I/O Card MCB 101.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Pas de fonction||
|[1]|Entrée ANA 53||

![](../_img/p0481-09.png){width=720px}

<span id="page-482"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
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
|[102]|Retour bus 3||
|[104]|Sensorless flow|Nécessite une configuration à l’aide du VLT® Motion Control Tool<br>MCT 10 avec module sans capteur.|
|[105]|Sensorless pressure|Nécessite une configuration à l’aide du VLT® Motion Control Tool<br>MCT 10 avec module sans capteur.|
|[110]|Air pres. to flow||

#### 21-35 Consigne ext. 2

|Valeur par défaut :|0 ExtPID2Unit|Type de paramètre :|Plage, -999999,999 à<br>999999,999 Ext.PID1Unit|
|---|---|---|---|
|Consigne :|Tous les process|Indice de conversion :|-3|
|Type de données :|Int32|Changement pendant<br>l’exploitation :|Vrai|

La référence de consigne est utilisée dans la boucle fermée étendue 2. La valeur Consigne ext. 1 est ajoutée à la valeur Source référence ext. 1 sélectionnée au paramètre 21-33 Source référence ext. 2.

#### 21-37 Réf. ext. 2 [unité]

|Valeur par défaut :<br>0 ExtPID2Unit|Type de paramètre :|Plage, -999999,999 à|
|---|---|---|
|||999999,999 Ext.PID2Unit|

![](../_img/p0482-07.png){width=701px}

<span id="page-483"></span>

|Process :|Tous les process|Indice de conversion :|-3|
|---|---|---|---|
|Type de données :|Int32|Changement pendant|Vrai|
|||l’exploitation :||

Affichage de la valeur de référence du contrôleur de boucle fermée 2.

21-38 Retour ext. 2 [unité]

|Valeur par défaut :|0 ExtPID2Unit|Type de paramètre :|Plage, -999999,999 à<br>999999,999 Ext.PID1Unit|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-3|
|Type de données :|Int32|Changement pendant<br>l’exploitation :|Vrai|

Affichage de la valeur du signal de retour du contrôleur de boucle fermée 2.

#### 21-39 Sortie ext. 2 [%]

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Int32|Changement pendant|Vrai|
|||l’exploitation :||

Affichage de la valeur de sortie du contrôleur de boucle fermée 2.

## 6.21.6 21-4* PID étendu 2

21-40 Contrôle normal/inverse ext 2

|Valeur par défaut :|[0] Normal|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :|Vrai|
|**Option**|**Nom**|**Description**||
|[0*]|Normal|Réduit la sortie lorsque le sig<br>référence.|nal de retour est supérieur à la|
|[1]|Inverse|Augmente la sortie lorsque l<br>référence.|e signal de retour est supérieur à la|

21-41 Gain proportionnel ext 2

|Valeur par défaut :|0,01|Type de paramètre :|Plage, 0=Inactif à 10|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant|Vrai|
|||l’exploitation :||

<span id="page-484"></span>

Le gain proportionnel indique le facteur d’amplification de l’erreur entre le signal de retour et la consigne. Si (erreur x gain) se déclenche avec une valeur égale à celle définie dans le paramètre 20-14 Réf./retour maximum, le contrôleur du PID essaie de modifier la fréquence de sortie égale à celle définie dans le paramètre 4-13 Vit.mot., limite supér. [tr/min]/paramètre 4-14 Vitesse moteur limite haute [Hz]. La fréquence de sortie est toutefois limitée par ce réglage.

Calculer l’intervalle proportionnel (erreur entraînant une variation en sortie dans une plage de 0 à 100 %) à l’aide de cette formule :

![](../_img/p0484-03.png){width=196px}

21-42 Tps intégral ext. 2

|Valeur par défaut :|10000 s|Type de paramètre :|0,01-10000=Off s|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint32|Changement pendant<br>l’exploitation :|Vrai|

Au fur et à mesure, l’intégrateur accumule un gain à la sortie du contrôleur du PID tant qu’il y a un écart entre la référence/la consigne et les signaux de retour. Le gain est proportionnel à l’ampleur de l’écart. Cela garantit que l’écart (erreur) est proche de zéro. Si le temps d’intégration est réglé sur une valeur faible, le système réagit rapidement à tout écart. Une valeur trop faible risque toutefois d’affecter la stabilité de contrôle. La valeur définie correspond au temps nécessaire à l’intégrateur pour ajouter un gain égal à la valeur proportionnelle d’un écart donné. Si la valeur est réglée sur 10000, le contrôleur agit comme un contrôleur proportionnel pur avec une bande P fondée sur la valeur définie au paramètre 20-93 Gain proportionnel PID. En l’absence d’écart, la sortie du contrôleur proportionnel est égale à 0.

#### 21-43 Temps de dérivée ext. 2

|Valeur par défaut :|0 s|Type de paramètre :|Plage, 0=Inactif à 10 s|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant|Vrai|
|||l’exploitation :||

Le différenciateur ne réagit pas à une erreur constante. Il apporte un gain uniquement lorsque le signal de retour change. Plus le signal de retour change rapidement, plus le gain du différentiateur est important.

#### 21-44 Limit.gain.D ext. 2 gain diff.

|Valeur par défaut :|5|Type de paramètre :|Plage, 1 à 50|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-1|
|Type de données :|Uint16|Changement pendant|Vrai|
|||l’exploitation :||

Régler la limite pour le gain différentiel (GD). Le GD augmente en cas de changements rapides. Limiter le GD pour obtenir un gain différentiel réel aux changements lents et un gain différentiel constant aux changements rapides.

#### 21-46 Ext. 2 On Reference Bandwidth

|Valeur par défaut :|5 %|Type de paramètre :|Plage, 0 à 200 %|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

![](../_img/p0484-15.png){width=701px}

<span id="page-485"></span>

Saisir la largeur de bande sur référence. Lorsque l’erreur du régulateur PID (différence entre la référence et le retour) est inférieure à la valeur de ce paramètre, le bit d’état Sur réf. est haut.

## 6.21.7 21-5* Réf/ret PID ét. 3.

21-50 Unité réf/retour ext. 3

|Valeur par défaut :|[1] %|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Sélectionner l’unité souhaitée pour la référence et le signal de retour.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Aucun||
|[1]*|%||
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

![](../_img/p0485-07.png){width=720px}

<span id="page-486"></span>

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

#### 21-51 Référence min. ext. 3

|Valeur par défaut :|0 ExtPID3Unit|Type de paramètre :|Plage, -999999,999 à par. 21-52<br>Ext.PID3Unit|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-3|
|Type de données :|Int32|Changement pendant<br>l’exploitation :|Vrai|

Sélectionner la référence minimale pour le contrôleur de boucle fermée 3.

#### 21-52 Référence max. ext. 3

|Valeur par défaut :|100 ExtPID3Unit|Type de paramètre :|Plage, par. 21-51 à 999999,999<br>Ext.PID3Unit|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-3|

<span id="page-487"></span>

Type de données : Int32 Changement pendant Vrai l’exploitation :

**REMARQUE**

Définir la valeur du paramètre 21-52 Référence max. ext. 3 avant de régler les valeurs pour le contrôleur du PID au _groupe de paramètres 20-9* Contrôleur PID_ .

Sélectionner la référence maximale pour le contrôleur de boucle fermée 3. La dynamique du contrôleur du PID dépend de la valeur définie dans ce paramètre. Voir aussi le paramètre 21-61 Gain proportionnel ext 3.

#### 21-53 Source référence ext. 3

|Valeur par défaut :|[0] Pas de fonction|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :|Vrai|

**REMARQUE**

Si le signal de retour n’est pas utilisé, régler sa source sur [0] Pas de fonction. Le paramètre 20-20 Fonction de retour détermine comment le contrôleur du PID utilise les 3 retours possibles.

Ce paramètre définit l’entrée du variateur à traiter comme la source du signal de référence du contrôleur de boucle fermée 3. Les entrées analogiques X30/11 et X30/12 font référence aux entrées du VLT® General Purpose I/O Card MCB 101.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Pas de fonction|Utiliser cette sélection si le retour n’est pas utilisé.|
|[1]|Entrée ANA 53||
|[2]|Entrée ANA 54||
|[7]|Entrée ANA X30/11||
|[8]|Entrée ANA X30/12||
|[11]|Référence bus locale||
|[20]|Potentiomètre digital||
|[21]|Entrée ANA X30/11||
|[22]|Entrée ANA X30/12||
|[23]|Entrée ANA X42/1||
|[24]|Entrée ANA X42/3||
|[25]|Entrée ANA X42/5||
|[29]|Entrée ANA X48/2||
|[30]|Boucle fermée ét. 1||
|[31]|Boucle fermée ét. 2||
|[32]|Boucle fermée ét. 3||
|[37]|Entrée ANA X49/1||
|[38]|Entrée ANA X49/3||

![](../_img/p0487-11.png){width=720px}

<span id="page-488"></span>

|**Option**|**Nom**|**Description**||
|---|---|---|---|
|[39]|Entrée ANA X49/5|||
|[133]|Fieldbus REF 1|||
|1-54 Source retou<br>Valeur par défaut :|r ext. 3<br>[0] Pas de fonction|Type de paramètre :|Option|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :|Vrai|

21-54 Source retour ext. 3

Ce paramètre définit l’entrée du variateur à traiter comme la source du signal de retour du contrôleur de boucle fermée 3. Les entrées analogiques X30/11 et X30/12 font référence aux entrées du VLT® General Purpose I/O Card MCB 101.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Pas de fonction||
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
|[102]|Retour bus 3||
|[104]|Sensorless flow|Nécessite une configuration à l’aide du VLT® Motion Control Tool|
|||MCT 10 avec module sans capteur.|

<span id="page-489"></span>

|**Option**|**Nom**|**Description**||
|---|---|---|---|
|[105]|Sensorless pressure|Nécessite une configuration<br>MCT 10 avec module sans ca|à l’aide du VLT® Motion Control Tool<br>pteur.|
|[110]|Air pres. to flow|||
|1-55 Consigne ext.<br>Valeur par défaut :|3<br>0 ExtPID3Unit|Type de paramètre :|Plage, -999999,999 à<br>999999,999 Ext.PID3Unit|
|Process :|Tous les process|Indice de conversion :|-3|
|Type de données :|Int32|Changement pendant<br>l’exploitation :|Vrai|

21-55 Consigne ext. 3

La référence de consigne est utilisée dans la boucle fermée étendue 1. La valeur Consigne ext. 1 est ajoutée à la valeur Source référence ext. 3 sélectionnée au paramètre 21-53 Source référence ext. 3.

#### 21-57 Réf. ext. 3 [unité]

|Valeur par défaut :|0 ExtPID3Unit|Type de paramètre :|Plage, -999999,999 à<br>999999,999 Ext.PID3Unit|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-3|
|Type de données :|Int32|Changement pendant<br>l’exploitation :|Vrai|

Affichage de la valeur de référence du contrôleur de boucle fermée 3.

#### 21-58 Retour ext. 3 [unité]

|Valeur par défaut :|0 ExtPID3Unit|Type de paramètre :|Plage, -999999,999 à<br>999999,999 Ext.PID3Unit|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-3|
|Type de données :|Int32|Changement pendant<br>l’exploitation :|Vrai|

Affichage de la valeur du signal de retour du contrôleur en boucle fermée 3.

#### 21-59 Sortie ext. 3 [%]

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Int32|Changement pendant|Vrai|
|||l’exploitation :||

Affichage de la valeur de sortie du contrôleur de boucle fermée 3.

## 6.21.8 21-6* PID étendu 3

#### 21-60 Contrôle normal/inverse ext 3

|Valeur par défaut :<br>[0] Normal|Type de paramètre :<br>Option|
|---|---|

<span id="page-490"></span>

|Process :|Tous les process|Indice de conversion :<br>–|
|---|---|---|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :<br>Vrai|
|**Option**|**Nom**|**Description**|
|[0*]|Normal|Réduit la sortie lorsque le signal de retour est supérieur à la<br>référence.|
|[1]|Inverse|Augmente la sortie lorsque le signal de retour est supérieur à la<br>référence.|

#### 21-41 Gain proportionnel ext 2

|Valeur par défaut :|0,01|Type de paramètre :|Plage, 0=Inactif à 10|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant|Vrai|
|||l’exploitation :||

Le gain proportionnel indique le facteur d’amplification de l’erreur entre le signal de retour et la consigne. Si (erreur x gain) se déclenche avec une valeur égale à celle définie dans le paramètre 20-14 Réf./retour maximum, le contrôleur du PID essaie de modifier la fréquence de sortie égale à celle définie dans le paramètre 4-13 Vit.mot., limite supér. [tr/min]/paramètre 4-14 Vitesse moteur limite haute [Hz]. La fréquence de sortie est toutefois limitée par ce réglage.

Calculer l’intervalle proportionnel (erreur entraînant une variation en sortie dans une plage de 0 à 100 %) à l’aide de cette formule :

![](../_img/p0490-06.png){width=196px}

#### 21-62 Tps intégral ext. 3

|Valeur par défaut :|10000 s|Type de paramètre :|0,01-10000=Off s|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint32|Changement pendant<br>l’exploitation :|Vrai|

Au fur et à mesure, l’intégrateur accumule un gain à la sortie du contrôleur du PID tant qu’il y a un écart entre la référence/la consigne et les signaux de retour. Le gain est proportionnel à l’ampleur de l’écart. Cela garantit que l’écart (erreur) est proche de zéro. Si le temps d’intégration est réglé sur une valeur faible, le système réagit rapidement à tout écart. Une valeur trop faible risque toutefois d’affecter la stabilité de contrôle. La valeur définie correspond au temps nécessaire à l’intégrateur pour ajouter un gain égal à la valeur proportionnelle d’un écart donné. Si la valeur est réglée sur 10000, le contrôleur agit comme un contrôleur proportionnel pur avec une bande P fondée sur la valeur définie au paramètre 20-93 Gain proportionnel PID. En l’absence d’écart, la sortie du contrôleur proportionnel est égale à 0.

21-63 Temps de dérivée ext. 3

|Valeur par défaut :|0 s|Type de paramètre :|Plage, 0=Inactif à 10 s|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant|Vrai|
|||l’exploitation :||

<span id="page-491"></span>

Le différenciateur ne réagit pas à une erreur constante. Il apporte un gain uniquement lorsque le signal de retour change. Plus le signal de retour change rapidement, plus le gain du différentiateur est important.

#### 21-64 Limit.gain.D gain diff.

|Valeur par défaut :|5|Type de paramètre :|Plage, 1 à 50|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-1|
|Type de données :|Uint16|Changement pendant|Vrai|
|||l’exploitation :||

21-66 Ext. 3 On Reference Bandwidth

|Valeur par défaut :|5 %|Type de paramètre :|Plage, 0 à 200 %|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Saisir la largeur de bande sur référence. Lorsque l’erreur du régulateur PID (différence entre la référence et le retour) est inférieure à la valeur de ce paramètre, le bit d’état Sur réf. est haut.
