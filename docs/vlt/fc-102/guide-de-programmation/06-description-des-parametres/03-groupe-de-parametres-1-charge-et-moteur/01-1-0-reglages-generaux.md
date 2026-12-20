# 6.3.1 1-0* Réglages généraux

Définir si le variateur fonctionne en boucle ouverte ou en boucle fermée.

### 1-00 Mode Config.

|Valeur par défaut :|–|Type de paramètre :|Option|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

**REMARQUE**

Ce paramètre ne peut pas être modifié lorsque le moteur est en marche.

**REMARQUE**

Lorsque ce paramètre est réglé sur [3] Boucle fermée, les ordres Inversion et Démarrage avec inversion n’inversent pas le sens du moteur.

Sélectionner le principe de fonctionnement d’application à utiliser quand une référence distante est active (c.-à-d. via une entrée analogique ou bus de terrain). Une référence distante peut uniquement être active lorsque le paramètre 3-13 Type référence est réglé sur [0] Mode Hand/Auto ou [1] A distance.

<span id="page-81"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Boucle ouverte|La vitesse du moteur est déterminée par l’application d’une<br>référence de vitesse ou par le réglage de la vitesse en mode Hand<br>on. La boucle ouverte est également utilisée si le variateur fait<br>partie d’un système de boucle fermée basé sur un contrôleur du<br>PID externe fournissant un signal de référence de vitesse comme<br>sortie.|
|[3]|Boucle fermée|La vitesse du moteur est déterminée par une référence provenant<br>du contrôleur du PID intégré qui change la vitesse du moteur<br>dans le cadre d’un processus de contrôle en boucle fermée<br>(une pression ou un débit constant, par exemple). Configurer le<br>contrôleur du PID dans le_groupe de paramètres 20-** Retour_ou via<br>la configuration des fonctions accessible en appuyant sur [Quick<br>Menu].|

### 1-01 Principe Contrôle Moteur

|Valeur par défaut :|[1] VVC+|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :|Faux|

Sélectionner le principe de contrôle du moteur à employer.

REMARQUE : Le flux sans capteur n’est pas disponible car il doit être activé par défaut via un code de licence ou commandé en usine.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|U/f||
|[1]*|VVC+|Le principe de contrôle vectoriel de tension convient à la plupart<br>des applications. L’avantage principal du mode VVC+ est le<br>recours à un modèle de moteur robuste.|
|[2]|Flux sans capteur|Contrôle vectoriel du flux sans retour du codeur, pour une<br>installation simple et une robustesse face aux changements|
|||soudains de charge.|

### 1-03 Caract. couple

|Valeur par défaut :|–|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

**REMARQUE**

Sélectionner la caractéristique de couple nécessaire. VT et AEO permettant de faire des économies d’énergie.

<span id="page-82"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Couple compresseur|Pour la commande de vitesse des compresseurs à vis et à spirale.<br>Fournit une tension optimisée pour une caractéristique de charge<br>de couple constant du moteur dans toute la plage s’étendant<br>jusqu’à 10 Hz.|
|[1]|Couple variable|Pour la commande de vitesse des pompes centrifuges et<br>des ventilateurs. À utiliser également en cas de commande<br>de plusieurs moteurs sur le même variateur (p. ex. multiples<br>ventilateurs de condenseur ou de tour de refroidissement). Fournit<br>une tension optimisée pour une caractéristique de charge au carré<br>du moteur.|
|[2]|Optim.AUTO énergie CT|Pour une commande de vitesse avec efficacité énergétique<br>optimale des compresseurs à vis et à spirale. Fournit une tension<br>optimisée pour une caractéristique de charge de couple constant<br>du moteur dans toute la plage s’étendant jusqu’à 15 Hz. La<br>caractéristique d’optimisation automatique de l’énergie (AEO)<br>adapte aussi la tension à la situation exacte de la charge de<br>courant, réduisant ainsi la consommation et le bruit du moteur.<br>Pour atteindre des performances optimales, définir correctement<br>le facteur de puissance du moteur cos phi. Cette valeur est définie<br>auparamètre 14-43 Cos phi moteur. La valeur par défaut de ce<br>paramètre est automatiquement ajustée lorsque les données du<br>moteur sont programmées. Ces réglages garantissent une tension<br>optimale du moteur. Si le facteur de puissance du moteur cos phi<br>nécessite un ajustement, une fonction AMA peut être exécutée<br>à l’aide duparamètre 1-29 Adaptation auto. au moteur (AMA).<br>Il est rarement nécessaire d’adapter le paramètre de facteur de<br>puissance du moteur manuellement.|
|[3]|Optim.AUTO énergie VT|Permet d’assurer une commande de vitesse écoénergétique<br>optimale des pompes centrifuges et des ventilateurs. Fournit une<br>tension optimisée pour une caractéristique de charge de couple<br>au carré du moteur. La caractéristique d’optimisation automatique<br>de l’énergie (AEO) adapte aussi la tension à la situation exacte<br>de la charge de courant, réduisant ainsi la consommation et le<br>bruit du moteur. Pour atteindre des performances optimales,<br>définir correctement le facteur de puissance du moteur cos phi.<br>Cette valeur est définie auparamètre 14-43 Cos phi moteur. Ce<br>paramètre a une valeur par défaut et il est automatiquement<br>ajusté au moment de la programmation des données du moteur.<br>Ces réglages garantissent une tension optimale du moteur. Si le<br>facteur de puissance du moteur cos phi nécessite un ajustement,<br>une fonction AMA peut être exécutée à l’aide duparamètre 1-29<br>Adaptation auto. au moteur (AMA). Il est rarement nécessaire<br>d’adapter le paramètre de facteur de puissance du moteur<br>manuellement.|

1-05 Configuration mode Local

|Valeur par défaut :|[0] Boucle ouverte|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|

![](../../_img/p0082-04.png){width=701px}

<span id="page-83"></span>

|Type de données :<br>Uint8|Changement pendant|Vrai|
|---|---|---|
||l’exploitation :||

Sélectionner le mode de configuration de l’application (paramètre 1-00 Mode Config.), à savoir le principe de contrôle de l’application, à utiliser quand une référence locale (LCP) est active. Une référence locale peut uniquement être active lorsque le paramètre 3-13 Type référence est réglé sur [0] Mode Hand/Auto ou [2] Local . Par défaut, la référence locale est uniquement active en mode Hand on.

|**Option**|**Nom**|**Description**||
|---|---|---|---|
|[0]*|Boucle ouverte|||
|[2]<br>-06 Sens horaire|= mode par. 1-00|||
|Valeur par défaut :|[0] Normal|Type de paramètre :|Option|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :|Faux|

### 1-06 Sens horaire

**REMARQUE**

Ce paramètre ne peut pas être réglé lorsque le moteur est en marche.

Ce paramètre définit le terme sens horaire correspondant à la flèche de direction du LCP. Permet de changer facilement le sens de rotation de l’arbre sans intervertir les fils du moteur.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Normal|L’arbre moteur tourne dans le sens horaire lorsque le variateur est|
|||raccordé au moteur comme suit : U⇒U, V⇒V et W⇒W.|
|[1]|Inverse|L’arbre moteur tourne dans le sens antihoraire lorsque le variateur<br>est raccordé au moteur comme suit : U⇒U, V⇒V et W⇒W.|
|[2]|Inverse all|Inverse le sens du moteur, le sens du signal de retour et le|
|||décalage de l’angle sur le moteur PM.|
