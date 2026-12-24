# 7.6.9 Commande de couple (indice de menu 5.10)

### P 5.10.1 Limite couple moteur

Utiliser ce paramètre pour saisir la limite de couple maximale pour le fonctionnement du moteur. Cette fonction limite le couple sur l’arbre afin de protéger l’installation mécanique.

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (dépend de la taille)|
|---|---|---|---|
|**Numéro de**|416|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture/écriture|

### P 5.10.2 Limite couple régénérateur

Utiliser ce paramètre pour saisir la limite de couple maximale pour le fonctionnement en mode générateur. Cette fonction limite le couple sur l’arbre afin de protéger l’installation mécanique.

|**Valeur par défaut :**|100|**Type de paramètre :**|Plage (dépend de la taille)|
|---|---|---|---|
|**Numéro de**|417|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture/écriture|

### P 5.10.3 Com.couple mode limite vit.

Utiliser ce paramètre pour sélectionner une entrée analogique pour la mise à l’échelle des réglages du P 2.3.14 Fréquence de sortie max. de 0 à 100 % (ou vice versa). Les niveaux de signal correspondant à 0 % et 100 % sont définis dans la mise à l’échelle de l’entrée analogique. Ce paramètre n’est actif que lorsque le P 5.4.2 Mod. exploitation est en mode couple.

|**Valeur par défaut :**|0 [Pas de fonction]|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|421|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre :

|**Numéro de sélection**|**Nom de la sélection**|
|---|---|
|0|Pas de fonction|
|2|Entrée ANA 33|
|4|Entrée ANA 33 inv|
|6|Entrée ANA 34|
|8|Entrée ANA 34 inv|

<span id="page-175"></span>

### P 5.10.4 Gain proportionnel PID couple

Utiliser ce paramètre pour saisir la valeur de gain proportionnel du contrôleur de couple. Si une valeur élevée est sélectionnée, le contrôleur réagit plus rapidement. Un réglage trop élevé entraîne une instabilité du contrôleur.

|**Valeur par défaut :**|100|**Type de paramètre :**|Plage (0-500)|
|---|---|---|---|
|**Numéro de**|712|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture/écriture|

### P 5.10.5 Tps intégr. PI couple

Utiliser ce paramètre pour saisir le temps d’intégration du contrôleur de couple. L’attribution d’une valeur plus basse accélère sa réaction mais une valeur trop faible conduit à une instabilité du contrôleur.

|**Valeur par défaut :**|0,020|**Type de paramètre :**|Plage (0,002-2,000)|
|---|---|---|---|
|**Numéro de**|713|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture/écriture|

### P 5.10.6 Délais Al./C.limit

Utiliser ce paramètre pour déterminer la temporisation d’arrêt de l’avertissement de couple. Un avertissement est déclenché lorsque le couple de sortie atteint la limite de couple. Si cet avertissement de limite de couple est présent en permanence sur la période spécifiée dans ce paramètre, le variateur de fréquence s’arrête. Pour désactiver la fonction, saisir la valeur de 60 s.

|**Valeur par défaut :**|60|**Type de paramètre :**|Plage (0-60)|
|---|---|---|---|
|**Numéro de**|1425|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|uint8|**Type d’accès :**|Lecture/écriture|
