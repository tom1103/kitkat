# 6.2.8 0-6* Mot de passe 0-60 Mt de passe menu princ.

|Valeur par défaut :|100|Type de paramètre :|Plage, -9999 à 9999|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|0|
|Type de données :|Int16|Changement pendant|Vrai|
|||l’exploitation||

Définir le mot de passe pour accéder au menu principal via la touche [Main Menu]. Si le paramètre 0-61 Accès menu princ. ss mt de passe est réglé sur [0] Accès complet, ce paramètre est ignoré.

### 0-61 Accès menu princ. ss mt de passe

|Valeur par défaut :|[0] Accès complet|Type de paramètre :|Option|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|–|

<span id="page-73"></span>

|Type de données :|Uint8|Changement pendant<br>l’exploitation :<br>Vrai|
|---|---|---|
|**Option**|**Nom**|**Description**|
|[0]*|Accès complet|Désactive le mot de passe défini auparamètre 0-60 Mt de passe<br>menu princ.|
|[1]|LCP: Lecture seule|Empêche toute modification non autorisée des paramètres du<br>menu principal.|
|[2]|LCP: pas d’accès|Évite les visualisations et modifications non autorisées des<br>paramètres du menu principal.|
|[3]|Bus : Lecture seule|Lit uniquement les fonctions des paramètres sur le bus de terrain<br>ou le bus standard FC.|
|[4]|Bus : pas d’accès|Aucun accès aux paramètres n’est autorisé via le bus de terrain ou<br>le bus standard FC.|
|[5]|Tous: Lecture seule|Lit uniquement les fonctions des paramètres sur le LCP, le bus de<br>terrain ou le bus standard FC.|
|[6]|Tous: pas d’accès|Aucun accès depuis le LCP, le bus de terrain ou le bus standard FC<br>n’est autorisé.|

### 0-65 Mot de passe menu personnel

|Valeur par défaut :|200|Type de paramètre :|Plage, -9999 à 9999|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|0|
|Type de données :|Int16|Changement pendant|Vrai|
|||l’exploitation :||

Définir le mot de passe pour accéder au menu rapide via la touche [Quick Menu]. Si le paramètre 0-66 Accès menu personnel ss mt de passe est réglé sur [0] Accès complet, ce paramètre est ignoré.

### 0-66 Accès menu personnel ss mt de passe

|Valeur par défaut :|[0] Accès complet|Type de paramètre :|Option|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Si le paramètre 0-61 Accès menu princ. ss mt de passe est réglé sur [0] Accès complet, ce paramètre est ignoré.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Accès complet|Désactive le mot de passe défini auparamètre 0-65 Mot de passe<br>menu personnel.|
|[1]|LCP: Lecture seule|Empêcher toute modification non autorisée des paramètres du<br>menu rapide.|

<span id="page-74"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[3]|Bus : Lecture seule|Fonctions en lecture seule des paramètres du menu rapide sur le|
|||bus de terrain et/ou le bus standard FC.|
|[5]|Tous: Lecture seule|Fonction en lecture seule des paramètres du menu rapide sur le|
|||LCP, le bus de terrain ou le bus standard FC.|

**Tableau 14: Fonctionnement des combinaisons de paramètres 0-61 et 0-66 avec le LCP**

|**Numéro de combinaison**|**Fonctionnement sélectionné**|**Option sélectionnée au**|**Comportement du LCP lorsque**|
|---|---|---|---|
||**au**paramètre 0-66 Accès menu<br>personnel ss mt de passe|paramètre 0-61 Accès menu<br>princ. ss mt de passe|**la touche [Quick Menu] est**<br>**actionnée après la mise sous**<br>**tension**|
|1|[1] LCP: lecture seule|[1] LCP: lecture seule|Les utilisateurs peuvent<br>voir_Mon menu personnel_et<br>tous les autres sous-menus<br>dans le menu rapide. Après<br>avoir saisi le mot de passe<br>duparamètre 0-65 Mot de<br>passe menu personnel, les<br>utilisateurs peuvent modifier<br>les paramètres dans_Mon menu_<br>_personnel_et les paramètres de<br>tous les sous-menus du menu<br>rapide.|
|2|[1] LCP: lecture seule|[2] LCP: pas d’accès.|Les utilisateurs peuvent uni-<br>quement lire_Mon menu per-_<br>_sonnel_et les paramètres dans<br>_Mon menu personnel_. Après<br>avoir saisi le mot de passe du<br>paramètre 0-65 Mot de passe<br>menu personnel, les utilisateurs<br>peuvent modifier et voir les<br>paramètres uniquement dans<br>_Mon menu personnel_.|
|3|[1] LCP: lecture seule|[5] Tous: lecture seule|Identique à la combinaison 1.|
|4|[1] LCP: lecture seule|[6] Tous: pas d’accès.|Identique à la combinaison 2.|
|5|[2] LCP: pas d’accès.|[1] LCP: lecture seule|Identique à la combinaison 1.|
|6|[2] LCP: pas d’accès.|[2] LCP: pas d’accès.|Les utilisateurs reçoivent le<br>message_Accès refusé_et la<br>boîte de dialogue Mot de<br>passe apparaît. Les utilisateurs<br>doivent saisir le mot de passe<br>duparamètre 0-60 Mt de passe<br>menu princ., et non le mot de<br>passe duparamètre 0-65 Mot<br>de passe menu personnel.|
|7|[2] LCP: pas d’accès.|[5] Tous: lecture seule|Identique à la combinaison 1.|
|8|[2] LCP: pas d’accès.|[6] Tous: pas d’accès.|Identique à la combinaison 6.|

<span id="page-75"></span>

**Tableau 14: Fonctionnement des combinaisons de paramètres 0-61 et 0-66 avec le LCP -** (suite)

|**Numéro de combinaison**|**Fonctionnement sélectionné**|**Option sélectionnée au**|**Comportement du LCP lorsque**|
|---|---|---|---|
||**au**paramètre 0-66 Accès menu|paramètre 0-61 Accès menu|**la touche [Quick Menu] est**|
||personnel ss mt de passe|princ. ss mt de passe|**actionnée après la mise sous**|
||||**tension**|
|9|[6] Tous: pas d’accès.|[1] LCP: lecture seule|Identique à la combinaison 1.|
|10|[6] Tous: pas d’accès.|[2] LCP: pas d’accès.|Identique à la combinaison 2.|
|11|[6] Tous: pas d’accès.|[5] Tous: lecture seule|Identique à la combinaison 1.|
|12|[6] Tous: pas d’accès.|[6] Tous: pas d’accès.|Identique à la combinaison 10.|

### 0-67 Mot de passe accès bus

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 9999|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint16|Changement pendant|Vrai|
|||l’exploitation :||

Utiliser ce paramètre pour déverrouiller le variateur via le bus de terrain ou le VLT® Motion Control Tool MCT 10.

Lorsqu’un mot de passe valide est saisi, les variateurs sont déverrouillés pendant 30 minutes.
