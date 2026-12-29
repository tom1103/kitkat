# 6.20.2 20-0* Retour

Ce groupe de paramètres permet de configurer le signal de retour du contrôleur de boucle fermée du PID du variateur. Que le variateur se trouve en mode boucle fermée ou boucle ouverte, les signaux de retour peuvent également être affichés sur le variateur, utilisés pour contrôler une sortie analogique du variateur et transmis sur plusieurs protocoles de communication série.

![](../../_img/p0439-03.png){width=682px}

**Illustration 79: Schéma fonctionnel illustrant le traitement du signal de retour**

### 20-00 Source retour 1

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[2] Entrée ANA 54</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

**REMARQUE**

Si le signal de retour n’est pas utilisé, régler sa source sur [0] Pas de fonction. Le paramètre 20-20 Fonction de retour détermine comment le contrôleur du PID utilise les 3 retours possibles.

Il est possible d’utiliser jusqu’à trois signaux de retour différents pour fournir le signal au contrôleur du PID du variateur. Ce paramètre définit l’entrée à utiliser comme source du premier signal de retour. Les entrées analogiques X30/11 et X30/12 font référence aux entrées du VLT® General Purpose I/O MCB 101.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Pas de fonction</td><td>Utiliser cette sélection si le retour n’est pas utilisé.</td></tr>
<tr><td>[1]</td><td>Entrée ANA 53</td><td></td></tr>
<tr><td>[2]*</td><td>Entrée ANA 54</td><td></td></tr>
<tr><td>[3]</td><td>Entrée impulsions 29</td><td></td></tr>
<tr><td>[4]</td><td>Entrée impulsions 33</td><td></td></tr>
</table>
</div>

![](../../_img/p0439-11.png){width=720px}

<span id="page-440"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[7]</td><td>Entrée ANA X30/11</td><td></td></tr>
<tr><td>[8]</td><td>Entrée ANA X30/12</td><td></td></tr>
<tr><td>[9]</td><td>Entrée ANA X42/1</td><td></td></tr>
<tr><td>[10]</td><td>Entrée ANA X42/3</td><td></td></tr>
<tr><td>[11]</td><td>Entrée ANA X42/5</td><td></td></tr>
<tr><td>[15]</td><td>Entrée ANA X48/2</td><td></td></tr>
<tr><td>[16]</td><td>Entrée ANA X49/1</td><td></td></tr>
<tr><td>[17]</td><td>Entrée ANA X49/3</td><td></td></tr>
<tr><td>[18]</td><td>Entrée ANA X49/5</td><td></td></tr>
<tr><td>[19]</td><td>Pressure 3</td><td></td></tr>
<tr><td>[20]</td><td>Pressure 4</td><td></td></tr>
<tr><td>[21]</td><td>Pressure 1</td><td></td></tr>
<tr><td>[22]</td><td>Pressure 2</td><td></td></tr>
<tr><td>[99]</td><td>Normal feedback</td><td></td></tr>
<tr><td>[100]</td><td>Retour du bus 1</td><td></td></tr>
<tr><td>[101]</td><td>Retour du bus 2</td><td></td></tr>
<tr><td>[102]</td><td>Retour bus 3</td><td></td></tr>
<tr><td>[104]</td><td>Sensorless flow</td><td>Nécessite une configuration à l’aide du VLT® Motion Control Tool MCT 10 avec module sans capteur.</td></tr>
<tr><td>[105]</td><td>Sensorless pressure</td><td>Nécessite une configuration à l’aide du VLT® Motion Control Tool MCT 10 avec module sans capteur.</td></tr>
<tr><td>[110]</td><td>Air Pres. to Flow</td><td></td></tr>
</table>
</div>

### 20-01 Conversion retour 1

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Linéaire</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Ce paramètre permet d’appliquer une fonction de conversion à Retour 1.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Linéaire</td><td>Pas d’effet sur le signal de retour.</td></tr>
<tr><td>[1]</td><td>Racine carrée</td><td>Généralement utilisée lorsqu’un capteur de pression fournit un signal de retour de débit.</td></tr>
</table>
</div>

<span id="page-441"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[2]|Pression à température|Utilisée dans les applications de compresseurs pour fournir un<br>signal de retour de température via un capteur de pression. La<br>température du réfrigérant est calculée à l’aide de la formule<br>suivante :|
|||où A1, A2 et A3 sont des constantes spécifiques au réfrigérant.<br>Sélectionner le réfrigérant auparamètre 20-30 Agent réfrigérant.<br>Lesparamètres 20-21 Consigne 1à20-23 Consigne 3permettent<br>de saisir les valeurs A1, A2 et A3 pour un réfrigérant non répertorié<br>dans leparamètre 20-30 Agent réfrigérant.|
|[3]|Pression en débit|Utilisée dans les applications où le débit d’air dans un conduit doit<br>être contrôlé. Le signal de retour est représenté par une mesure de<br>pression dynamique (tube de Pitot).|
|||Voir également lesparamètres 20-34 Surface conduit 1 [m2]à<br>20-38 Facteur densité air [%]pour le réglage de la surface de<br>conduit et de la densité d’air.|
|[4]|Vitesse en débit|Utilisée dans les applications où le débit d’air dans un conduit doit<br>être contrôlé. Le signal de retour est représenté par une mesure de<br>la vitesse de l’air.<br>Débit = surface de conduit x vitesse d’air<br>Voir également leparamètre 20-34 Surface conduit 1 [m2]au<br>paramètre 20-37 Surface conduit 2 [in2]pour le réglage de la<br>surface de conduit.|
|20-02 Unité source|retour 1||
|Valeur par défaut :|–|Type de paramètre :<br>Option|
|Process :|Tous les process|Indice de conversion :<br>–|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :<br>Vrai|

**REMARQUE**

Ce paramètre n’est disponible qu’en cas d’utilisation de la conversion du retour Pression à température. Si l’option [0] Linéaire est sélectionnée au paramètre 20-01 Conversion retour 1, le réglage d’une option quelconque au paramètre 20-02 Unité source retour 1 n’a pas d’importance, puisque la conversion est de 1 à 1.

Ce paramètre détermine l’unité utilisée pour cette source du retour avant application de la conversion du signal de retour du paramètre 20-01 Conversion retour 1. Cette unité n’est pas utilisée par le contrôleur du PID.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Aucun</td><td></td></tr>
<tr><td>[1]</td><td>%</td><td></td></tr>
<tr><td>[5]</td><td>PPM</td><td></td></tr>
</table>
</div>

![](../../_img/p0441-06.png){width=720px}

<span id="page-442"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[10]</td><td>1/min</td><td></td></tr>
<tr><td>[11]</td><td>tr/min</td><td></td></tr>
<tr><td>[12]</td><td>Imp/s</td><td></td></tr>
<tr><td>[20]</td><td>l/s</td><td></td></tr>
<tr><td>[21]</td><td>l/min</td><td></td></tr>
<tr><td>[22]</td><td>l/h</td><td></td></tr>
<tr><td>[23]</td><td>m<sup>3</sup>/s</td><td></td></tr>
<tr><td>[24]</td><td>m<sup>3</sup>/min</td><td></td></tr>
<tr><td>[25]</td><td>m<sup>3</sup>/h</td><td></td></tr>
<tr><td>[30]</td><td>kg/s</td><td></td></tr>
<tr><td>[31]</td><td>kg/min</td><td></td></tr>
<tr><td>[32]</td><td>kg/h</td><td></td></tr>
<tr><td>[33]</td><td>t/min</td><td></td></tr>
<tr><td>[34]</td><td>t/h</td><td></td></tr>
<tr><td>[40]</td><td>m/s</td><td></td></tr>
<tr><td>[41]</td><td>m/min</td><td></td></tr>
<tr><td>[45]</td><td>m</td><td></td></tr>
<tr><td>[60]</td><td>°C</td><td></td></tr>
<tr><td>[70]</td><td>mbar</td><td></td></tr>
<tr><td>[71]</td><td>bar</td><td></td></tr>
<tr><td>[72]</td><td>Pa</td><td></td></tr>
<tr><td>[73]</td><td>kPa</td><td></td></tr>
<tr><td>[74]</td><td>m WG</td><td></td></tr>
<tr><td>[75]</td><td>mm Hg</td><td></td></tr>
<tr><td>[80]</td><td>kW</td><td></td></tr>
<tr><td>[120]</td><td>GPM</td><td></td></tr>
<tr><td>[121]</td><td>gal/s</td><td></td></tr>
<tr><td>[122]</td><td>gal/min</td><td></td></tr>
<tr><td>[123]</td><td>gal/h</td><td></td></tr>
<tr><td>[124]</td><td>CFM</td><td></td></tr>
<tr><td>[125]</td><td>ft<sup>3</sup>/s</td><td></td></tr>
<tr><td>[126]</td><td>ft<sup>3</sup>/min</td><td></td></tr>
<tr><td>[127]</td><td>ft<sup>3</sup>/h</td><td></td></tr>
<tr><td>[130]</td><td>lb/s</td><td></td></tr>
<tr><td>[131]</td><td>lb/min</td><td></td></tr>
<tr><td>[132]</td><td>lb/h</td><td></td></tr>
</table>
</div>

![](../../_img/p0442-02.png){width=701px}

<span id="page-443"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[140]</td><td>pi/s</td><td></td></tr>
<tr><td>[141]</td><td>pi/min</td><td></td></tr>
<tr><td>[145]</td><td>pi</td><td></td></tr>
<tr><td>[160]</td><td>°F</td><td></td></tr>
<tr><td>[170]</td><td>psi</td><td></td></tr>
<tr><td>[171]</td><td>lb/po<sup>2</sup></td><td></td></tr>
<tr><td>[172]</td><td>po WG</td><td></td></tr>
<tr><td>[173]</td><td>pi WG</td><td></td></tr>
<tr><td>[174]</td><td>po Hg</td><td></td></tr>
<tr><td>[180]</td><td>CV</td><td></td></tr>
</table>
</div>

### 20-03 Source retour 2

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Pas de fonction</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

**REMARQUE**

Si le signal de retour n’est pas utilisé, régler sa source sur [0] Pas de fonction. Le paramètre 20-20 Fonction de retour détermine comment le contrôleur du PID utilise les 3 retours possibles.

Il est possible d’utiliser jusqu’à trois signaux de retour différents pour fournir le signal au contrôleur du PID du variateur. Ce paramètre définit l’entrée à utiliser comme source du deuxième signal de retour. Les entrées analogiques X30/11 et X30/12 font référence aux entrées du VLT® General Purpose I/O MCB 101.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Pas de fonction</td><td>Utiliser cette sélection si le retour n’est pas utilisé.</td></tr>
<tr><td>[1]</td><td>Entrée ANA 53</td><td></td></tr>
<tr><td>[2]</td><td>Entrée ANA 54</td><td></td></tr>
<tr><td>[3]</td><td>Entrée impulsions 29</td><td></td></tr>
<tr><td>[4]</td><td>Entrée impulsions 33</td><td></td></tr>
<tr><td>[7]</td><td>Entrée ANA X30/11</td><td></td></tr>
<tr><td>[8]</td><td>Entrée ANA X30/12</td><td></td></tr>
<tr><td>[9]</td><td>Entrée ANA X42/1</td><td></td></tr>
<tr><td>[10]</td><td>Entrée ANA X42/3</td><td></td></tr>
<tr><td>[11]</td><td>Entrée ANA X42/5</td><td></td></tr>
<tr><td>[15]</td><td>Entrée ANA X48/2</td><td></td></tr>
<tr><td>[16]</td><td>Entrée ANA X49/1</td><td></td></tr>
<tr><td>[17]</td><td>Entrée ANA X49/3</td><td></td></tr>
</table>
</div>

![](../../_img/p0443-08.png){width=720px}

<span id="page-444"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[18]</td><td>Entrée ANA X49/5</td><td></td></tr>
<tr><td>[19]</td><td>Pressure 3</td><td></td></tr>
<tr><td>[20]</td><td>Pressure 4</td><td></td></tr>
<tr><td>[21]</td><td>Pressure 1</td><td></td></tr>
<tr><td>[22]</td><td>Pressure 2</td><td></td></tr>
<tr><td>[99]</td><td>Normal feedback</td><td></td></tr>
<tr><td>[100]</td><td>Retour du bus 1</td><td></td></tr>
<tr><td>[101]</td><td>Retour du bus 2</td><td></td></tr>
<tr><td>[102]</td><td>Retour bus 3</td><td></td></tr>
<tr><td>[104]</td><td>Sensorless flow</td><td>Nécessite une configuration à l’aide du VLT® Motion Control Tool MCT 10 avec module sans capteur.</td></tr>
<tr><td>[105]</td><td>Sensorless pressure</td><td>Nécessite une configuration à l’aide du VLT® Motion Control Tool MCT 10 avec module sans capteur.</td></tr>
<tr><td>[110]</td><td>Air Pres. to Flow</td><td></td></tr>
</table>
</div>

### 20-04 Conversion retour 2

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Linéaire</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Ce paramètre permet d’appliquer une fonction de conversion au retour 2.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Linéaire</td><td>Pas d’effet sur le signal de retour.</td></tr>
<tr><td>[1]</td><td>Racine carrée</td><td>Généralement utilisée lorsqu’un capteur de pression fournit un signal de retour de débit.</td></tr>
<tr><td>[2]</td><td>Pression à température</td><td>Utilisée dans les applications de compresseurs pour fournir un signal de retour de température via un capteur de pression. La température du réfrigérant est calculée à l’aide de la formule suivante :<br>où A1, A2 et A3 sont des constantes spécifiques au réfrigérant. Sélectionner le réfrigérant au paramètre 20-30 Agent réfrigérant. Les paramètres 20-21 Consigne 1 à 20-23 Consigne 3 permettent de saisir les valeurs A1, A2 et A3 pour un réfrigérant non répertorié dans le paramètre 20-30 Agent réfrigérant.</td></tr>
</table>
</div>

<span id="page-445"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[3]</td><td>Pression en débit</td><td>Utilisée dans les applications où le débit d’air dans un conduit doit être contrôlé. Le signal de retour est représenté par une mesure de pression dynamique (tube de Pitot).<br>Voir également les paramètres 20-34 Surface conduit 1 [m2] à 20-38 Facteur densité air [%] pour le réglage de la surface de conduit et de la densité d’air.</td></tr>
<tr><td>[4]</td><td>Vitesse en débit</td><td>Utilisée dans les applications où le débit d’air dans un conduit doit être contrôlé. Le signal de retour est représenté par une mesure de la vitesse de l’air.<br>Débit = surface de conduit x vitesse d’air<br>Voir également le paramètre 20-34 Surface conduit 1 [m2] au paramètre 20-37 Surface conduit 2 [in2] pour le réglage de la surface de conduit.</td></tr>
</table>
</div>

### 20-05 Unité source retour 2

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>–</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

**REMARQUE**

Ce paramètre n’est disponible qu’en cas d’utilisation de la conversion du retour Pression à température. Si l’option [0] Linéaire est sélectionnée au paramètre 20-04 Conversion retour 2, le réglage d’une option quelconque dans le paramètre 20-05 Unité source retour 2 n’a pas d’importance, puisque la conversion est de 1 à 1.

Ce paramètre détermine l’unité utilisée pour cette source du retour avant application de la conversion du signal de retour du paramètre 20-04 Conversion retour 2. Cette unité n’est pas utilisée par le contrôleur du PID.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Aucun</td><td></td></tr>
<tr><td>[1]</td><td>%</td><td></td></tr>
<tr><td>[5]</td><td>PPM</td><td></td></tr>
<tr><td>[10]</td><td>1/min</td><td></td></tr>
<tr><td>[11]</td><td>tr/min</td><td></td></tr>
<tr><td>[12]</td><td>Imp/s</td><td></td></tr>
<tr><td>[20]</td><td>l/s</td><td></td></tr>
<tr><td>[21]</td><td>l/min</td><td></td></tr>
<tr><td>[22]</td><td>l/h</td><td></td></tr>
<tr><td>[23]</td><td>m<sup>3</sup>/s</td><td></td></tr>
<tr><td>[24]</td><td>m<sup>3</sup>/min</td><td></td></tr>
</table>
</div>

![](../../_img/p0445-08.png){width=720px}

<span id="page-446"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[25]</td><td>m<sup>3</sup>/h</td><td></td></tr>
<tr><td>[30]</td><td>kg/s</td><td></td></tr>
<tr><td>[31]</td><td>kg/min</td><td></td></tr>
<tr><td>[32]</td><td>kg/h</td><td></td></tr>
<tr><td>[33]</td><td>t/min</td><td></td></tr>
<tr><td>[34]</td><td>t/h</td><td></td></tr>
<tr><td>[40]</td><td>m/s</td><td></td></tr>
<tr><td>[41]</td><td>m/min</td><td></td></tr>
<tr><td>[45]</td><td>m</td><td></td></tr>
<tr><td>[60]</td><td>°C</td><td></td></tr>
<tr><td>[70]</td><td>mbar</td><td></td></tr>
<tr><td>[71]</td><td>bar</td><td></td></tr>
<tr><td>[72]</td><td>Pa</td><td></td></tr>
<tr><td>[73]</td><td>kPa</td><td></td></tr>
<tr><td>[74]</td><td>m WG</td><td></td></tr>
<tr><td>[75]</td><td>mm Hg</td><td></td></tr>
<tr><td>[80]</td><td>kW</td><td></td></tr>
<tr><td>[120]</td><td>GPM</td><td></td></tr>
<tr><td>[121]</td><td>gal/s</td><td></td></tr>
<tr><td>[122]</td><td>gal/min</td><td></td></tr>
<tr><td>[123]</td><td>gal/h</td><td></td></tr>
<tr><td>[124]</td><td>CFM</td><td></td></tr>
<tr><td>[125]</td><td>ft<sup>3</sup>/s</td><td></td></tr>
<tr><td>[126]</td><td>ft<sup>3</sup>/min</td><td></td></tr>
<tr><td>[127]</td><td>ft<sup>3</sup>/h</td><td></td></tr>
<tr><td>[130]</td><td>lb/s</td><td></td></tr>
<tr><td>[131]</td><td>lb/min</td><td></td></tr>
<tr><td>[132]</td><td>lb/h</td><td></td></tr>
<tr><td>[140]</td><td>pi/s</td><td></td></tr>
<tr><td>[141]</td><td>pi/min</td><td></td></tr>
<tr><td>[145]</td><td>pi</td><td></td></tr>
<tr><td>[160]</td><td>°F</td><td></td></tr>
<tr><td>[170]</td><td>psi</td><td></td></tr>
<tr><td>[171]</td><td>lb/po<sup>2</sup></td><td></td></tr>
<tr><td>[172]</td><td>po WG</td><td></td></tr>
<tr><td>[173]</td><td>pi WG</td><td></td></tr>
</table>
</div>

![](../../_img/p0446-02.png){width=701px}

<span id="page-447"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[174]</td><td>po Hg</td><td></td></tr>
<tr><td>[180]</td><td>CV</td><td></td></tr>
</table>
</div>

### 20-06 Source retour 3

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Pas de fonction</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

**REMARQUE**

Si le signal de retour n’est pas utilisé, régler sa source sur [0] Pas de fonction. Le paramètre 20-20 Fonction de retour détermine comment le contrôleur du PID utilise les 3 retours possibles.

Il est possible d’utiliser jusqu’à trois signaux de retour différents pour fournir le signal au contrôleur du PID du variateur. Ce paramètre définit l’entrée à utiliser comme source du troisième signal de retour. Les entrées analogiques X30/11 et X30/12 font référence aux entrées du VLT® General Purpose I/O MCB 101.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Pas de fonction</td><td>Utiliser cette sélection si le retour n’est pas utilisé.</td></tr>
<tr><td>[1]</td><td>Entrée ANA 53</td><td></td></tr>
<tr><td>[2]</td><td>Entrée ANA 54</td><td></td></tr>
<tr><td>[3]</td><td>Entrée impulsions 29</td><td></td></tr>
<tr><td>[4]</td><td>Entrée impulsions 33</td><td></td></tr>
<tr><td>[7]</td><td>Entrée ANA X30/11</td><td></td></tr>
<tr><td>[8]</td><td>Entrée ANA X30/12</td><td></td></tr>
<tr><td>[9]</td><td>Entrée ANA X42/1</td><td></td></tr>
<tr><td>[10]</td><td>Entrée ANA X42/3</td><td></td></tr>
<tr><td>[11]</td><td>Entrée ANA X42/5</td><td></td></tr>
<tr><td>[15]</td><td>Entrée ANA X48/2</td><td></td></tr>
<tr><td>[16]</td><td>Entrée ANA X49/1</td><td></td></tr>
<tr><td>[17]</td><td>Entrée ANA X49/3</td><td></td></tr>
<tr><td>[18]</td><td>Entrée ANA X49/5</td><td></td></tr>
<tr><td>[19]</td><td>Pressure 3</td><td></td></tr>
<tr><td>[20]</td><td>Pressure 4</td><td></td></tr>
<tr><td>[21]</td><td>Pressure 1</td><td></td></tr>
<tr><td>[22]</td><td>Pressure 2</td><td></td></tr>
<tr><td>[99]</td><td>Normal feedback</td><td></td></tr>
<tr><td>[100]</td><td>Retour du bus 1</td><td></td></tr>
<tr><td>[101]</td><td>Retour du bus 2</td><td></td></tr>
</table>
</div>

![](../../_img/p0447-08.png){width=720px}

<span id="page-448"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[102]</td><td>Retour bus 3</td><td></td></tr>
<tr><td>[104]</td><td>Sensorless flow</td><td>Nécessite une configuration à l’aide du VLT® Motion Control Tool MCT 10 avec module sans capteur.</td></tr>
<tr><td>[105]</td><td>Sensorless pressure</td><td>Nécessite une configuration à l’aide du VLT® Motion Control Tool MCT 10 avec module sans capteur.</td></tr>
<tr><td>[110]</td><td>Air Pres. to Flow</td><td></td></tr>
</table>
</div>

20-07 Conversion retour 3

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Linéaire</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Ce paramètre permet d’appliquer une fonction de conversion au retour 3.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Linéaire</td><td>Pas d’effet sur le signal de retour.</td></tr>
<tr><td>[1]</td><td>Racine carrée</td><td>Généralement utilisée lorsqu’un capteur de pression fournit un signal de retour de débit.</td></tr>
<tr><td>[2]</td><td>Pression à température</td><td>Utilisée dans les applications de compresseurs pour fournir un signal de retour de température via un capteur de pression. La température du réfrigérant est calculée à l’aide de la formule suivante :<br>où A1, A2 et A3 sont des constantes spécifiques au réfrigérant. Sélectionner le réfrigérant au paramètre 20-30 Agent réfrigérant. Les paramètres 20-21 Consigne 1 à 20-23 Consigne 3 permettent de saisir les valeurs A1, A2 et A3 pour un réfrigérant non répertorié dans le paramètre 20-30 Agent réfrigérant.</td></tr>
</table>
</div>

<span id="page-449"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[3]</td><td>Pression en débit</td><td>Utilisée dans les applications où le débit d’air dans un conduit doit être contrôlé. Le signal de retour est représenté par une mesure de pression dynamique (tube de Pitot).<br>Voir également les paramètres 20-34 Surface conduit 1 [m2] à 20-38 Facteur densité air [%] pour le réglage de la surface de conduit et de la densité d’air.</td></tr>
<tr><td>[4]</td><td>Vitesse en débit</td><td>Utilisée dans les applications où le débit d’air dans un conduit doit être contrôlé. Le signal de retour est représenté par une mesure de la vitesse de l’air.<br>Débit = surface de conduit x vitesse d’air<br>Voir également le paramètre 20-34 Surface conduit 1 [m2] au paramètre 20-37 Surface conduit 2 [in2] pour le réglage de la surface de conduit.</td></tr>
</table>
</div>

### 20-08 Unité source retour 3

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>–</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

**REMARQUE**

Ce paramètre n’est disponible qu’en cas d’utilisation de la conversion du retour Pression à température. Si l’option [0] Linéaire est sélectionnée au paramètre 20-07 Conversion retour 3, le réglage d’une option quelconque au paramètre 20-08 Unité source retour 3 n’a pas d’importance, puisque le rapport de conversion est 1:1.

Ce paramètre détermine l’unité utilisée pour cette source du retour avant application de la conversion du signal de retour du paramètre 20-07 Conversion retour 3. Cette unité n’est pas utilisée par le contrôleur du PID.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Aucun</td><td></td></tr>
<tr><td>[1]</td><td>%</td><td></td></tr>
<tr><td>[5]</td><td>PPM</td><td></td></tr>
<tr><td>[10]</td><td>1/min</td><td></td></tr>
<tr><td>[11]</td><td>tr/min</td><td></td></tr>
<tr><td>[12]</td><td>Imp/s</td><td></td></tr>
<tr><td>[20]</td><td>l/s</td><td></td></tr>
<tr><td>[21]</td><td>l/min</td><td></td></tr>
<tr><td>[22]</td><td>l/h</td><td></td></tr>
<tr><td>[23]</td><td>m<sup>3</sup>/s</td><td></td></tr>
<tr><td>[24]</td><td>m<sup>3</sup>/min</td><td></td></tr>
</table>
</div>

![](../../_img/p0449-08.png){width=720px}

<span id="page-450"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[25]</td><td>m<sup>3</sup>/h</td><td></td></tr>
<tr><td>[30]</td><td>kg/s</td><td></td></tr>
<tr><td>[31]</td><td>kg/min</td><td></td></tr>
<tr><td>[32]</td><td>kg/h</td><td></td></tr>
<tr><td>[33]</td><td>t/min</td><td></td></tr>
<tr><td>[34]</td><td>t/h</td><td></td></tr>
<tr><td>[40]</td><td>m/s</td><td></td></tr>
<tr><td>[41]</td><td>m/min</td><td></td></tr>
<tr><td>[45]</td><td>m</td><td></td></tr>
<tr><td>[60]</td><td>°C</td><td></td></tr>
<tr><td>[70]</td><td>mbar</td><td></td></tr>
<tr><td>[71]</td><td>bar</td><td></td></tr>
<tr><td>[72]</td><td>Pa</td><td></td></tr>
<tr><td>[73]</td><td>kPa</td><td></td></tr>
<tr><td>[74]</td><td>m WG</td><td></td></tr>
<tr><td>[75]</td><td>mm Hg</td><td></td></tr>
<tr><td>[80]</td><td>kW</td><td></td></tr>
<tr><td>[120]</td><td>GPM</td><td></td></tr>
<tr><td>[121]</td><td>gal/s</td><td></td></tr>
<tr><td>[122]</td><td>gal/min</td><td></td></tr>
<tr><td>[123]</td><td>gal/h</td><td></td></tr>
<tr><td>[124]</td><td>CFM</td><td></td></tr>
<tr><td>[125]</td><td>ft<sup>3</sup>/s</td><td></td></tr>
<tr><td>[126]</td><td>ft<sup>3</sup>/min</td><td></td></tr>
<tr><td>[127]</td><td>ft<sup>3</sup>/h</td><td></td></tr>
<tr><td>[130]</td><td>lb/s</td><td></td></tr>
<tr><td>[131]</td><td>lb/min</td><td></td></tr>
<tr><td>[132]</td><td>lb/h</td><td></td></tr>
<tr><td>[140]</td><td>pi/s</td><td></td></tr>
<tr><td>[141]</td><td>pi/min</td><td></td></tr>
<tr><td>[145]</td><td>pi</td><td></td></tr>
<tr><td>[160]</td><td>°F</td><td></td></tr>
<tr><td>[170]</td><td>psi</td><td></td></tr>
<tr><td>[171]</td><td>lb/po<sup>2</sup></td><td></td></tr>
<tr><td>[172]</td><td>po WG</td><td></td></tr>
<tr><td>[173]</td><td>pi WG</td><td></td></tr>
</table>
</div>

![](../../_img/p0450-02.png){width=701px}

<span id="page-451"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[174]</td><td>po Hg</td><td></td></tr>
<tr><td>[180]</td><td>CV</td><td></td></tr>
</table>
</div>

### 20-12 Unité référence/retour

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>–</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre détermine l’unité utilisée pour les références et le retour en fonctionnement en boucle fermée.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Aucun</td><td></td></tr>
<tr><td>[1]</td><td>%</td><td></td></tr>
<tr><td>[5]</td><td>PPM</td><td></td></tr>
<tr><td>[10]</td><td>1/min</td><td></td></tr>
<tr><td>[11]</td><td>tr/min</td><td></td></tr>
<tr><td>[12]</td><td>Imp/s</td><td></td></tr>
<tr><td>[20]</td><td>l/s</td><td></td></tr>
<tr><td>[21]</td><td>l/min</td><td></td></tr>
<tr><td>[22]</td><td>l/h</td><td></td></tr>
<tr><td>[23]</td><td>m<sup>3</sup>/s</td><td></td></tr>
<tr><td>[24]</td><td>m<sup>3</sup>/min</td><td></td></tr>
<tr><td>[25]</td><td>m<sup>3</sup>/h</td><td></td></tr>
<tr><td>[30]</td><td>kg/s</td><td></td></tr>
<tr><td>[31]</td><td>kg/min</td><td></td></tr>
<tr><td>[32]</td><td>kg/h</td><td></td></tr>
<tr><td>[33]</td><td>t/min</td><td></td></tr>
<tr><td>[34]</td><td>t/h</td><td></td></tr>
<tr><td>[40]</td><td>m/s</td><td></td></tr>
<tr><td>[41]</td><td>m/min</td><td></td></tr>
<tr><td>[45]</td><td>m</td><td></td></tr>
<tr><td>[60]</td><td>°C</td><td></td></tr>
<tr><td>[70]</td><td>mbar</td><td></td></tr>
<tr><td>[71]</td><td>bar</td><td></td></tr>
<tr><td>[72]</td><td>Pa</td><td></td></tr>
<tr><td>[73]</td><td>kPa</td><td></td></tr>
<tr><td>[74]</td><td>m WG</td><td></td></tr>
</table>
</div>

![](../../_img/p0451-06.png){width=720px}

<span id="page-452"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[75]</td><td>mm Hg</td><td></td></tr>
<tr><td>[80]</td><td>kW</td><td></td></tr>
<tr><td>[120]</td><td>GPM</td><td></td></tr>
<tr><td>[121]</td><td>gal/s</td><td></td></tr>
<tr><td>[122]</td><td>gal/min</td><td></td></tr>
<tr><td>[123]</td><td>gal/h</td><td></td></tr>
<tr><td>[124]</td><td>CFM</td><td></td></tr>
<tr><td>[125]</td><td>ft<sup>3</sup>/s</td><td></td></tr>
<tr><td>[126]</td><td>ft<sup>3</sup>/min</td><td></td></tr>
<tr><td>[127]</td><td>ft<sup>3</sup>/h</td><td></td></tr>
<tr><td>[130]</td><td>lb/s</td><td></td></tr>
<tr><td>[131]</td><td>lb/min</td><td></td></tr>
<tr><td>[132]</td><td>lb/h</td><td></td></tr>
<tr><td>[140]</td><td>pi/s</td><td></td></tr>
<tr><td>[141]</td><td>pi/min</td><td></td></tr>
<tr><td>[145]</td><td>pi</td><td></td></tr>
<tr><td>[160]</td><td>°F</td><td></td></tr>
<tr><td>[170]</td><td>psi</td><td></td></tr>
<tr><td>[171]</td><td>lb/po<sup>2</sup></td><td></td></tr>
<tr><td>[172]</td><td>po WG</td><td></td></tr>
<tr><td>[173]</td><td>pi WG</td><td></td></tr>
<tr><td>[174]</td><td>po Hg</td><td></td></tr>
<tr><td>[180]</td><td>CV</td><td></td></tr>
</table>
</div>

### 20-13 Réf./retour minimum

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 ProcessCtrlUnit</td><td>Type de paramètre :</td><td>Plage, -999999,999 à 999999,999 ProcessCtrlUnit</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir la valeur minimale souhaitée pour la référence distante lorsque le paramètre 1-00 Mode Config. est réglé sur [3] Boucle fermée. Les unités sont sélectionnées au paramètre 20-12 Unité référence/retour. Le retour minimal est de -200 % de la valeur définie dans le paramètre 20-13 Réf./retour minimum ou le paramètre 20-14 Réf./retour maximum, la valeur numérique la plus élevée étant retenue.

### 20-14 Réf./retour maximum

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>100 ProcessCtrlUnit</td><td>Type de paramètre :</td><td>Plage, -999999,999 à 999999,999 ProcessCtrlUnit</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
</table>
</div>

<span id="page-453"></span>

Type de données : Int32 Changement pendant l’exploitation :

Vrai

**REMARQUE**

En cas de fonctionnement avec le paramètre 1-00 Mode Config. réglé sur [0] Boucle ouverte, utiliser le paramètre 3-03 Réf. max.

**REMARQUE**

La dynamique du contrôleur du PID dépend de la valeur définie dans ce paramètre. Voir également le paramètre 20-93 Gain proportionnel PID. Le paramètre 20-13 Réf./retour minimum et le paramètre 20-13 Réf./retour maximum déterminent également la plage de retour en cas d’utilisation du signal de retour pour la lecture d’affichage avec le paramètre 1-00 Mode Config. réglé sur [0] Boucle ouverte.

Saisir la réf. max./retour pour le fonctionnement en boucle fermée. Le réglage détermine la valeur la plus haute qu’il est possible d’obtenir en additionnant toutes les sources de référence pour un fonctionnement en boucle fermée. Le réglage détermine un retour de 100 % en boucles ouverte et fermée (plage totale de retour : -200 % à +200 %).
