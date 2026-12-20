# 7.6.12 Potentiomètre digital (indice de menu 5.13)

## 7.6.12.1 État du potentiomètre digital (indice de menu 5.13.1)

Le potentiomètre digital permet d’augmenter ou de diminuer la référence réelle en ajustant la programmation des entrées digitales à l’aide des fonctions Augmenter, Diminuer ou Effacer. Pour activer cette fonction, au moins une entrée digitale doit être programmée comme Augmenter ou Diminuer.

![](../../_img/p0184-06.png){width=682px}

*Illustration 80: Augmenter la référence réelle*

*Illustration 81: Augmenter/diminuer la référence réelle*

### P 5.13.1.1 Référence pot. digital

Ce paramètre affiche la contribution du potentiomètre digital à la référence réelle.

|**Valeur par défaut :**|0,00|**Type de paramètre :**|Plage (-200,00-200,00)|
|---|---|---|---|
|**Numéro de**|1653|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|int16|**Type d’accès :**|Lecture|

## 7.6.12.2 Commande du potentiomètre digital (indice de menu 5.13.2)

### P 5.13.2.1 Dimension de pas

Saisir la taille d’incrément nécessaire pour augmenter/diminuer, sous forme de % de la vitesse de moteur synchrone ns. Si la fonction augmenter/diminuer est activée, la référence résultante augmente/diminue selon la quantité définie dans ce paramètre.

|**Valeur par défaut :**|0,10|**Type de paramètre :**|Plage (0,01–200,00)|
|---|---|---|---|
|**Numéro de**|390|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture/écriture|

![](../../_img/p0184-14.png){width=701px}

<span id="page-185"></span>

### P 5.13.2.2 Restauration de puissance

Réinitialiser ou restaurer la référence du potentiomètre digital.

|**Valeur par défaut :**|0 [Inactif]|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|392|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre :

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Off|Réinitialise la référence du potentiomètre à 0 % après la mise sous|
|||tension.|
|1|On|Restaure la référence du potentiomètre la plus récente lors de la|
|||mise sous tension.|

### P 5.13.2.3 Limite maximale

Définir la valeur maximale autorisée pour la référence résultante. Cela est recommandé si le potentiomètre digital est destiné à ajuster précisément la référence résultante.

|**Valeur par défaut :**|100|**Type de paramètre :**|Plage (-200-200)|
|---|---|---|---|
|**Numéro de**|393|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|int16|**Type d’accès :**|Lecture/écriture|

### P 5.13.2.4 limite minimale

Définir la valeur minimale autorisée pour la référence résultante. Cela est recommandé si le potentiomètre digital est destiné à ajuster précisément la référence résultante.

|**Valeur par défaut :**|-100|**Type de paramètre :**|Plage (-200-200)|
|---|---|---|---|
|**Numéro de**|394|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|int16|**Type d’accès :**|Lecture/écriture|

### P 5.13.2.5 Retard de rampe

Saisir le retard requis à partir de l’activation de la fonction du potentiomètre digital jusqu’à ce que le variateur commence à accélérer jusqu’à la référence. Avec un retard de 0 ms, la réf. commence à monter dès que Augmenter/Diminuer est activé.

|**Valeur par défaut :**|1000|**Type de paramètre :**|Plage (0–3600000)|
|---|---|---|---|
|**Numéro de**|395|**Unité :**|ms|
|**paramètre :**||||
|**Type de données :**|uint32|**Type d’accès :**|Lecture/écriture|

<span id="page-186"></span>
