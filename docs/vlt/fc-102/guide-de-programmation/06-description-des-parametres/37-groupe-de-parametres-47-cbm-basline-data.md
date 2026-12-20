# 6.37 Groupe de paramètres 47- CBM Basline Data

## 6.37.1 47-0* History

Les paramètres de ce groupe contiennent l’historique de référence des horodatages de début et de fin de la référence active et précédente.

### 47-00 Actual Start Time

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 0 à 0|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|TimeOfDay|Changement pendant<br>l’exploitation :|Vrai|

Ce paramètre affiche un horodatage indiquant quand la capture de la référence réelle a été commencée.

### 47-01 Actual Time Stop

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 0 à 0|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|

![](../_img/p0693-16.png){width=720px}

<span id="page-694"></span>

|Type de données :|TimeOfDay|Changement pendant|Vrai|
|---|---|---|---|
|||l’exploitation :||

Ce paramètre affiche un horodatage indiquant quand la capture de la référence réelle a été arrêtée.

### 47-02 Previous Start Time

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 0 à 0|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|TimeOfDay|Changement pendant<br>l’exploitation :|Vrai|

Ce paramètre affiche l’horodatage correspondant au démarrage de la capture de référence précédente.

### 47-03 Previous Stop Time

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 0 à 0|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|TimeOfDay|Changement pendant<br>l’exploitation :|Vrai|

Ce paramètre affiche un horodatage indiquant quand la capture de la référence précédente a été arrêtée.

## 6.37.2 47-0* Speeds

Les paramètres de ce groupe affichent les points de vitesse de référence des données de référence actives et précédentes.

### 47-04 Actual Speed

|Valeur par défaut :|0 tr/min|Type de paramètre :|Plage, 0 à 65535 [tr/min],<br>tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|67|
|Changement|Vrai|||
|pendant||||
|l’exploitation :||||

Ce paramètre indique les points de vitesse de référence des données de référence réelles capturées.

### 47-05 Previous Speed

|Valeur par défaut :|0 tr/min|Type de paramètre :|Plage, 0 à 65535 [tr/min],<br>tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|67|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

Ce paramètre affiche les points de vitesse de référence des données de référence capturées précédentes.

<span id="page-695"></span>

## 6.37.3 47-0* Stator

### 47-06 Actual Max

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

Ce paramètre indique les relevés d’enroulement du stator maximum pour la référence active.

### 47-07 Actual Mean + 3 Std. Dev.

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

Ce paramètre indique l’écart moyen à trois écarts types des relevés d’enroulement du stator pour la référence active.

### 47-08 Actual Mean

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

Ce paramètre indique la moyenne des relevés d’enroulement du stator pour la référence active.

### 47-09 Actual Min

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

Le paramètre indique la valeur minimale des enroulements du stator du moteur pour la référence active.

### 47-10 Actual Counter

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 65535, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Faux|

Le paramètre affiche les minutes actives de capture des valeurs surveillées pour les points de vitesse.

### 47-11 Previous Max

|Valeur par défaut :<br>0 %<br>Type de paramètre :|Plage, 0 à 100 %, tableau [20]|
|---|---|

<span id="page-696"></span>

|Process :|Tous les process|Indice de conversion :|-2|
|---|---|---|---|
|Type de données :|Uint16|Changement pendant|Vrai|
|||l’exploitation :||

Ce paramètre indique les relevés d’enroulement du stator maximum pour la référence précédente.

### 47-12 Previous Mean + 3 Std. Dev.

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

Ce paramètre indique l’écart moyen à trois écarts types des relevés d’enroulement du stator pour la référence précédente.

### 47-13 Previous Mean

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

Ce paramètre indique la moyenne des relevés d’enroulement du stator pour la référence précédente.

### 47-14 Previous Min

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

Le paramètre indique la valeur minimale des enroulements du stator du moteur pour la référence précédente.

### 47-15 Previous Counter

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 65535, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Faux|

Le paramètre affiche les minutes précédentes de capture des valeurs surveillées pour les points de vitesse.

## 6.37.4 47-1* Stator Res. Active

### 47-16 Actual Max

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Faux|

<span id="page-697"></span>

Ce paramètre indique la résistance stator active.

### 47-17 Actual Mean + 3 Std. Dev.

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Faux|

Ce paramètre indique l’écart moyen à trois écarts types des relevés de résistance stator pour la référence active.

### 47-18 Actual Mean

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Faux|

Affiche la moyenne des enregistrements de résistance stator pour la charge active dans la référence active.

### 47-19 Actual Min

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Faux|

Affiche le minimum de tous les enregistrements de résistance stator pour la charge active dans la référence active.

### 47-20 Previous Max

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Faux|

Ce paramètre indique les relevés de résistance stator maximale pour la référence précédente.

### 47-21 Previous Mean + 3 Std. Dev.

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Faux|

Ce paramètre indique l’écart moyen à trois écarts types des relevés de résistance stator pour la référence précédente.

### 47-22 Previous Mean

|Valeur par défaut :<br>0 %<br>Type de paramètre :|Plage, 0 à 100 %, tableau [20]|
|---|---|

<span id="page-698"></span>

|Process :|Tous les process|Indice de conversion :|-2|
|---|---|---|---|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Faux|

Ce paramètre indique la moyenne des relevés de résistance stator pour la référence précédente.

### 47-23 Previous Min

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %, tableau [10]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Faux|

Le paramètre indique la valeur minimale de la résistance stator du moteur pour la référence précédente.

## 6.37.5 47-2* Stator Res. Load

### 47-24 Actual Max

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 655,35 %, tableau [40]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant|Faux|
|||l’exploitation :||

Ce paramètre indique la résonance maximale du stator en fonction de la charge. Un paramètre indexé avec 20 pointeurs montrant les enregistrements de charge de résonance du stator du minimum au maximum.

### 47-25 Actual Mean + 3 Std. Dev.

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 655,35 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Faux|

Ce paramètre indique l’écart moyen et l’écart type des enregistrements de charge de résonance du stator pour la référence active.

### 47-26 Actual Mean

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 655,35 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Faux|

Ce paramètre indique la moyenne des enregistrements de charge de résonance du stator pour la référence active.

### 47-27 Actual Min

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 655,35 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|

<span id="page-699"></span>

|Type de données :<br>Uint16|Changement pendant<br>l’exploitation :|Faux|
|---|---|---|

Ce paramètre indique la valeur minimale des enregistrements de charge de résonance du stator pour la référence active.

### 47-28 Previous Max

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 655,35 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant|Faux|
|||l’exploitation :||

Ce paramètre indique les relevés de résonance de stator maximale pour la référence précédente.

### 47-29 Previous Mean + 3 Std. Dev.

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 655,35 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Faux|

Ce paramètre indique l’écart moyen à trois écarts types des relevés de résonance du stator pour la référence précédente.

### 47-30 Previous Mean

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 655,35 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :<br>e paramètre indique l<br>7-31 Previous Min|Uint16<br>a moyenne des relevés de réson|Changement pendant<br>l’exploitation :<br>ance du stator pour la référence précédente.|Faux|
|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 655,35 %, tableau [20]|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Faux|

Ce paramètre indique la moyenne des relevés de résonance du stator pour la référence précédente.

### 47-31 Previous Min

Le paramètre indique la valeur minimale de la résonance du stator du moteur pour la référence précédente.

## 6.37.6 47-3* Load

### 47-32 Réel max.

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 655,35 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant|Faux|
|||l’exploitation :||

<span id="page-700"></span>

Ce paramètre indique les enregistrements d’enveloppe de charge positive maximum pour la référence active. Paramètre indexé avec 20 pointeurs d’enregistrements d’enveloppe de charge positive du minimum au maximum.

### 47-33 Actual Mean + 3 Std. Dev.

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 655,35 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Faux|

Ce paramètre indique l’écart actif moyen à trois écarts types des enregistrements d’enveloppe de charge pour la référence active.

### 47-34 Actual Mean

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 655,35 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant|Faux|
|||l’exploitation :||

Ce paramètre indique la moyenne active des enregistrements d’enveloppe de charge pour la référence active.

### 47-35 Actual Mean - 3 Std. Dev.

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 655,35 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Faux|

Ce paramètre indique l’écart moyen actif moins trois écarts types des enregistrements de l’enveloppe de charge pour la référence active.

### 47-36 Actual Min

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 655,35 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant|Faux|
|||l’exploitation :||

Ce paramètre indique la valeur minimale des enregistrements d’enveloppe de charge pour la référence active.

### 47-37 Actual Counter

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 65535, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Faux|

Le paramètre affiche les minutes actives de capture des valeurs surveillées pour l’enveloppe de charge.

### 47-38 Previous Max

|Valeur par défaut :<br>0 %<br>Type de paramètre :|Plage, 0 à 655,35 %, tableau [20]|
|---|---|

<span id="page-701"></span>

|Process :|Tous les process|Indice de conversion :|-2|
|---|---|---|---|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Faux|

Ce paramètre indique la valeur maximale des relevés de l’enveloppe de charge pour la référence précédente.

##### 47-39 Previous Mean + 3 Std. Dev.

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 655,35 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Faux|

Ce paramètre indique l’écart moyen à trois écarts types des relevés d’enveloppe de charge pour la référence précédente.

##### 47-40 Previous Mean

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 655,35 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Faux|

Ce paramètre indique la moyenne des relevés de l’enveloppe de charge pour la référence précédente.

##### 47-41 Previous Mean - 3 Std. Dev.

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 655,35 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Faux|

Ce paramètre indique l’écart moyen moins trois écarts types des relevés de l’enveloppe de charge pour la référence précédente.

##### 47-42 Previous Min

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 655,35 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Faux|

Le paramètre indique la valeur minimale de l’enveloppe de charge pour la référence précédente.

##### 47-43 Previous Counter

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 65535, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Faux|

<span id="page-702"></span>

Le paramètre affiche les minutes précédentes de capture des valeurs surveillées pour l’enveloppe de charge.

## 6.37.7 47-4* Sensor 1

##### 47-44 Actual Max

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Faux|

Ce paramètre indique les enregistrements maximaux des capteurs de vibrations pour la référence active.

##### 47-45 Actual Mean + 3 Std. Dev.

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Faux|

Ce paramètre indique l’écart moyen à trois écarts types du seuil supérieur des enregistrements des capteurs de vibrations pour la référence active.

##### 47-46 Actual Mean

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Faux|

Ce paramètre indique la valeur moyenne des enregistrements des capteurs de vibrations pour la référence active.

##### 47-47 Actual Min

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Faux|

Ce paramètre indique la valeur minimale des enregistrements des capteurs de vibrations pour la référence active.

##### 47-48 Actual Counter

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 65535, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Faux|

Le paramètre indique les minutes actives de capture des valeurs surveillées pour le capteur 1.

<span id="page-703"></span>

##### 47-49 Previous Max

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Faux|

Ce paramètre indique la valeur maximale des relevés du capteur 1 pour la référence précédente.

##### 47-50 Previous Mean + 3 Std. Dev.

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Faux|

Ce paramètre indique l’écart moyen à trois écarts types des relevés du capteur 1 pour la référence précédente.

##### 47-51 Previous Mean

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Faux|

Ce paramètre indique la moyenne des relevés du capteur 1 pour la référence précédente.

##### 47-52 Previous Min

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Faux|

Le paramètre indique la valeur minimale du capteur 1 pour la référence précédente.

##### 47-53 Previous Counter

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 65535, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Faux|

Le paramètre affiche les minutes précédentes de capture des valeurs surveillées pour le capteur 1.

## 6.37.8 47-5* Sensor 2

##### 47-54 Actual Max

|Valeur par défaut :<br>0 %<br>Type de paramètre :|Plage, 0 à 100 %, tableau [10]|
|---|---|

<span id="page-704"></span>

|Process :|Tous les process|Indice de conversion :|-2|
|---|---|---|---|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Faux|

Ce paramètre indique les enregistrements maximaux des capteurs de vibrations pour la référence active.

##### 47-55 Actual Mean + 3 Std. Dev.

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Faux|

Ce paramètre indique l’écart moyen à trois écarts types du seuil supérieur des enregistrements des capteurs de vibrations pour la référence active.

##### 47-56 Actual Mean

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Faux|

Affiche la valeur moyenne des enregistrements des capteurs de vibrations pour la référence active.

##### 47-57 Actual Min

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Faux|

Ce paramètre indique la valeur minimale des enregistrements des capteurs de vibrations pour la référence active.

##### 47-58 Actual Counter

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 65535, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Faux|

Le paramètre indique les minutes actives de capture des valeurs surveillées pour le capteur 2.

##### 47-59 Previous Max

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Faux|

![](../_img/p0704-17.png){width=701px}

<span id="page-705"></span>

Ce paramètre indique la valeur maximale des relevés du capteur 2 pour la référence précédente.

##### 47-60 Previous Mean + 3 Std. Dev.

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Faux|

Ce paramètre indique l’écart moyen à trois écarts types des relevés du capteur 2 pour la référence précédente.

##### 47-61 Previous Mean

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Faux|

Ce paramètre indique la moyenne des relevés du capteur 2 pour la référence précédente.

##### 47-62 Previous Min

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Faux|

Le paramètre indique la valeur minimale du capteur 2 pour la référence précédente.

##### 47-63 Previous Counter

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 65535, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Faux|

Le paramètre affiche les minutes précédentes de capture des valeurs surveillées pour le capteur 2.

## 6.37.9 47-6* Sensor 3

##### 47-64 Actual Max

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Faux|

Ce paramètre indique les enregistrements maximaux des capteurs de vibrations pour la référence active.

<span id="page-706"></span>

##### 47-65 Actual Mean + 3 Std. Dev.

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Faux|

Ce paramètre indique l’écart moyen à trois écarts types du seuil supérieur des enregistrements des capteurs de vibrations pour la référence active.

##### 47-66 Actual Mean

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Faux|

Affiche la valeur moyenne des enregistrements des capteurs de vibrations pour la référence active.

##### 47-67 Actual Min

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Faux|

Ce paramètre indique la valeur minimale des enregistrements des capteurs de vibrations pour la référence active.

##### 47-68 Actual Counter

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 65535, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Faux|

Le paramètre indique les minutes actives de capture des valeurs surveillées pour le capteur 3.

##### 47-69 Previous Max

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Faux|

Ce paramètre indique la valeur maximale des relevés du capteur 3 pour la référence précédente.

##### 47-70 Previous Mean + 3 Std. Dev.

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|

![](../_img/p0706-18.png){width=701px}

<span id="page-707"></span>

|Type de données :<br>Uint16|Changement pendant<br>l’exploitation :|Faux|
|---|---|---|

Ce paramètre indique l’écart moyen à trois écarts types des relevés du capteur 3 pour la référence précédente.

##### 47-71 Previous Mean

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Faux|

Ce paramètre indique la moyenne des relevés du capteur 3 pour la référence précédente.

##### 47-72 Previous Min

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Faux|

Le paramètre indique la valeur minimale du capteur 3 pour la référence précédente.

##### 47-73 Previous Counter

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 65535, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Faux|

Le paramètre affiche les minutes précédentes de capture des valeurs surveillées pour le capteur 3.

## 6.37.10 47-7* Sensor 4

##### 47-74 Actual Max

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Faux|

Ce paramètre indique les enregistrements maximaux des capteurs de vibrations pour la référence active.

##### 47-75 Actual Mean + 3 Std. Dev.

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Faux|

<span id="page-708"></span>

Ce paramètre indique l’écart moyen à trois écarts types du seuil supérieur des enregistrements des capteurs de vibrations pour la référence active.

##### 47-76 Actual Mean

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Faux|

Affiche la valeur moyenne des enregistrements des capteurs de vibrations pour la référence active.

##### 47-77 Actual Min

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Faux|

Ce paramètre indique la valeur minimale des enregistrements des capteurs de vibrations pour la référence active.

##### 47-78 Actual Counter

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 65535, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Faux|
|e paramètre indique l<br>7-79 Previous Max<br>Valeur par défaut :|es minutes actives de capture de<br>0 %|s valeurs surveillées pour le capteur 4.<br>Type de paramètre :|Plage, 0 à 100 %, tableau [20]|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Faux|

Le paramètre indique les minutes actives de capture des valeurs surveillées pour le capteur 4.

##### 47-79 Previous Max

Ce paramètre indique la valeur maximale des relevés du capteur 4 pour la référence précédente.

##### 47-80 Previous Mean + 3 Std. Dev.

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Faux|

Ce paramètre indique l’écart moyen à trois écarts types des relevés du capteur 4 pour la référence précédente.

##### 47-81 Previous Mean

|Valeur par défaut :<br>0 %<br>Type de paramètre :|Plage, 0 à 100 %, tableau [20]|
|---|---|

<span id="page-709"></span>

|Process :|Tous les process|Indice de conversion :|-2|
|---|---|---|---|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Faux|

Ce paramètre indique la moyenne des relevés du capteur 4 pour la référence précédente.

##### 47-82 Previous Min

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Faux|

Le paramètre indique la valeur minimale du capteur 4 pour la référence précédente.

##### 47-83 Previous Counter

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 65535, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Faux|

Le paramètre affiche les minutes précédentes de capture des valeurs surveillées pour le capteur 4.

## 6.37.11 47-9* Min Max Speed

##### 47-95 Actual Min Speed

|Valeur par défaut :|0 tr/min|Type de paramètre :|Plage, 0 à 35700 [tr/min]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|67|
|Type de données :|Uint16|Changement pendant|Vrai|
|||l’exploitation :||

Ce paramètre indique la vitesse minimale des données de référence actuelles.

##### 47-96 Actual Max Speed

|Valeur par défaut :|0 tr/min|Type de paramètre :|Plage, 0 à 35700 [tr/min]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|67|
|Type de données :|Uint16|Changement pendant|Vrai|
|||l’exploitation :||

Ce paramètre indique la vitesse maximale des données de référence réelles.

##### 47-97 Previous Min Speed

|Valeur par défaut :|0 tr/min|Type de paramètre :|Plage, 0 à 35700 [tr/min]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|67|
|Type de données :|Uint16|Changement pendant|Vrai|
|||l’exploitation :||

<span id="page-710"></span>

Ce paramètre indique la vitesse minimale des données de référence précédentes.

##### 47-98 Previous Max Speed

|Valeur par défaut :|0 tr/min|Type de paramètre :|Plage, 0 à 35700 [tr/min]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|67|
|Type de données :|Uint16|Changement pendant|Vrai|
|||l’exploitation :||

Ce paramètre indique la vitesse maximale des données de référence précédentes.

## 6.37.12 47-9* Version

##### 47-99 Version

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 255|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :|Vrai|

Afficher le numéro de version du CBM. L’affichage apparaît uniquement dans le VLT® Motion Control Tool MCT 10.
