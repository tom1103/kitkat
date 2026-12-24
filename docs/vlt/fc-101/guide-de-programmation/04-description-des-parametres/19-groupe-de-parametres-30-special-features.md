# 4.19 Groupe de paramètres 30- Special Features

## 4.19.1 30-2* Adv. Start Adjust

Groupe de paramètres pour les réglages de démarrage avancés.

#### 30-22 Locked Rotor Protection

|**Valeur par défaut :**|[0] Off|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Régler la détection de rotor bloqué pour les moteurs PM.

|**Option**|**Nom**|
|---|---|
|[0]*|Off|
|[1]|On|

#### 30-23 Locked Rotor Detection Time [s]

|**Valeur par défaut :**|0.10 s|**Type de paramètre :**|Plage (0.05–1.00 s)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|-2|
|**Type de données :**|Uint8|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Régler le temps de détection de rotor bloqué en secondes pour les moteurs PM.

## 4.19.2 30-5* Unit Configuration

Groupe de paramètres de configuration du fonctionnement de l’unité interne.

#### 30-58 LockPassword

|**Valeur par défaut :**|[0] No|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**<br>**l’exploitation :**|Vrai|
|**Option**|**Nom**|**Description**||
|[0]*|No|Le mot de passe défini aupa<br>peut pas être contourné à l’a<br>+ [▼]).|ramètre 0-60 Main Menu Passwordne<br>ide des touches du LCP ([_Menu_] + [▲]|
|[1]|Yes|Le mot de passe défini aupa<br>peut être contourné à l’aide<br>[▼]).|ramètre 0-60 Main Menu Password<br>des touches du LCP ([_Menu_] + [▲] +|

<span id="page-203"></span>
