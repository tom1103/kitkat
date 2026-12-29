# 6.4 Filtres et hâcheur de freinage (indice de menu 3)

## 6.4.1 Vue d’ensemble des filtres et du hâcheur de freinage

Ce groupe de paramètres contient les paramètres de configuration, de surveillance et de commande des filtres d’entrée, des filtres de sortie, du hâcheur de freinage et des résistances de freinage.

## 6.4.2 État des filtres et du hâcheur de freinage (indice de menu 3.1)

#### P 3.1.1 Puissance de freinage

Indique la puissance dissipée dans la résistance de freinage.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>NA</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.00 à \*)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2933</td><td><strong>Unité :</strong></td><td>kW</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture seule</td></tr>
</table>
</div>

#### P 3.1.2 Puissance de freinage moyenne

Indique la puissance moyenne dissipée dans la résistance de freinage, calculée sur 120 s.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>NA</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.00 à \*)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2934</td><td><strong>Unité :</strong></td><td>kW</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture seule</td></tr>
</table>
</div>

![](../_img/p0105-21.png){width=701px}

<span id="page-106"></span>

#### P 3.1.3 Condensateur AHF connecté

Indique si le condensateur du filtre harmonique avancé (AHF) est connecté.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>NA</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>5410</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>BOOL</td><td><strong>Type d’accès :</strong></td><td>Lecture seule</td></tr>
</table>
</div>

![](../_img/p0106-05.png){width=362px}

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Faux</td><td>Valeur fixe – Faux</td></tr>
<tr><td>1</td><td>Vrai</td><td>Valeur fixe - Vrai.</td></tr>
</table>
</div>

## 6.4.3 Hacheur de freinage (indice de menu 3.2)

#### P 3.2.1 Hacheur de freinage

Sélectionner le mode de fonctionnement du hâcheur de freinage.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 (désactivé)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2935</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Désactivé</td><td></td></tr>
<tr><td>1</td><td>Activé en marche et en roue libre</td><td>Active le hâcheur de freinage en marche et en roue libre.</td></tr>
<tr><td>2</td><td>Activé en mode fonctionnement uniquement</td><td>Active le hâcheur de freinage en cours d’exécution.</td></tr>
</table>
</div>

#### P 3.2.2 Réduction de la tension du hacheur de freinage

Configurer le niveau d’activation du hâcheur de freinage. S’il est réglé sur 0, le hâcheur de freinage est actif si la tension dépasse le niveau d’activation du contrôle de surtension. La valeur définie est soustraite du niveau d’activation du contrôle de surtension, ce qui abaisse le niveau d’activation du hâcheur de freinage.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 50)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2938</td><td><strong>Unité :</strong></td><td>V</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

<span id="page-107"></span>

## 6.4.4 Résistance de freinage (indice de menu 3.3)

#### P 3.3.1 Test de résistance de freinage

Active le test de la résistance de freinage. Le variateur effectue un test de résistance de freinage lorsque le variateur est en roue libre. Le démarrage du variateur est interdit tant que le test n’est pas terminé.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>NA</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>430</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/Écriture conditionnelle</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Off</td><td></td></tr>
<tr><td>1</td><td>Activer le test du hâcheur de freinage</td><td>Exécute un test du hâcheur de freinage et de la résistance de freinage pour vérifier s’ils sont opérationnels.</td></tr>
</table>
</div>

#### P 3.3.2 Résistance de freinage

Configurer la valeur de la résistance de freinage.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>5</td><td><strong>Type de paramètre :</strong></td><td>Plage (\* à \*)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2936</td><td><strong>Unité :</strong></td><td>Ω</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/Écriture conditionnelle</td></tr>
</table>
</div>

#### P 3.3.3 Limite puissance résistance freinage

Configurer la limite de puissance pour le freinage par résistance.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à \*)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2937</td><td><strong>Unité :</strong></td><td>kW</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

## 6.4.5 Filtre harmonique avancé (indice de menu 3.4)

#### P 3.4.1 Filtre harmonique avancé

Sélectionner si le filtre harmonique avancé est connecté au variateur.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Faux</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>3410</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>BOOL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

<span id="page-108"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Désactivé</td><td>Désactive la fonction.</td></tr>
<tr><td>1</td><td>Activée</td><td>Active cette fonction.</td></tr>
</table>
</div>

#### P 3.4.2 Sortie déconnexion du condensateur

Sélectionner la borne de sortie destinée à la déconnexion du condensateur.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>3412</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

#### P 3.4.3 Réponse contact thermique

Sélectionner la fonction à activer si l’entrée thermique indique une température trop élevée.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1 (Défaut, rampe vers roue libre)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>3413</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>1</td><td>Défaut, rampe vers roue libre</td><td>Émet un défaut, décélère et se met en roue libre.</td></tr>
<tr><td>2</td><td>Déclasser</td><td>Le variateur émet un défaut, continue de fonctionner et se déclasse pour protéger le filtre.</td></tr>
</table>
</div>

#### P 3.4.4 Entrée contact thermique

Sélectionner la borne d’entrée digitale pour le contact thermique.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>3414</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

#### P 3.4.5 Gain du stabilisateur de puissance

Configurer le gain du contrôleur pour la stabilisation de la puissance. Le stabilisateur de puissance atténue les éventuelles résonances avec le réseau. Si elle est réglée sur -1, la valeur est sélectionnée automatiquement. Si elle est réglée sur 0, le contrôleur est désactivé.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>-1</td><td><strong>Type de paramètre :</strong></td><td>Plage (-1 à 500)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>3415</td><td><strong>Unité :</strong></td><td>%</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

<span id="page-109"></span>

#### P 3.4.6 Largeur de bande du stabilisateur de puissance

Configurer la largeur de bande du contrôleur pour stabiliser la puissance.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>100</td><td><strong>Type de paramètre :</strong></td><td>Plage (1 à 10000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>3416</td><td><strong>Unité :</strong></td><td>%</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

## 6.4.6 Filtre de sortie (indice de menu 3.5)

#### P 3.5.1 Type de filtre de sortie

Sélectionner le type de filtre de sortie.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 (Aucun)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>5501</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/Écriture conditionnelle</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Aucun|Aucun filtre de sortie connecté.|
|1|Filtre sinus|En cas d’utilisation d’un filtre si|

En cas d’utilisation d’un filtre sinus, le courant de sortie maximal du variateur peut être réduit pour protéger le filtre et le variateur. Veuillez vérifier et corriger les valeurs de capacité et d’inductance du filtre.

#### P 3.5.2 Valeur de condensateur du filtre

Configurer la valeur de condensateur du filtre de sortie.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>\*</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.00 à 1000000.00)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>5502</td><td><strong>Unité :</strong></td><td>μF</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/Écriture conditionnelle</td></tr>
</table>
</div>

#### P 3.5.3 Valeur de l’inductance du filtre

Configurer la valeur d’inductance du filtre de sortie.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>\*</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.00 à 1000.00)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>5503</td><td><strong>Unité :</strong></td><td>mH</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/Écriture conditionnelle</td></tr>
</table>
</div>

#### P 3.5.4 Résistance équivalente du filtre

Configurer la résistance équivalente pour l’inductance du filtre de sortie conformément à la plaque signalétique du filtre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>\*</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 1000000)</td></tr>
</table>
</div>

<span id="page-110"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Numéro de paramètre :</strong></td><td>5499</td><td><strong>Unité :</strong></td><td>Ω</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/Écriture conditionnelle</td></tr>
</table>
</div>
