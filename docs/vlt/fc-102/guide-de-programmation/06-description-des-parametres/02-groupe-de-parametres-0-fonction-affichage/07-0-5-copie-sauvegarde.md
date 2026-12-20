# 6.2.7 0-5* Copie/Sauvegarde

Copier les paramètres depuis et vers le LCP. Utiliser ces paramètres pour enregistrer et copier les process d’un variateur à un autre.

### 0-50 Copie LCP

|Valeur par défaut :|[0] Pas de copie|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :|Faux|

**REMARQUE**

Ce paramètre ne peut pas être réglé lorsque le moteur est en marche.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Pas de copie||
|[1]|Lect.PAR.LCP|Copie tous les paramètres de tous les process de la mémoire du|
|||variateur vers celle du LCP.|

![](../../_img/p0071-15.png){width=720px}

<span id="page-72"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[2]|Ecrit.PAR. LCP|Copie tous les paramètres de tous les process de la mémoire du<br>LCP vers celle du variateur.|
|[3]|Ecrit.LCP sans puis.|Copier uniquement les paramètres qui sont indépendants de<br>la taille du moteur. Cette sélection peut servir à programmer<br>plusieurs variateurs avec la même fonction sans altérer les<br>données du moteur.|
|[10]|Delete LCP copy data|Sert à supprimer la copie une fois le transfert terminé.|
|0-51 Copie process|||
|Valeur par défaut :|[0] Pas de copie|Type de paramètre :<br>Option|
|Process :|Tous les process|Indice de conversion :<br>–|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :<br>Faux|
|**Option**|**Nom**|**Description**|
|[0]*|Pas de copie|Pas de fonction.|
|[1]|Copie dans process 1|Copie tous les paramètres actuels de programmation process<br>(défini auparamètre 0-11 Programmer process) vers le process 1.|
|[2]|Copie dans process 2|Copie tous les paramètres actuels de programmation process<br>(défini auparamètre 0-11 Programmer process) vers le process 2.|
|[3]|Copie dans process 3|Copie tous les paramètres actuels de programmation process<br>(défini auparamètre 0-11 Programmer process) vers le process 3.|
|[4]|Copie dans process 4|Copie tous les paramètres actuels de programmation process<br>(défini auparamètre 0-11 Programmer process) vers le process 4.|
|[9]|Copie vers tous|Copie les paramètres du process actuel vers chacun des process 1<br>à 4.|
