# 6.6.9.7 Rampes de vitesse (indice de menu 5.8.6)

## 6.6.9.7.1 Vue d’ensemble des rampes de vitesse

Les rampes sont utilisées pour atteindre la référence de vitesse souhaitée de manière contrôlée. Les paramètres du groupe de paramètres Speed Ramps servent à sélectionner le type de rampe et à ajuster ses formes.

Les rampes 1 à 4 peuvent être configurées comme rampes linéaires ou en S. Les rampes linéaires assurent une accélération constante du moteur. La rampe S permet au variateur de compenser les à-coups dans l’application et/ou de réduire le balancement.

La fonction anti-balancement est une sélection de type de rampe destinée aux ponts roulants à charge suspendue.

Le diagramme suivant illustre la manière dont les paramètres de rampe sont utilisés pour ajuster les profils de rampe.

![](../../../_img/p0199-09.png){width=682px}

**Illustration 68: Rampes de vitesse**

- **1** Temps d'accélération de rampe **2** Temps de décélération de rampe **3** Temps d’augmentation de l’accélération pour rampes S **4** Temps de réduction de l’accélération pour rampes S **5** Temps d’augmentation de la décélération pour rampes S **6** Temps de réduction de la décélération pour rampes S

Par ailleurs, le variateur prend en charge un profil de rampe variable, ce qui permet de modifier les temps d’accélération et de décélération de manière dynamique avec des entrées analogiques.

### Anti-balancement

La rampe anti-balancement permet un démarrage et un arrêt en douceur sans balancement excessif de la charge. La fonction antibalancement est destinée uniquement à être utilisée sur l’entraînement qui déplace la charge horizontalement.

La fonction anti-balancement ne peut être utilisée qu’avec une rampe linéaire. Si la fonction anti-balancement est activée lorsqu’une rampe en S est sélectionnée, une rampe linéaire est appliquée à la place de la rampe en S.

Lorsque la fonction anti-balancement est activée, le temps de rampe calculé dans le module anti-balancement est utilisé pendant l’accélération et la décélération de la vitesse réelle à la référence de vitesse définie.

Cette fonction est activée avec le paramètre 5.8.6.1.7 Enable Anti-Sway, et configurée avec les paramètres du groupe 5.8.6.8 Anti-Sway.

<span id="page-200"></span>

## 6.6.9.7.2 Réglages rampe vitesse (indice de menu 5.8.6.1)

P 5.8.6.1.1 Sélecteur de rampe

Sélectionner la rampe de vitesse.

|**Valeur par défaut :**|0 (Rampe 1)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|1100|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|4|Sélection du bit|Utiliser les entrées digitales pour sélectionner la rampe.|
|0|Rampe 1|Utiliser la rampe 1.|
|1|Rampe 2|Utiliser la rampe 2.|
|2|Rampe 3|Utiliser la rampe 3.|
|3|Rampe 4|Utiliser la rampe 4.|
|5|Rampe variable.||

P 5.8.6.1.2 Entrée sélection de rampe bit 0

Sélectionner l’entrée digitale utilisée comme bit 0 pour l’adressage de la rampe de vitesse.

|**Valeur par défaut :**<br>–|**Type de paramètre :**|Sélection|
|---|---|---|
|**Numéro de**<br>1130|**Unité :**|–|
|**paramètre :**|||
|**Type de données :**<br>UINT|**Type d’accès :**|Lecture/écriture|

P 5.8.6.1.3 Entrée sélection de rampe bit 1

Sélectionner l’entrée digitale utilisée comme bit 1 pour l’adressage de la rampe de vitesse.

|**Valeur par défaut :**|–|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|1131|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|
|5.8.6.1.7 Activer l’<br>ctive la fonctionnalit<br>**Valeur par défaut :**|anti-ballant<br>é anti-ballant.<br>0 (désactivé)|**Type de paramètre :**|Sélection|
|**Numéro de**|1144|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|BOOL|**Type d’accès :**|Lecture/écriture|

P 5.8.6.1.7 Activer l’anti-ballant

Active la fonctionnalité anti-ballant.

<span id="page-201"></span>

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Désactivé|Désactive la fonction.|
|1|Activée|Active cette fonction.|

## 6.6.9.7.3 Rampe 1 (indice de menu 5.8.6.2)

P 5.8.6.2.1 Type rampe 1

Sélectionner le type de rampe.

|**Valeur par défaut :**|0 (Rampe linéaire)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|1125|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Rampe linéaire|Utiliser la rampe linéaire.|
|1|Rampe S|Utiliser la rampe S pour réduire les changements de couple.|

P 5.8.6.2.2 Temps d’accél. rampe 1

Configurer le temps d’accélération de 0 à la vitesse nominale du moteur.

|**Valeur par défaut :**|5|**Type de paramètre :**|Plage (0 à 10000)|
|---|---|---|---|
|**Numéro de**|1101|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

P 5.8.6.2.3 Temps de décél. rampe 1

Configurer le temps de décélération, de la vitesse nominale du moteur à 0.

|**Valeur par défaut :**|5|**Type de paramètre :**|Plage (0 à 10000)|
|---|---|---|---|
|**Numéro de**|1105|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

P 5.8.6.2.4 Temps d’augmentation accél. rampe S 1

Configurer le temps d’accélération pour la rampe S.

|**Valeur par défaut :**|1|**Type de paramètre :**|Plage (0 à 10000)|
|---|---|---|---|
|**Numéro de**|1109|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

P 5.8.6.2.5 Temps de réduction accél. rampe S 1

Configurer le temps de réduction de l’accélération pour la rampe S.

<span id="page-202"></span>

### Description des paramètres

|**Valeur par défaut :**<br>1|**Type de paramètre :**|Plage (0 à 10000)|
|---|---|---|
|**Numéro de**<br>1113|**Unité :**|s|
|**paramètre :**|||
|**Type de données :**<br>REAL|**Type d’accès :**|Lecture/écriture|

P 5.8.6.2.6 Temps d’augmentation décél. rampe S 1

Configurer le temps d’augmentation de la décélération pour la rampe S.

|**Valeur par défaut :**<br>1|**Type de paramètre :**|Plage (0 à 10000)|
|---|---|---|
|**Numéro de**<br>1117|**Unité :**|s|
|**paramètre :**|||
|**Type de données :**<br>REAL|**Type d’accès :**|Lecture/écriture|

P 5.8.6.2.7 Temps de réduction décél. rampe S 1

Configurer le temps de décélération pour la rampe S.

|**Valeur par défaut :**|1|**Type de paramètre :**|Plage (0 à 10000)|
|---|---|---|---|
|**Numéro de**|1121|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

## 6.6.9.7.4 Rampe 2 (indice de menu 5.8.6.3)

P 5.8.6.3.1 Type rampe 2

Sélectionner le type de rampe.

|**Valeur par défaut :**|0 (Rampe linéaire)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|1126|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Rampe linéaire|Utiliser la rampe linéaire.|
|1|Rampe S|Utiliser la rampe S pour réduire les changements de couple.|

P 5.8.6.3.2 Temps d’accél. rampe 2

Configurer le temps d’accélération de 0 à la vitesse nominale du moteur.

|**Valeur par défaut :**|5|**Type de paramètre :**|Plage (0 à 10000)|
|---|---|---|---|
|**Numéro de**|1106|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

P 5.8.6.3.3 Temps de décél. rampe 2

Configurer le temps de décélération, de la vitesse nominale du moteur à 0.

<span id="page-203"></span>

|**Valeur par défaut :**|5|**Type de paramètre :**|Plage (0 à 10000)|
|---|---|---|---|
|**Numéro de**<br>**paramètre :**|1102|**Unité :**|s|
|**Type de données :**<br>5.8.6.3.4 Temps d’|REAL<br>augmentation accél. rampe S 2|**Type d’accès :**|Lecture/écriture|
|onfigurer le temps d’<br>**Valeur par défaut :**|accélération pour la rampe S.<br>1|**Type de paramètre :**|Plage (0 à 10000)|
|**Numéro de**<br>**paramètre :**|1110|**Unité :**|s|
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

P 5.8.6.3.4 Temps d’augmentation accél. rampe S 2

Configurer le temps d’accélération pour la rampe S.

P 5.8.6.3.5 Temps de réduction accél. rampe S 2

Configurer le temps de réduction de l’accélération pour la rampe S.

|**Valeur par défaut :**<br>1|**Type de paramètre :**|Plage (0 à 10000)|
|---|---|---|
|**Numéro de**<br>1114|**Unité :**|s|
|**paramètre :**|||
|**Type de données :**<br>REAL|**Type d’accès :**|Lecture/écriture|

P 5.8.6.3.6 Temps d’augmentation décél. rampe S 2

Configurer le temps d’augmentation de la décélération pour la rampe S.

|**Valeur par défaut :**|1|**Type de paramètre :**|Plage (0 à 10000)|
|---|---|---|---|
|**Numéro de**|1118|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

P 5.8.6.3.7 Temps de réduction décél. rampe S 2

Configurer le temps de décélération pour la rampe S.

|**Valeur par défaut :**<br>1|**Type de paramètre :**|Plage (0 à 10000)|
|---|---|---|
|**Numéro de**<br>1122|**Unité :**|s|
|**paramètre :**|||
|**Type de données :**<br>REAL|**Type d’accès :**|Lecture/écriture|
|6.6.9.7.5**Rampe 3 (indice de menu 5.8.6.4)**|||
|P 5.8.6.4.1 Type rampe 3|||

Sélectionner le type de rampe.

|**Valeur par défaut :**|0 (Rampe linéaire)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|1127|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

<span id="page-204"></span>

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Rampe linéaire|Utiliser la rampe linéaire.|
|1|Rampe S|Utiliser la rampe S pour réduire les changements de couple.|

P 5.8.6.4.2 Temps d’accél. rampe 3

Configurer le temps d’accélération de 0 à la vitesse nominale du moteur.

|**Valeur par défaut :**|5|**Type de paramètre :**|Plage (0 à 10000)|
|---|---|---|---|
|**Numéro de**|1103|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

P 5.8.6.4.3 Temps de décél. rampe 3

Configurer le temps de décélération, de la vitesse nominale du moteur à 0.

|**Valeur par défaut :**|5|**Type de paramètre :**|Plage (0 à 10000)|
|---|---|---|---|
|**Numéro de**|1107|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

P 5.8.6.4.4 Temps d’augmentation accél. rampe S 3

Configurer le temps d’accélération pour la rampe S.

|**Valeur par défaut :**<br>1|**Type de paramètre :**|Plage (0 à 10000)|
|---|---|---|
|**Numéro de**<br>1111|**Unité :**|s|
|**paramètre :**|||
|**Type de données :**<br>REAL|**Type d’accès :**|Lecture/écriture|

P 5.8.6.4.5 Temps de réduction accél. rampe S 3

Configurer le temps de réduction de l’accélération pour la rampe S.

|**Valeur par défaut :**<br>1|**Type de paramètre :**|Plage (0 à 10000)|
|---|---|---|
|**Numéro de**<br>1115|**Unité :**|s|
|**paramètre :**|||
|**Type de données :**<br>REAL|**Type d’accès :**|Lecture/écriture|

P 5.8.6.4.6 Temps d’augmentation décél. rampe S 3

Configurer le temps d’augmentation de la décélération pour la rampe S.

|**Valeur par défaut :**<br>1|**Type de paramètre :**|Plage (0 à 10000)|
|---|---|---|
|**Numéro de**<br>1119|**Unité :**|s|
|**paramètre :**|||
|**Type de données :**<br>REAL|**Type d’accès :**|Lecture/écriture|

P 5.8.6.4.7 Temps de réduction décél. rampe S 3

Configurer le temps de décélération pour la rampe S.

<span id="page-205"></span>

|**Valeur par défaut :**|1|**Type de paramètre :**|Plage (0 à 10000)|
|---|---|---|---|
|**Numéro de**|1123|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**<br>.6.9.7.6**Rampe 4**|REAL<br>**(indice de menu 5.8.6.5)**|**Type d’accès :**|Lecture/écriture|
|5.8.6.5.1 Type ram<br>électionner le type d<br>**Valeur par défaut :**|pe 4<br>e rampe.<br>0 (Rampe linéaire)|**Type de paramètre :**|Sélection|
|**Numéro de**|1128|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

## 6.6.9.7.6 Rampe 4 (indice de menu 5.8.6.5)

P 5.8.6.5.1 Type rampe 4

Sélectionner le type de rampe.

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Rampe linéaire|Utiliser la rampe linéaire.|
|1|Rampe S|Utiliser la rampe S pour réduire les changements de couple.|

P 5.8.6.5.2 Temps d’accél. rampe 4

Configurer le temps d’accélération de 0 à la vitesse nominale du moteur.

|**Valeur par défaut :**|5|**Type de paramètre :**|Plage (0 à 10000)|
|---|---|---|---|
|**Numéro de**|1104|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

P 5.8.6.5.3 Temps de décél. rampe 4

Configurer le temps de décélération, de la vitesse nominale du moteur à 0.

|**Valeur par défaut :**|5|**Type de paramètre :**|Plage (0 à 10000)|
|---|---|---|---|
|**Numéro de**|1108|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|
|5.8.6.5.4 Temps d’<br>onfigurer le temps d’<br>**Valeur par défaut :**|augmentation accél. rampe S 4<br>accélération pour la rampe S.<br>1|**Type de paramètre :**|Plage (0 à 10000)|
|**Numéro de**|1112|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

P 5.8.6.5.4 Temps d’augmentation accél. rampe S 4

Configurer le temps d’accélération pour la rampe S.

P 5.8.6.5.5 Temps de réduction accél. rampe S 4

Configurer le temps de réduction de l’accélération pour la rampe S.

<span id="page-206"></span>

### Description des paramètres

|**Valeur par défaut :**|1|**Type de paramètre :**|Plage (0 à 10000)|
|---|---|---|---|
|**Numéro de**|1116|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

P 5.8.6.5.6 Temps d’augmentation décél. rampe S 4

Configurer le temps d’augmentation de la décélération pour la rampe S.

|**Valeur par défaut :**|1|**Type de paramètre :**|Plage (0 à 10000)|
|---|---|---|---|
|**Numéro de**|1120|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

P 5.8.6.5.7 Temps de réduction décél. rampe S 4

Configurer le temps de décélération pour la rampe S.

|**Valeur par défaut :**|1|**Type de paramètre :**|Plage (0 à 10000)|
|---|---|---|---|
|**Numéro de**|1124|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

6.6.9.7.7 **Rampe variable (indice de menu 5.8.6.6)** P 5.8.6.6.1 Entrée temps d’accélération

Sélectionner l’entrée ou une valeur fixe pour ajuster le temps d’accélération de la rampe variable.

|**Valeur par défaut :**|–|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**<br>**paramètre :**|1132|**Unité :**|–|
|**Type de données :**<br>5.8.6.6.2 Temps d’<br>onfigurer le temps d’|UINT<br>accélération maximal rampe variable<br>accélération max. pour la rampe variable.|**Type d’accès :**|Lecture/écriture|
|**Valeur par défaut :**|120|**Type de paramètre :**|Plage (0 à 10000)|
|**Numéro de**<br>**paramètre :**|1134|**Unité :**|s|
|**Type de données :**<br>5.8.6.6.3 Temps d’<br>onfigurer le temps d’|REAL<br>accélération minimal rampe variable<br>accélération minimal pour la rampe variable.|**Type d’accès :**|Lecture/écriture|
|**Valeur par défaut :**|–|**Type de paramètre :**|Plage (0 à 10000)|
|**Numéro de**<br>**paramètre :**|1135|**Unité :**|s|
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

P 5.8.6.6.2 Temps d’accélération maximal rampe variable

Configurer le temps d’accélération max. pour la rampe variable.

P 5.8.6.6.3 Temps d’accélération minimal rampe variable

Configurer le temps d’accélération minimal pour la rampe variable.

P 5.8.6.6.4 Entrée temps de décélération rampe variable

<span id="page-207"></span>

Sélectionner l’entrée ou une valeur fixe pour ajuster le temps de décélération de la rampe variable.

|**Valeur par défaut :**<br>–|**Type de paramètre :**|Sélection|
|---|---|---|
|**Numéro de**<br>1133|**Unité :**|–|
|**paramètre :**|||
|**Type de données :**<br>UINT|**Type d’accès :**|Lecture/écriture|

P 5.8.6.6.5 Temps de décélération maximal

Configurer le temps de décélération maximal pour la rampe variable.

|**Valeur par défaut :**|120|**Type de paramètre :**|Plage (0 à 10000)|
|---|---|---|---|
|**Numéro de**|1136|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

P 5.8.6.6.6 Temps de décélération minimal rampe variable

Configurer le temps de décélération minimal pour la rampe variable.

|**Valeur par défaut :**<br>–|**Type de paramètre :**|Plage (0 à 10000)|
|---|---|---|
|**Numéro de**<br>1137|**Unité :**|s|
|**paramètre :**|||
|**Type de données :**<br>REAL|**Type d’accès :**|Lecture/écriture|

## 6.6.9.7.8 Anti-ballant (indice de menu 5.8.6.8)

### P 5.8.6.8.1 Longueur de corde

Longueur du câble utilisé dans le calcul des rampes dans la fonctionnalité anti-ballant.

|**Valeur par défaut :**|1.49|**Type de paramètre :**|Plage (0.50 à 24.91)|
|---|---|---|---|
|**Numéro de**|1140|**Unité :**|LongueurEnMètres|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### P 5.8.6.8.2 Période de balancement

Période de balancement utilisée dans le calcul des rampes dans la fonctionnalité anti-ballant.

|**Valeur par défaut :**|3|**Type de paramètre :**|Plage (1 à 50)|
|---|---|---|---|
|**Numéro de**|1141|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### P 5.8.6.8.3 Limite de changement de référence

Limite de changement de référence de vitesse pour l’utilisation des rampes calculées dans la fonctionnalité anti-ballant.

|**Valeur par défaut :**|2|**Type de paramètre :**|Plage (1 à 50)|
|---|---|---|---|
|**Numéro de**|1142|**Unité :**|Hz|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

![](../../../_img/p0207-20.png){width=701px}

<span id="page-208"></span>

### P 5.8.6.8.4 Temps de rampe réel

Temps de rampe réel calculé dans la fonctionnalité anti-ballant.

|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (\* à \*)|
|---|---|---|---|
|**Numéro de**|1143|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture seule|
