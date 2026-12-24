# 6.6.9.8 Retour vitesse (indice de menu 5.8.7)

## P 5.8.7.1 Cste temps filtre retour vitesse

Configurer la constante de temps du filtre de retour vitesse (lorsque la vitesse est contrôlée par le capteur de vitesse).

|**Valeur par défaut :**|5.00|**Type de paramètre :**|Plage (0.00 à 1000.00)|
|---|---|---|---|
|**Numéro de**|4544|**Unité :**|ms|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

## P 5.8.7.2 Cste temps filtre vitesse estimée

Configurer la constante de temps de filtrage pour la vitesse estimée (lorsque la vitesse est contrôlée sans capteur de vitesse).

|**Valeur par défaut :**|10,00|**Type de paramètre :**|Plage (5.00 à 100000.00)|
|---|---|---|---|
|**Numéro de**|4545|**Unité :**|ms|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

## P 5.8.7.3 Décalage de l’angle de retour

Configurer le décalage entre l’angle de l’aimant permanent (axe direct) et la valeur absolue de l’angle de retour du modèle électrique. La valeur du décalage est additionnée à l’angle de retour pour atteindre l’angle de l’aimant permanent utilisé dans la commande. Il est important de régler correctement cette valeur lorsque le FVC+ fonctionne avec des moteurs synchrones en boucle fermée.

|**Valeur par défaut :**|–|**Type de paramètre :**|Plage (0 à 360)|
|---|---|---|---|
|**Numéro de**|9017|**Unité :**|°|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|
