# 6.2.9 0-7* Régl. horloge

Régler l’heure et la date de l’horloge interne. L’horloge interne peut être utilisée pour des fonctions telles que :

- Actions tempo

- Journal énergétique

- Analyse des tendances

- Horodatage des alarmes

- Données enregistrées

- Maintenance préventive

Il est possible de programmer l’horloge pour l’heure d’été, les jours ouvrables/chômés hebdomadaires, incluant 20 exceptions, comme les vacances. Même si les réglages de l’horloge peuvent être définis via le LCP, il est également possible de les définir avec des actions temporisées et des fonctions de maintenance préventive à l’aide du VLT Motion Control Tool MCT 10.

**REMARQUE**

Le variateur ne comporte pas de sauvegarde de la fonction horloge, et le réglage de la date et de l’heure est réinitialisé à la valeur par défaut (2007-01-01 00:00) après une mise hors tension, sauf si un module d’horloge temps réel avec sauvegarde est installé. Si aucun module doté d’une sauvegarde n’est installé, utiliser la fonction horloge uniquement si le variateur est intégré au BMS à l’aide de la communication série, le BMS assurant la synchronisation des heures d’horloge des équipements de contrôle. Le paramètre 0-79 Déf.horloge permet de programmer un avertissement au cas où l’horloge n’aurait pas été correctement réglée, par exemple après une mise hors tension.

**REMARQUE**

En cas de montage du VLT® Analog I/O Option MCB 109, une batterie de secours pour la date et l’heure est incluse.

<span id="page-76"></span>

#### 0-70 Régler date&heure

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 0 à 0|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|TimeOfDay|Changement pendant<br>l’exploitation :|Vrai|

Règle la date et l’heure de l’horloge interne. Le format à utiliser est défini au paramètre 0-71 Format date et au paramètre 0-72 Format heure. Lors de l’utilisation de l’option VLT® Real-time Clock MCB 117, l’heure est synchronisée tous les jours à 15h00.

#### 0-71 Format date

|Valeur par défaut :|–|Type de paramètre :|Option|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Sélectionner le format de date à utiliser sur le LCP.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|AAAA-MM-JJ||
|[1]|JJ-MM-AAAA||
|[2]|MM/JJ/AAAA||

#### 0-72 Format heure

|Valeur par défaut :|–|Type de paramètre :|Option|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Sélectionner le format de l’heure à utiliser sur le LCP.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|24 h||
|[1]|12 h||

#### 0-73 Écart fuseau hor.

|Valeur par défaut :|0 min|Type de paramètre :|Plage, -780 à 780 min|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|70|
|Type de données :|Int16|Changement pendant|Faux|
|||l’exploitation :||

Régler le décalage horaire à UTC. Ce paramètre est nécessaire pour régler automatiquement l’heure d’été.

#### 0-74 Heure d’été

|Valeur par défaut :<br>[0] Inactif|Type de paramètre :<br>Option|
|---|---|

<span id="page-77"></span>

|Process :|1 process|Indice de conversion :|–|
|---|---|---|---|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Choisir le mode de gestion de l’heure d’été. Pour le réglage manuel de l’heure d’été, saisir la date de début et la date de fin au paramètre 0-76 Début heure d’été et au paramètre 0-77 Fin heure d’été.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Inactif||
|[2]|Manuel||

#### 0-75 Last Power Off Time

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 0 à 0, tableau [5]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|TimeOfDay|Changement pendant<br>l’exploitation :|Vrai|

Ce paramètre enregistre les 5 derniers horodatages de mise hors tension du variateur. L’indice [0] est le dernier temps de mise hors tension et l’indice [4] est le plus ancien.

#### 0-76 Début heure d’été

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 0 à 0|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|0|
|Type de données :|TimeOfDay|Changement pendant<br>l’exploitation :|Vrai|

Règle la date et l’heure de début de l’heure d’été. La date est programmée au format sélectionné au paramètre 0-71 Format date.

#### 0-77 Fin heure d’été

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 0 à 0|
|---|---|---|---|
|Process :|1 process|Type de données :|TimeOfDay|
|Changement|Vrai|||
|pendant||||
|l’exploitation :||||

Règle la date et l’heure de fin de l’heure d’été. La date est programmée au format sélectionné au paramètre 0-71 Format date.

#### 0-79 Déf.horloge

|Valeur par défaut :|–|Type de paramètre :|Option|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|-1|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Active/désactive l’avertissement d’horloge, quand l’horloge n’est pas réglée ou a été réinitialisée après une mise hors tension et qu’aucune alimentation de secours n’est installée. Si le VLT® Analog I/O Option MCB 109 est installé, [1] Activé est la valeur par défaut.

<span id="page-78"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Désactivé||
|[1]|Activé||
|0-81 Jours de fct|||

|Valeur par défaut :|En fonction de l’élément de tableau<br>sélectionné.|Type de paramètre :|Option, tableau [7]|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :|Vrai|

Tableau comportant 7 éléments, [0]-[6], affichés sous le numéro de paramètre de l’affichage. Appuyer sur [OK] et passer d’un élément à un autre à l’aide des touches [▲] et [▼]. Définir pour chaque jour de la semaine s’il s’agit d’un jour ouvrable ou chômé. Le premier élément du tableau correspond à lundi. Les jours ouvrables sont utilisés pour les actions temporisées.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Non||
|[1]|Oui||

#### 0-82 Jours de fct supp.

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 0 à 0, tableau [5]|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|0|
|Type de données :|TimeOfDay|Changement pendant|Vrai|
|||l’exploitation :||

Tableau comportant 5 éléments, [0]-[4], affichés sous le numéro de paramètre de l’affichage. Appuyer sur [OK] et passer d’un élément à un autre à l’aide des touches [▲] et [▼]. Définit les dates de jours de fct supp. qui devraient être des jours sans fct selon le paramètre 0-81 Jours de fct.

#### 0-83 Jours d’arrêt supp.

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 0 à 0, tableau [15]|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|0|
|Type de données :|TimeOfDay|Changement pendant|Vrai|
|||l’exploitation :||

Tableau comportant 15 éléments, [0]-[14], affichés sous le numéro de paramètre de l’affichage. Appuyer sur [OK] et passer d’un élément à un autre à l’aide des touches [▲] et [▼]. Définit les dates de jours de fct supp. qui devraient être des jours sans fct selon le paramètre 0-81 Jours de fct.

#### 0-84 Time for Fieldbus

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 4294967295, tableau<br>[2]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|

<span id="page-79"></span>

|Type de données :|Uint32|Changement pendant|Vrai|
|---|---|---|---|
|||l’exploitation :||

Affiche l’heure du bus de terrain.

#### 0-85 Summer Time Start for Fieldbus

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 4294967295, tableau<br>[2]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de paramètre :|Uint32|Changement pendant<br>l’exploitation :|Vrai|

Affiche le début de l’heure d’été du bus de terrain.

#### 0-86 Summer Time End for Fieldbus

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 4294967295, tableau<br>[2]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint32|Changement pendant<br>l’exploitation :|Vrai|

Affiche la fin de l’heure d’été du bus de terrain.

#### 0-88 Clock Restore at Powerup

|Valeur par défaut :|[0] Désactivé|Type de paramètre :<br>Option|
|---|---|---|
|Process :|1 process|Indice de conversion :<br>–|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :<br>Vrai|
|**Option**|**Nom**|**Description**|
|[0]*|Désactivé|La restauration de l’heure à la mise sous tension est désactivée.|
|[1]|Activé|La restauration de l’heure à la mise sous tension est activée.<br>La date et l’heure seront enregistrées à la mise hors tension.<br>Lors de la mise sous tension du variateur, l’heure précédente<br>est utilisée. Étant donné que l’heure précédente est incorrecte,<br>l’avertissement 98, Déf.horlogeest émis et reste actif jusqu’à ce<br>que la date et l’heure soient à nouveau réglées.|

#### 0-89 Lecture date et heure

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 25|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|VisStr[25]|Changement pendant|Vrai|
|||l’exploitation :||

<span id="page-80"></span>

Indique la date et l’heure actuelles. La date et l’heure sont mises à jour en permanence. L’horloge ne commence à compter que lorsque le réglage par défaut a été modifié au paramètre 0-70 Régler date&heure.
