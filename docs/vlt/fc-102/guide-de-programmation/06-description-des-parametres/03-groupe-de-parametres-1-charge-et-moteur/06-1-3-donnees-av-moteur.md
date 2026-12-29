# 6.3.6 1-3* Données av. moteur

Paramètres pour les données avancées du moteur. S’assurer que les données du moteur du paramètre 1-30 Résistance stator (Rs) au paramètre 1-39 Pôles moteur correspondent au moteur. Les réglages par défaut sont basés sur des valeurs de moteurs standard. Si les paramètres moteur sont mal configurés, le système pourrait connaître des dysfonctionnements. Si les données moteur sont inconnues, il est conseillé de réaliser une AMA (adaptation automatique au moteur). Voir le paramètre 1-29 Adaptation auto. au moteur (AMA).

Les _groupes de paramètres 1-3* Données av. moteur_ et _1-4* Données av. moteur II_ ne peuvent pas être réglés lorsque le moteur tourne.

<span id="page-94"></span>

**REMARQUE**

Une manière simple de vérifier la somme des valeurs X1 + Xh consiste à diviser la tension du moteur phase à phase par la racine carrée de 3 puis à diviser cette valeur par le courant sans charge. [VL-L/sqrt(3)]/INL = X1 + Xh. Ces valeurs sont importantes pour magnétiser correctement le moteur. Pour les moteurs avec de nombreux pôles, il est vivement conseillé d’effectuer cette vérification.

![](../../_img/p0094-03.png){width=682px}

*Illustration 31: Schéma moteur équivalent pour un moteur asynchrone*

**Illustration 32: Schéma de câblage moteur équivalent pour un moteur PM non saillant**

### 1-30 Résistance stator (Rs)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0,0140 à 140,0000 Ohm</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-4</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Régler la valeur de la résistance du stator phase au commun. Saisir la valeur de la fiche technique du moteur ou effectuer une AMA sur un moteur froid.

<span id="page-95"></span>

**REMARQUE**

**REMARQUE**

La valeur du paramètre est mise à jour après chaque étalonnage de couple si l’option [3] 1st start with store ou [4] Every start with store est sélectionnée au paramètre 1-47 Étal.couple à vit.basse.

### 1-31 Résistance rotor (Rr)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0,0100 à 100,0000 Ohm</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-4</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

**REMARQUE**

Le paramètre 1-31 Résistance rotor (Rr) n’a aucun effet lorsque le paramètre 1-10 Construction moteur est réglé sur [1] PM, SPM non saillant, [2] PM, IPM saillant, [5] SynRM et [6] PMaSynRM.

Régler la valeur de la résistance du rotor Rr afin d’améliorer la performance de l’arbre à l’aide de l’une de ces méthodes :

- Réaliser une AMA sur moteur froid. Le variateur mesure la valeur à partir du moteur. Toutes les compensations sont remises à 100 %.

- Saisir la valeur Rr manuellement. Se procurer la valeur auprès du fournisseur du moteur.

- Utiliser le réglage par défaut de Rr. Le variateur définit le réglage en fonction des données de la plaque signalétique du moteur.

### 1-33 Réactance fuite stator (X1)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0,0400 à 400,0000 Ohm</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-4</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

**REMARQUE**

Ce paramètre concerne uniquement les moteurs asynchrones.

Régler la réactance de fuite stator du moteur à l’aide de l’une des méthodes suivantes :

- Réaliser une AMA sur moteur froid. Le variateur mesure la valeur à partir du moteur.

- Saisir la valeur X1 manuellement. Se procurer la valeur auprès du fournisseur du moteur.

- Utiliser le réglage par défaut de X1. Le variateur définit le réglage en fonction des données de la plaque signalétique du moteur.

**REMARQUE**

La valeur du paramètre est mise à jour après chaque étalonnage de couple si l’option [3] 1st start with store ou [4] Every start with store est sélectionnée au paramètre 1-47 Étal.couple à vit.basse.

### 1-34 Réactance de fuite rotor (X2)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0,0400 à 400,0000 Ohm</td></tr>
</table>
</div>

<span id="page-96"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-4</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

**REMARQUE**

Ce paramètre concerne uniquement les moteurs à induction.

Régler la réactance du rotor à la fuite du moteur à l’aide de l’une des méthodes suivantes :

- Réaliser une AMA sur moteur froid. Le variateur mesure la valeur à partir du moteur.

- Saisir la valeur X2 manuellement. Se procurer la valeur auprès du fournisseur du moteur.

- Utiliser le réglage par défaut de X2. Le variateur définit le réglage en fonction des données de la plaque signalétique du moteur.

**REMARQUE**

La valeur du paramètre est mise à jour après chaque étalonnage de couple si l’option [3] 1st start with store ou [4] Every start with store est sélectionnée au paramètre 1-47 Étal.couple à vit.basse.

### 1-35 Réactance principale (Xh)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 1,0000 à 10000,0000 [Ohm]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-4</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

**REMARQUE**

Ce paramètre ne peut pas être réglé lorsque le moteur est en marche.

**REMARQUE**

Le paramètre 1-35 Réactance principale (Xh) n’a aucun effet lorsque le paramètre 1-10 Construction moteur est réglé sur [1] PM, SPM non saillant.

Régler la réactance principale du moteur à l’aide de l’une des méthodes suivantes :

- Réaliser une AMA sur moteur froid. Le variateur mesure la valeur à partir du moteur.

- Saisir la valeur Xh manuellement. Se procurer la valeur auprès du fournisseur du moteur.

- Utiliser le réglage par défaut de Xh. Le variateur définit le réglage en fonction des données de la plaque signalétique du moteur.

**REMARQUE**

La valeur du paramètre est mise à jour après chaque étalonnage de couple si l’option [3] 1st start with store ou [4] Every start with store est sélectionnée au paramètre 1-47 Étal.couple à vit.basse.

### 1-36 Résistance perte de fer (Rfe)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à 10000,000 Ohm</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
</table>
</div>

![](../../_img/p0096-24.png){width=701px}

<span id="page-97"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

**REMARQUE**

Ce paramètre ne peut pas être réglé lorsque le moteur est en marche.

Saisir la valeur de la résistance de perte de fer équivalente (RFe) pour compenser la perte de fer du moteur. Il n’est pas possible de trouver la valeur RFe en réalisant une AMA. La valeur RFe value est particulièrement importante dans les applications de commande de couple. Si RFe est inconnu, laisser le paramètre 1-36 Résistance perte de fer (Rfe) sur le réglage par défaut.

### 1-37 Inductance axe d (Ld)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0,001 à 1000,0 mH</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-6</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Saisir l’inductance de l’axe direct moteur PM de la phase au point commun. Celle-ci se trouve sur la fiche technique des moteurs à magnétisation permanente. Si seules les données phase à phase sont disponibles, diviser la valeur phase à phase par 2 pour obtenir la valeur de la phase au commun (point de début). Il est aussi possible de mesurer la valeur avec un inductancemètre, qui tient également compte de l’inductance du câble. Diviser la valeur mesurée par 2 et saisir le résultat. Ce paramètre est uniquement actif lorsque le paramètre 1-10 Construction moteur est réglé sur [1] PM, SPM non saillant (moteur à magnétisation permanente) ou [5] Sync. Reluctance. Pour une sélection avec une décimale, utiliser ce paramètre. Pour une sélection avec trois décimales, utiliser le paramètre 30-80 d-axis Inductance (Ld).

**REMARQUE**

La valeur du paramètre est mise à jour après chaque étalonnage de couple si l’option [3] 1st start with store ou [4] Every start with store est sélectionnée au paramètre 1-47 Étal.couple à vit.basse.

### 1-38 Inductance axe q (Lq)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0,001 à 1000 mH</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-6</td></tr>
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Régler la valeur d’inductance de l’axe q. Voir la fiche technique du moteur.

### 1-39 Pôles moteur

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 2 à 255</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

**REMARQUE**

<span id="page-98"></span>

Saisir le nombre de pôles du moteur. Le nombre de pôles du moteur doit toujours être pair puisqu’il fait référence au nombre total de pôles du moteur et non de paires de pôles.

### 1-40 FCEM à 1000 tr/min.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 1 à 9000 V</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Indice de conversion :</td><td>Faux</td></tr>
</table>
</div>

**REMARQUE**

Ce paramètre est uniquement actif lorsque le paramètre 1-10 Construction moteur est réglé sur les options activant les moteurs à magnétisation permanente (PM).

Régler la force contre-électromotrice nominale du moteur fonctionnant à 1 000 tr/min. La FCEM est la tension générée par un moteur PM lorsqu’aucun variateur n’est connecté et que l’arbre est en rotation. Généralement, la FCEM est spécifiée comme mesure entre deux phases pour la vitesse nominale du moteur ou pour 1 000 tr/min. Si la valeur n’est pas disponible pour une vitesse de moteur de 1 000 tr/ min, calculer la valeur correcte comme suit.

Dans un exemple où la tension est de 320 V et le tr/min est de 1 800, la FCEM à 1 000 tr/min est :

### 1-44 d-axis Inductance Sat. (LdSat)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0,001 à 1000 mH</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-6</td></tr>
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Ce paramètre correspond à la saturation de l’inductance de Ld. Idéalement, ce paramètre a la même valeur que le paramètre 1-37 Inductance axe d (Ld). Si le fabricant du moteur fournit une courbe d’induction, saisir la valeur d’induction à 200 % de la valeur nominale.

### 1-45 q-axis Inductance Sat. (LqSat)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0,001 à 1000 mH</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-6</td></tr>
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Ce paramètre correspond à la saturation de l’inductance de Lq. Idéalement, ce paramètre a la même valeur que le paramètre 1-38 Inductance axe q (Lq). Si le fabricant du moteur fournit une courbe d’induction, saisir la valeur d’induction à 200 % de la valeur nominale.

### 1-46 Gain détection position

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>120 %</td><td>Type de paramètre :</td><td>Plage, 20 à 200 %</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

![](../../_img/p0098-16.png){width=701px}

<span id="page-99"></span>

Règle l’amplitude de l’impulsion d’essai pendant la détection de position au début. Régler ce paramètre pour améliorer la mesure de position.

1-47 Étal.couple à vit.basse

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Inactif</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Utiliser ce paramètre pour optimiser le couple estimé sur toute la plage de vitesse. Le couple estimé est calculé à partir de la puissance de l’arbre Parbre = Pm - Rs x I<sup>2</sup> . S’assurer que la valeur Rs est correcte. La valeur Rs dans cette formule est égale à la perte de puissance dans le moteur, le câble et le variateur. Lorsque ce paramètre est actif, le variateur calcule la valeur Rs à la mise sous tension, afin de garantir une estimation de couple et des performances optimales. Utiliser cette fonction lorsqu’il n’est pas possible d’ajuster le paramètre 1-30 Résistance stator (Rs) sur chaque variateur pour compenser la longueur de câble, les pertes du variateur et l’écart de température sur le moteur.

|**Option**|**Nom**|**Description**||
|---|---|---|---|
|[0]*|Inactif|||
|[1]|1er dém. après tens°|Étalonne lors du premier démarrage après la mise sous tension<br>et conserve cette valeur jusqu’à la réinitialisation par un cycle de<br>puissance.||
|[2]|Chaque dém.|Étalonne à chaque démarrage pour compenser une éventuelle<br>modification de la température du moteur depuis le dernier<br>démarrage. La valeur est réinitialisée après un cycle de puissance.||
|[3]|1st start with store|Le variateur étalonne le couple lors du premier démarrage après la<br>mise sous tension. Cette option sert à mettre à jour les paramètres<br>du moteur :<br>l<br>l<br>l<br>l|Paramètre 1-30 Résistance stator (Rs) .<br>Paramètre 1-33 Réactance fuite stator (X1).<br>Paramètre 1-34 Réactance de fuite rotor (X2) .<br>Paramètre 1-37 Inductance axe d (Ld).|
|[4]|Every start with store|Le variateur étalonne le couple à chaque démarrage pour<br>compenser une éventuelle modification de la température du<br>moteur depuis le dernier démarrage. Cette option sert à mettre à<br>jour les paramètres du moteur :<br>l<br>l<br>l<br>l|Paramètre 1-30 Résistance stator (Rs) .<br>Paramètre 1-33 Réactance fuite stator (X1).<br>Paramètre 1-34 Réactance de fuite rotor (X2) .<br>Paramètre 1-37 Inductance axe d (Ld).|

1-48 d-axis Inductance Sat. Point

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 1 à 500 %</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Int16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

<span id="page-100"></span>

**REMARQUE**

Réaliser une AMA pour définir la valeur de ce paramètre. Modifier uniquement la valeur manuellement lorsque l’application nécessite une valeur autre que celle déterminée par l’AMA.

Sélectionner le point de saturation d’inductance axe d. Le variateur utilise cette valeur pour optimiser les performances des moteurs SynRM. Sélectionner la valeur qui correspond au point où l’inductance est égale à la valeur moyenne du paramètre 1-37 Inductance axe d (Ld) et du paramètre 1-44 d-axis Inductance Sat. (LdSat), en pourcentage du courant nominal.

### 1-49 q-axis Inductance Sat. Point

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 1 à 500 %</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

**REMARQUE**

Réaliser une AMA pour définir la valeur de ce paramètre. Modifier uniquement la valeur manuellement lorsque l’application nécessite une valeur autre que celle déterminée par l’AMA.

Saisir le point de saturation d’inductance axe q. Le variateur utilise cette valeur pour optimiser les performances des moteurs IPM. Sélectionner la valeur qui correspond au point où l’inductance est égale à la valeur moyenne du paramètre 1-38 Inductance axe q(Lq) et du paramètre 1-45 q-axis Inductance Sat. (LqSat), en pourcentage du courant nominal.
