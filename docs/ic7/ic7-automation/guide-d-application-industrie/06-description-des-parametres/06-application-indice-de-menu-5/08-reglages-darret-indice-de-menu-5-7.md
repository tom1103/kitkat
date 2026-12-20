# 6.6.8 Réglages d’arrêt (indice de menu 5.7)

## 6.6.8.1 Vue d’ensemble des réglages d’arrêt

### Freinage CC

Le logiciel d’application permet de configurer le freinage CC pour contrôler un moteur à induction.

Par défaut, le freinage CC est désactivé et le paramètre 5.6.2.1 DC Start Time est réglé sur 0.

Les réglages suivants sont configurables :

- Vitesse à laquelle le freinage CC démarre en réglant la vitesse requise avec le paramètre 5.7.2.3 DC Brake Speed.

- Pourcentage du courant de freinage à appliquer au moteur avec le paramètre 5.7.2.2 DC Brake Current.

- Durée pendant laquelle le freinage CC est actif pour une injection de courant de freinage CC avec le paramètre 5.7.2.1 DC Brake Time.

L’illustration suivante représente un cas de figure de freinage CC.

<span id="page-178"></span>

![](../../_img/p0178-02.png){width=683px}

**Illustration 64: Freinage CC et arrêt CC**

### Arrêt CC et retard d’arrêt

En dehors du freinage CC, l’application logicielle permet de configurer l’arrêt CC, qui peut être utilisé à des fins de maintien CC ou de magnétisation. L’arrêt CC est configuré avec les paramètres 5.7.2.5 DS Stop Current % et 5.7.2.4 DC Stop Time. Par défaut, l’arrêt CC est désactivé et le paramètre 5.7.2.4 DC Stop Time est réglé sur 0.

L’arrêt CC est toujours appliqué à vitesse nulle et comme dernière activité avant que le variateur ne commence à tourner en roue libre.

![](../../_img/p0178-07.png){width=683px}

**Illustration 65: Arrêt CC et retard d’arrêt**

Lorsque les deux paramètres 5.7.1.1 Stop Zero Speed Time et 5.7.2.4 DC Stop Time sont réglés sur -1, le paramètre 5.7.1.1 Stop Zero Speed Time a la priorité.

Pour introduire le retard d’arrêt, utilisez le paramètre 5.7.1.1 Stop Zero Speed Time. Par défaut, le retard d’arrêt est désactivé et le paramètre 5.7.1.1 Stop Zero Speed Time est réglé sur 0. Ce paramètre définit la durée entre le moment où la vitesse nulle est atteinte et celui où le variateur arrête la modulation ou poursuit l’arrêt CC. Pendant la durée du retard d’arrêt, le variateur reste en mode marche, module et réagit aux changements de charge.

**REMARQUE :** Lorsque le variateur est configuré pour le freinage CC, le paramètre 5.7.1.1 Stop Zero Speed Time n’a aucun effet.

## 6.6.8.2 Réglages (indice de menu 5.7.1)

### P 5.7.1.1 Temporisation arrêt vitesse nulle

<span id="page-179"></span>

Configurer la durée pendant laquelle la commande du moteur reste active après avoir atteint la vitesse 0. La valeur -1 signifie indéfiniment.

|**Valeur par défaut :**|–|**Type de paramètre :**|Plage (-1 à 10000)|
|---|---|---|---|
|**Numéro de**|2331|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### P 5.7.1.3 Temps rampe de décélération couple

Configurer le temps de rampe de décélération du couple restant une fois le moteur à l’arrêt.

|**Valeur par défaut :**|–|**Type de paramètre :**|Plage (0 à 10000)|
|---|---|---|---|
|**Numéro de**|2336|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### P 5.7.1.4 Niveau de détection de vitesse nulle

Configurer la vitesse en dessous de laquelle on considère que le moteur est à l'arrêt.

|**Valeur par défaut :**|0,2|**Type de paramètre :**|Plage (0 à 2)|
|---|---|---|---|
|**Numéro de**|2339|**Unité :**|Hz|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### P 5.7.1.5 Temporisation détection de vitesse nulle

Configurer la temporisation pendant laquelle la vitesse doit être inférieure au niveau de détection de la vitesse nulle avant que l’arrêt ne soit détecté.

|**Valeur par défaut :**|0,02|**Type de paramètre :**|Plage (0 à 2)|
|---|---|---|---|
|**Numéro de**|2356|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

## 6.6.8.3 Injection courant continu (indice de menu 5.7.2)

### P 5.7.2.1 Temps de freinage CC

Configurer la durée d’une injection de courant de freinage CC.

|**Valeur par défaut :**|–|**Type de paramètre :**|Plage (0 à 10000)|
|---|---|---|---|
|**Numéro de**|2267|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### P 5.7.2.2 Courant de freinage CC

Configurer le courant de freinage CC en % du courant nominal du moteur.

|**Valeur par défaut :**<br>–|**Type de paramètre :**|Plage (0 à 1000)|
|---|---|---|
|**Numéro de**<br>2266|**Unité :**|%|
|**paramètre :**|||

![](../../_img/p0179-20.png){width=701px}

<span id="page-180"></span>

|**Type de données :**<br>REAL|**Type d’accès :**|Lecture/écriture|
|---|---|---|

### P 5.7.2.3 Vitesse de freinage CC

Configurer la vitesse en dessous de laquelle le freinage CC est activé.

|**Valeur par défaut :**|–|**Type de paramètre :**|Plage (0 à \*)|
|---|---|---|---|
|**Numéro de**|2268|**Unité :**|Hz|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### P 5.7.2.4 Temps d’arrêt CC

Configurer la durée d’injection d’arrêt du courant continu. La valeur -1 signifie indéfiniment.

|**Valeur par défaut :**|–|**Type de paramètre :**|Plage (-1 à 10000)|
|---|---|---|---|
|**Numéro de**|2320|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### P 5.7.2.5 Courant d’arrêt CC

Configurer le courant d’arrêt CC en % du courant nominal du moteur. Appliqué après l’arrêt du variateur.

|**Valeur par défaut :**|–|**Type de paramètre :**|Plage (0 à 1000)|
|---|---|---|---|
|**Numéro de**|2321|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

## 6.6.8.4 Arrêt rapide (indice de menu 5.7.3)

### P 5.7.3.1 Entrée inversée arrêt rapide

Sélectionner une borne d’entrée pour activer la fonction Arrêt rapide inversé.

|**Valeur par défaut :**<br>–|**Type de paramètre :**|Sélection|
|---|---|---|
|**Numéro de**<br>212|**Unité :**|–|
|**paramètre :**|||
|**Type de données :**<br>UINT|**Type d’accès :**|Lecture/écriture|

### P 5.7.3.2 Temps rampe arrêt rapide

Configurer le temps de décélération de la rampe d’arrêt rapide.

|**Valeur par défaut :**|1|**Type de paramètre :**|Plage (0 à 10000)|
|---|---|---|---|
|**Numéro de**|1129|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### P 5.7.3.8 Autoriser arrêt rapide dans toutes les sources de commande

Autoriser l’arrêt rapide dans toutes les sources de commande, y compris la commande locale.

|**Valeur par défaut :**<br>0 (désactivé)<br>**Type de paramètre :**<br>Sélection|
|---|

<span id="page-181"></span>

|**Numéro de**|213|**Unité :**|–|
|---|---|---|---|
|**paramètre :**||||
|**Type de données :**|BOOL|**Type d’accès :**|Lecture/écriture|
|oici les sélections pou<br>**Numéro de**<br>**sélection**|r le paramètre.<br>**Nom de la sélection**|**Description de la sélection**||
|0|Désactivé|Désactive la fonction.||
|1|Activée|Active cette fonction.||
|.6.8.5**Freinage C**<br>**5.7.4.1 Freinage C**<br>ctive le freinage CA.<br>**Valeur par défaut :**|**A (indice de menu 5.7.4)**<br>**A**<br>Faux|**Type de paramètre :**|Sélection|
|**Numéro de**<br>**paramètre :**|4026|**Unité :**|–|
|**Type de données :**|BOOL|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

## 6.6.8.5 Freinage CA (indice de menu 5.7.4)

### P 5.7.4.1 Freinage CA

Active le freinage CA.

![](../../_img/p0181-07.png){width=362px}

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Désactivé|Désactive la fonction.|
|1|Activée|Active cette fonction.|

### P 5.7.4.2 Contrôleur Kp de la tension de freinage CA

Configurer la mise à l’échelle du gain proportionnel du contrôleur de freinage CA.

|**Valeur par défaut :**|100|**Type de paramètre :**|Plage (0 à 500)|
|---|---|---|---|
|**Numéro de**|4027|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### P 5.7.4.3 Contrôleur Ti de la tension de freinage CA

Configurer la mise à l’échelle du temps d’intégration du contrôleur de freinage CA.

|**Valeur par défaut :**|100|**Type de paramètre :**|Plage (0 à 500)|
|---|---|---|---|
|**Numéro de**|4028|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### P 5.7.4.4 Courant de freinage CA

Configurer le courant maximal autorisé pour le moteur en % du courant nominal du moteur à l’activation du freinage CA.

|**Valeur par défaut :**<br>100|**Type de paramètre :**|Plage (0 à 150)|
|---|---|---|

<span id="page-182"></span>

|**Numéro de**|4057|**Unité :**|%|
|---|---|---|---|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|
