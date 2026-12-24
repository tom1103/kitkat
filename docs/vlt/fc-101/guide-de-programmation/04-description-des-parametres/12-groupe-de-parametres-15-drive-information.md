# 4.12 Groupe de paramètres 15- Drive Information

## 4.12.1 15-0* Operating Data

#### 15-00 Operating Hours

|**Valeur par défaut :**|0 h|**Type de paramètre :**|Plage (0–2147483647 h)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|0|
|**Type de données :**|Uint32|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Afficher le nombre d’heures de fonctionnement du variateur. La valeur est enregistrée à la mise hors tension du variateur.

#### 15-01 Running Hours

|**Valeur par défaut :**|0 h|**Type de paramètre :**|Plage (0–2147483647 h)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|0|
|**Type de données :**|Uint32|**Changement pendant**|Vrai|
|||**l’exploitation :**||

<span id="page-154"></span>

Afficher le nombre d’heures de fonctionnement du moteur. Réinitialiser le compteur au paramètre 15-07 Reset Running Hours Counter. La valeur est enregistrée à la mise hors tension du variateur.

#### 15-02 kWh Counter

|**Valeur par défaut :**|0 kWh|**Type de paramètre :**|Plage (0–65535 kWh)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|0|
|**Type de données :**|Uint32|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Afficher la puissance de sortie moyenne du variateur par heure en kWh. Réinitialiser le compteur dans le paramètre 15-06 Reset kWh Counter.

#### 15-03 Power Up’s

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0–2147483647)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|0|
|**Type de données :**|Uint32|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Afficher le nombre de mises sous tension du variateur.

#### 15-04 Over Temp’s

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0–65535)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|0|
|**Type de données :**|Uint16|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Afficher le nombre d’erreurs de température du variateur.

#### 15-05 Overvolt’s

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0–65535)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|0|
|**Type de données :**|Uint16|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Afficher le nombre de surtensions pour le variateur.

#### 15-06 Reset kWh Counter

|**Valeur par défaut :**|[0] Do not reset|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**<br>**l’exploitation :**|Vrai|
|**Option**|**Nom**|**Description**||
|[0]*|Do not reset|Pas de reset.||
|[1]|Reset counter|Sélectionner cette option et<br>compteur kWh à 0 (voir lepa|appuyer sur [_OK_] pour remettre le<br>ramètre 15-02 kWh Counter).|

<span id="page-155"></span>

#### 15-07 Reset Running Hours Counter

|**Valeur par défaut :**|[0] Do not reset|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**<br>**l’exploitation :**|Vrai|
|**Option**|**Nom**|**Description**||
|[0]*|Do not reset|Pas de reset.||
|[1]|Reset counter|Sélectionner cette option et<br>compteur heures de fonctio<br>Running Hours).|appuyer sur [_OK_] pour remettre le<br>nnement à 0 (voir leparamètre 15-01|

## 4.12.2 15-3* Alarm Log

Paramètres de tableau où 10 mémoires des défauts max. sont visualisables, [0] correspondant aux dernières données consignées et [9] aux plus anciennes. Les codes de défaut, valeurs et horodatages peuvent être visualisés pour toutes les données enregistrées.

#### 15-30 Alarm Log: Error Code

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0–255), tableau [10]|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|0|
|**Type de données :**|Uint8|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Afficher le code de défaut : sa signification se trouve dans le _chapitre Dépannage_ .

#### 15-31 InternalFaultReason

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (-32767–32767)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|0|
|**Type de données :**|Int16|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Afficher une description de l’erreur. Ce paramètre est utilisé avec l’alarme 38, Internal Fault.

#### 15-32 Alarm Log: Time

|**Valeur par défaut :**|0 s|**Type de paramètre :**|Plage (0–2147483647 s), tableau<br>[10]|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|0|
|**Type de données :**|Uint32|**Changement pendant**<br>**l’exploitation :**|False|

Afficher l’heure à laquelle l’événement enregistré s’est produit. L’heure est mesurée en secondes dès le démarrage du variateur.

## 4.12.3 15-4* Drive Identification

Par. contenant des informations en lecture seule sur la config. matérielle et logicielle du variateur.

#### 15-40 FC Type

|**Valeur par défaut :**<br>0|**Type de paramètre :**|Plage (0–6)|
|---|---|---|

<span id="page-156"></span>

|**Process :**|1 process|**Indice de conversion :**|0|
|---|---|---|---|
|**Type de données :**|VisStr|**Changement pendant**|False|
|||**l’exploitation :**||

Afficher le type de produit du variateur. L’affichage est identique au champ de puissance de la série du variateur pour la définition du code de type, caractères 1 à 6.

#### 15-41 Power Section

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0–20)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|0|
|**Type de données :**|VisStr|**Changement pendant**|False|
|||**l’exploitation :**||

Afficher la puissance du variateur. L’affichage est identique au champ de puissance de la série du variateur pour la définition du code de type, caractères 7 à 10.

#### 15-42 Voltage

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0–20)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|0|
|**Type de données :**|VisStr|**Changement pendant**|False|
|||**l’exploitation :**||

Afficher la tension réseau du variateur. L’affichage est identique au champ de puissance de la série du variateur pour la définition du code de type, caractères 11 à 12.

#### 15-43 Software Version

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0–20)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|0|
|**Type de données :**|VisStr|**Changement pendant**|False|
|||**l’exploitation :**||

Afficher version logiciel du variateur. La version du logiciel comprend la version du logiciel de puissance et la version du logiciel de commande.

#### 15-44 Ordered TypeCode

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0–40)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|0|
|**Type de données :**|VisStr|**Changement pendant**|False|
|||**l’exploitation :**||

Afficher le type de code string utilisé pour commander à nouveau le variateur dans sa config. d’origine.

#### 15-45 Actual Typecode String

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0–40)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|0|

<span id="page-157"></span>

|**Type de données :**|VisStr|**Changement pendant**<br>**l’exploitation :**|False|
|---|---|---|---|

Afficher le type de code string actuel.

#### 15-46 Drive Ordering No

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0–8)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|0|
|**Type de données :**|VisStr|**Changement pendant**<br>**l’exploitation :**|False|

Afficher le code produit à 8 chiffres pour commander à nouveau le variateur dans sa configuration d’origine.

#### 15-48 LCP Id No

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0–21)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|0|
|**Type de données :**|VisStr|**Changement pendant**|False|
|||**l’exploitation :**||

Afficher le numéro d’identification du LCP.

#### 15-49 SW ID Control Card

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0–24)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|0|
|**Type de données :**|VisStr|**Changement pendant**|False|
|||**l’exploitation :**||

Afficher le numéro de version logicielle de la carte de commande.

#### 15-50 SW ID Power Card

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0–24)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|0|
|**Type de données :**|VisStr|**Changement pendant**|False|
|||**l’exploitation :**||

Afficher le numéro de version logicielle de la carte de puissance.

#### 15-51 Drive Serial Number

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0–10)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|0|
|**Type de données :**|VisStr|**Changement pendant**|False|
|||**l’exploitation :**||

Afficher le numéro de série du variateur.

#### 15-52 OEM Information

|**Valeur par défaut :**<br>0|**Type de paramètre :**|Plage (0–40), tableau [4]|
|---|---|---|

<span id="page-158"></span>

|**Process :**|1 process|**Indice de conversion :**|0|
|---|---|---|---|
|**Type de données :**|VisStr|**Changement pendant**|False|
|||**l’exploitation :**||

Informations OEM. [0] désigne le nom de l’OEM. [1] designe le code type de l’OEM. [2] désigne le numéro d’identification de l’OEM. [3] désigne le numéro de série de l’OEM.

#### 15-53 Power Card Serial Number

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0–20)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|0|
|**Type de données :**|VisStr|**Changement pendant**|False|
|||**l’exploitation :**||

Afficher le numéro de série de la carte de puissance.

#### 15-57 File Version

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0–65535), tableau [6]|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|0|
|**Type de données :**|Uint16|**Changement pendant**|False|
|||**l’exploitation :**||

Version du fichier. [0] désigne la version du fichier OEM-SIVP. [1] désigne la version du fichier de base de données du moteur. [2] désigne la version du fichier de tableau de pompes. [3] désigne la version du fichier de démarrage ACP. [4] désigne la version du fichier de démarrage MCP.

#### 15-59 Filename

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0–16), tableau [2]|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|0|
|**Type de données :**|VisStr|**Changement pendant**|False|
|||**l’exploitation :**||

Le nom de fichier réel des fichiers OEM.

## 4.12.4 15-9* Parameter Info

Afficher les informations concernant les paramètres du variateur.

#### 15-92 Defined Parameters

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0–2000), tableau [44]|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|0|
|**Type de données :**|Uint16|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Afficher une liste de tous les paramètres définis dans le variateur. La liste se termine par 0.

#### 15-97 Application Type

|**Valeur par défaut :**<br>0|**Type de paramètre :**<br>Plage (0–4294967295)|
|---|---|

<span id="page-159"></span>

|**Process :**|1 process|**Indice de conversion :**|0|
|---|---|---|---|
|**Type de données :**|Uint32|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Ce paramètre contient des données utilisées par l’outil logiciel MC T10.

#### 15-98 Drive Identification

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0–56)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|0|
|**Type de données :**|VisStr|**Changement pendant**|False|
|||**l’exploitation :**||

Ce paramètre contient des données utilisées par l’outil logiciel MC T10.
