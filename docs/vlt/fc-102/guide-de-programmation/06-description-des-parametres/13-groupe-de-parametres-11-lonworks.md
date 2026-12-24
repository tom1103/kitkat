# 6.13 Groupe de paramètres 11- LonWorks

## 6.13.1 11-0* ID LonWorks

#### 11-00 ID Neuron

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 0|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|OctStr[6]|Changement pendant|Vrai|
|||l’exploitation :||

Afficher l’ID Neuron unique du composant Neuron.

## 6.13.2 11-1* Fonctions LON

#### 11-10 Profil variateur

|Valeur par défaut :|[0] Profil VSD|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :|Vrai|

Ce paramètre permet de choisir parmi les profils fonctionnels LONMARK.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Profil VSD|Le profil et l’objet nœud sont communs à tous les profils.|

#### 11-15 Mot avertis. LON

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 65535|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint16|Changement pendant|Vrai|
|||l’exploitation :||

Ce paramètre contient les avert. spécifiques LON.

**Tableau 37: Mot avertis. LON**

|**Bit**|**État**|
|---|---|
|0|Erreur interne|
|1|Erreur interne|
|2|Erreur interne|
|3|Erreur interne|
|4|Erreur interne|
|5|Réservé|
|6|Réservé|
|7|Réservé|

<span id="page-273"></span>

**Tableau 37: Mot avertis. LON -** (suite)

|**Bit**|**État**|
|---|---|
|8|Réservé|
|9|Types modifiables|
|10|Erreur initialisation|
|11|Erreur communication interne|
|12|Incompatibilité de version logicielle|
|13|Bus inactif|
|14|Option non présente|
|15|L’entrée LON (nvi/nci) dépasse les limites|

#### 11-17 Révision XIF

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 5|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|VisStr[5]|Changement pendant|Vrai|
|||l’exploitation :||

Ce paramètre contient la version du fichier d’interface externe du composant Neuron C de l’option LON.

#### 11-18 Révision LonWorks

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 5|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|VisStr[5]|Changement pendant|Vrai|
|||l’exploitation :||

Ce paramètre contient la version logicielle du programme de l’application du composant Neuron C de l’option LON.

## 6.13.3 11-2* Accès param. LON

#### 11-21 Stock.val.données

|Valeur par défaut :|[0] Inactif|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Utiliser ce paramètre pour activer le stockage de données dans la mémoire volatile.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Inactif|La fonction de stockage n’est pas activée.|
|[2]|Stock.tous les proc.|Tous les process sont stockés dans la mémoire volatile.|

<span id="page-274"></span>
