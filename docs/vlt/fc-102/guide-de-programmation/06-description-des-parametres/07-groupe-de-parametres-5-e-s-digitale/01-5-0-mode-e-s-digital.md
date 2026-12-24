# 6.7.1 5-0* Mode E/S digital

Ce groupe de paramètres contient des paramètres de configuration de l’entrée et de la sortie à l’aide de NPN et PNP.

### 5-00 Mode E/S digital

|Valeur par défaut :|[0] PNP|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :|Faux|

**REMARQUE**

Lancer un cycle de puissance pour activer le paramètre une fois qu’il a été modifié.

Les entrées digitales et les sorties digitales programmées sont pré-programmables pour fonctionner sur des systèmes PNP ou NPN.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|PNP|Action sur les impulsions directionnelles positives (↕). Les<br>systèmes PNP sont ramenés à GND.|
|[1]|NPN|Action sur les impulsions directionnelles négatives (↕). Les<br>systèmes NPN sont réglés sur +24 V (en interne dans le variateur).|

### 5-01 Mode born.27

|Valeur par défaut :|[0] Entrée|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

<span id="page-149"></span>

|**Option**|**Nom**|**Description**||
|---|---|---|---|
|[0]*|Entrée|Définit la borne 27 comme une entrée digitale.||
|[1]|Sortie|Définit la borne 27 comme une sortie digitale.||
|5-02 Mode born.29||||
|Valeur par défaut :|[0] Entrée|Type de paramètre :|Option|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :|Vrai|
|**Option**|**Nom**|**Description**||
|[0]*|Entrée|Définit la borne 29 comme une entrée digitale.||
|[1]|Sortie|Définit la borne 29 comme une sortie digitale.||
