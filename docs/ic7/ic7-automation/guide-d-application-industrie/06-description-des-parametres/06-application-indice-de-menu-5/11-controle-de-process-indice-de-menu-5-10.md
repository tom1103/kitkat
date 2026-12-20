# 6.6.11 Contrôle de process (indice de menu 5.10)

## 6.6.11.1 Vue d’ensemble du contrôle de process

Le contrôleur de procédé permet de maintenir les paramètres de process comme la température, la pression et le débit dans une plage spécifiée ou à une valeur souhaitée. Pour cela, la fréquence de sortie du variateur est contrôlée sur la base d’une mesure continue de la valeur réelle du paramètre de process (retour) et d’une comparaison du paramètre de process avec une consigne.

<span id="page-224"></span>

![](../../_img/p0224-02.png){width=683px}

**Illustration 75: Contrôleur de process**

Caractéristiques du contrôleur de procédé intégré :

- Gain proportionnel, temps d’intégration et temps dérivé réglables

- Réglage automatique du contrôleur

- Fonctionnement en toute simplicité

- 8 références prédéfinies

- Possibilité de combiner 2 sources de référence

- Commande d'action directe

- Contrôle inversé

- 2 sources de retour (entrées analogiques et bus de terrain)

- Calculs de retour incluant la somme, la différence, la moyenne, le minimum et le maximum

- Anti-saturation

- Filtre passe-bas de la consigne ou du retour

- État des paramètres de process les plus importants

## 6.6.11.2 État du contrôle de process (indice de menu 5.10.1)

### P 5.10.1.1 Sur référence

Indique si le process contrôlé fonctionne sur la référence actuelle.

|**Valeur par défaut :**|NA|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|6074|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|BOOL|**Type d’accès :**|Lecture seule|

![](../../_img/p0224-21.png){width=362px}

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Faux|Valeur fixe – Faux|
|1|Vrai|Valeur fixe - Vrai.|

### P 5.10.1.2 Sortie contrôleur de process

Indique la sortie du contrôleur de process en Hz. Il s’agit de la référence de vitesse fournie au contrôleur de vitesse.

|**Valeur par défaut :**<br>NA|**Type de paramètre :**|Plage (-1000000 à 1000000)|
|---|---|---|
|**Numéro de**<br>6075|**Unité :**|Hz|
|**paramètre :**|||

<span id="page-225"></span>

|**Type de données :**|REAL|**Type d’accès :**|Lecture seule|
|---|---|---|---|
|**5.10.1.3 Valeur de**<br>ffiche la valeur réelle<br>**Valeur par défaut :**|**consigne**<br>de la consigne.<br>NA|**Type de paramètre :**|Plage (-1000000 à 1000000)|
|**Numéro de**<br>**paramètre :**|6092|**Unité :**|–|
|**Type de données :**<br>**5.10.1.4 Valeur de**|REAL<br>**retour**|**Type d’accès :**|Lecture seule|
|ffiche la valeur réelle<br>**Valeur par défaut :**|du retour.<br>NA|**Type de paramètre :**|Plage (\* à \*)|
|**Numéro de**<br>**paramètre :**|6090|**Unité :**|UnitéDeProcessPersonnalisée|
|**Type de données :**|REAL|**Type d’accès :**|Lecture seule|
|**5.10.1.5 Valeur de**<br>ffiche la valeur réelle<br>**Valeur par défaut :**|**l’anticipation avancée**<br>de l'anticipation avancée.<br>NA|**Type de paramètre :**|Plage (-1000000 à 1000000)|
|**Numéro de**<br>**paramètre :**|6086|**Unité :**|–|
|**Type de données :**|REAL|**Type d’accès :**|Lecture seule|
|**5.10.1.6 Valeur re**<br>ndique la valeur réell<br>**Valeur par défaut :**|**tour 1**<br>e du retour 1.<br>NA|**Type de paramètre :**|Plage (-1000000 à 1000000)|
|**Numéro de**|6080|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture seule|

### P 5.10.1.3 Valeur de consigne

Affiche la valeur réelle de la consigne.

### P 5.10.1.4 Valeur de retour

Affiche la valeur réelle du retour.

### P 5.10.1.5 Valeur de l’anticipation avancée

Affiche la valeur réelle de l'anticipation avancée.

### P 5.10.1.6 Valeur retour 1

Indique la valeur réelle du retour 1.

### P 5.10.1.7 Valeur retour 2

Indique la valeur réelle du retour 2.

|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (-1000000 à 1000000)|
|---|---|---|---|
|**Numéro de**|6085|**Unité :**|UnitéDeProcessPersonnalisée|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture seule|

### P 5.10.1.9 Référence de process du panneau de commande

Affiche la valeur de la référence de process donnée par le panneau de commande.

|**Valeur par défaut :**<br>NA|**Type de paramètre :**|Plage (-1000000 à 1000000)|
|---|---|---|
|**Numéro de**<br>6094|**Unité :**|UnitéDeProcessPersonnalisée|
|**paramètre :**|||

<span id="page-226"></span>

|**Type de données :**<br>**5.10.1.10 Contrôl**|REAL<br>**eur de process activé**|**Type d’accès :**|Lecture/écriture|
|---|---|---|---|
|ndique si le contrôleu<br>**Valeur par défaut :**|r de process est actif ou non.<br>NA|**Type de paramètre :**|Sélection|
|**Numéro de**|6053|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|BOOL|**Type d’accès :**|Lecture seule|

### P 5.10.1.10 Contrôleur de process activé

Indique si le contrôleur de process est actif ou non.

![](../../_img/p0226-05.png){width=362px}

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Faux|Valeur fixe – Faux|
|1|Vrai|Valeur fixe - Vrai.|

### P 5.10.1.19 Référence de process Logique

Indique la référence de process Logique.

|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (\* à \*)|
|---|---|---|---|
|**Numéro de**|21112|**Unité :**|UnitéDeProcessPersonnalisée|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

## 6.6.11.3 Réglages généraux (indice de menu 5.10.2)

### P 5.10.2.1 Tolérance relative sur référence

Configurer la largeur de bande pour « Sur référence » en tant que % du point de consigne. Si l’erreur de contrôle est inférieure au pourcentage défini pour le point de consigne, l’indicateur « Sur référence » est Vrai. La tolérance utilisée correspond à la valeur la plus élevée des références absolue et relative.

|**Valeur par défaut :**|0.01|**Type de paramètre :**|Plage (0 à 1)|
|---|---|---|---|
|**Numéro de**|6050|**Unité :**|PourcentageDe LaFraction|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### P 5.10.2.2 Tolérance absolue sur référence

Configurer la largeur de bande pour Sur réf. en tant que valeur absolue. Si l’erreur de contrôle est inférieure au pourcentage défini pour le point de consigne, l’indicateur Sur réf. est Vrai. La tolérance utilisée correspond à la valeur la plus élevée des références absolue et relative.

|**Valeur par défaut :**|0.01|**Type de paramètre :**|Plage (0 à 100000)|
|---|---|---|---|
|**Numéro de**|6064|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### P 5.10.2.3 Unité de process

<span id="page-227"></span>

Unité des références et retours du contrôleur de process (aucune conversion n’est effectuée lors de la modification de la valeur de ce paramètre).

|**Valeur par défaut :**|31 ( )|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|6628|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|USINT|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|31||Unité de process (Pas d’unité ou Unité de process personnalisée).|
|0|mbar|Pression en millibar.|
|1|bar|Pression en bar.|
|2|Pa|Pression en pascal.|
|3|kPa|Pression en kilopascal.|
|4|l/s|Litres par seconde.|
|5|l/min|Litres par minute.|
|6|l/h|Litres par heure.|
|7|m³/s|Mètres cubes par seconde.|
|8|m³/min|Mètres cubes par minute.|
|9|m³/h|Mètres cubes par heure.|
|10|Gallon américain/s (GPS)|Gallons américains par seconde.|
|11|Gallon américain/min (GPM)|Gallons américains par minute.|
|12|Gallons américains/h (GPH)|Gallons américains par heure.|
|13|in³/s|Pouces cubes par seconde.|
|14|in³/min|Pouces cubes par minute.|
|15|in³/h|Pouces cubes par heure.|
|16|pi³/s|Pieds cubes par seconde.|
|17|pi³/min|Pieds cubes par minute.|
|18|pi³/h|Pieds cubes par heure.|
|19|m WG|Compteur d’eau.|
|20|mm Hg|Millimètres de mercure.|
|21|°C|Degrés Celsius|
|22|°F|Degrés Fahrenheit|
|23|kg/s|Kilogrammes par seconde.|
|24|kg/min|Kilogrammes par minute.|
|25|kg/h|Kilogrammes par heure.|
|26|t/min|Tonnes par minute.|
|27|t/h|Tonnes par heure.|

<span id="page-228"></span>

|**Numéro de**<br>**sélection**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|28|m/s|Mètres par seconde.|
|29|m/min|Mètres par minute.|
|30|m/h|Mètres par heure.|
|32|psi|lb/po²|
|33|po WG|Pouces d’eau.|
|34|in Hg|Pouces de mercure.|
|35|pi WG|Pieds d’eau.|

## 6.6.11.4 Référence de process (indice de menu 5.10.3)

### P 5.10.3.1 Limite maximum référence de process

Configurer la valeur maximale de la référence. Permet de définir la limite supérieure pour l’entrée de référence.

|**Valeur par défaut :**|10|**Type de paramètre :**|Plage (-1000000 à 1000000)|
|---|---|---|---|
|**Numéro de**|6013|**Unité :**|UnitéDeProcessPersonnalisée|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### P 5.10.3.2 Limite minimum référence de process

Configurer la valeur minimale de la référence. Permet de définir la limite inférieure pour l’entrée de référence.

|**Valeur par défaut :**<br>–|**Type de paramètre :**|Plage (-1000000 à 1000000)|
|---|---|---|
|**Numéro de**<br>6014|**Unité :**|UnitéDeProcessPersonnalisée|
|**paramètre :**|||
|**Type de données :**<br>REAL|**Type d’accès :**|Lecture/écriture|

### P 5.10.3.3 Entrée référence de process 1

Sélectionner la borne d’entrée ou une valeur fixe prédéfinie pour la référence de process.

|**Valeur par défaut :**|–|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|6025|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

### P 5.10.3.4 Entrée référence de process 2

Sélectionner la borne d’entrée ou une valeur fixe prédéfinie pour la référence de process.

|**Valeur par défaut :**|–|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|6026|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

### P 5.10.3.5 Minimum référence de process 1

Configurer la référence de process min. pour l’entrée.

<span id="page-229"></span>

|**Valeur par défaut :**|–|**Type de paramètre :**|Plage (-1000000 à 1000000)|
|---|---|---|---|
|**Numéro de**<br>**paramètre :**|6047|**Unité :**|UnitéDeProcessPersonnalisée|
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|
|**5.10.3.6 Maximu**<br>onfigurer la référenc<br>**Valeur par défaut :**|**m référence de process 1**<br>e de process max. pour l’entrée.<br>10|**Type de paramètre :**|Plage (-1000000 à 1000000)|
|**Numéro de**<br>**paramètre :**|6048|**Unité :**|UnitéDeProcessPersonnalisée|
|**Type de données :**<br>**5.10.3.7 Minimum**|REAL<br>**référence de process 2**|**Type d’accès :**|Lecture/écriture|
|onfigurer la référenc<br>**Valeur par défaut :**|e de process min. pour l’entrée.<br>–|**Type de paramètre :**|Plage (-1000000 à 1000000)|
|**Numéro de**<br>**paramètre :**|6033|**Unité :**|UnitéDeProcessPersonnalisée|
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### P 5.10.3.6 Maximum référence de process 1

Configurer la référence de process max. pour l’entrée.

### P 5.10.3.7 Minimum référence de process 2

Configurer la référence de process min. pour l’entrée.

### P 5.10.3.8 Maximum référence de process 2

Configurer la référence de process max. pour l’entrée.

|**Valeur par défaut :**|10|**Type de paramètre :**|Plage (-1000000 à 1000000)|
|---|---|---|---|
|**Numéro de**|6029|**Unité :**|UnitéDeProcessPersonnalisée|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### P 5.10.3.9 Sélecteur process référence prédéfinie

Sélectionner la référence prédéfinie. La référence prédéfinie peut être sélectionnée comme valeur fixe ou par 3 entrées digitales.

|**Valeur par défaut :**|1 (Préréglage 1)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|6032|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Sélection du bit|Utiliser les entrées digitales pour sélectionner le numéro de<br>référence prédéfini.|
|1|Préréglage 1|Utiliser le préréglage 1.|
|2|Préréglage 2|Utiliser le préréglage 2.|
|3|Préréglage 3|Utiliser le préréglage 3.|

<span id="page-230"></span>

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|4|Préréglage 4|Utiliser le préréglage 4.|
|5|Préréglage 5|Utiliser le préréglage 5.|
|6|Préréglage 6|Utiliser le préréglage 6.|
|7|Préréglage 7|Utiliser le préréglage 7.|
|8|Préréglage 8|Utiliser le préréglage 8.|

### P 5.10.3.10 Entrée process référence prédéfinie bit 0

Sélectionner l’entrée digitale utilisée comme bit 0 pour l’adressage de la référence prédéfinie.

|**Valeur par défaut :**|–|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|6034|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

### P 5.10.3.11 Entrée process référence prédéfinie bit 1

Sélectionner l’entrée digitale utilisée comme bit 1 pour l’adressage de la référence prédéfinie.

|**Valeur par défaut :**|–|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|6035|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

### P 5.10.3.12 Entrée process référence prédéfinie bit 2

Sélectionner l’entrée digitale utilisée comme bit 2 pour l’adressage de la référence prédéfinie.

|**Valeur par défaut :**|–|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|6036|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

### P 5.10.3.13 Process référence prédéfinie 1

Configurer la valeur de la référence prédéfinie.

|**Valeur par défaut :**|1|**Type de paramètre :**|Plage (-1000000 à 1000000)|
|---|---|---|---|
|**Numéro de**|6037|**Unité :**|UnitéDeProcessPersonnalisée|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### P 5.10.3.14 Process référence prédéfinie 2

Configurer la valeur de la référence prédéfinie.

|**Valeur par défaut :**|2|**Type de paramètre :**|Plage (-1000000 à 1000000)|
|---|---|---|---|
|**Numéro de**|6038|**Unité :**|UnitéDeProcessPersonnalisée|
|**paramètre :**||||

<span id="page-231"></span>

|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|
|---|---|---|---|
|**P 5.10.3.15 Process**<br>Configurer la valeur d|**référence prédéfinie 3**<br>e la référence prédéfinie.|||
|**Valeur par défaut :**|3|**Type de paramètre :**|Plage (-1000000 à 1000000)|
|**Numéro de**<br>**paramètre :**|6039|**Unité :**|UnitéDeProcessPersonnalisée|
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|
|**P 5.10.3.16 Process**<br>Configurer la valeur d<br>**Valeur par défaut :**|**référence prédéfinie 4**<br>e la référence prédéfinie.<br>4|**Type de paramètre :**|Plage (-1000000 à 1000000)|
|**Numéro de**|6040|**Unité :**|UnitéDeProcessPersonnalisée|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|
|**P 5.10.3.17 Process**<br>Configurer la valeur d<br>**Valeur par défaut :**|**référence prédéfinie 5**<br>e la référence prédéfinie.<br>5|**Type de paramètre :**|Plage (-1000000 à 1000000)|
|**Numéro de**<br>**paramètre :**|6041|**Unité :**|UnitéDeProcessPersonnalisée|
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|
|**P 5.10.3.18 Process**<br>Configurer la valeur d<br>**Valeur par défaut :**|**référence prédéfinie 6**<br>e la référence prédéfinie.<br>6|**Type de paramètre :**|Plage (-1000000 à 1000000)|
|**Numéro de**|6042|**Unité :**|UnitéDeProcessPersonnalisée|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|
|**P 5.10.3.19 Process**<br>Configurer la valeur d<br>**Valeur par défaut :**|**référence prédéfinie 7**<br>e la référence prédéfinie.<br>7|**Type de paramètre :**|Plage (-1000000 à 1000000)|
|**Numéro de**<br>**paramètre :**|6043|**Unité :**|UnitéDeProcessPersonnalisée|
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|
|**P 5.10.3.20 Process**<br>Configurer la valeur d<br>**Valeur par défaut :**|**référence prédéfinie 8**<br>e la référence prédéfinie.<br>8|**Type de paramètre :**|Plage (-1000000 à 1000000)|
|**Numéro de**<br>**paramètre :**|6044|**Unité :**|UnitéDeProcessPersonnalisée|

<span id="page-232"></span>

#### Description des paramètres

|**Type de données :**<br>**5.10.3.21 Temps**|REAL<br>**Type d’accès :**<br>**de montée de la rampe référence de process**|Lecture/écriture|
|---|---|---|
|onfigurer la vitesse d<br>**Valeur par défaut :**|e montée de la rampe pour atteindre le point de consigne.<br>10000<br>**Type de paramètre :**|Plage (0 à 1000000)|
|**Numéro de**|6005<br>**Unité :**|–|
|**paramètre :**|||
|**Type de données :**|REAL<br>**Type d’accès :**|Lecture/écriture|

### P 5.10.3.21 Temps de montée de la rampe référence de process

Configurer la vitesse de montée de la rampe pour atteindre le point de consigne.

### P 5.10.3.22 Temps de descente de la rampe référence de process

Configurer la vitesse de descente de la rampe pour le point de consigne.

|**Valeur par défaut :**|10000|**Type de paramètre :**|Plage (0 à 1000000)|
|---|---|---|---|
|**Numéro de**|6006|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### P 5.10.3.23 Cste temps filtre passe-bas référence de process

Configurer la constante de temps du filtre de référence. Le réglage sur 0 désactive le filtre.

|**Valeur par défaut :**|–|**Type de paramètre :**|Plage (0.00 à 30000.00)|
|---|---|---|---|
|**Numéro de**|6083|**Unité :**|ms|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### P 5.10.3.24 Vitesse de démarrage du contrôleur de process

Configurer la vitesse de démarrage du contrôleur de process.

|**Valeur par défaut :**|–|**Type de paramètre :**|Plage (-1000 à 1000)|
|---|---|---|---|
|**Numéro de**|6056|**Unité :**|Hz|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### P 5.10.3.26 Mise à l'échelle de la référence de process via le bus de terrain

Configurer l’échelle de référence du bus de terrain pour une référence de 100 %.

|**Valeur par défaut :**|10|**Type de paramètre :**|Plage (-1000000 à 1000000)|
|---|---|---|---|
|**Numéro de**|6030|**Unité :**|UnitéDeProcessPersonnalisée|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

## 6.6.11.5 Retour (indice de menu 5.10.4)

### P 5.10.4.1 Mode de retour

Sélectionner la fonction pour combiner les retours 1 et 2.

|**Valeur par défaut :**<br>0 (Retour 1)|**Type de paramètre :**<br>Sélection|
|---|---|

<span id="page-233"></span>

|**Numéro de**|6008|**Unité :**<br>–|
|---|---|---|
|**paramètre :**|||
|**Type de données :**<br>oici les sélections po|UINT<br>ur le paramètre.|**Type d’accès :**<br>Lecture/écriture|
|**Numéro de**<br>**sélection**|**Nom de la sélection**|**Description de la sélection**|
|0|Retour 1|Utiliser uniquement la valeur de la source du retour 1.|
|1|Retour 2|Utiliser uniquement la valeur de la source du retour 2.|
|2|Somme|Ajouter des références des sources 1 et 2 ensemble.|
|3|Différence|Soustraire la source 2 de la source 1.|
|4|Moyenne|Valeur moyenne des sources 1 et 2.|
|5|Minimum|Utiliser la valeur la plus basse des sources 1 et 2.|
|6|Maximum|Utiliser la valeur la plus élevée des sources 1 et 2.|

Voici les sélections pour le paramètre.

### P 5.10.4.2 Type retour 1

Sélectionner le type de retour.

|**Valeur par défaut :**|1 (Borne de retour analogique)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|6021|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Retour désactivé||
|1|Borne de retour analogique|Utiliser la valeur de retour de l’entrée analogique.|
|2|Retour bus de terrain|Utiliser la valeur de retour du bus de terrain.|

### P 5.10.4.3 Maximum retour 1

Configurer la valeur de mise à l’échelle max. du retour.

|**Valeur par défaut :**|10|**Type de paramètre :**|Plage (-1000000 à 1000000)|
|---|---|---|---|
|**Numéro de**|6015|**Unité :**|UnitéDeProcessPersonnalisée|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### P 5.10.4.4 Minimum retour 1

Configurer la valeur de mise à l’échelle min. du retour.

|**Valeur par défaut :**<br>–|**Type de paramètre :**|Plage (-1000000 à 1000000)|
|---|---|---|
|**Numéro de**<br>6016|**Unité :**|UnitéDeProcessPersonnalisée|
|**paramètre :**|||

<span id="page-234"></span>

|**Type de données :**<br>**5.10.4.5 Entrée an**<br>électionner l’entrée o|REAL<br>**alogique retour 1**<br>u une valeur fixe prédéfinie pour le retour.|**Type d’accès :**|Lecture/écriture|
|---|---|---|---|
|**Valeur par défaut :**|–|**Type de paramètre :**|Sélection|
|**Numéro de**<br>**paramètre :**|6027|**Unité :**|–|
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|
|**5.10.4.6 Conversi**<br>électionner une fonc<br>**Valeur par défaut :**|**on retour 1**<br>tion de conversion pour le retour.<br>0 (Linéaire)|**Type de paramètre :**|Sélection|
|**Numéro de**<br>**paramètre :**|6009|**Unité :**|–|
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

### P 5.10.4.5 Entrée analogique retour 1

Sélectionner l’entrée ou une valeur fixe prédéfinie pour le retour.

### P 5.10.4.6 Conversion retour 1

Sélectionner une fonction de conversion pour le retour.

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Linéaire|La valeur du retour n’est pas convertie.|
|1|Quadratique|La valeur de retour est convertie par la racine carrée de la valeur.|

### P 5.10.4.7 Type retour 2

Sélectionner le type de retour.

|**Valeur par défaut :**|0 (Retour désactivé)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|6022|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|
|oici les sélections po<br>**Numéro de**<br>**sélection**|ur le paramètre.<br>**Nom de la sélection**|**Description de la sélection**||
|0|Retour désactivé|||
|1|Borne de retour analogique|Utiliser la valeur de retour de l’|entrée analogique.|
|2|Retour bus de terrain|Utiliser la valeur de retour du b|us de terrain.|

Voici les sélections pour le paramètre.

### P 5.10.4.8 Maximum retour 2

Configurer la valeur de mise à l’échelle max. du retour.

|**Valeur par défaut :**<br>100|**Type de paramètre :**|Plage (-1000000 à 1000000)|
|---|---|---|
|**Numéro de**<br>6017|**Unité :**|UnitéDeProcessPersonnalisée|
|**paramètre :**|||

<span id="page-235"></span>

|**Type de données :**<br>**5.10.4.9 Minimum**|REAL<br>**retour 2**|**Type d’accès :**|Lecture/écriture|
|---|---|---|---|
|onfigurer la valeur d<br>**Valeur par défaut :**|e mise à l’échelle min. du retour.<br>–|**Type de paramètre :**|Plage (-1000000 à 1000000)|
|**Numéro de**|6018|**Unité :**|UnitéDeProcessPersonnalisée|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### P 5.10.4.9 Minimum retour 2

Configurer la valeur de mise à l’échelle min. du retour.

### P 5.10.4.10 Entrée analogique retour 2

Configurer l’entrée pour le retour.

|**Valeur par défaut :**|–|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|6028|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

### P 5.10.4.11 Conversion retour 2

Sélectionner une fonction de conversion pour le retour.

|**Valeur par défaut :**|0 (Linéaire)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|6010|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Linéaire|La valeur du retour n’est pas convertie.|
|1|Quadratique|La valeur de retour est convertie par la racine carrée de la valeur.|

### P 5.10.4.17 Cste temps filtre de retour

Configurer la constante de temps du filtre de retour. Pertinent si le signal de retour fluctue ou est bruyant.

|**Valeur par défaut :**|–|**Type de paramètre :**|Plage (0.00 à 30000.00)|
|---|---|---|---|
|**Numéro de**|6084|**Unité :**|ms|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

## 6.6.11.6 Contrôleur du PID (indice de menu 5.10.5)

### P 5.10.5.1 Gain proportionnel

Configurer le gain proportionnel du contrôleur du PID.

|**Valeur par défaut :**<br>10<br>**Type de paramètre :**<br>Plage (0 à 100000)|
|---|

<span id="page-236"></span>

|**Numéro de**<br>**paramètre :**|6065|**Unité :**|–|
|---|---|---|---|
|**Type de données :**<br>**5.10.5.2 Temps d’**<br>onfigurer le temps d|REAL<br>**intégration**<br>’intégration du contrôleur du PID.|**Type d’accès :**|Lecture/écriture|
|**Valeur par défaut :**|1|**Type de paramètre :**|Plage (0 à 1000000)|
|**Numéro de**|6058|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### P 5.10.5.2 Temps d’intégration

Configurer le temps d’intégration du contrôleur du PID.

### P 5.10.5.3 Réinitialisation intégrale

Réinitialise la partie I du contrôleur du PID. La sélection revient automatiquement à faux. Réinitialiser la partie I permet de démarrer à partir d’un point bien défini après avoir effectué une modification dans le process.

|**Valeur par défaut :**|Faux|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|6060|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|BOOL|**Type d’accès :**|Lecture/écriture|

![](../../_img/p0236-08.png){width=362px}

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Désactivé|Désactive la fonction.|
|1|Activée|Active cette fonction.|

### P 5.10.5.4 Anti-saturation

Activer l’anti-saturation qui arrête la régulation d’une erreur lorsque la vitesse minimale ou maximale est atteinte.

|**Valeur par défaut :**|1 (Activé)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|6061|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|BOOL|**Type d’accès :**|Lecture/écriture|

![](../../_img/p0236-14.png){width=362px}

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Désactivé|Désactive la fonction.|
|1|Activée|Active cette fonction.|

### P 5.10.5.5 Temps dérivé

Configurer le temps dérivé du contrôleur du PID. Le différenciateur ne réagit pas à une erreur constante, mais fournit un gain uniquement lorsque l’erreur change. Plus le temps de dérivée du PID est court, plus le gain du différenciateur est important. Lorsqu’il est défini sur 0, la part dérivée est désactivée.

<span id="page-237"></span>

|**Valeur par défaut :**|–|**Type de paramètre :**|Plage (0 à 1000)|
|---|---|---|---|
|**Numéro de**|6068|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### P 5.10.5.6 Gain dérivé

Configurer une limite pour le gain différentiel. S’il n’y a pas de limite, le gain différentiel augmente en cas de changements rapides. Pour obtenir un gain différentiel pur gain différentielaux changements lents et un gain différentiel constant aux changements rapides, limiter le gain différentiel.

|**Valeur par défaut :**|5|**Type de paramètre :**|Plage (1 à 100)|
|---|---|---|---|
|**Numéro de**|6069|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### P 5.10.5.7 PID inversé

Inverse la sortie du contrôleur du PID.

|**Valeur par défaut :**|Faux|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|6066|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|BOOL|**Type d’accès :**|Lecture/écriture|

![](../../_img/p0237-09.png){width=362px}

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Désactivé|Désactive la fonction.|
|1|Activée|Active cette fonction.|

## 6.6.11.7 Contrôleur d’anticipation (indice de menu 5.10.6)

### P 5.10.6.1 Facteur de l’anticipation avancée

Configurer le facteur de l'anticipation PID. Le facteur envoie une fraction constante du signal de référence pour contourner le contrôle PID. Le facteur d’anticipation permet de réduire le dépassement et d’augmenter la dynamique lorsque la référence est modifiée.

|**Valeur par défaut :**|–|**Type de paramètre :**|Plage (0 à 10000)|
|---|---|---|---|
|**Numéro de**|6063|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### P 5.10.6.2 Maximum anticipation avancée

Configurer la valeur de mise à l’échelle de l'anticipation avancée qui correspond à la valeur maximale pour la source de référence sélectionnée.

|**Valeur par défaut :**|10|**Type de paramètre :**|Plage (-1000000 à 1000000)|
|---|---|---|---|
|**Numéro de**|6011|**Unité :**|–|
|**paramètre :**||||

<span id="page-238"></span>

#### Description des paramètres

|**Type de données :**<br>REAL|**Type d’accès :**|Lecture/écriture|
|---|---|---|

### P 5.10.6.3 Minimum anticipation avancée

Configurer la valeur de mise à l’échelle du controleur de l'anticipation avancée qui correspond à la valeur minimale pour la source de référence sélectionnée.

|**Valeur par défaut :**|–|**Type de paramètre :**|Plage (-1000000 à 1000000)|
|---|---|---|---|
|**Numéro de**|6012|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### P 5.10.6.4 Mode de référence de l'anticipation avancée

Sélectionner la source de référence pour le contrôleur d'anticipation avancée.

|**Valeur par défaut :**|0 (Aucun)|**Type de paramètre :**<br>Sélection|
|---|---|---|
|**Numéro de**<br>**paramètre :**|6019|**Unité :**<br>–|
|**Type de données :**<br>oici les sélections po|UINT<br>ur le paramètre.|**Type d’accès :**<br>Lecture/écriture|
|**Numéro de**<br>**sélection**|**Nom de la sélection**|**Description de la sélection**|
|0|Aucun|Aucune source sélectionnée.|
|1|Entrée référence 1|Utiliser la référence de la référence 1 E/S.|
|2|Entrée référence 2|Utiliser la référence de la référence E/S 2.|
|3|Référence d’entrée analogique 1+2|Utiliser la somme des valeurs des sources E/S 1 et 2 comme source<br>de référence.|
|4|Référence du bus de terrain|Utiliser la valeur du bus de terrain comme source de référence.|

Voici les sélections pour le paramètre.

### P 5.10.6.5 Entrée référence de l'anticipation avancée 1

Sélectionner l’entrée référence 1 du contrôleur d’anticipation avancée.

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0 à 29999)|
|---|---|---|---|
|**Numéro de**|6023|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

### P 5.10.6.6 Entrée référence de l'anticipation avancée 2

Configurer l’entrée référence 2 du contrôleur d’anticipation avancée.

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0 à 29999)|
|---|---|---|---|
|**Numéro de**|6024|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

### P 5.10.6.7 Inversion de l’anticipation avancée

<span id="page-239"></span>

Inverse la réaction du contrôleur d'anticipation avancée.

|**Valeur par défaut :**|Faux|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|6073|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|BOOL|**Type d’accès :**|Lecture/écriture|

![](../../_img/p0239-04.png){width=362px}

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Désactivé|Désactive la fonction.|
|1|Activée|Active cette fonction.|

## 6.6.11.8 Réglage automatique (indice de menu 5.10.7)

### P 5.10.7.1 Réglage automatique du contrôleur de process

Active le processus de réglage automatique du contrôleur de process. Nécessite un signal de démarrage et revient à faux une fois l’opération terminée.

|**Valeur par défaut :**|Faux|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|6901|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|BOOL|**Type d’accès :**|Lecture/écriture|

![](../../_img/p0239-11.png){width=362px}

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Désactivé|Désactive la fonction.|
|1|Activée|Active cette fonction.|

### P 5.10.7.2 Référence de réglage automatique

Configurer le point de référence où le réglage automatique est exécuté. Les valeurs sont saisies en unités de process.

|**Valeur par défaut :**|–|**Type de paramètre :**|Plage (-1000000 à 1000000)|
|---|---|---|---|
|**Numéro de**|6902|**Unité :**|UnitéDeProcessPersonnalisée|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### P 5.10.7.3 Type boucle fermée

Sélectionne la constante de temps « tau » de votre système. Elle doit être configurée comme suit : <10 s – PRESSION RAPIDE, 10-30 s – PRESSION LENTE, 30-600 s – TEMPÉRATURE RAPIDE, > 600 s – TEMPÉRATURE LENTE.

|**Valeur par défaut :**|10 (Pression rapide)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|7000|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

![](../../_img/p0239-20.png){width=701px}

<span id="page-240"></span>

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|10|Pression rapide||
|30|Pression lente||
|600|Température rapide||
|1800|Température lente||
