# 6.6.15 Données du bus de terrain (indice de menu 5.27)

<span id="page-249"></span>

|**Valeur par défaut :**|–|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**<br>**paramètre :**|207|**Unité :**|–|
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|
|**5.26.1.4 Sortie Dé**<br>électionner une sorti<br>**Valeur par défaut :**|**faut**<br>e pour indiquer qu’un défaut s’est produit.<br>–|**Type de paramètre :**|Sélection|
|**Numéro de**|208|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

### P 5.26.1.4 Sortie Défaut

Sélectionner une sortie pour indiquer qu’un défaut s’est produit.

### P 5.26.1.5 Sortie Avertissement

Sélectionner une sortie pour indiquer qu’un avertissement s’est produit.

|**Valeur par défaut :**<br>–|**Type de paramètre :**|Sélection|
|---|---|---|
|**Numéro de**<br>209|**Unité :**|–|
|**paramètre :**|||
|**Type de données :**<br>UINT|**Type d’accès :**|Lecture/écriture|

### P 5.26.1.26 Sortie Moteur déconnecté

Sélectionner une sortie pour indiquer que le moteur est débranché. La vérification du moteur doit être activée en cas de réponse moteur déconnecté.

|**Valeur par défaut :**<br>–|**Type de paramètre :**|Sélection|
|---|---|---|
|**Numéro de**<br>216|**Unité :**|–|
|**paramètre :**|||
|**Type de données :**<br>UINT|**Type d’accès :**|Lecture/écriture|

6.6.15 **Données du bus de terrain (indice de menu 5.27)** 6.6.15.1 **État des données du bus de terrain (indice de menu 5.27.1)**

### P 5.27.1.42 Mot de contrôle du bus de terrain

Affiche le mot de contrôle du bus de terrain spécifique au profil.

|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (\* à \*)|
|---|---|---|---|
|**Numéro de**<br>**paramètre :**|1335|**Unité :**|–|
|**Type de données :**<br>**5.27.1.43 Référen**|WORD<br>**ce de vitesse du bus de terrain 1**|**Type d’accès :**|Lecture/écriture|
|ndique la référence d<br>**Valeur par défaut :**|e vitesse du bus de terrain.<br>NA|**Type de paramètre :**|Plage (-32768 à 32767)|
|**Numéro de**|1339|**Unité :**|–|
|**paramètre :**||||

### P 5.27.1.43 Référence de vitesse du bus de terrain 1

Indique la référence de vitesse du bus de terrain.

<span id="page-250"></span>

|**Type de données :**<br>**5.27.1.44 Référen**|INT<br>**ce de couple du bus de terrain**|**Type d’accès :**|Lecture/écriture|
|---|---|---|---|
|ndique la référence d<br>**Valeur par défaut :**|e couple du bus de terrain.<br>NA|**Type de paramètre :**|Plage (-49152.00 à 49152.00)|
|**Numéro de**|1343|**Unité :**|N2MoteurCoupleNom|
|**paramètre :**||||
|**Type de données :**|INT|**Type d’accès :**|Lecture/écriture|

### P 5.27.1.44 Référence de couple du bus de terrain

Indique la référence de couple du bus de terrain.

### P 5.27.1.50 Mot d’état du bus de terrain

Affiche le mot d’état du bus de terrain spécifique au profil.

|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (\* à \*)|
|---|---|---|---|
|**Numéro de**|1307|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|WORD|**Type d’accès :**|Lecture seule|

### P 5.27.1.51 Vitesse du moteur réelle

Indique la vitesse du moteur réelle.

|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (-32768 à 32767)|
|---|---|---|---|
|**Numéro de**|1308|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|INT|**Type d’accès :**|Lecture seule|

### P 5.27.1.54 Référence de vitesse du bus de terrain

Indique la référence de vitesse du bus de terrain.

|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (-1000 à 1000)|
|---|---|---|---|
|**Numéro de**|1345|**Unité :**|Hz|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|
|**P 5.27.1.73 Valeur r**|**éelle principale couple du bus de terrain**|||

Indique le couple appliqué par le moteur.

|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (-32768 à 32767)|
|---|---|---|---|
|**Numéro de**<br>**paramètre :**|1346|**Unité :**|–|
|**Type de données :**|INT|**Type d’accès :**|Lecture seule|
|**P 5.27.1.89 Mot de**<br>Affiche le mot de cont|**contrôle du bus de terrain 2**<br>rôle du bus de terrain 2.|||
|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (\* à \*)|
|**Numéro de**|1347|**Unité :**|–|
|**paramètre :**||||

<span id="page-251"></span>

|**Type de données :**<br>**5.27.1.90 Mot d’é**|WORD<br>**tat bus de terrain 2**|**Type d’accès :**|Lecture/écriture|
|---|---|---|---|
|ffiche le mot d’état 2<br>**Valeur par défaut :**|du bus de terrain spécifique au profil.<br>NA|**Type de paramètre :**|Plage (\* à \*)|
|**Numéro de**|1344|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|WORD|**Type d’accès :**|Lecture seule|

#### P 5.27.1.90 Mot d’état bus de terrain 2

Affiche le mot d’état 2 du bus de terrain spécifique au profil.

#### P 5.27.1.100 Référence de process du bus de terrain

Indique la référence de process du bus de terrain utilisée dans le contrôleur de process.

|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (-32768 à 32767)|
|---|---|---|---|
|**Numéro de**|6046|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|INT|**Type d’accès :**|Lecture/écriture|
