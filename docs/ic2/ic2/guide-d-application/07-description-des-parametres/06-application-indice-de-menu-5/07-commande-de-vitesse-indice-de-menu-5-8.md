# 7.6.7 Commande de vitesse (indice de menu 5.8)

### P 5.8.1 Sens de rotation

Utiliser ce paramètre pour sélectionner les sens de vitesse du moteur souhaités. Utiliser ce paramètre pour éviter une inversion non souhaitée.

|**Valeur par défaut :**|2 [Les deux sens]|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|410|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Clockwise|Seul un fonctionnement en sens horaire est autorisé.|
|2|Les deux sens|Le fonctionnement en sens horaire et antihoraire est permis.|

### P 5.8.2 Vitesse moteur limite haute [Hz]

Utiliser ce paramètre pour saisir la limite maximale pour la vitesse du moteur. Le paramètre peut être réglé pour correspondre à la vitesse du moteur maximale préconisée par le constructeur. La valeur de Vitesse moteur limite haute doit dépasser la valeur de P 5.8.3 Vitesse moteur limite basse [Hz]. La fréq. sortie ne doit pas dépasser 1/10e de la fréq. de commutation.

|**Valeur par défaut :**|65,0|**Type de paramètre :**|Plage (dépend de la taille)|
|---|---|---|---|
|**Numéro de**|414|**Unité :**|Hz|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture/écriture|

### P 5.8.3 Vitesse moteur limite basse [Hz]

Utiliser ce paramètre pour saisir la limite minimale pour la vitesse du moteur. Peut être réglée pour correspondre à la fréquence de sortie minimale de l’arbre moteur. La vitesse moteur limite basse ne doit pas dépasser le P 5.8.2 Vitesse moteur limite haute.

|**Valeur par défaut :**|0,0|**Type de paramètre :**|Plage (dépend de la taille)|
|---|---|---|---|
|**Numéro de**|412|**Unité :**|Hz|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture/écriture|

### P 5.8.4 Mode Limite Directionnelle

Sélectionner si les limites directionnelles sont activées. Lorsque les limites directionnelles sont activées, il est possible de spécifier différentes limites de vitesse pour les sens de rotation horaire et antihoraire.

|**Valeur par défaut :**<br>0 [Désactivé]|**Type de paramètre :**|Sélection|
|---|---|---|

<span id="page-172"></span>

|**Numéro de**<br>490|**Unité :**|–|
|---|---|---|
|**paramètre :**|||
|**Type de données :**<br>enum|**Type d’accès :**|Lecture/écriture|
|oici les sélections pour le paramètre :<br>**Numéro de sélection**|**Nom de la sélection**||
|0|Désactivé||
|1|du frein||

Voici les sélections pour le paramètre :

### P 5.8.5 Vitesse limite positive [Hz]

Saisir la limite de vitesse du moteur lorsque le sens de rotation est dans le sens horaire.

|**Valeur par défaut :**|50,0|**Type de paramètre :**|Plage (0,0-500,0)|
|---|---|---|---|
|**Numéro de**|492|**Unité :**|Hz|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture/écriture|

### P 5.8.6 Vitesse limite négative [Hz]

Saisir la limite de vitesse du moteur lorsque le sens de rotation est dans le sens antihoraire.

|**Valeur par défaut :**|50,0|**Type de paramètre :**|Plage (0,0-500,0)|
|---|---|---|---|
|**Numéro de**|494|**Unité :**|Hz|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture/écriture|

### P 5.8.8 Comm.vitesse mode limite couple

Utiliser ce paramètre pour sélectionner une entrée analogique pour la mise à l’échelle des réglages des paramètres P 5.10.1 Mode moteur limite couple et P 5.10.2 Mode générateur limite couple de 0 à 100 % (ou vice versa). Les niveaux de signal correspondant à 0 % et 100 % sont définis dans la mise à l’échelle de l’entrée analogique. Ce paramètre n’est actif que lorsque le P 5.4.2 Mode Config. est en mode vitesse.

|**Valeur par défaut :**|0 [Pas de fonction]|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|420|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de sélection**|**Nom de la sélection**|
|---|---|
|0|Pas de fonction|
|2|Entrée ANA 33|
|4|Entrée ANA 33 inv|
|6|Entrée ANA 34|
|8|Entrée ANA 34 inv|

<span id="page-173"></span>

### P 5.8.11 Bande, limite haute

Certains systèmes imposent de ne pas utiliser certaines fréquences de sortie afin d’éviter des problèmes de résonance dans le système. Des fréquences moteur spécifiques peuvent être contournées pendant le fonctionnement. Utiliser ce paramètre, un tableau [4], pour saisir les limites supérieures des fréquences à éviter.

|**Valeur par défaut :**|0,0|**Type de paramètre :**|Plage (dépend de la taille)|
|---|---|---|---|
|**Numéro de**|463|**Unité :**|Hz|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture/écriture|

### P 5.8.12 Bande, limite basse

Certains systèmes imposent de ne pas utiliser certaines fréquences de sortie afin d’éviter des problèmes de résonance dans le système. Des fréquences moteur spécifiques peuvent être contournées pendant le fonctionnement. Utiliser ce paramètre, un tableau [4], pour saisir les limites inférieures des fréquences à éviter.

|**Valeur par défaut :**|0,0|**Type de paramètre :**|Plage (dépend de la taille)|
|---|---|---|---|
|**Numéro de**|461|**Unité :**|Hz|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture/écriture|
