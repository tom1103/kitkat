# 6.2.6 0-4* Clavier LCP

Activer, désactiver et protéger par mot de passe les touches individuelles sur le LCP.

### 0-40 Touche [Hand On] sur LCP

|Valeur par défaut :|[1] Activé|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

<span id="page-69"></span>

|**Option**|**Nom**|**Description**||
|---|---|---|---|
|[0]|Désactivé|Aucun effet lorsque [Hand On] est actionné. Sélectionner [0]<br>Désactivé pour éviter tout démarrage accidentel du variateur en<br>mode Hand on.||
|[1]*|Activé|Le LCP passe en mode Hand on directement lorsque [Hand On] est<br>actionné.||
|[2]|Mot de passe|Une fois [Hand On] actionné, un mot de passe est nécessaire. Si le<br>paramètre 0-40 Touche [Hand on] sur LCP est compris dans Mon<br>menu personnel , définir le mot de passe au paramètre 0-65 Mot de<br>passe menu personnel . Sinon définir le mot de passe au paramètre<br>0-60 Mt de passe menu princ .||
|[3]|Activé sans OFF|||
|[4]|Mot de passe ss OFF|||
|[5]|Activé avec OFF|||
|[6]|Mot passe avec OFF|||
|[9]|Enabled, ref=0|||

### 0-41 Touche [Off] sur LCP

|Valeur par défaut :|[1] Activé|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :|Vrai|
|**Option**|**Nom**|**Description**||
|[0]|Désactivé|Évite tout arrêt accidentel du variateur.||
|[1]*|Activé|||
|[2]|Mot de passe|Évite un arrêt non autorisé. Si le paramètre 0-41 Touche [Off] sur<br>LCP est compris dans le menu rapide, définir le mot de passe au<br>paramètre 0-65 Mot de passe menu personnel .||

### 0-42 Touche [Auto On] sur LCP

|Valeur par défaut :|[1] Activé|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

<span id="page-70"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Désactivé|Évite tout démarrage accidentel du variateur en mode Auto on.|
|[1]*|Activé||
|[2]|Mot de passe|Évite tout démarrage non autorisé en mode Auto on. Si le<br>paramètre 0-42 Touche [Auto On] sur LCPest compris dans le<br>menu rapide, définir le mot de passe auparamètre 0-65 Mot de|
|||passe menu personnel.|

### 0-43 Touche [Reset] sur LCP

|Valeur par défaut :|[1] Activé|Type de paramètre :<br>Option|
|---|---|---|
|Process :|Tous les process|Indice de conversion :<br>–|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :<br>Vrai|
|**Option**|**Nom**|**Description**|
|[0]|Désactivé|Aucun effet lorsque [Reset] est actionné. Évite tout reset d’alarme<br>accidentel.|
|[1]*|Activé||
|[2]|Mot de passe|Évite tout démarrage non autorisé en mode Auto on. Si le<br>paramètre 0-43 Touche [Reset] sur LCPest compris dans le menu<br>rapide, définir le mot de passe auparamètre 0-65 Mot de passe<br>menu personnel.|
|[3]|Activé sans OFF|Réinitialise le variateur sans le régler en mode Off.|
|[4]|Mot de passe ss OFF|Réinitialise le variateur sans le régler en mode Off. Un mot de<br>passe est nécessaire lorsque la touche [Reset] est actionné (voir<br>l’option[2] Mot de passe).|
|[5]|Activé avec OFF||
|[6]|Mot passe avec OFF||

### 0-44 Touche [Off/Reset] sur LCP

|Valeur par défaut :|[1] Activé|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

**REMARQUE**

Ce paramètre est uniquement disponible lorsqu’un VLT® Bypass Option MCB 104 est installé dans le variateur.

Activer ou désactiver la touche [Off/Reset].

<span id="page-71"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Désactivé|Aucun effet lorsque [Reset] est actionné. Évite tout reset d’alarme<br>accidentel.|
|[1]*|Activé||
|[2]|Mot de passe|Évite tout démarrage non autorisé en mode Auto on. Si le<br>paramètre 0-43 Touche [Reset] sur LCPest compris dans le menu<br>rapide, définir le mot de passe auparamètre 0-65 Mot de passe<br>menu personnel.|

0-45 Touche [Drive Bypass] du LCP

|Valeur par défaut :|[1] Activé|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :|Vrai|

**REMARQUE**

Ce paramètre n’est disponible que lorsqu’un VLT® Bypass Option MCB 114 est installé dans le variateur.

Appuyer sur [Off] et sélectionner [0] Désactivé pour éviter un arrêt accidentel du variateur. Appuyer sur [Off] et choisir [2] Mot de passe pour éviter tout bipasse non autorisé du variateur. Si le paramètre 0-45 Touche [Drive Bypass] du LCP est inclus dans le menu rapide, définir le mot de passe au paramètre 0-65 Mot de passe menu personnel.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Désactivé|Désactive la touche.|
|[1]*|Activé||
|[2]|Mot de passe||
