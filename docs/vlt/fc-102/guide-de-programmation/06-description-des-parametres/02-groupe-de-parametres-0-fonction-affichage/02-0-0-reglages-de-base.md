# 6.2.2 0-0* Réglages de base

### 0-01 Langue

|Valeur par défaut :|[0] Anglais|Type de paramètre :|Option|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Définit la langue qui sera utilisée pour l’affichage. Le variateur est fourni avec 4 ensembles de langues différents. L’anglais et l’allemand sont inclus d’office. Il est impossible d’effacer ou de manipuler l’anglais.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Anglais|Inclus dans les ensembles de langues 1 à 4.|
|[1]|Allemand|Inclus dans les ensembles de langues 1 à 4.|
|[2]|Français|Inclus dans l’ensemble de langues 1.|
|[3]|Danois|Inclus dans l’ensemble de langues 1.|
|[4]|Espagnol|Inclus dans l’ensemble de langues 1.|
|[5]|Italien|Inclus dans l’ensemble de langues 1.|
|[6]|Suédois|Inclus dans l’ensemble de langues 1.|
|[7]|Néerlandais|Inclus dans l’ensemble de langues 1.|
|[10]|Chinois|Inclus dans l’ensemble de langues 2.|
|[20]|Suomi|Inclus dans l’ensemble de langues 1.|
|[22]|Anglais américain|Inclus dans l’ensemble de langues 4.|
|[27]|Grec|Inclus dans l’ensemble de langues 4.|

![](../../_img/p0049-15.png){width=720px}

<span id="page-50"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[28]|Portugais (Brésil)|Inclus dans l’ensemble de langues 4.|
|[36]|Slovène|Inclus dans l’ensemble de langues 3.|
|[39]|Coréen|Inclus dans l’ensemble de langues 2.|
|[40]|Japonais|Inclus dans l’ensemble de langues 2.|
|[41]|Turc|Inclus dans l’ensemble de langues 4.|
|[42]|Chinois traditionnel|Inclus dans l’ensemble de langues 2.|
|[43]|Bulgare|Inclus dans l’ensemble de langues 3.|
|[44]|Serbe|Inclus dans l’ensemble de langues 3.|
|[45]|Roumain|Inclus dans l’ensemble de langues 3.|
|[46]|Hongrois|Inclus dans l’ensemble de langues 3.|
|[47]|Tchèque|Inclus dans l’ensemble de langues 3.|
|[48]|Polonais|Inclus dans l’ensemble de langues 4.|
|[49]|Russe|Inclus dans l’ensemble de langues 3.|
|[50]|Thaï|Inclus dans l’ensemble de langues 2.|
|[51]|Indonésien|Inclus dans l’ensemble de langues 2.|
|[52]|Croate||
|[53]|Arabe||
|0-02 Unité vit.mot.|||

|Valeur par défaut :|[1] Hz|Type de paramètre :|Option|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Faux|
|||l’exploitation :||

**REMARQUE**

Ce paramètre ne peut pas être réglé lorsque le moteur est en marche.

**REMARQUE**

Le fait de modifier l’unité de vitesse du moteur réinitialise certains paramètres à leur valeur initiale. Sélectionner en premier l’unité de vitesse du moteur, avant de modifier les autres paramètres.

Les informations affichées à l’écran dépendent des réglages du paramètre 0-02 Unité vit. mot. et du paramètre 0-03 Réglages régionaux. Les réglages par défaut du paramètre 0-02 Unité vit. mot. et du paramètre 0-03 Réglages régionaux dépendent de la région du monde où le variateur est livré.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|tr/min|Sélectionner pour afficher les variables de vitesse du moteur et les<br>paramètres utilisant la vitesse du moteur (tr/min).|
|[1]*|Hz|Sélectionner pour afficher les variables de vitesse du moteur et les|
|||paramètres utilisant la fréquence de sortie (Hz).|

![](../../_img/p0050-09.png){width=701px}

<span id="page-51"></span>

## 0-03 Réglages régionaux

|Valeur par défaut :|–|Type de paramètre :|Option|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Faux|
|||l’exploitation :||

**REMARQUE**

Ce paramètre ne peut pas être réglé lorsque le moteur est en marche.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|International|Activer leparamètre 1-20 Puissance moteur [kW]pour définir<br>la puissance du moteur en kW et régler la valeur par défaut du<br>paramètre 1-23 Fréq. moteursur 50 Hz.|
|[1]|Amérique Nord|Activer leparamètre 1-20 Puissance moteur [kW]pour définir<br>la puissance du moteur en kW et régler la valeur par défaut du<br>paramètre 1-23 Fréq. moteursur 60 Hz.|

## 0-04 État exploi. à mise ss tension (manuel)

|Valeur par défaut :|[0] Redém auto|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Sélectionner le mode d’exploitation lors de la reconnexion du variateur à la tension réseau après une mise hors tension en mode Hand on.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Redém auto|Redémarre le variateur avec les mêmes conditions de démarrage/<br>arrêt (appliquées par [Hand On/Off]) qu’avant la mise hors tension<br>du variateur.|
|[1]|Arr.forcé, réf.mémor|Redémarrer le variateur avec une référence locale enregistrée,<br>après rétablissement de la tension réseau et après avoir appuyé<br>sur [Hand On].|

## 0-05 Unité mode local

|Valeur par défaut :|[0] Comme unité vit.mot.|Type de paramètre :|Option|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :|Faux|

Ce paramètre définit si l’unité de référence locale doit être affichée comme la vitesse d’arbre moteur (tr/min ou Hz) ou sous la forme d’un pourcentage.

<span id="page-52"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Comme unité vit. mot.||
|[1]|%||
