# 6.30 Groupe de paramètres 35- Opt° entrée capt.

## 6.30.1 35-0* Entrée en mode T°

### 35-00 Unité temp. born.X48/4

|Valeur par défaut :|[60] °C|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Choisir l’unité à utiliser pour les régl. et affich. à l’entrée de temp. X48/4.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[60]*|°C||
|[160]|°F||

### 35-01 Type entrée born.X48/4

|Valeur par défaut :|[0] Non connecté|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Afficher le type de capteur de température détecté à l’entrée X48/4.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Non connecté||
|[1]|PT100 2-fils||
|[3]|PT1000 2-fils||
|[5]|PT100 3-fils||
|[7]|PT1000 3-fils||

<span id="page-611"></span>

### 35-02 Unité temp. born.X48/7

|Valeur par défaut :|[60] °C|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Choisir l’unité à utiliser pour les régl. et affich. à l’entrée de temp. X48/7.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[60]*|°C||
|[160]|°F||

### 35-03 Type entrée born.X48/7

|Valeur par défaut :|[0] Non connecté|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Afficher le type de capteur de t° détecté à l’entrée X48/7.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Non connecté||
|[1]|PT100 2-fils||
|[3]|PT1000 2-fils||
|[5]|PT100 3-fils||
|[7]|PT1000 3-fils||

### 35-04 Unité temp. born.X48/10

|Valeur par défaut :|[60] °C|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Choisir l’unité à utiliser pour les régl. et affich. à l’entrée de temp. X48/10.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[60]*|°C||
|[160]|°F||

### 35-05 Type entrée born.X48/10

|Valeur par défaut :|[0] Non connecté|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|

<span id="page-612"></span>

|Type de données :<br>fficher le type de ca|Uint8<br>pteur de t° détecté à l’entrée X48/10.|Changement pendant<br>l’exploitation :|Vrai|
|---|---|---|---|
|**Option**|**Nom**|**Description**||
|[0]*|Non connecté|||
|[1]|PT100 2-fils|||
|[3]|PT1000 2-fils|||
|[5]|PT100 3-fils|||
|[7]|PT1000 3-fils|||
|5-06 Fonct° alarm<br>Valeur par défaut :|e capteur de t°<br>[5] Arrêt et alarme|Type de paramètre :|Option|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :|Vrai|

Afficher le type de capteur de t° détecté à l’entrée X48/10.

35-06 Fonct° alarme capteur de t°

Régler la fonction d’alarme.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Inactif||
|[2]|Arrêt||
|[5]*|Arrêt et alarme||
|[27]|Forced stop and trip||

## 6.30.2 35-1* Entrée temp.X48/4

35-14 Constante tps filtre borne X48/4

|Valeur par défaut :|0,005 s|Type de paramètre :|Plage, 0,005 à 10 s|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint16|Changement pendant|Vrai|
|||l’exploitation :||

Saisir la constante de temps de filtrage. Il s’agit de la constante de temps numérique du filtre passe-bas de 1<sup>er</sup> ordre pour la suppression du bruit électrique sur la borne X48/4. Une valeur élevée améliore l’atténuation mais accroît le retard via le filtre.

### 35-15 Surv. temp. borne X48/4

|Valeur par défaut :|[0] Désactivé|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

<span id="page-613"></span>

Ce paramètre permet d’activer ou de désactiver la surveillance de température pour la borne X48/4. Régler les limites de température au paramètre 35-16 Limite temp. basse born.X48/4 et au paramètre 35-17 Limite temp. haute born.X48/4.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Désactivé||
|[1]|Activé||

35-16 Limite temp. basse born.X48/4

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, -50 à par. 35-17|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Int16|Changement pendant|Vrai|
|||l’exploitation :||

Saisir l’affichage de température minimum souhaité pour le fonctionnement normal du capteur de température à la borne X48/4.

35-17 Limite temp. haute born.X48/4

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, par. 35-16 à 204|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Int16|Changement pendant<br>l’exploitation :|Vrai|

Saisir l’affichage de température maximum souhaité pour le fonctionnement normal du capteur de température à la borne X48/4.

## 6.30.3 35-2* Entrée temp.X48/7

35-24 Constante tps filtre borne X48/7

|Valeur par défaut :|0,005 s|Type de paramètre :|Plage, 0,005 à 10 s|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint16|Changement pendant|Vrai|
|||l’exploitation :||

Saisir la constante de temps de filtrage. Il s’agit de la constante de temps numérique du filtre passe-bas de 1<sup>er</sup> ordre pour la suppression du bruit électrique sur la borne X48/7. Une valeur élevée améliore l’atténuation mais accroît le retard via le filtre.

35-25 Surv. temp. borne X48/7

|Valeur par défaut :|[0] Désactivé|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Ce paramètre permet d’activer ou de désactiver la surveillance de température pour la borne X48/4. Régler les limites de température au paramètre 35-26 Limite temp. basse born.X48/7 et au paramètre 35-27 Limite temp. haute born.X48/7.

<span id="page-614"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Désactivé||
|[1]|Activé||

35-26 Limite temp. basse born.X48/7

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, -50 à par. 35-27|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Int16|Changement pendant|Vrai|
|||l’exploitation :||

Saisir l’affichage de température minimum souhaité pour le fonctionnement normal du capteur de température à la borne X48/7.

35-27 Limite temp. haute born.X48/7

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, par. 35-26 à 204|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Int16|Changement pendant<br>l’exploitation :|Vrai|

Saisir l’affichage de température maximum souhaité pour le fonctionnement normal du capteur de température à la borne X48/7.

## 6.30.4 35-3* Entrée t° X48/10

35-34 Constante tps filtre borne X48/10

|Valeur par défaut :|0,005 s|Type de paramètre :|Plage, 0,005 à 10 s|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint16|Changement pendant|Vrai|
|||l’exploitation :||

Saisir la constante de temps de filtrage. Il s’agit de la constante de temps numérique du filtre passe-bas de 1<sup>er</sup> ordre pour la suppression du bruit électrique sur la borne X48/10. Une valeur élevée améliore l’atténuation mais accroît le retard via le filtre.

35-35 Surv. temp. borne X48/10

|Valeur par défaut :|[0] Désactivé|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Ce paramètre permet d’activer ou de désactiver la surveillance de température pour la borne X48/4. Régler les limites de température dans le paramètre 35-36 Limite temp. basse born.X48/10 et dans le paramètre 35-37 Limite temp. haute born.X48/10.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Désactivé||
|[1]|Activé||

<span id="page-615"></span>

35-36 Limite temp. basse born.X48/10

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, -50 à par. 35-37|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Int16|Changement pendant|Vrai|
|||l’exploitation :||

Saisir l’affichage de température minimum souhaité pour le fonctionnement normal du capteur de température à la borne X48/10.

35-37 Limite temp. haute born.X48/10

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, par. 35-36 à 204|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Int16|Changement pendant|Vrai|
|||l’exploitation :||

Saisir l’affichage de température maximum souhaité pour le fonctionnement normal du capteur de température à la borne X48/10.

## 6.30.5 35-4* Entrée ANA X48/2

35-42 Ech.min.I/ born X48/2

|Valeur par défaut :|4 mA|Type de paramètre :|Plage, 0 à 20 mA|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-3|
|Type de données :|Int32|Changement pendant|Vrai|
|||l’exploitation :||

Saisir le courant (mA) correspondant à la valeur de réf. basse définie au paramètre 35-44 Val. ret./Réf.bas.born.X48/2. La valeur doit être supérieure à 2 mA pour activer la fonction de temporisation zéro signal dans le paramètre 6-01 Fonction/tempo60.

35-43 Ech.max.I/ born X48/2

|Valeur par défaut :|20 mA|Type de paramètre :|Plage, 0 à 20 mA|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-3|
|Type de données :|Int16|Changement pendant|Vrai|
|||l’exploitation :||

Saisir le courant (mA) correspondant à la valeur de réf. haute définie au paramètre 35-45 Val. ret./Réf.haut.born.X48/2.

35-44 Val.ret./Réf.bas.born.X48/2

|Valeur par défaut :|0 ReferenceFeedbackUnit|Type de paramètre :|Plage, -999999,999<br>à 999999,999<br>ReferenceFeedbackUnit|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Int32|Changement pendant<br>l’exploitation :|Vrai|

Saisir la valeur de référence ou de signal de retour (en tr/min, Hz, bar, etc.) correspondant à la tension ou au courant défini au paramètre 35-42 Ech.min.I/ born X48/2.

<span id="page-616"></span>

### 35-45 Val.ret./Réf.haut.born.X48/2

|Valeur par défaut :|100 ReferenceFeedbackUnit|Type de paramètre :|Plage, -999999,999<br>à 999999,999<br>ReferenceFeedbackUnit|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Int32|Changement pendant<br>l’exploitation :|Vrai|

Saisir la valeur de référence ou de signal de retour (en tr/min, Hz, bar, etc.) correspondant à la tension ou au courant défini au paramètre 35-43 Ech.max.I/ born. X48/2.

35-46 Constante tps filtre borne X48/2

|Valeur par défaut :|0,005 s|Type de paramètre :|Plage, 0,005 à 10 s|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint16|Changement pendant|Vrai|
|||l’exploitation :||

Saisir la constante de temps de filtrage. Il s’agit de la constante de temps numérique du filtre passe-bas de 1<sup>er</sup> ordre pour la suppression du bruit électrique sur la borne X48/2. Une valeur élevée améliore l’atténuation mais accroît le retard via le filtre.

35-48 Term. X48/10 Live Zero

|Valeur par défaut :|[1] Activé|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Utiliser ce paramètre pour désactiver ou activer la fonction de surveillance zéro signal.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Désactivé||
|[1]*|Activé||
