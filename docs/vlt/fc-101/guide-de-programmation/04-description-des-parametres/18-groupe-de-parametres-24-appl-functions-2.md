# 4.18 Groupe de paramètres 24- Appl. Functions 2

## 4.18.1 24-0* Fire Mode

**ATTENTION**

#### DOMMAGES MATÉRIELS ET BLESSURES

La non-interruption du variateur en raison du fonctionnement du mode incendie risque de provoquer une surpression et d’endommager le système et ses composants, notamment les registres et conduits d’air. Le variateur lui-même risque d’être endommagé et peut entraîner des dommages ou provoquer un incendie.

l Vérifier que le système est conçu correctement et que les composants utilisés sont soigneusement sélectionnés.

- Vérifier que les systèmes de ventilation fonctionnant dans des applications liées à la sécurité des personnes sont homologués par les services locaux de protection contre l’incendie.

<span id="page-194"></span>

#### Contexte

Le mode incendie est utilisé dans les situations critiques, lorsqu’il est impératif que le moteur continue à fonctionner, quelles que soient les fonctions de protection normale du variateur. Il peut s’agir de ventilateurs d’aération dans les tunnels ou les cages d’escaliers par exemple, où le fonctionnement continu du ventilateur facilite l’évacuation sûre du personnel en cas d’incendie. Certaines options de la fonction mode incendie permettent de ne pas tenir compte des conditions d’alarme et d’arrêt et de laisser ainsi le moteur fonctionner sans interruption.

#### Activation

Le mode incendie est activé uniquement via les bornes d’entrées digitales. Voir le groupe de paramètres 5-1* Digital Inputs.

#### Messages affichés

Lorsque le mode incendie est activé, l’affichage affiche le message d’état _Fire Mode_ . Une fois le mode incendie désactivé, le message d’état disparaît.

Si une alarme affectant la garantie (voir le paramètre 24-09 FM Alarm Handling) se produit alors que le variateur est en mode incendie, l’affichage affiche le message d’état _Fire Mode Limits Exceeded_ . Une fois que ce message d’état s’affiche, il reste affiché tant qu’un cycle de mise hors/sous tension n’a pas été effectué. Le variateur enregistre et mémorise automatiquement la condition, et la garantie est annulée si le variateur est renvoyé à des fins d’entretien. Il est possible de configurer les sorties digitales et relais pour les messages d’état _Fire Mode Active_ . Voir le groupe de paramètres 5-3* Digital Outputs et le groupe de paramètres 5-4* Relays. Accéder aux messages d’état _Fire Mode_ et _Fire Mode Limits Exceeded_ via le mot d’état élargi.

**Tableau 21: Messages affichés en mode incendie**

|**Message**|**Type**|**LCP**|**Message**|**Mot d’avertissement**|**Mot d’état élargi 2**|
|---|---|---|---|---|---|
|||||**2**||
|Fire Mode|État|+|+||+(bit 25)|
|Fire Mode Limits Exceeded|État|+|+||+(bit 27)|

#### Journal

Le journal du mode incendie donne une vue d’ensemble des événements liés au mode incendie, voir aussi le groupe de paramètres 18-1* Fire Mode Log. Le journal comporte au maximum les 10 derniers événements. Fire Mode Limits Exceeded a une priorité supérieure à Fire Mode Active. Le journal ne peut pas être remis à zéro.

Les événements suivants sont enregistrés :

- Mode incendie activé.

- Fire Mode Limits Exceeded (alarmes affectant la garantie).

Toutes les autres alarmes survenant lorsque le mode incendie est actif sont enregistrées comme d’habitude.

**REMARQUE**

Lors d’un fonctionnement en mode incendie, toutes les commandes d’arrêt du variateur sont ignorés, y compris roue libre, lâchage et verrouillage externe.

**REMARQUE**

Si la commande [11] Start Reversing est définie sur une borne d’entrée digitale au paramètre 5-10 Terminal 18 Digital Input, le variateur interprète cela comme une commande d’inversion.

#### 24-00 FM Function

|**Valeur par défaut :**<br>[0] Disabled|**Type de paramètre :**|Option|
|---|---|---|

<span id="page-195"></span>

|**Process :**|1 process||**Indice de conversion :**|–|
|---|---|---|---|---|
|**Type de données :**|Uint8||**Changement pendant**<br>**l’exploitation :**|Vrai|

Sélectionner la fonction à exécuter au passage en mode incendie.

|||**REMARQUE**|||
|---|---|---|---|---|
|En mode incendie, les alarmes sont générées ou ignorées selon la sélection faite au paramètre 24-09 FM Alarm Handling .|||||
|**Option**|**Nom**||**Description**||
|[0]*|Disabled||La fonction mode incendie n’est pas active.||
|[1]|Forward with Single-Ref||Dans ce mode, le moteur continue à tourner dans le sens horaire.<br>La référence provient du paramètre 24-05 FM Preset Reference .||
|[2]|Reverse with Single-Ref||Dans ce mode, le moteur continue à tourner dans le sens<br>antihoraire. La référence provient du paramètre 24-05 FM Preset<br>Reference .||
|[3]|Coast||Quand ce mode est actif, la sortie est désactivée et le moteur peut<br>se mettre en roue libre jusqu’à l’arrêt. Lorsque le paramètre 24-01<br>Fire Mode Configuration est réglé sur [3] Closed Loop , ce mode ne<br>peut pas être sélectionné.||
|[4]|Fwd/Rev with Single-Ref||Dans ce mode, le moteur continue à tourner dans le sens<br>horaire. Lors de la réception d’un signal d’inversion, le moteur<br>fonctionne dans le sens antihoraire. Si le paramètre 24-01 Fire<br>Mode Configuration est réglé sur [3] Closed Loop , le moteur<br>ne peut pas fonctionner dans le sens antihoraire. La référence<br>provient du paramètre 24-05 FM Preset Reference .||
|[5]|Forward with Multi-Ref||Dans ce mode, le moteur continue à tourner dans le sens<br>horaire. La référence provient du paramètre 24-08 Mul FM Preset<br>Reference .||
|[6]|Reverse with Multi-Ref||Dans ce mode, le moteur continue à tourner dans le sens<br>antihoraire. La référence provient du paramètre 24-08 Mul FM<br>Preset Reference .||
|[7]|Fwd/Rev with Multi-Ref||Dans ce mode, le moteur continue à tourner dans le sens<br>horaire. Lors de la réception d’un signal d’inversion, le moteur<br>fonctionne dans le sens antihoraire. Si le paramètre 24-01 Fire<br>Mode Configuration est réglé sur [3] Closed Loop , le moteur<br>ne peut pas fonctionner dans le sens antihoraire. La référence<br>provient du paramètre 24-08 Mul FM Preset Reference .||

#### 24-01 Fire Mode Configuration

|**Valeur par défaut :**|[0] Open Loop|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Sélectionner pour utiliser les fonctionnements en boucle ouverte ou fermée.

<span id="page-196"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Open Loop|Sélectionner le fonctionnement en boucle ouverte.|
|[3]|Process Closed Loop|La vitesse du moteur est déterminée par une référence provenant<br>du régulateur PI intégré qui change la vitesse du moteur dans le<br>cadre d’un processus de contrôle en boucle fermée (une pression<br>ou un débit constant, par exemple). Configurer le régulateur PI<br>dans legroupe de paramètres 20-8* PI Basic Settinget legroupe<br>de paramètres 20-9* PI Controller.|

**REMARQUE**

Lorsque ce paramètre est réglé sur [3] Process Closed Loop, les commandes _Reversing_ et _Start Reversing_ n’inversent pas le sens du moteur.

#### 24-03 Fire Mode Min Reference

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (-4999.000–4999.000<br>FireModeUnit)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|-3|
|**Type de données :**|Int32|**Changement pendant**<br>**l’exploitation :**|Vrai|

La référence minimale est la valeur minimum pouvant être obtenue en additionnant les références. La valeur et l’unité de la référence minimale correspondent à la configuration du paramètre 1-00 Configuration Mode et à l’unité du paramètre 20-12 Reference/Feedback Unit.

#### 24-04 Fire Mode Max Reference

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (-4999.000–4999.000<br>FireModeUnit)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|-3|
|**Type de données :**|Int32|**Changement pendant**<br>**l’exploitation :**|Vrai|

La référence maximale est la valeur maximum pouvant être obtenue en additionnant toutes les références. La valeur et l’unité de la référence maximale correspondent à la configuration du paramètre 1-00 Configuration Mode et à l’unité du paramètre 20-12 Reference/ Feedback Unit.

#### 24-05 FM Preset Reference

|**Valeur par défaut :**|0%|**Type de paramètre :**|Plage (-100–100%)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|0|
|**Type de données :**|Int16|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Saisir la référence prédéfinie/la consigne requise sous forme de pourcentage de la référence maximale du mode incendie réglée en Hz.

#### 24-06 Fire Mode Reference Source

|**Valeur par défaut :**|[0] No function|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|–|

<span id="page-197"></span>

|**Type de données :**<br>Uint8|**Changement pendant**<br>**l’exploitation :**|Vrai|
|---|---|---|

Sélectionner l’entrée à utiliser pour le signal de référence du mode incendie.

|**Option**|**Nom**|
|---|---|
|[0]*|No function|
|[1]|Analog input 53|
|[2]|Analog input 54|
|[7]|Pulse input 29|

![](../_img/p0197-04.png){width=364px}

#### 24-07 Fire Mode Feedback Source

|**Valeur par défaut :**|[0] No function|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Ce par. définit quelle entrée du variateur devrait être traitée comme la source du signal de retour.

|**Option**|**Nom**|
|---|---|
|[0]*|No function|
|[1]|Analog input 53|
|[2]|Analog input 54|
|[3]|Pulse input 29|
|[100]|Bus feedback 1|
|[101]|Bus feedback 2|

#### 24-08 Mul FM Preset Reference

|**Valeur par défaut :**|0.00%|**Type de paramètre :**|Plage (-100.00–100.00%),<br>tableau [8]|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|-2|
|**Type de données :**|Int16|**Changement pendant**<br>**l’exploitation :**|Vrai|

Saisir réf. prédéfinie multiple/consigne requise pour fct en mode incendie. Pour sélectionner les références dédiées, sélectionner le bit de référence de mode incendie 0/1/2 [190], [191], ou [192] pour les entrées digitales correspondantes dans le groupe de paramètres 5-1* Digital Inputs.

#### 24-09 FM Alarm Handling

|**Valeur par défaut :**|[1] Trip, Crit.Alarms|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**<br>**l’exploitation :**|False|

Ce par. permet de tester le fct en mode incendie, mais tous les états d’alarme sont activés normalement (reset manuel).

<span id="page-198"></span>

**REMARQUE**

Certaines alarmes peuvent affecter la durée de vie du variateur. Si l’une de ces alarmes ignorées survient en mode incendie, un journal de cet événement est enregistré dans le journal du mode incendie.

Dans ce journal, les 10 derniers événements d’alarmes affectant la garantie, l’activation et la désactivation du mode incendie sont enregistrés.

**REMARQUE**

Le réglage du paramètre 14-20 Reset Mode n’est pas pris en compte si le mode incendie est actif (voir le groupe de paramètres 24-0* Fire Mode).

**Tableau 22: Trait.alarm.mode incendie**

|**N° défaut**||**Texte de défaut**|**Alarmes critiques**|**Alarmes affectant la garantie**|
|---|---|---|---|---|
|4||Mains Ph. Loss|–|x|
|7||DC overvolt|x|–|
|8||DC undervolt|x|–|
|9||Inverter Overld.|–|x|
|13||Overcurrent|x|–|
|14||Earth Fault|x|–|
|16||Short Circuit|x|–|
|38||Internal Fault|x|–|
|69||Pwr. Card Temp|–|x|
|**Option**|**Nom**||**Description**||
|[0]|Trip+Reset, Critical Alarms||Si ce mode est sélectionn<br>ignorant la plupart des ala<br>le variateur. Des alarmes c<br>pas être supprimées mais<br>possible (reset automatiq|é, le variateur continue à fonctionner,<br>rmes, même si cela peut endommager<br>ritiques sont des alarmes qui ne peuvent<br>une tentative de redémarrage est<br>ue à l’infini).|
|[1]*|Trip, Crit|. Alarms|En cas d’alarme critique, l<br>automatiquement (reset|e variateur s’arrête et ne redémarre pas<br>manuel).|
|[2]|Trip, All|Alarms/Test|Il est possible de tester le<br>tous les états d’alarme so|fonctionnement en mode incendie, mais<br>nt activés normalement (reset manuel).|

## 4.18.2 24-1* Drive Bypass

En cas de roue libre en mode incendie (voir le paramètre 24-00 FM Function), le variateur comporte une fonction permettant d’activer automatiquement un bipasse électromécanique externe.

Le bipasse fait commuter le moteur sur une exploitation directe sur le secteur. L’une des sorties digitales ou l’un des relais du variateur active le bipasse externe, selon la programmation du groupe de paramètres 5-3* Digital Outputs ou du groupe de paramètres 5-4* Relays.

**REMARQUE**

Le bipasse variateur ne peut pas être désactivé si le mode incendie est activé. Il faut soit annuler le signal de commande du mode incendie, soit couper l’alimentation du variateur.

<span id="page-199"></span>

Lorsque la fonction bipasse variateur est activée, l’affichage du LCP affiche le message d’état _Drive bypass_ . Ce message est prioritaire par rapport aux messages d’état du mode incendie. Lorsque la fonction bipasse variateur automatique est activée, cela déclenche le bipasse externe selon l’Illustration 20.

![](../_img/p0199-02.png){width=684px}

**Illustration 20: Drive Bypass**

Relever l’état dans le mot d’état élargi 2, bit numéro 24.

#### 24-10 Drive Bypass Function

|**Valeur par défaut :**|[0] Disabled|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**<br>**l’exploitation :**|Vrai|

Cette fonction permet de désactiver ou d’activer le bipasse variateur en mode incendie.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Disabled|Désactiver la fonction.|
|[2]|Enabled (Fire Mode only)|Si la temporisation expire avant que les tentatives de reset ne<br>soient terminées, la fonction de bipasse déclenche un arrêt en cas<br>d’alarmes critiques, de roue libre ou de temporisation du bipasse.|

#### 24-11 Drive Bypass Delay Time

|**Valeur par défaut :**|0 s|**Type de paramètre :**|Plage (0–600 s)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|0|
|**Type de données :**|Uint16|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Programmable par incréments de 1 s. Une fois la fonction de bipasse activée selon le réglage du paramètre 24-10 Drive Bypass Function, la temporisation de bipasse commence. Si plusieurs tentatives de redémarrage du variateur ont été définies, la temporisation continue lorsque le variateur essaie de redémarrer. Si le moteur redémarre pendant le délai de temporisation du bipasse, la temporisation est réinitialisée.

Si le moteur ne redémarre pas à la fin de la temporisation de bipasse, le relais de bipasse variateur, qui a été programmé pour le bipasse au paramètre 5-40 Function Relay, est activé.

<span id="page-200"></span>

Lorsqu’aucune tentative de redémarrage n’a été programmée, la temporisation fonctionne pendant la période prévue dans ce paramètre et active ensuite le relais de bipasse variateur, qui a été programmé pour le bipasse au paramètre 5-40 Function Relay.

## 4.18.3 24-9* Multi-Motor Funct.

Ce groupe de par. comporte des fonct. de détection des situations de charge insuffisante et surcharge dans applications multimoteurs.

#### 24-90 Missing Motor Function

|**Valeur par défaut :**|[0] Off|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Sélectionner l’action à effectuer si le courant du moteur descend sous la limite calculée comme une fonction de la fréquence de sortie. La fonction permet de détecter, par exemple, un moteur manquant dans des applications multimoteurs.

|**Option**|**Nom**|
|---|---|
|[0]*|Off|
|[1]|Warning|

#### 24-91 Missing Motor Coefficient 1

|**Valeur par défaut :**|0.0000|**Type de paramètre :**|Plage (-10.0000–10.0000)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|-4|
|**Type de données :**|Int32|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Saisir le coefficient cubique de la fonct. détection moteur manquant, multiplié par 1000.

#### 24-92 Missing Motor Coefficient 2

|**Valeur par défaut :**|0.0000|**Type de paramètre :**|Plage (-100.0000–100.0000)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|-4|
|**Type de données :**|Int32|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Saisir le coefficient quadratique de la fonction de détection de moteur manquant, multiplié par 1000.

#### 24-93 Missing Motor Coefficient 3

|**Valeur par défaut :**|0.0000|**Type de paramètre :**|Plage (-100.0000–100.0000)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|-4|
|**Type de données :**|Int32|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Saisir le coefficient linéaire de la fonction de détection de moteur manquant.

#### 24-94 Missing Motor Coefficient 4

|**Valeur par défaut :**|0.000|**Type de paramètre :**|Plage (-500.000–500.000)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|-3|

<span id="page-201"></span>

|**Type de données :**|Int32|**Changement pendant**<br>**l’exploitation :**|Vrai|
|---|---|---|---|

Saisir la constante de la fonction de détection de moteur manquant.

#### 24-95 Locked Rotor Function

|**Valeur par défaut :**|[0] Off|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**<br>**l’exploitation :**|Vrai|

Sélectionner l’action à effectuer si le courant du moteur est supérieur à la limite calculée comme une fonction de la fréquence de sortie. La fonction permet de détecter par exemple un rotor bloqué dans des applications multimoteurs.

|**Option**|**Nom**|
|---|---|
|[0]*|Off|
|[1]|Warning|

#### 24-96 Locked Rotor Coefficient 1

|**Valeur par défaut :**|0.0000|**Type de paramètre :**|Plage (-10.0000–10.0000)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|-4|
|**Type de données :**|Int32|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Saisir le coefficient cubique de la fonct. détection rotor verrouillé, multiplié par 1000.

#### 24-97 Locked Rotor Coefficient 2

|**Valeur par défaut :**|0.0000|**Type de paramètre :**|Plage (-100.0000–100.0000)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|-4|
|**Type de données :**|Int32|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Saisir le coefficient quadratique de la fonction de détection de rotor verrouillé, multiplié par 1000.

#### 24-98 Locked Rotor Coefficient 3

|**Valeur par défaut :**|0.0000|**Type de paramètre :**|Plage (-100.0000–100.0000)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|-4|
|**Type de données :**|Int32|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Saisir le coefficient linéaire de la fonction de détection de rotor verrouillé.

#### 24-99 Locked Rotor Coefficient 4

|**Valeur par défaut :**|0.000|**Type de paramètre :**|Plage (-500.000–500.000)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|-3|

<span id="page-202"></span>

**Type de données :** Int32 **Changement pendant** Vrai **l’exploitation :**

Saisir la constante de la fonction de détection de rotor verrouillé.
