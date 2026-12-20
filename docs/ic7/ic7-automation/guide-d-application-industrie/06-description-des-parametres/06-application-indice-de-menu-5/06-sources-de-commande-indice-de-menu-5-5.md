# 6.6.6 Sources de commande (indice de menu 5.5)

## 6.6.6.1 Vue d’ensemble des sources de commande

Les paramètres du groupe de paramètres 5.5 sont utilisés pour configurer la source à partir de laquelle le variateur reçoit ses ordres et les types de références utilisés. La configuration des sources de référence fait partie du paramétrage du contrôleur d’application. Les ordres et références sont configurés par mode de fonctionnement du variateur (voir également le paramètre 5.4.2.16). L’application logicielle Industry prend en charge les sources de commande suivantes :

- Contrôle local via le panneau de commande

- Contrôle par bus de terrain

- Contrôle E/S

- Contrôle avancé

Le contrôle avancé permet la combinaison logique de 2 sources d’ordre.

La logique d’ordre prise en charge pour le contrôle avancé est la suivante :

- Source 1

- Source 2

- AND

- OR

- NAND

- NOR

- XOR

- XNOR

Logique de référence prise en charge (sauf pour la commande locale) :

- Source 1

- Source 2

- Sum

- Subtract

- Divide

- Multiply

- Maximum

- Minimum

- Toggle

L'illustration suivante représente le mode de fonctionnement des sources de commande du variateur iC7 :

<span id="page-152"></span>

![](../../_img/p0152-02.png){width=657px}

![](../../_img/p0152-03.png){width=8px}

**Illustration 60: Sources de commande**

## 6.6.6.2 État des sources de commande (indice de menu 5.5.1)

### P 5.5.1.1 Source de commande active

Indique la source de commande qui commande le variateur.

|**Valeur par défaut :**|NA|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|113|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture seule|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Commande PC|Le variateur est contrôlé par un outil logiciel.|
|1|Commande locale|Le variateur est contrôlé par un panneau de commande connecté.|
|2|Contrôle par bus de terrain|Le variateur est contrôlé via un bus de terrain.|
|3|Contrôle E/S|Le variateur est contrôlé par les E/S.|
|4|Contrôle avancé|Le variateur est contrôlé par une combinaison d’E/S et de bus de|
|||terrain.|

### P 5.5.1.2 Sortie active commande locale

Sélectionner une borne de sortie indiquant que le variateur est en contrôle local.

**Valeur par défaut :** – **Type de paramètre :** Sélection

<span id="page-153"></span>

|**Numéro de**|5178|**Unité :**|–|
|---|---|---|---|
|**paramètre :**||||
|**Type de données :**<br>**5.5.1.3 Sortie acti**<br>électionner une born|UINT<br>**ve contrôle par bus de terrain**<br>e de sortie indiquant que le variateur est|**Type d’accès :**<br>sous contrôle du bus de terrain.|Lecture/écriture|
|**Valeur par défaut :**|–|**Type de paramètre :**|Sélection|
|**Numéro de**|5197|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

### P 5.5.1.3 Sortie active contrôle par bus de terrain

Sélectionner une borne de sortie indiquant que le variateur est sous contrôle du bus de terrain.

### P 5.5.1.4 Sortie active commande E/S

Sélectionner une borne de sortie indiquant que le variateur est en contrôle E/S.

|**Valeur par défaut :**<br>–|**Type de paramètre :**|Sélection|
|---|---|---|
|**Numéro de**<br>5177|**Unité :**|–|
|**paramètre :**|||
|**Type de données :**<br>UINT|**Type d’accès :**|Lecture/écriture|

### Sortie active de contrôle avancé

Sélectionner une borne de sortie indiquant que le variateur est en contrôle avancé.

|**Valeur par défaut :**<br>–|**Type de paramètre :**|Sélection|
|---|---|---|
|**Numéro de**<br>4727|**Unité :**|–|
|**paramètre :**|||
|**Type de données :**<br>UINT|**Type d’accès :**|Lecture/écriture|

## 6.6.6.3 Réglages des sources de commande (indice de menu 5.5.2)

### P 5.5.2.1 Sélection source de commande

Sélectionner la source de commande active.

|**Valeur par défaut :**|4 (Contrôle avancé)|**Type de paramètre :**<br>Sélection|
|---|---|---|
|**Numéro de**<br>**paramètre :**|114|**Unité :**<br>–|
|**Type de données :**|UINT|**Type d’accès :**<br>Lecture/écriture|
|oici les sélections po<br>**Numéro de**<br>**sélection**|ur le paramètre.<br>**Nom de la sélection**|**Description de la sélection**|
|1|Commande locale|Le variateur est contrôlé par un panneau de commande connecté.|
|2|Contrôle par bus de terrain|Le variateur est contrôlé via un bus de terrain.|
|3|Contrôle E/S|Le variateur est contrôlé par les E/S.|
|4|Contrôle avancé|Le variateur est contrôlé par une combinaison d’E/S et de bus de<br>terrain.|

![](../../_img/p0153-16.png){width=702px}

<span id="page-154"></span>

### P 5.5.2.7 Réinitialisation indépendante de la source de commande

Permet de réinitialiser les défauts à partir de toutes les sources de commande.

|**Valeur par défaut :**|1 (Activé)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|109|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|BOOL|**Type d’accès :**|Lecture/écriture|

![](../../_img/p0154-05.png){width=362px}

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Désactivé|Désactive la fonction.|
|1|Activée|Active cette fonction.|

### P 5.5.2.9 Sélection source de commande alternative

Sélectionner la source de commande alternative.

|**Valeur par défaut :**|4 (Contrôle avancé)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|115|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|1|Commande locale|Le variateur est contrôlé par un panneau de commande connecté.|
|2|Contrôle par bus de terrain|Le variateur est contrôlé via un bus de terrain.|
|3|Contrôle E/S|Le variateur est contrôlé par les E/S.|
|4|Contrôle avancé|Le variateur est contrôlé par une combinaison d’E/S et de bus de|
|||terrain.|

### P 5.5.2.10 Entrée source de commande alternative

Sélectionner la borne d’entrée digitale pour l’activation de la source de commande alternative.

|**Valeur par défaut :**<br>–|**Type de paramètre :**|Sélection|
|---|---|---|
|**Numéro de**<br>111|**Unité :**|–|
|**paramètre :**|||
|**Type de données :**<br>UINT|**Type d’accès :**|Lecture/écriture|

## 6.6.6.4 Commande locale (indice de menu 5.5.3)

### 6.6.6.4.1 Réglages (indice de menu 5.5.3.1)

P 5.5.3.1.1 Autoriser l’arrêt forcé par le contrôle local

Sélectionner si le bouton d’arrêt du panneau de commande arrête systématiquement le variateur, quel que soit la source de commande sélectionnée. Le bouton d’arrêt permet également de mettre le variateur en commande locale.

<span id="page-155"></span>

|**Valeur par défaut :**|1 (Activé)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|106|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|BOOL|**Type d’accès :**|Lecture/écriture|

![](../../_img/p0155-03.png){width=362px}

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Désactivé|Désactive la fonction.|
|1|Activée|Active cette fonction.|

P 5.5.3.1.2 Mode de commande locale

Sélectionner les restrictions de la commande locale à l’aide du panneau de commande.

|**Valeur par défaut :**|0 (Autoriser le contrôle local)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|107|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Autoriser le contrôle local|Le mode local est activé sur le panneau de commande.|
|1|Interdire le démarrage local|Le démarrage en mode local à partir du panneau de commande|
|||est désactivé.|
|2|Interdire le contrôle local|Le mode local à partir du panneau de commande est désactivé.|

P 5.5.3.1.3 Poursuivre l’exploitation en commande locale

Active l’état de fonctionnement lors du passage en commande locale.

|**Valeur par défaut :**|1 (Activé)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|108|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|BOOL|**Type d’accès :**|Lecture/écriture|

![](../../_img/p0155-14.png){width=362px}

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Désactivé|Désactive la fonction.|
|1|Activée|Active cette fonction.|

P 5.5.3.1.4 Action du bouton d’arrêt de la commande locale

Sélectionner l’action du bouton d’arrêt sur le panneau de commande. La sélection de « Arrêt, maintien vers roue libre » permet d’arrêter et de mettre en roue libre si le bouton d’arrêt est enfoncé pendant 2 secondes.

<span id="page-156"></span>

|**Valeur par défaut :**|2 (Arrêt, maintien vers roue libre)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|110|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Arrêt|Appuyer sur le bouton d’arrêt pour arrêter le moteur.|
|1|Arrêt en roue libre|Appuyer sur le bouton d’arrêt pour mettre le moteur en roue libre.|
|2|Arrêt, maintien vers roue libre|Appuyer sur le bouton d’arrêt pour arrêter. S’il est enfoncé|
|||pendant 2 s, le moteur tourne en roue libre.|

### 6.6.6.4.2 Références (indice de menu 5.5.3.2)

P 5.5.3.2.1 Source de référence locale de vitesse

Sélectionner la source de référence de vitesse lorsque le variateur est en commande locale.

|**Valeur par défaut :**|1 (Référence locale)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|1912|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|1|Référence locale|Utiliser la référence locale du panneau de commande.|
|2|Référence du bus de terrain|Utiliser la référence du bus de terrain.|
|3|Entrée référence 1|Utiliser la référence de la référence 1 E/S.|
|4|Entrée référence 2|Utiliser la référence de la référence E/S 2.|
|5|Référence prédéfinie|Utiliser la référence de la référence prédéfinie.|
|9|Référence logique|Utiliser la référence de Logique.|

P 5.5.3.2.2 Source de référence locale de couple

Sélectionner la source de référence de couple lorsque le variateur est en contrôle local.

|**Valeur par défaut :**|1 (Référence locale)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|1925|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

<span id="page-157"></span>

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|1|Référence locale|Utiliser la référence locale du panneau de commande.|
|2|Référence du bus de terrain|Utiliser la référence du bus de terrain.|
|3|Entrée référence 1|Utiliser la référence de la référence 1 E/S.|
|4|Entrée référence 2|Utiliser la référence de la référence E/S 2.|
|5|Référence prédéfinie|Utiliser la référence de la référence prédéfinie.|
|9|Référence logique|Utiliser la référence de Logique.|

P 5.5.3.2.3 Source de référence locale de process

Sélectionner la source de référence du contrôle de process lorsque le variateur est en contrôle local.

|**Valeur par défaut :**|1 (Référence locale)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|6051|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|1|Référence locale|Utiliser la référence locale du panneau de commande.|
|2|Référence du bus de terrain|Utiliser la référence du bus de terrain.|
|3|Entrée référence 1|Utiliser la référence de la référence 1 E/S.|
|4|Entrée référence 2|Utiliser la référence de la référence E/S 2.|
|5|Référence prédéfinie|Utiliser la référence de la référence prédéfinie.|
|9|Référence logique|Utiliser la référence de Logique.|

## 6.6.6.5 Contrôle par bus de terrain (indice de menu 5.5.4)

### 6.6.6.5.1 Références (indice de menu 5.5.4.1)

P 5.5.4.1.1 Source de référence de vitesse du bus de terrain

Sélectionner les sources de référence de vitesse pour le fonctionnement du variateur sous contrôle du bus de terrain. Sélectionner 2 sources pour les combiner en 1 valeur de référence.

|**Valeur par défaut :**|[2,0]|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|1914|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

<span id="page-158"></span>

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Aucun|Aucune source sélectionnée.|
|2|Référence du bus de terrain|Utiliser la référence du bus de terrain.|
|3|Entrée référence 1|Utiliser la référence de la référence 1 E/S.|
|4|Entrée référence 2|Utiliser la référence de la référence E/S 2.|
|5|Référence prédéfinie|Utiliser la référence de la référence prédéfinie.|
|9|Référence logique|Utiliser la référence de Logique.|

P 5.5.4.1.2 Logique de référence de vitesse du bus de terrain

Sélectionner le mode de création de la référence de vitesse à partir des 2 entrées dans le cadre du fonctionnement en contrôle par bus de terrain.

|**Valeur par défaut :**|0 (Source 1)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|1911|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Source 1|Utiliser uniquement la valeur de la source 1.|
|1|Source 2|Utiliser uniquement la valeur de la source 2.|
|2|Somme|Ajouter des références des sources 1 et 2 ensemble.|
|3|Soustraire|Soustraire la source 2 de la source 1.|
|4|Diviser|Diviser la source 1 par la source 2.|
|5|Multiplier|Multiplier la source 1 par la source 2.|
|6|Maximum|Utiliser la valeur la plus élevée des sources 1 et 2.|
|7|Minimum|Utiliser la valeur la plus basse des sources 1 et 2.|
|8|Basculement|Basculer entre les sources 1 et 2 à l’aide d’une entrée digitale.|

P 5.5.4.1.3 Entrée de commutation de la source de référence de vitesse du bus de terrain

Sélectionner une entrée pour alterner les 2 sources de référence de vitesse sélectionnées, en cas de fonctionnement sous contrôle du bus de terrain et d’utilisation d’une logique de basculement. Un signal faible sélectionne la 1re source et un signal élevé sélectionne la 2e source.

|**Valeur par défaut :**<br>–|**Type de paramètre :**|Sélection|
|---|---|---|
|**Numéro de**<br>1939|**Unité :**|–|
|**paramètre :**|||
|**Type de données :**<br>UINT|**Type d’accès :**|Lecture/écriture|

P 5.5.4.1.4 Source de référence de couple du bus de terrain

<span id="page-159"></span>

Sélectionner les sources de référence du couple en cas de fonctionnement du variateur en commande par bus de terrain. Sélectionner 2 sources pour les combiner en 1 valeur de référence.

|**Valeur par défaut :**|[2,0]|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|1928|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

![](../../_img/p0159-04.png){width=362px}

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Aucun|Aucune source sélectionnée.|
|2|Référence du bus de terrain|Utiliser la référence du bus de terrain.|
|3|Entrée référence 1|Utiliser la référence de la référence 1 E/S.|
|4|Entrée référence 2|Utiliser la référence de la référence E/S 2.|
|5|Référence prédéfinie|Utiliser la référence de la référence prédéfinie.|
|9|Référence logique|Utiliser la référence de Logique.|

P 5.5.4.1.5 Logique de référence de couple du bus de terrain

Sélectionner le mode de création de la référence de couple à partir des 2 sources dans le cadre du fonctionnement en contrôle par bus de terrain.

|**Valeur par défaut :**|0 (Source 1)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|1918|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Source 1|Utiliser uniquement la valeur de la source 1.|
|1|Source 2|Utiliser uniquement la valeur de la source 2.|
|2|Somme|Ajouter des références des sources 1 et 2 ensemble.|
|3|Soustraire|Soustraire la source 2 de la source 1.|
|4|Diviser|Diviser la source 1 par la source 2.|
|5|Multiplier|Multiplier la source 1 par la source 2.|
|6|Maximum|Utiliser la valeur la plus élevée des sources 1 et 2.|
|7|Minimum|Utiliser la valeur la plus basse des sources 1 et 2.|

P 5.5.4.1.6 Source de référence de process du bus de terrain

Sélectionner les sources de référence du contrôle de process lorsque le variateur fonctionne en commande par bus de terrain. Configurer plusieurs entrées pour combiner plusieurs sources en 1 valeur de référence.

|**Valeur par défaut :**|[2,0]|**Type de paramètre :**|Sélection|
|---|---|---|---|

<span id="page-160"></span>

|**Numéro de**|6052|**Unité :**<br>–|
|---|---|---|
|**paramètre :**|||
|**Type de données :**<br>oici les sélections po|UINT<br>ur le paramètre.|**Type d’accès :**<br>Lecture/écriture|
|**Numéro de**<br>**sélection**|**Nom de la sélection**|**Description de la sélection**|
|0|Aucun|Aucun élément sélectionné.|
|2|Référence du bus de terrain|Utiliser la référence du bus de terrain.|
|3|Entrée référence 1|Utiliser la référence de la référence 1 E/S.|
|4|Entrée référence 2|Utiliser la référence de la référence E/S 2.|
|5|Référence prédéfinie|Utiliser la référence de la référence prédéfinie.|
|9|Référence logique|Utiliser la référence de Logique.|

Voici les sélections pour le paramètre.

P 5.5.4.1.7 Logique de référence de process du bus de terrain

Sélectionner le mode de création de la référence de contrôle de process à partir des 2 sources dans le cadre du fonctionnement en contrôle par bus de terrain.

|**Valeur par défaut :**|0 (Source 1)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|6057|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Source 1|Utiliser uniquement la valeur de la source 1.|
|1|Source 2|Utiliser uniquement la valeur de la source 2.|
|2|Somme|Ajouter des références des sources 1 et 2 ensemble.|
|3|Soustraire|Soustraire la source 2 de la source 1.|
|4|Diviser|Diviser la source 1 par la source 2.|
|5|Multiplier|Multiplier la source 1 par la source 2.|
|6|Maximum|Utiliser la valeur la plus élevée des sources 1 et 2.|
|7|Minimum|Utiliser la valeur la plus basse des sources 1 et 2.|

## 6.6.6.6 Contrôle E/S (indice de menu 5.5.5)

### 6.6.6.6.1 Commandes (indice de menu 5.5.5.1)

P 5.5.5.1.1 Entrée démarrage

Sélectionner l’entrée digitale pour la commande de démarrage.

**Valeur par défaut :** – **Type de paramètre :** Sélection

<span id="page-161"></span>

|**Numéro de**|200|**Unité :**|–|
|---|---|---|---|
|**paramètre :**||||
|**Type de données :**<br>5.5.5.1.2 Entrée d<br>électionner l’entrée d|UINT<br>émarrage avec inversion<br>igitale pour la commande de démarr|**Type d’accès :**<br>age en marche arrière.|Lecture/écriture|
|**Valeur par défaut :**|–|**Type de paramètre :**|Sélection|
|**Numéro de**|210|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

P 5.5.5.1.2 Entrée démarrage avec inversion

Sélectionner l’entrée digitale pour la commande de démarrage en marche arrière.

P 5.5.5.1.3 Entrée arrêt inversé

Sélectionner l’entrée digitale pour l’ordre d’arrêt inversé.

|**Valeur par défaut :**<br>–|**Type de paramètre :**|Sélection|
|---|---|---|
|**Numéro de**<br>201|**Unité :**|–|
|**paramètre :**|||
|**Type de données :**<br>UINT|**Type d’accès :**|Lecture/écriture|

P 5.5.5.1.4 Entrée roue libre inversée

Sélectionner l’entrée digitale pour l’ordre de roue libre inversée.

|**Valeur par défaut :**<br>–|**Type de paramètre :**|Sélection|
|---|---|---|
|**Numéro de**<br>202|**Unité :**|–|
|**paramètre :**|||
|**Type de données :**<br>UINT|**Type d’accès :**|Lecture/écriture|

P 5.5.5.1.5 Entrée inversion

Sélectionner l’entrée digitale pour inverser le signal de référence. La commande d’inversion ne fournit pas de signal de démarrage.

|**Valeur par défaut :**<br>–|**Type de paramètre :**|Sélection|
|---|---|---|
|**Numéro de**<br>204|**Unité :**|–|
|**paramètre :**|||
|**Type de données :**<br>UINT|**Type d’accès :**|Lecture/écriture|

P 5.5.5.1.6 Entrée réinitialisation

Sélectionner l’entrée digitale pour réinitialiser les défauts.

|**Valeur par défaut :**<br>–|**Type de paramètre :**|Sélection|
|---|---|---|
|**Numéro de**<br>203|**Unité :**|–|
|**paramètre :**|||
|**Type de données :**<br>UINT|**Type d’accès :**|Lecture/écriture|

P 5.5.5.1.8 Mode signal de démarrage

Sélectionner le mode du signal de démarrage.

|**Valeur par défaut :**|0 (Démarrage sur niveau haut)|**Type de paramètre :**|Sélection|
|---|---|---|---|

<span id="page-162"></span>

|**Numéro de**<br>**paramètre :**|211|**Unité :**<br>–|
|---|---|---|
|**Type de données :**|UINT|**Type d’accès :**<br>Lecture/écriture|
|oici les sélections po<br>**Numéro de**<br>**sélection**|ur le paramètre.<br>**Nom de la sélection**|**Description de la sélection**|
|0|Démarrage sur niveau haut|La commande de démarrage demeure tant que l’entrée est Vrai.|
|1|Démarrage sur front montant|La commande de démarrage est définie lorsque l’entrée devient<br>Vrai et reste verrouillée jusqu’à ce qu’une commande d’arrêt soit<br>donnée.|
|2|Impulsion de démarrage élevée|La commande de démarrage est définie lorsque l’entrée devient<br>Vrai et reste verrouillée jusqu’à ce que la commande d’arrêt soit<br>donnée.|

Voici les sélections pour le paramètre.

### 6.6.6.6.2 Références (indice de menu 5.5.5.2)

P 5.5.5.2.1 Source de référence de vitesse E/S

Sélectionner les sources de référence de vitesse à utiliser pour le fonctionnement du variateur en contrôle E/S. Sélectionner 2 sources pour les combiner en 1 valeur de référence.

|**Valeur par défaut :**|[3,0]|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|1913|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

![](../../_img/p0162-08.png){width=362px}

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Aucun|Aucune source sélectionnée.|
|2|Référence du bus de terrain|Utiliser la référence du bus de terrain.|
|3|Entrée référence 1|Utiliser la référence de la référence 1 E/S.|
|4|Entrée référence 2|Utiliser la référence de la référence E/S 2.|
|5|Référence prédéfinie|Utiliser la référence de la référence prédéfinie.|
|9|Référence logique|Utiliser la référence de Logique.|

P 5.5.5.2.2 Logique de référence de vitesse E/S

Sélectionner le mode de création de la référence de vitesse à partir des 2 sources dans le cadre du fonctionnement en contrôle E/S.

|**Valeur par défaut :**|0 (Source 1)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|1910|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

<span id="page-163"></span>

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Source 1|Utiliser uniquement la valeur de la source 1.|
|1|Source 2|Utiliser uniquement la valeur de la source 2.|
|2|Somme|Ajouter des références des sources 1 et 2 ensemble.|
|3|Soustraire|Soustraire la source 2 de la source 1.|
|4|Diviser|Diviser la source 1 par la source 2.|
|5|Multiplier|Multiplier la source 1 par la source 2.|
|6|Maximum|Utiliser la valeur la plus élevée des sources 1 et 2.|
|7|Minimum|Utiliser la valeur la plus basse des sources 1 et 2.|
|8|Basculement|Basculer entre les sources 1 et 2 à l’aide d’une entrée digitale.|

P 5.5.5.2.3 Entrée de commutation de la source de référence de vitesse E/S

Sélectionner une entrée pour basculer entre les 2 sources de référence de vitesse sélectionnées, en cas de fonctionnement en contrôle E/ S et d’utilisation d’une logique de basculement. Un signal faible sélectionne la 1re source et un signal élevé sélectionne la 2e source.

|**Valeur par défaut :**<br>–|**Type de paramètre :**|Sélection|
|---|---|---|
|**Numéro de**<br>1940|**Unité :**|–|
|**paramètre :**|||
|**Type de données :**<br>UINT|**Type d’accès :**|Lecture/écriture|

P 5.5.5.2.4 Source de référence de couple E/S

Sélectionner les sources de référence de couple lorsque le variateur fonctionne en contrôle E/S. Sélectionner 2 sources pour les combiner en 1 valeur de référence.

|**Valeur par défaut :**|[3,0]|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|1927|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

![](../../_img/p0163-09.png){width=362px}

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Aucun|Aucune source sélectionnée.|
|2|Référence du bus de terrain|Utiliser la référence du bus de terrain.|
|3|Entrée référence 1|Utiliser la référence de la référence 1 E/S.|
|4|Entrée référence 2|Utiliser la référence de la référence E/S 2.|
|5|Référence prédéfinie|Utiliser la référence de la référence prédéfinie.|
|9|Référence logique|Utiliser la référence de Logique.|

P 5.5.5.2.5 Logique de référence de couple E/S

Sélectionner le mode de création de la référence de couple à partir des 2 sources dans le cadre du fonctionnement en contrôle E/S.

|**Valeur par défaut :**<br>0 (Source 1)|**Type de paramètre :**|Sélection|
|---|---|---|

<span id="page-164"></span>

|**Numéro de**|1917|**Unité :**<br>–|
|---|---|---|
|**paramètre :**|||
|**Type de données :**|UINT|**Type d’accès :**<br>Lecture/écriture|
|oici les sélections po<br>**Numéro de**<br>**sélection**|ur le paramètre.<br>**Nom de la sélection**|**Description de la sélection**|
|0|Source 1|Utiliser uniquement la valeur de la source 1.|
|1|Source 2|Utiliser uniquement la valeur de la source 2.|
|2|Somme|Ajouter des références des sources 1 et 2 ensemble.|
|3|Soustraire|Soustraire la source 2 de la source 1.|
|4|Diviser|Diviser la source 1 par la source 2.|
|5|Multiplier|Multiplier la source 1 par la source 2.|
|6|Maximum|Utiliser la valeur la plus élevée des sources 1 et 2.|
|7|Minimum|Utiliser la valeur la plus basse des sources 1 et 2.|

Voici les sélections pour le paramètre.

P 5.5.5.2.6 Source de référence de process E/S

Sélectionner les sources de référence de contrôle de process pour lesquelles le variateur fonctionne en contrôle E/S. Sélectionner 2 sources pour les combiner en 1 valeur de référence.

|**Valeur par défaut :**|[3,0]|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|6055|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

![](../../_img/p0164-07.png){width=362px}

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Aucun|Aucun élément sélectionné.|
|2|Référence du bus de terrain|Utiliser la référence du bus de terrain.|
|3|Entrée référence 1|Utiliser la référence de la référence 1 E/S.|
|4|Entrée référence 2|Utiliser la référence de la référence E/S 2.|
|5|Référence prédéfinie|Utiliser la référence de la référence prédéfinie.|
|9|Référence logique|Utiliser la référence de Logique.|

P 5.5.5.2.7 Logique de référence de process E/S

Sélectionner le mode de création de la référence de contrôle de process à partir des 2 sources dans le cadre du fonctionnement en contrôle E/S.

|**Valeur par défaut :**|0 (Source 1)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|6059|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

![](../../_img/p0164-13.png){width=701px}

<span id="page-165"></span>

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Source 1|Utiliser uniquement la valeur de la source 1.|
|1|Source 2|Utiliser uniquement la valeur de la source 2.|
|2|Somme|Ajouter des références des sources 1 et 2 ensemble.|
|3|Soustraire|Soustraire la source 2 de la source 1.|
|4|Diviser|Diviser la source 1 par la source 2.|
|5|Multiplier|Multiplier la source 1 par la source 2.|
|6|Maximum|Utiliser la valeur la plus élevée des sources 1 et 2.|
|7|Minimum|Utiliser la valeur la plus basse des sources 1 et 2.|

## 6.6.6.7 Contrôle avancé (indice de menu 5.5.6)

### 6.6.6.7.1 Commandes (indice de menu 5.5.6.1)

P 5.5.6.1.1 Entrée de démarrage du contrôle avancé

Sélectionner les entrées pour le démarrage en marche avant en cas de fonctionnement en contrôle avancé.

|**Valeur par défaut :**<br>–|**Type de paramètre :**|Sélection|
|---|---|---|
|**Numéro de**<br>4722|**Unité :**|–|
|**paramètre :**|||
|**Type de données :**<br>UINT|**Type d’accès :**|Lecture/écriture|

P 5.5.6.1.2 Logique de démarrage du contrôle avancé

Sélectionner la logique de combinaison pour la commande de démarrage du contrôle avancé.

|**Valeur par défaut :**|3 (OU)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|1933|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

![](../../_img/p0165-12.png){width=362px}

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Source 1|Utiliser uniquement la valeur de la source 1.|
|1|Source 2|Utiliser uniquement la valeur de la source 2.|
|2|AND (ET)|Sources logiques AND 1 et 2.|
|3|OR (OU)|Sources OR logiques 1 et 2.|
|4|NAND (NON ET)|Sources logiques NON ET 1 et 2.|
|5|NOR (NON OU)|Sources NON OU logiques 1 et 2.|
|6|XOR (OU EXCLUSIF)|Source XOR logiques 1 et 2.|
|7|XNOR (NON OU EXCLUSIF)|Sources logiques XNOR 1 et 2.|

<span id="page-166"></span>

#### P 5.5.6.1.3 Entrée démarrage avec inversion du contrôle avancé

Sélectionner les entrées pour le démarrage en marche arrière en cas de fonctionnement en contrôle avancé.

|**Valeur par défaut :**<br>–|**Type de paramètre :**|Sélection|
|---|---|---|
|**Numéro de**<br>4725|**Unité :**|–|
|**paramètre :**|||
|**Type de données :**<br>UINT|**Type d’accès :**|Lecture/écriture|

P 5.5.6.1.4 Logique de démarrage avec inversion du contrôle avancé

Sélectionner la logique de combinaison pour la commande de marche arrière du contrôle avancé.

|**Valeur par défaut :**|0 (Source 1)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|1934|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

![](../../_img/p0166-08.png){width=362px}

Voici les sélections pour le paramètre.

|**Numéro de**<br>**sélection**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|0|Source 1|Utiliser uniquement la valeur de la source 1.|
|1|Source 2|Utiliser uniquement la valeur de la source 2.|
|2|AND (ET)|Sources logiques AND 1 et 2.|
|3|OR (OU)|Sources OR logiques 1 et 2.|
|4|NAND (NON ET)|Sources logiques NON ET 1 et 2.|
|5|NOR (NON OU)|Sources NON OU logiques 1 et 2.|
|6|XOR (OU EXCLUSIF)|Source XOR logiques 1 et 2.|
|7|XNOR (NON OU EXCLUSIF)|Sources logiques XNOR 1 et 2.|

P 5.5.6.1.5 Entrée arrêt inversé du contrôle avancé

Sélectionner les entrées d’arrêt en cas de fonctionnement en contrôle avancé. Faux signifie que le variateur est arrêté.

|**Valeur par défaut :**<br>–|**Type de paramètre :**|Sélection|
|---|---|---|
|**Numéro de**<br>4723|**Unité :**|–|
|**paramètre :**|||
|**Type de données :**<br>UINT|**Type d’accès :**|Lecture/écriture|

P 5.5.6.1.6 Logique d’arrêt du contrôle avancé

Sélectionner la logique de combinaison pour la commande d’arrêt du contrôle avancé.

|**Valeur par défaut :**|0 (Source 1)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|1935|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

<span id="page-167"></span>

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Source 1|Utiliser uniquement la valeur de la source 1.|
|1|Source 2|Utiliser uniquement la valeur de la source 2.|
|2|AND (ET)|Sources logiques AND 1 et 2.|
|3|OR (OU)|Sources OR logiques 1 et 2.|
|4|NAND (NON ET)|Sources logiques NON ET 1 et 2.|
|5|NOR (NON OU)|Sources NON OU logiques 1 et 2.|
|6|XOR (OU EXCLUSIF)|Source XOR logiques 1 et 2.|
|7|XNOR (NON OU EXCLUSIF)|Sources logiques XNOR 1 et 2.|

P 5.5.6.1.7 Entrée roue libre inversée du contrôle avancé

Sélectionner les entrées pour la roue libre en cas de fonctionnement en contrôle avancé. Faux signifie que le variateur est en roue libre.

|**Valeur par défaut :**<br>–|**Type de paramètre :**|Sélection|
|---|---|---|
|**Numéro de**<br>4724|**Unité :**|–|
|**paramètre :**|||
|**Type de données :**<br>UINT|**Type d’accès :**|Lecture/écriture|

P 5.5.6.1.8 Logique de roue libre inverse du contrôle avancé

Sélectionner la logique de combinaison pour la commande roue libre inversée du contrôle avancé.

|**Valeur par défaut :**|0 (Source 1)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|1936|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

![](../../_img/p0167-09.png){width=362px}

Voici les sélections pour le paramètre.

|**Numéro de**<br>**sélection**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|0|Source 1|Utiliser uniquement la valeur de la source 1.|
|1|Source 2|Utiliser uniquement la valeur de la source 2.|
|2|AND (ET)|Sources logiques AND 1 et 2.|
|3|OR (OU)|Sources OR logiques 1 et 2.|
|4|NAND (NON ET)|Sources logiques NON ET 1 et 2.|
|5|NOR (NON OU)|Sources NON OU logiques 1 et 2.|
|6|XOR (OU EXCLUSIF)|Source XOR logiques 1 et 2.|
|7|XNOR (NON OU EXCLUSIF)|Sources logiques XNOR 1 et 2.|

P 5.5.6.1.9 Entrée inversion du contrôle avancé

Sélectionner les entrées pour inverser le signal de référence en cas de fonctionnement en contrôle avancé. La commande d’inversion ne fournit pas de signal de démarrage.

|**Valeur par défaut :**<br>–|**Type de paramètre :**|Sélection|
|---|---|---|

<span id="page-168"></span>

|**Numéro de**|4730|**Unité :**|–|
|---|---|---|---|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

P 5.5.6.1.10 Logique inversion du contrôle avancé

Sélectionner la logique de combinaison pour la commande d’inversion du contrôle avancé.

|**Valeur par défaut :**|3 (OU)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|1937|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

![](../../_img/p0168-06.png){width=362px}

Voici les sélections pour le paramètre.

|**Numéro de**<br>**sélection**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|0|Source 1|Utiliser uniquement la valeur de la source 1.|
|1|Source 2|Utiliser uniquement la valeur de la source 2.|
|2|AND (ET)|Sources logiques AND 1 et 2.|
|3|OR (OU)|Sources OR logiques 1 et 2.|
|4|NAND (NON ET)|Sources logiques NON ET 1 et 2.|
|5|NOR (NON OU)|Sources NON OU logiques 1 et 2.|
|6|XOR (OU EXCLUSIF)|Source XOR logiques 1 et 2.|
|7|XNOR (NON OU EXCLUSIF)|Sources logiques XNOR 1 et 2.|

P 5.5.6.1.11 Entrée réinitialisation du contrôle avancé

Sélectionner les entrées pour réinitialiser les défauts en cas de fonctionnement en contrôle avancé.

|**Valeur par défaut :**<br>–|**Type de paramètre :**|Sélection|
|---|---|---|
|**Numéro de**<br>4731|**Unité :**|–|
|**paramètre :**|||
|**Type de données :**<br>UINT|**Type d’accès :**|Lecture/écriture|

P 5.5.6.1.13 Mode de démarrage du contrôle avancé

Sélectionner la logique de démarrage pour le contrôle avancé.

|**Valeur par défaut :**|0 (Démarrage sur niveau haut)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|4726|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

<span id="page-169"></span>

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Démarrage sur niveau haut|La commande de démarrage demeure tant que l’entrée est Vrai.|
|1|Démarrage sur front montant|La commande de démarrage est définie lorsque l’entrée devient<br>Vrai et reste verrouillée jusqu’à ce qu’une commande d’arrêt soit<br>donnée.|
|2|Impulsion de démarrage élevée|La commande de démarrage est définie lorsque l’entrée devient<br>Vrai et reste verrouillée jusqu’à ce que la commande d’arrêt soit<br>donnée.|

P 5.5.6.1.15 Définition des bits du mot de contrôle du bus de terrain

Active les bits de mot de contrôle non dépendants de la source de contrôle en contrôle avancé.

|**Valeur par défaut :**|1 (Activé)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|4627|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|BOOL|**Type d’accès :**|Lecture/écriture|

![](../../_img/p0169-06.png){width=362px}

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Désactivé|Désactive la fonction.|
|1|Activée|Active cette fonction.|

### 6.6.6.7.2 Références (indice de menu 5.5.6.2)

P 5.5.6.2.1 Source de référence de vitesse du contrôle avancé

Sélectionner les sources de référence de vitesse pour le fonctionnement du variateur en contrôle avancé. Sélectionner 2 sources pour les combiner en 1 valeur de référence.

|**Valeur par défaut :**|[2,3]|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|1915|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

![](../../_img/p0169-13.png){width=362px}

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Aucun|Aucune source sélectionnée.|
|2|Référence du bus de terrain|Utiliser la référence du bus de terrain.|
|3|Entrée référence 1|Utiliser la référence de la référence 1 E/S.|
|4|Entrée référence 2|Utiliser la référence de la référence E/S 2.|
|5|Référence prédéfinie|Utiliser la référence de la référence prédéfinie.|
|9|Référence logique|Utiliser la référence de Logique.|

P 5.5.6.2.2 Logique de référence de vitesse du contrôle avancé

<span id="page-170"></span>

Sélectionner le mode de création de la référence de vitesse à partir des 2 sources dans le cadre du fonctionnement en contrôle avancé.

|**Valeur par défaut :**|2 (Somme)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|1916|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Source 1|Utiliser uniquement la valeur de la source 1.|
|1|Source 2|Utiliser uniquement la valeur de la source 2.|
|2|Somme|Ajouter des références des sources 1 et 2 ensemble.|
|3|Soustraire|Soustraire la source 2 de la source 1.|
|4|Diviser|Diviser la source 1 par la source 2.|
|5|Multiplier|Multiplier la source 1 par la source 2.|
|6|Maximum|Utiliser la valeur la plus élevée des sources 1 et 2.|
|7|Minimum|Utiliser la valeur la plus basse des sources 1 et 2.|
|8|Basculement|Basculer entre les sources 1 et 2 à l’aide d’une entrée digitale.|

P 5.5.6.2.3 Entrée de commutation de la source de référence de vitesse du contrôle avancé

Sélectionner une entrée pour basculer entre les 2 sources de référence de vitesse sélectionnées, en cas de fonctionnement en contrôle avancé et d’utilisation d’une logique de basculement. Un signal faible sélectionne la 1re source et un signal élevé sélectionne la 2e source.

|**Valeur par défaut :**<br>–|**Type de paramètre :**|Sélection|
|---|---|---|
|**Numéro de**<br>1941|**Unité :**|–|
|**paramètre :**|||
|**Type de données :**<br>UINT|**Type d’accès :**|Lecture/écriture|

P 5.5.6.2.4 Source de référence de couple du contrôle avancé

Sélectionner les sources de référence de couple pour le fonctionnement du variateur en contrôle avancé. Sélectionner 2 sources pour les combiner en 1 valeur de référence.

|**Valeur par défaut :**|[2,0]|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|1929|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

![](../../_img/p0170-12.png){width=362px}

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Aucun|Aucune source sélectionnée.|
|2|Référence du bus de terrain|Utiliser la référence du bus de terrain.|

![](../../_img/p0170-15.png){width=702px}

<span id="page-171"></span>

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|3|Entrée référence 1|Utiliser la référence de la référence 1 E/S.|
|4|Entrée référence 2|Utiliser la référence de la référence E/S 2.|
|5|Référence prédéfinie|Utiliser la référence de la référence prédéfinie.|
|9|Référence logique|Utiliser la référence de Logique.|

P 5.5.6.2.5 Logique de référence de couple du contrôle avancé

Sélectionner le mode de création de la référence de couple à partir des 2 entrées dans le cadre du fonctionnement en contrôle avancé.

|**Valeur par défaut :**|0 (Source 1)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|1919|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Source 1|Utiliser uniquement la valeur de la source 1.|
|1|Source 2|Utiliser uniquement la valeur de la source 2.|
|2|Somme|Ajouter des références des sources 1 et 2 ensemble.|
|3|Soustraire|Soustraire la source 2 de la source 1.|
|4|Diviser|Diviser la source 1 par la source 2.|
|5|Multiplier|Multiplier la source 1 par la source 2.|
|6|Maximum|Utiliser la valeur la plus élevée des sources 1 et 2.|
|7|Minimum|Utiliser la valeur la plus basse des sources 1 et 2.|

P 5.5.6.2.6 Source de référence de process du contrôle avancé

Sélectionner les sources de référence du contrôle de process lorsque le variateur fonctionne en contrôle avancé. Configurer plusieurs entrées pour combiner plusieurs sources en 1 valeur de référence.

|**Valeur par défaut :**|[2,3]|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|6054|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

![](../../_img/p0171-11.png){width=362px}

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Aucun|Aucun élément sélectionné.|
|2|Référence du bus de terrain|Utiliser la référence du bus de terrain.|
|3|Entrée référence 1|Utiliser la référence de la référence 1 E/S.|
|4|Entrée référence 2|Utiliser la référence de la référence E/S 2.|

![](../../_img/p0171-14.png){width=702px}

<span id="page-172"></span>

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|5|Référence prédéfinie|Utiliser la référence de la référence prédéfinie.|
|9|Référence logique|Utiliser la référence de Logique.|

P 5.5.6.2.7 Logique référence de process du contrôle avancé

Sélectionner le mode de création de la référence de contrôle de process à partir des 2 entrées dans le cadre du fonctionnement en contrôle avancé.

|**Valeur par défaut :**|2 (Somme)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|6045|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Source 1|Utiliser uniquement la valeur de la source 1.|
|1|Source 2|Utiliser uniquement la valeur de la source 2.|
|2|Somme|Ajouter des références des sources 1 et 2 ensemble.|
|3|Soustraire|Soustraire la source 2 de la source 1.|
|4|Diviser|Diviser la source 1 par la source 2.|
|5|Multiplier|Multiplier la source 1 par la source 2.|
|6|Maximum|Utiliser la valeur la plus élevée des sources 1 et 2.|
|7|Minimum|Utiliser la valeur la plus basse des sources 1 et 2.|
