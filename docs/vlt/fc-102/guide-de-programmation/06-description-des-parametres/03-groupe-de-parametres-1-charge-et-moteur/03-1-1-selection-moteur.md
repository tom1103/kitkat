# 6.3.3 1-1* Sélection Moteur

### 1-10 Construction moteur

|Valeur par défaut :|[0] Asynchrone|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Faux|
|||l’exploitation :||

Sélectionner le type de construction moteur.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Asynchrone|À utiliser pour les moteurs ASM/IM.|
|[1]|PM, SPM non saillant|À utiliser pour les moteurs SPM, avec aimant monté en surface. Les<br>moteurs PM sont divisés en 2 groupes : avec aimants montés en<br>surface/non saillants (SPM) ou internes/saillants (IPM).|
|[2]|PM, IPM saillant|À utiliser pour les moteurs IPM, avec aimant interne. Les moteurs<br>PM sont divisés en 2 groupes : avec aimants montés en surface/<br>non saillants (SPM) ou internes/saillants (IPM).|

<span id="page-87"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[5]|SynRM|À utiliser pour les moteurs à réluctance synchrone SynRM.|
|||**REMARQUE**|
|||Cette option présente les limitations suivantes en fonction<br>de la version du micrologiciel :|
|||l Version 4.2x ou inférieure – ne pas utiliser cette option.<br>Le variateur risque d’être endommagé.<br>l Version 4.3x et ultérieure – utiliser cette option<br>uniquement lorsque le démarrage à la volée est activé<br>au_paramètre 1-73 Démarr. volée_.|
|[6]|PMaSynRM|À utiliser pour PMaSynRM, moteurs à réluctance synchrone à<br>magnétisation permanente.|
