# 6.31.2 36-1* Entrée ANA X49/1

## 36-10 Ech.min.U/born. X49/1

|Valeur par défaut :|0,07 V|Type de paramètre :|Plage, 0 à 10 V|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Int32|Changement pendant<br>l’exploitation :|Vrai|

Saisir la tension (V) correspondant à la valeur de réf. basse définie au paramètre 36-14 Val. ret./Réf.bas.born. X49/1 .

## 36-11 Ech.min.I/born.X49/1

|Valeur par défaut :|4 mA|Type de paramètre :|Plage, 0 à 20 mA|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-3|
|Type de données :|Int16|Changement pendant<br>l’exploitation :|Vrai|

Saisir le courant (mA) correspondant à la valeur de réf. basse définie au paramètre 36-14 Val. ret./Réf.bas.born. X49/1 .

## 36-12 Ech.max.U/born. X49/1

|Valeur par défaut :|10 V|Type de paramètre :|Plage, 0 à 10 V|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Int16|Changement pendant<br>l’exploitation :|Vrai|

Saisir la tension correspondant à la valeur de réf. haute définie au paramètre 36-15 Val. ret/ réf.haut.born. X49/1.

## 36-13 Ech.max.I/born.X49/1

|Valeur par défaut :|20 mA|Type de paramètre :|Plage, 0 à 20 mA|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-3|
|Type de données :|Int16|Changement pendant|Vrai|
|||l’exploitation :||

Saisir le courant (mA) correspondant à la valeur de référence haute définie au paramètre 36-15 Val. ret/Réf.haut.born. X49/1.

## 36-14 Val. ret./Réf.bas.born. X49/1

|Valeur par défaut :|0 ReferenceFeedbackUnit|Type de paramètre :|Plage, -999999,999|
|---|---|---|---|
||||à 999999,999|
||||ReferenceFeedbackUnit|
|Process :|Tous les process|Indice de conversion :|0|

<span id="page-620"></span>

|Type de données :<br>Int32|Changement pendant|Vrai|
|---|---|---|
||l’exploitation :||

Saisir la valeur de référence ou de retour (en tr/min, Hz, bar, etc.) correspondant à la tension ou au courant défini au paramètre 36-10 Ech.min.U/born. X49/1 ou au paramètre 36-11 Ech.min.I/born.X49/1.

## 36-15 Val. ret/Réf.haut.born. X49/1

|Valeur par défaut :|100 ReferenceFeedbackUnit|Type de paramètre :|Plage, -999999,999<br>à 999999,999<br>ReferenceFeedbackUnit|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Int32|Changement pendant<br>l’exploitation :|Vrai|

Saisir la valeur de référence ou de signal de retour (en tr/min, Hz, bar, etc.) correspondant à la tension ou au courant défini dans les paramètres 36-12 Ech.max.U/born. X49/1 ou Ech.max.I/born.X49/1.

## 36-16 Const. tps filtre borne X49/1

|Valeur par défaut :|0,005 s|Type de paramètre :|Plage, 0,005 à 10 s|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint16|Changement pendant|Vrai|
|||l’exploitation :||

Saisir la constante de temps de filtrage. Il s’agit de la constante de temps numérique du filtre passe-bas de 1<sup>er</sup> ordre pour la suppression du bruit électrique sur la borne X49/1. Une valeur élevée améliore l’atténuation mais accroît le retard via le filtre.

## 36-17 Zéro sign. born X49/1

|Valeur par défaut :|[1] Activé|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :|Vrai|

Utiliser ce paramètre pour désactiver ou activer la fonction de surveillance zéro signal.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Désactivé||
|[1]*|Activé||
