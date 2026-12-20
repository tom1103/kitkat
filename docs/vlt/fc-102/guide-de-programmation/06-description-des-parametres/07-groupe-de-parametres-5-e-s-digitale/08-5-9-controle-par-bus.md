# 6.7.8 5-9* Contrôle par bus

Ce groupe de paramètres sélectionne les sorties relais et digitales à l’aide du réglage du bus de terrain.

<span id="page-193"></span>

### 5-90 Ctrl bus sortie dig.&relais

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 0xFFFFFFFF|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint32|Changement pendant|Vrai|
|||l’exploitation :||

Ce paramètre contient l’état des sorties digitales et des relais contrôlé par le bus. Une logique 1 indique que la sortie est haute ou active. Une logique 0 indique que la sortie est basse ou inactive.

5-93 Ctrl par bus sortie impulsions 27

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|N2|Changement pendant|Vrai|
|||l’exploitation :||

Régler la fréquence de sortie transmise à la borne de sortie 27 lorsque la borne est configurée comme [45] Ctrl bus au paramètre 5-60 Fréq.puls./S.born.27.

### 5-94 Tempo. prédéfinie sortie impulsions 27

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant|Vrai|
|||l’exploitation :||

Régler la fréquence de sortie transmise à la borne de sortie 27 lorsque celle-ci est configurée comme [48] Ctrl bus, tempo. au paramètre 5-60 Fréq.puls./S.born.27 et qu’une temporisation est détectée.

### 5-95 Ctrl par bus sortie impulsions 29

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|N2|Changement pendant|Vrai|
|||l’exploitation :||

Régler la fréquence de sortie transmise à la borne de sortie 29 lorsque la borne est configurée comme [45] Ctrl bus au paramètre 5-63 Fréq.puls./S.born.29.

### 5-96 Tempo. prédéfinie sortie impulsions 29

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant|Vrai|
|||l’exploitation :||

Régler la fréquence de sortie transmise à la borne de sortie 29 lorsque celle-ci est configurée comme [48] Ctrl bus, tempo. au paramètre 5-63 Fréq.puls./S.born.29 et qu’une temporisation est détectée.

<span id="page-194"></span>

### 5-97 Ctrl bus sortie impuls.X30/6

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|N2|Changement pendant|Vrai|
|||l’exploitation :||

Régler la fréquence de sortie transmise à la borne de sortie X30/6 lorsque la borne est configurée comme [45] Ctrl bus au paramètre 5-66 Fréq.puls./S.born.X30/6.

### 5-98 Tempo. prédéfinie sortie impulsions X30/6

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant|Vrai|
|||l’exploitation :||

Régler la fréquence de sortie transmise à la borne de sortie X30/6 lorsque celle-ci est configurée comme [48] Ctrl bus, tempo. au paramètre 5-66 Fréq.puls./S.born.X30/6 et qu’une temporisation est détectée.
