# 6.20.4 20-3* Conv. ret. avancée

Dans les applications de compresseur de climatisation, il est souvent utile de contrôler le système basé sur la température du réfrigérant. Cependant, la mesure directe de sa pression se révèle plus pratique. Ce groupe de paramètres permet au contrôleur du PID du variateur de convertir les mesures de pression du réfrigérant en valeurs de température.

### 20-30 Agent réfrigérant

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] R22</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner le réfrigérant utilisé dans l’application de compresseur. Ce paramètre doit être spécifié correctement pour que la conversion de la pression en température soit précise. Si le réfrigérant utilisé n’est pas répertorié dans les options [0] à [6], sélectionner [7] Déf. par utilis. Utiliser ensuite le paramètre 20-31 Réfrigérant déf. par utilis. A1, le paramètre 20-32 Réfrigérant déf. par utilis. A2et le paramètre 20-33 Réfrigérant déf. par utilis. A3 pour obtenir A1, A2 et A3 pour la formule ci-dessous :

![](../../_img/p0457-16.png){width=696px}

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>R22</td><td></td></tr>
<tr><td>[1]</td><td>R134a</td><td></td></tr>
</table>
</div>

![](../../_img/p0457-18.png){width=720px}

<span id="page-458"></span>

- **Option Nom Description** [2] R404A [3] R407C [4] R410A [5] R502 [6] R744 [7] User defined [8] 23 [9] R500 [10] R503 [11] R114 [12] R142b [14] R32 [15] R227 [16] R401A [17] R507 [18] R12 [19] R12 [20] R717 [21] R407A [22] R407B [23] R13 [24] R170 [25] R290 [26] R600 [27] R600a [28] R13b1 [29] R1270 [30] R417A [31] R422A [32] R413A [33] Isceon 29 [34] R427A [35] R438A [36] R513A/OpteonXP10 [37] R407F [38] R1234ze [39] R1234yf

<span id="page-459"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[40]</td><td>R448A</td><td></td></tr>
<tr><td>[41]</td><td>R449A</td><td></td></tr>
<tr><td>[42]</td><td>R452A</td><td></td></tr>
<tr><td>[43]</td><td>R450A</td><td></td></tr>
<tr><td>[44]</td><td>R452B</td><td></td></tr>
<tr><td>[45]</td><td>R454B</td><td></td></tr>
<tr><td>[46]</td><td>R1233zdE</td><td></td></tr>
<tr><td>[47]</td><td>R1234zeZ</td><td></td></tr>
<tr><td>[48]</td><td>R449B</td><td></td></tr>
<tr><td>[49]</td><td>R407H</td><td></td></tr>
<tr><td>[50]</td><td>R454A</td><td></td></tr>
<tr><td>[51]</td><td>R454C</td><td></td></tr>
<tr><td>[52]</td><td>R455A</td><td></td></tr>
<tr><td>[53]</td><td>R516A</td><td></td></tr>
<tr><td>[54]</td><td>R469A</td><td></td></tr>
</table>
</div>

### 20-31 Réfrigérant déf. par utilis. A1

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>10</td><td>Type de paramètre :</td><td>Plage, 8 à 13</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-4</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Utiliser ce paramètre pour saisir la valeur du coefficient A1 lorsque le paramètre 20-30 Agent réfrigérant est défini sur [7] Déf. par utilis.

### 20-32 Réfrigérant déf. par utilis. A2

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>-2250</td><td>Type de paramètre :</td><td>Plage, -3000 à -1500</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Utiliser ce paramètre pour saisir la valeur du coefficient A2 lorsque le paramètre 20-30 Agent réfrigérant est défini sur [7] Déf. par utilis.

### 20-33 Réfrigérant déf. par utilis. A3

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>250</td><td>Type de paramètre :</td><td>Plage, -200 à 300</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Utiliser ce paramètre pour saisir la valeur du coefficient A3 lorsque le paramètre 20-30 Agent réfrigérant est défini sur [7] Déf. par utilis.

<span id="page-460"></span>

20-34 Surface conduit 1 [m<sup>2</sup> ]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0,500 m<sup>2</sup></td><td>Type de paramètre :</td><td>Plage, 0 à 10 m<sup>2</sup></td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Utilisé pour définir la surface des conduites d’air liées à la conversion du retour pression/vitesse à débit. L’unité (m<sup>2</sup> ) est déterminée par le réglage du paramètre 0-03 Réglages régionaux. Ventilateur 1 est utilisé avec le retour 1. Pour un contrôle de la différence de débit, régler le paramètre 20-20 Fonction de retour sur [1] Différence pour contrôler le débit du ventilateur 1-débit ventilateur 2.

### 20-35 Surface conduit 1 [in<sup>2</sup> ]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 1 à 15500 in<sup>2</sup></td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Utilisé pour définir la surface des conduites d’air liées à la conversion du retour pression/vitesse à débit. L’unité (in<sup>2</sup> ) est déterminée par le réglage du paramètre 0-03 Réglages régionaux. Ventilateur 1 est utilisé avec le retour 1. Pour un contrôle de la différence de débit, régler le paramètre 20-20 Fonction de retour sur [1] Différence pour contrôler le débit du ventilateur 1-débit ventilateur 2.

20-36 Surface conduit 2 [m<sup>2</sup> ]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0,500 m<sup>2</sup></td><td>Type de paramètre :</td><td>Plage, 0 à 10 m<sup>2</sup></td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Utilisé pour définir la surface des conduites d’air liées à la conversion du retour pression/vitesse à débit. L’unité (m<sup>2</sup> ) est déterminée par le réglage du paramètre 0-03 Réglages régionaux. Ventilateur 2 est utilisé avec le retour 2. Pour un contrôle de la différence de débit, régler le paramètre 20-20 Fonction de retour sur [1] Différence pour contrôler le débit du ventilateur 1-débit ventilateur 2.

20-37 Surface conduit 2 [in<sup>2</sup> ]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 1 à 15500 in<sup>2</sup></td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Utilisé pour définir la surface des conduites d’air liées à la conversion du retour pression/vitesse à débit. L’unité (in<sup>2</sup> ) est déterminée par le réglage du paramètre 0-03 Réglages régionaux. Ventilateur 2 est utilisé avec le retour 2. Pour un contrôle de la différence de débit, régler le paramètre 20-20 Fonction de retour sur [1] Différence pour contrôler le débit du ventilateur 1-débit ventilateur 2.

### 20-38 Facteur densité air [%]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>100 %</td><td>Type de paramètre :</td><td>Plage, 50 à 150 %</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
</table>
</div>

<span id="page-461"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Régler le facteur de densité de l’air pour la conversion de pression à débit en % relatif de la densité de l’air au niveau de la mer à 20 °C (68 °F) (100 % ~ 1 200 kg/m<sup>3</sup> (75 lb/pi<sup>3</sup> )).
