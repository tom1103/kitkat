# 6.32 Groupe de paramètres 40- Special Settings

## 6.32.1 40-1* Aux. Functions Control

40-10 Kin. Back-up UdcRef

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 300 à 1080 V|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

Régler la tension du bus CC pour le mode sauvegarde cinétique. Pour régler une tension du bus CC plus élevée en cas de défaut déséquilibré, régler le paramètre 14-10 Panne secteur sur [4] Sauvegarde cinétique et laisser le paramètre 40-14 Mains Loss Duration comme défini. Si un maintien de l’alimentation n’est pas nécessaire, régler le paramètre 14-10 Panne secteur sur [1] Décélération ctrlée, [2] Ctrl. ramp-down, trip ou [5] Sauv. cinétiq&alarm.

40-11 Kin. Back-up Integral Time

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 0,001 à 1000 s|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-3|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

La valeur du temps d’intégration du contrôleur de sauvegarde cinétique permet d’optimiser la réponse de tension du bus CC. En cas de capacité externe sur le bus CC, augmenter la valeur. Pour obtenir une réponse de contrôle rapide, diminuer la valeur. Cependant, si la valeur est trop basse, le process devient instable.

#### 40-12 Kin.Back-up Lead Filter Time

|Valeur par défaut :|0,150 s|Type de paramètre :|Plage, 0,001 à 1000 s|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-3|

![](../_img/p0649-17.png){width=720px}

<span id="page-650"></span>

Type de données : Uint16 Changement pendant Vrai l’exploitation :

**REMARQUE**

Ce paramètre est disponible uniquement en mode contrôle VVC+.

Ce paramètre spécifie le temps de filtrage du contrôleur de sauvegarde cinétique. Augmenter cette valeur pour assurer une commande stable de la tension du bus CC pour les applications à forte inertie.

#### 40-13 Kin. Back-up Min Run Time

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 0,005 à 2 s|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-3|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

Temps de fonctionnement minimal de la sauvegarde cinétique. Le contrôle de la sauvegarde cinétique doit fonctionner pendant ce temps, même si la tension réseau peut se rétablir pendant ce temps. L’objectif de cette fonction est d’éviter que le variateur n’entre et ne sorte fréquemment du mode de sauvegarde cinétique en cas de fluctuations de la tension réseau.

#### 40-14 Mains Loss Duration

|Valeur par défaut :|60,00 s|Type de paramètre :|Plage, 0,05 à 60,00 s|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|UInt16|Changement pendant|Vrai|
|||l’exploitation :||

Saisir la valeur maximale de la durée de perte réseau. Lorsque le paramètre 14-10 Panne secteur = [4] Sauvegarde cinétique, la tension du bus CC augmente jusqu’à la valeur définie au paramètre 40-10 Kin. Back-up UdcRef. Le variateur revient ensuite au fonctionnement normal. Le variateur autorise deux défauts de réseau successifs. Un troisième défaut de réseau déclenche un arrêt. Régler ce paramètre sur 60 s pour désactiver la fonction.

#### 40-15 Kin.Back-up Start Off

|Valeur par défaut :|0.0 V|Type de paramètre :|Plage, -200,0 à 200,0 V|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-1|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

Régler le décalage de tension à ajouter à la référence de la sauvegarde cinétique pour augmenter le gain lorsque la sauvegarde cinétique est activée. Cette fonction est utilisée dans les applications à faible inertie.

## 6.32.2 40-2* PM Motor Specific

#### 40-26 Individual Currents

|Valeur par défaut :|[0] Inactif|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|

<span id="page-651"></span>

|Type de données :<br>Uint8|Changement pendant|Vrai|
|---|---|---|
||l’exploitation :||

Sélectionner si les courants des axes individuels doivent être utilisés ou non pour les calculs d’induction.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Inactif||
|[1]|Actif||

## 6.32.3 40-4* Extend. Alarm Log

Les paramètres de ce groupe sont de type tableau, permettant d’afficher 10 journaux d’alarmes max.. [0] correspond aux dernières données enregistrées et [9] aux plus anciennes. Ce groupe de paramètres fournit des détails sur la référence, la fréquence, le courant du moteur, la tension, la tension du bus CC, l’état et les valeurs du mot de contrôle au moment d’une alarme.

#### 40-40 Alarm Log: Ext. Référence

|Valeur par défaut :|0 %|Type de paramètre :|Plage, -200 à 200 %, tableau [10]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-1|
|Type de données :|Int16|Changement pendant<br>l’exploitation :|Faux|

Afficher la valeur de référence actuelle appliquée sur une base impulsionnelle ou analogique lorsque l’événement enregistré s’est produit.

40-41 Alarm Log: Fréquence

|Valeur par défaut :|0 Hz|Type de paramètre :|Plage, -3276,8 à 3276,7 [Hz],<br>tableau [10]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-1|
|Type de données :|Int16|Changement pendant<br>l’exploitation :|Faux|

Afficher la fréquence réelle du moteur à laquelle l’événement enregistré s’est produit.

#### 40-42 Alarm Log: VLT

|Valeur par défaut :|0 A|Type de paramètre :|Plage, 0 à 10000 A, tableau [10]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Int32|Changement pendant<br>l’exploitation :|Faux|

Afficher le courant du moteur mesuré lorsque l’événement enregistré s’est produit.

#### 40-43 Alarm Log: Tension

|Valeur par défaut :|0 V|Type de paramètre :|Plage, 0 à 6000 V, tableau [10]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint16|Changement pendant|Faux|
|||l’exploitation :||

![](../_img/p0651-17.png){width=720px}

<span id="page-652"></span>

Afficher la tension du moteur lorsque l’événement enregistré s’est produit.

#### 40-44 Alarm Log: DC Link Voltage

|Valeur par défaut :|0 V|Type de paramètre :|Plage, 0 à 10000 V, tableau [10]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :<br>fficher la tension du<br>0-45 Alarm Log: Co|Uint16<br>bus CC lorsque l’événement enre<br>ntrol Word|Changement pendant<br>l’exploitation :<br>gistré s’est produit.|Faux|
|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 65535, tableau [10]|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|V2|Changement pendant<br>l’exploitation :|Faux|

Afficher la tension du bus CC lorsque l’événement enregistré s’est produit.

#### 40-45 Alarm Log: Control Word

Afficher le mot de contrôle envoyé par le variateur lorsque l’événement enregistré s’est produit.

#### 40-46 Alarm Log: élargi

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 65535, tableau [10]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|V2|Changement pendant<br>l’exploitation :|Faux|

Afficher le mot d’état envoyé par le variateur lorsque l’événement enregistré s’est produit. 40-47 Alarm Log: Torque

|Valeur par défaut :|0 Nm|Type de paramètre :|Plage, -30000 à 30000 [Nm],<br>tableau [10]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-1|
|Type de données :|Int32|Changement pendant<br>l’exploitation :|Faux|

Afficher le couple moteur réel lorsque l’événement enregistré s’est produit.

#### 40-48 Alarm Log: CBM Value

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 300 %, tableau [10]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Int32|Changement pendant<br>l’exploitation :|Faux|

Afficher la valeur réelle du CBM pour cette alarme.

40-49 Alarm Log: CBM Threshold

|Valeur par défaut :<br>0 %<br>Type de paramètre :|Plage, 0 à 300 %, tableau [10]|
|---|---|

<span id="page-653"></span>

|Process :|Tous les process|Indice de conversion :|-2|
|---|---|---|---|
|Type de données :|Int32|Changement pendant<br>l’exploitation :|Faux|

Afficher le seuil du CBM pour cette alarme.

## 6.32.4 40-5* Advanced Control Settings

#### 40-50 Flux Sensorless Model Shift

|Valeur par défaut :|–|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Utiliser ce paramètre pour activer ou désactiver la commutation entre le modèle de flux 1 et le modèle de flux 2 à faible vitesse. Voir également le paramètre 1-66 Courant min. à faible vitesse.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Inactif|La commutation entre les modèles de flux 1 et 2 est désactivée.|
|[1]|Actif|La commutation entre les modèles de flux 1 et 2 est activée.|

#### 40-51 Flux Sensorless Corr. gain

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 0,1 à 200,0|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-1|
|Type de données :|Uint32|Changement pendant<br>l’exploitation :|Vrai|

Régler le gain de correction de flux utilisé à basse vitesse.

#### 40-52 Speed PID Anti Windup Gain

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 0 à 500 %|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Int16|Changement pendant<br>l’exploitation :|Vrai|

Ce paramètre de flux est actif dans le variateur lorsque les paramètres suivants sont réglés sur l’une des valeurs répertoriées ici :

- Paramètre 1-00 Mode Config.

   - ¢ [0] Boucle ouverte ou

   - ¢ [1] Boucle fermée ou

   - ¢ [4] Torque open loop

- Paramètre 1-01 Principe Contrôle Moteur

   - ¢ [2] Flux ss retour ou

   - ¢ [3] Flux w/motor feedback

<span id="page-654"></span>

- Paramètre 1-10 Construction moteur

   - ¢ [0] Asynchrone ou

   - ¢ [1] PM, SPM non saillant ou

   - ¢ [2] PM, IPM saillant

#### 40-53 Current PID Anti Windup Gain

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 0 à 500 %|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Int16|Changement pendant|Vrai|
|||l’exploitation :||

Ce paramètre de flux est actif dans le variateur lorsque les paramètres suivants sont réglés sur l’une des valeurs répertoriées ici :

- Paramètre 1-00 Mode Config.

- ¢ [0] Boucle ouverte ou

   - ¢ [1] Boucle fermée ou

   - ¢ [4] Torque open loop

- Paramètre 1-01 Principe Contrôle Moteur

   - ¢ [2] Flux ss retour ou

   - ¢ [3] Flux w/motor feedback

- Paramètre 1-10 Construction moteur

   - ¢ [0] Asynchrone ou

   - ¢ [1] PM, SPM non saillant ou

   - ¢ [2] PM, IPM saillant

#### 40-55 Modulation Index

|Valeur par défaut :|100 %|Type de paramètre :|Plage, 80 à 106 %|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :|Vrai|

**REMARQUE**

Ce paramètre s’applique uniquement aux moteurs IPM et SPM en principe de contrôle VVC+.

Activer ce paramètre en réglant le paramètre 14-03 Surmodulation sur [2] User Defined. Utiliser ce paramètre pour définir l’indice de modulation maximal et ainsi compenser l’application, en particulier si elle fonctionne avec des moteurs de haute puissance sans filtres sinus. L’augmentation de l’indice de modulation maximum augmente la tension du moteur et améliore le rendement et la stabilité. Un réglage trop élevé de l’indice de modulation peut entraîner des ondulations du couple sur l’arbre moteur.

#### 40-56 Rotor Position Estimation Gain

|Valeur par défaut :|100 %|Type de paramètre :|Plage, 10 à 100 %|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint16|Changement pendant|Vrai|
|||l’exploitation :||

<span id="page-655"></span>

En cas de fonctionnement de l’IPM à vitesse élevée, charge élevée et tension réseau basse, il existe un risque accru de fausses alarmes. Pour réduire ce risque, diminuer la valeur, ce qui augmente ensuite la stabilité du contrôle.

## 6.32.5 40-6* IPv6 Settings

#### 40-60 IPv6 Address Assignment

|Valeur par défaut :|[3] Désactiver|Type de paramètre :|Option|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Sélectionner la méthode d’attribution de l’adresse IP. Si [0] Manual est sélectionné, l’adresse IP peut être définie au paramètre 40-61 IPv6 Address. Pour arrêter la communication via IPv6, sélectionner [3] Disable.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Manuel||
|[1]|Auto configuration||
|[2]|DHCPv6||
|[3]*|Désactiver||

#### 40-61 IPv6 Address

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 3 à 39, tableau [4]|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|0|
|Type de données :|VisStr[39]|Changement pendant|Vrai|
|||l’exploitation :||

Utiliser ce paramètre pour configurer l’adresse IP de l’option au format IPv6.

#### 40-62 Prefix Length

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 128, tableau [4]|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|0|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

**REMARQUE**

Si le paramètre 40-60 IPv6 Address est réglé sur [1] Auto Configuration ou [2] DHCPv6, ce paramètre est en lecture seule.

Utiliser ce paramètre pour configurer le sous-masque de l’option.

#### 40-63 Default Gateway

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 3 à 39|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|0|
|Type de données :|VisStr[39]|Changement pendant<br>l’exploitation :|Vrai|

![](../_img/p0655-17.png){width=720px}

<span id="page-656"></span>

Utiliser ce paramètre pour définir la passerelle par défaut pour IPv6.

#### 40-64 DHCPv6 Server

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 3 à 39|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|0|
|Type de données :|VisStr[39]|Changement pendant<br>l’exploitation :|Vrai|

Ce paramètre indique l’adresse IP du serveur DHCPv6 détecté.

#### 40-65 Lease Expires IPv6

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 0 à 0|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|TimD|Changement pendant<br>l’exploitation :|Vrai|

Ce paramètre indique le temps restant pour l’adresse IP actuellement attribuée par le serveur DHCPv6 au format JJ:HH:MM:SS.

#### 40-66 Name Servers IPv6

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 3 à 39, tableau [2]|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|0|
|Type de données :|VisStr[39]|Changement pendant|Vrai|
|||l’exploitation :||

Ce paramètre indique l’adresse IP trouvée sur le serveur DHCPv6.

## 6.32.6 40-8* IoT Settings

#### 40-80 IoT Profile

|Valeur par défaut :|[0] Désactiver|Type de paramètre :|Option|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Sélectionner le profil pour publier les données sur le protocole IoT sélectionné.

|**Option**|**Nom**|**Description**||
|---|---|---|---|
|[0]*|Désactiver|||
|[1]|Profile 1|||
|[2]|Profile 2|||
|[3]<br>0-81 IoT Connecti|Profile 3<br>on Info|||
|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 64, tableau [8]|

#### 40-81 IoT Connection Info

![](../_img/p0656-17.png){width=701px}

<span id="page-657"></span>

|Process :|1 process|Indice de conversion :|0|
|---|---|---|---|
|Type de données :|VisStr[64]|Changement pendant|Vrai|
|||l’exploitation :||

Affiche les informations d’état et de configuration du protocole IoT actuel.

## 6.32.7 40-9* Security

#### 40-90 UUID

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 36 à 36|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|0|
|Type de données :|VisStr[36]|Changement pendant<br>l’exploitation :|Vrai|

L’identificateur unique universel (UUID) identifie cet appareil sur le réseau.

#### 40-92 802.1X Port-Based Network Access Control

|Valeur par défaut :|[0] Désactivé|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Utiliser ce paramètre pour définir le protocole utilisé pour le contrôle d’accès aux ports réseau via 802.1X.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Désactiver||
|[1]|Enable EAP-TLS||

#### 40-99 Protocol Status Word

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 0xFFFFFFFF, tableau<br>[10]|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|0|
|Type de données :|Uint32|Changement pendant<br>l’exploitation :|Vrai|

Ce paramètre indique le mot d’état du protocole pour le variateur en code hexadécimal.
