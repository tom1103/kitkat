# 7.6.13 Données du bus de terrain (indice de menu 5.27)

### P 5.27.1 Sélection écriture PCD

Utiliser ce paramètre pour sélectionner les paramètres à attribuer aux télégrammes du PCD. Le nombre de PCD disponibles dépend du type de télégramme. Les valeurs contenues dans les PCD sont ensuite écrites dans les paramètres sélectionnés sous forme de valeurs de données.

Saisir jusqu’à 16 mappages prédéfinis différents 0-15 dans ce paramètre en utilisant une programmation de type tableau. Si ce paramètre est actif, les adresses 2810 à 2825 représentent les valeurs des 16 paramètres. Si ce paramètre n’est pas actif, les adresses 2810 et 2811 sont utilisées comme mot de contrôle de données d’entrée de variateur et référence du bus. Les adresses 2812 à 2825 sont réservées.

|**Valeur par défaut :**|0 [Aucun]|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|842|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre :

|**Numéro de sélection**|**Nom de la sélection**|
|---|---|
|0|Aucun|
|1|Référence minimale|
|2|Référence maximale|
|3|Temps d’accél. rampe 1|
|4|Temps de décél. rampe 1|
|5|Temps d’accél. rampe 2|
|6|Temps de décél. rampe 2|
|7|Tps rampe Jog.|
|8|Temps rampe arrêt rapide|
|9|Vitesse moteur limite basse [Hz]|
|10|Vitesse moteur limite haute [Hz]|
|11|Ctrl bus sortie dig.&relais|
|13|Ctrl bus sortie born. 31|
|15|Mot ctrl port FC|
|16|Réf. port FC|
|81|Déf. par utilis. 0|
|82|Déf. par utilis. 1|
|83|Déf. par utilis. 2|
|84|Déf. par utilis. 3|
|85|Déf. par utilis. 4|
|86|Déf. par utilis. 5|
|87|Déf. par utilis. 6|
|88|Déf. par utilis. 7|

<span id="page-187"></span>

### P 5.27.2 Sélection lecture PCD

Utiliser ce paramètre pour sélectionner les paramètres à attribuer aux PCD des télégrammes. Le nombre de PCD disponibles dépend du type de télégramme. Les PCD contiennent les valeurs de données réelles des paramètres sélectionnés.

Saisir jusqu’à 16 mappages prédéfinis différents 0-15 dans ce paramètre en utilisant une programmation de type tableau. Si ce paramètre est actif, les adresses 2910 à 2925 représentent les valeurs des 16 paramètres. Si ce paramètre n’est pas actif, les adresses 2910 et 2911 sont utilisées comme registre de mot d’état et valeur réelle principale. Les adresses 2912 à 2925 sont réservées.

|**Valeur par défaut :**|0 [Aucun]|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|843|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre :

|**Numéro de sélection**|**Nom de la sélection**|
|---|---|
|0|Aucun|
|1|Heures mises ss tension|
|2|Heures fonction.|
|3|Compteur kWh|
|4|Mot contrôle|
|5|Référence [unité]|
|6|Référence %|
|7|Mot d’état|
|8|Valeur réelle princ. [%]|
|9|Lect.Paramétr|
|10|Puissance [kW]|
|11|Puissance moteur [ch]|
|12|Tension du moteur|
|13|Fréquence|
|14|Courant du moteur|
|15|Fréquence [%]|
|16|Couple [Nm]|
|17|Thermique moteur|
|18|Tension bus CC|
|19|Température du radiateur|
|20|Thermique onduleur|
|22|Réf. externe|
|23|Signal de retour [Unité]|
|24|Entrée digitale 13, 14, 15, 17, 18|
|25|Régl.commut.born.33|
|26|Entrée ANA 33|

![](../../_img/p0187-07.png){width=720px}

<span id="page-188"></span>

|**Numéro de sélection**|**Nom de la sélection**|
|---|---|
|27|Régl.commut.born.34|
|28|Entrée ANA 34|
|29|Sortie ANA 31 [mA]|
|30|Sortie relais|
|33|Mot défaut|
|34|Mot avertis.|
|35|Mot état élargi|
|39|Mot défaut 2|
|40|Mot d’avertissement 2|
|43|Vitesse [tr/min]|
|44|Sortie digitale|
|54|Mot état élargi 2|
|55|Mot défaut 3|
|56|Mot d’avertissement 3|
|81|Déf. par utilis. 8|
|82|Déf. par utilis. 9|
|83|Déf. par utilis. 10|
|84|Déf. par utilis. 11|
|85|Déf. par utilis. 12|
|86|Déf. par utilis. 13|
|87|Déf. par utilis. 14|
|88|Déf. par utilis. 15|
|100|Valeur réelle principale [N2]|

### P 5.27.3 Déf. par utilis. PCD

Personnaliser Déf. par utilis. X du paramètre Config. écriture PCD ou Config. lecture PCD, [0–7] pour Écriture PCD, [8–15] pour Lecture PCD.

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0-65535)|
|---|---|---|---|
|**Numéro de**|844|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture/écriture|
