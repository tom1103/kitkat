# 4.4 Groupe de paramètres 2- Brakes

## 4.4.1 2-0* DC-Brake

Paramètres de configuration des fonctions DC brake et DC hold.

#### 2-00 DC Hold/Motor Preheat Current

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>50%</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–160%)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

**REMARQUE**

#### MOTEUR EN SURCHAUFFE

La valeur maximale dépend du courant nominal du moteur.

l Pour éviter d’endommager le moteur à cause d’une surchauffe, ne pas faire fonctionner à 100 % pendant trop longtemps.

Définir CC de maintien en % de l’intensité nominale du moteur IM, N au paramètre 1-24 Motor Current. Le paramètre 2-00 DC Hold/Motor Preheat Current maintient la fonction moteur (couple de maintien) ou préchauffe le moteur. Ce paramètre est actif si le maintien CC est sélectionné au paramètre 1-72 Start Function [0] DC Hold/delay time ou au paramètre 1-80 Function at Stop [1] DC hold/Motor Preheat.

#### 2-01 DC Brake Current

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>50%</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–150%)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

**REMARQUE**

#### MOTEUR EN SURCHAUFFE

La valeur maximale dépend du courant nominal du moteur.

l Pour éviter d’endommager le moteur à cause d’une surchauffe, ne pas faire fonctionner à 100 % pendant trop longtemps.

<span id="page-67"></span>

Définir le courant comme un pourcentage du courant nominal du moteur, paramètre 1-24 Motor Current. Quand la vitesse est inférieure à la limite définie au paramètre 2-04 DC Brake Cut In Speed ou quand la fonction DC-brake inverse est active (dans le groupe de paramètres 5-1* Digital Inputs, régler sur [5] DC-brake inverse ; ou via le port série), un courant de freinage CC est appliqué sur une commande d’arrêt. Voir le paramètre 2-02 DC Braking Time pour connaître la durée.

#### 2-02 DC Braking Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>10.0 s</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.0–60.0 s)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-1</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Régler la durée du courant de freinage CC défini au paramètre 2-01 DC Brake Current, une fois activé.

#### 2-04 DC Brake Cut In Speed

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0.0 Hz</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.0–500.0 Hz)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-1</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre permet de régler la vitesse d’enclenchement du frein CC à laquelle le paramètre 2-01 DC Brake Current doit être actif lors d’une commande d’arrêt.

#### 2-06 Parking Current

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>100%</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–150%)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

**REMARQUE**

Le paramètre 2-06 Parking Current est actif uniquement si l’une des options de construction de moteur PM est sélectionnée au paramètre 1-10 Motor Construction.

Définir le courant comme un pourcentage du courant nominal du moteur, paramètre 1-24 Motor Current. Avant de régler ce paramètre, sélectionner [1] Parking au paramètre 1-70 Start Mode.

#### 2-07 Parking Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>3.0 s</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.1–60.0 s)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-1</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

**REMARQUE**

Le paramètre 2-07 Parking Time est uniquement actif si le paramètre 1-10 Motor Construction est réglé sur les options activant les moteurs PM.

Régler la durée du courant de parking défini au paramètre 2-06 Parking Current.

<span id="page-68"></span>

## 4.4.2 2-1* Brake Energy Funct.

Groupe de paramètres de sélection des réglages de freinage dynamique.

#### 2-10 Brake Function

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[0] Off</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

![](../_img/p0068-05.png){width=195px}

Sélectionner méthode dissipation énergie freinage excédentaire.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Off</td><td>La résistance de freinage n’est pas active.</td></tr>
<tr><td>[2]</td><td>AC brake</td><td>Le frein CA est actif.</td></tr>
</table>
</div>

#### 2-16 AC Brake, Max Current

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>100%</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–160%)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Saisir le courant maximal autorisé lors de l’utilisation du frein CA pour éviter une surchauffe des enroulements du moteur.

#### 2-17 Overvoltage Control

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[2] Enabled</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Activer ou non l’OVC pendant la décélération, pour éviter que le variateur ne s’arrête en raison d’une surtension sur le bus CC, provoquée par la puissance génératrice de la charge.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Disabled|Aucune fonction OVC requise.|
|[1]|Enabled (not at stop)|Active la fonction OVC lorsque le variateur n’est pas en état Arrêt.|
|[2]*|Enabled|Active la fonction OVC.|

|**REMARQUE**|
|---|
|Le temps de rampe est automatiquement ajusté pour éviter|
|que le variateur ne s’arrête.|

#### 2-19 Overvoltage Gain

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>100%</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–2500%)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
</table>
</div>

<span id="page-69"></span>

**Type de données :** Uint16 **Changement pendant** Vrai **l’exploitation :**

Ce paramètre permet à l’utilisateur d’ajuster le gain de surtension pour le paramètre 2-17 Over-voltage Control. Il n’est pas nécessaire de modifier ce paramètre pour des applications normales.
