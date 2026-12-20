# 7.1 Lecture du tableau des paramètres

Le guide d’application comprend les tableaux des paramètres. Les descriptions suivantes expliquent comment lire les paramètres.

![](../_img/p0103-04.png){width=682px}

**Illustration 69: Lecture du tableau des paramètres**

1 indique le nom du paramètre et son indice, et commence par un P.

2 indique la description du paramètre qui est visible dans le texte d’aide de MyDrive® Insight.

- 3 indique le réglage d’usine par défaut.

- 4 indique le numéro de paramètre unique pertinent pour les registres Modbus. Voir le 6.1.6.2.8 <u>Numéro de paramètre (PNU)</u> et le <u>6.1.7.5.1 Gestion des paramètres.</u>

- 5 indique le type de données du paramètre. Voir 7.1.2 <u>Explication des types de données.</u>

- 6 indique le type de paramètre. Les paramètres ont des plages ou des sélections définies. Voir 7.1.1 <u>Explication des types de paramètres.</u>

- 7 indique l’unité du paramètre.

8 indique le type d’accès du paramètre. Voir <u>7.1.3 Explication des types d’accès.</u>

## 7.1.1 Explication des types de paramètres

Voici des informations sur les différents types de paramètres.

**Tableau 59: Types de paramètre et description**

|**Type de paramètre**|**Description**|
|---|---|
|Sélection|Le paramètre fournit une liste de sélections que l’utilisateur peut sélectionner.|
|Plage (0-255)|La valeur du paramètre se situe dans la plage spécifiée. Dans l’exemple spécifié, toute valeur comprise entre 0 et|
||255 peut être définie pour le paramètre.|

## 7.1.2 Explication des types de données

Voici une vue d’ensemble des types de données utilisés dans l’application logicielle iC2.

**Tableau 60: Vue d’ensemble du type de données**

|**Type de données**|**Description**|**Type**|**Plage**|
|---|---|---|---|
|enum|Énumération||0,1,2....|
|int|Nombre entier|8, 16, 32|-32768...32767|
|uint|Nombre entier non signé|8, 16, 32|0 jusqu’à 65535|
|visStr|Chaîne visible||Toutes les chaînes|

<span id="page-104"></span>

## 7.1.3 Explication des types d’accès

Voici les types d’accès aux paramètres et leurs descriptions.

**Tableau 61: Types d’accès et descriptions**

|**Type d’accès**|**Descriptions**|
|---|---|
|Lecture/écriture|Le réglage du paramètre peut être lu ou modifié.|
|Lecture|Les informations sur les paramètres peuvent uniquement être<br>lues.|
