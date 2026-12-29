# 6.6.7 Réglages de démarrage (indice de menu 5.6)

## 6.6.7.1 Vue d’ensemble des réglages de démarrage

L’application logicielle permet de configurer un démarrage CC avant d’entrer dans le contrôle moteur normal, à des fins de préchauffage du moteur, de prémagnétisation, de maintien CC ou de retard du démarrage.

<span id="page-173"></span>

![](../../_img/p0173-02.png){width=682px}

**Illustration 61: Démarrage du moteur à induction à partir de la vitesse nulle avec démarrage CC et démarrage à vitesse nulle Temps > 0**

Le démarrage CC est configuré à l’aide de 3 paramètres : 5.6.2.3 DC Start Current %, 5.6.2.1 DC Start Timeet 5.6.2.2 DC Start Rise Time.

Par défaut, le démarrage CC est désactivé en réglant le paramètre 5.6.2.1 DC Start Time sur 0. L’illustration suivante montre un exemple de démarrage d’une induction à vitesse nulle.

Le démarrage CC est également utilisé comme retard du démarrage en réglant le paramètre 5.6.2.1 DC Start Time sur le temps de retard souhaité et le paramètre 5.6.2.3 DC Start Current % sur 0.

Le démarrage CC est appliqué seulement au démarrage à la vitesse nulle ou lorsque le paramètre 5.6.1.2 Enable Flying Start est réglé sur 0 [Disable] et qu’aucune FCEM du moteur n’est détectée.

### Réglages de démarrage de la commande du moteur synchrone

Le démarrage CC est également possible à partir de la vitesse nulle avec la commande de moteur synchrone.

L’illustration suivante montre un exemple de vitesse nulle avec démarrage CC et traitement de la position initiale comme détection de l’angle du rotor. Pour régler le traitement de la position initiale sur la détection d’angle du rotor, régler le paramètre 5.6.3.1 Sync. Motor Start Mode sur 0 [Rotor angle detection].

<span id="page-174"></span>

![](../../_img/p0174-04.png){width=451px}

**Illustration 62: Démarrage du moteur synchrone à partir de la vitesse nulle avec démarrage CC**

Comme alternative à la détection d’angle du rotor pour un moteur synchrone, il est possible de définir le traitement de la position initiale comme stationnement de l’angle du rotor en définissant le paramètre 5.6.3.1 Sync. Motor Start Mode sur 1 [Rotor angle parking]. Cette option force l’arbre moteur à se déplacer vers une position fixe définie par le paramètre 5.6.3.5 Sync. Motor Parking Angle Reference, avant la libération de la rampe.

Le démarrage du moteur synchrone à partir de la vitesse nulle avec démarrage CC et stationnement est représenté sur l’illustration suivante.

![](../../_img/p0174-08.png){width=440px}

**Illustration 63: Démarrage du moteur synchrone à partir de la vitesse nulle avec démarrage CC et stationnement**

## 6.6.7.2 Réglages généraux (indice de menu 5.6.1)

### P 5.6.1.1 Temporisation de magnétisation

Configurer un délai pour magnétiser le moteur ou synchroniser des moteurs parallèles avant de lancer le mouvement. Configurer sur -1 pour le calcul automatique.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>-1</td><td><strong>Type de paramètre :</strong></td><td>Plage (-1 à 10000)</td></tr>
</table>
</div>

<span id="page-175"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Numéro de paramètre :</strong></td><td>2328</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.6.1.2 Démarrage à la volée

Permet un démarrage à la volée. Le variateur détecte sa vitesse actuelle au moment où le signal de démarrage est donné et commence à accélérer jusqu’à la référence donnée.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Faux</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>4025</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>BOOL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

![](../../_img/p0175-06.png){width=362px}

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Désactivé</td><td>Désactive la fonction.</td></tr>
<tr><td>1</td><td>Activée</td><td>Active cette fonction.</td></tr>
</table>
</div>

### P 5.6.1.5 Entrée validation marche

Sélectionner une entrée permettant au variateur de fonctionner.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>103</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.6.1.8 Entrée autorisation démarrage avant

Sélectionner l’entrée digitale pour la commande d’autorisation du démarrage avec une référence positive. Si ce paramètre n’est pas actif, le variateur s’arrête tant que la référence est positive.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1601</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.6.1.9 Entrée autorisation démarrage inversé

Sélectionner l’entrée digitale pour la commande d’autorisation du démarrage avec une référence négative. Si ce paramètre n’est pas actif, le variateur est arrêté alors que la référence est négative.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1602</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

<span id="page-176"></span>

## 6.6.7.3 Démarrage CC (indice de menu 5.6.2)

### P 5.6.2.1 Temporisation de démarrage CC

Configurer la durée de l’injection de courant au démarrage CC.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 10000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2264</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.6.2.2 Temps de montée en courant du démarrage CC

Configurer le temps nécessaire pour faire passer le courant de 0 au niveau d’injection spécifié.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 100)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2265</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.6.2.3 Courant de démarrage CC

Configurer le courant continu en % du courant nominal du moteur. Ce courant est injecté pendant la temporisation du démarrage CC.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 1000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2263</td><td><strong>Unité :</strong></td><td>%</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

## 6.6.7.4 Démarrage du moteur synchrone (indice de menu 5.6.3)

### P 5.6.3.1 Mode de démarrage du moteur synchrone

Configurer le traitement de la position initiale du moteur synchrone.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1 (Détection angle du rotor)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2322</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Désactivé</td><td>Le variateur n’essayera pas d’obtenir l’angle de moteur.</td></tr>
<tr><td>1</td><td>Détection angle du rotor</td><td>Le variateur forcera le moteur à se positionner à l’angle défini comme angle de parking du moteur.</td></tr>
<tr><td>2</td><td>Angle de parking du rotor</td><td>Le variateur forcera le moteur à se positionner à l’angle défini comme angle de parking du moteur.</td></tr>
</table>
</div>

### P 5.6.3.2 Courant de détection moteur synchrone

Configurer le courant de détection d’angle du rotor en % du courant nominal du moteur.

<span id="page-177"></span>

|**Valeur par défaut :**|150|**Type de paramètre :**|Plage (0 à 200)|
|---|---|---|---|
|**Numéro de**<br>**paramètre :**|2323|**Unité :**|%|
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|
|**P 5.6.3.3 Temps de**<br>Configurer la durée de<br>**Valeur par défaut :**|**parking moteur synchro.**<br>parking du rotor.<br>3|**Type de paramètre :**|Plage (0 à 10000)|
|**Numéro de**<br>**paramètre :**|2324|**Unité :**|s|
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|
|**P 5.6.3.4 Courant d**<br>Configurer le courant<br>**Valeur par défaut :**|**e parking moteur synchro.**<br>de parking de l’angle du rotor en % du<br>100|courant nominal du moteur.<br>**Type de paramètre :**|Plage (0 à 1000)|
|**Numéro de**<br>**paramètre :**|2325|**Unité :**|%|
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|
|**P 5.6.3.5 Angle de p**<br>Configurer l’angle de|**arking du moteur synchro.**<br>parking électrique du rotor.|||
|**Valeur par défaut :**|–|**Type de paramètre :**|Plage (0 à 360)|
|**Numéro de**<br>**paramètre :**|2326|**Unité :**|°|
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|
