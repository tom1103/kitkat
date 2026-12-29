# 7.4 Filtres et hacheur de freinage (indice de menu 3)

## 7.4.1 État (indice de menu 3.1)

#### P 3.1.1 Énergie de freinage

Indiquer la puissance de freinage transmise à une résistance de freinage externe. La puissance moyenne est calculée sur une base moyenne pour les 120 dernières secondes.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0,000-10000,000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1633</td><td><strong>Unité :</strong></td><td>kW</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint32</td><td><strong>Type d’accès :</strong></td><td>Lecture</td></tr>
</table>
</div>

## 7.4.2 Hacheur de freinage (indice de menu 3.2)

#### P 3.2.1 Activer hacheur de freinage

Sélectionner méthode dissipation énergie freinage excédentaire.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 [Inactif]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>215</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th></tr>
<tr><td>0</td><td>Désactiver</td></tr>
<tr><td>1</td><td>Activer</td></tr>
</table>
</div>

#### P 3.2.2 Réduction de la tension du hacheur de freinage

Ce paramètre peut réduire la tension CC à laquelle la résistance de freinage est active. Il est uniquement valide pour l’unité T4.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (dépend de la taille)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>214</td><td><strong>Unité :</strong></td><td>V</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

## 7.4.3 Résistance de freinage (indice de menu 3.3)

#### P 3.3.2 Valeur de résistance de freinage

Régler la valeur de la résistance de freinage en Ω. Cette valeur est utilisée pour surveiller l’alimentation de la résistance de freinage. P 3.3.2 Valeur de résistance de freinage est seulement actif dans des variateurs de fréquence avec module de freinage dynamique. Utiliser ce paramètre pour des valeurs sans décimale.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (dépend de la taille)</td></tr>
</table>
</div>

<span id="page-119"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Numéro de paramètre :</strong></td><td>211</td><td><strong>Unité :</strong></td><td>Ω</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

#### P 3.3.3 Limite puissance résistance freinage

Régler la limite de surveillance de la puissance de freinage transmise à la résistance. Ce paramètre est actif uniquement dans des variateurs avec module de freinage dynamique.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (0,001–2000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>212</td><td><strong>Unité :</strong></td><td>kW</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint32</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

La formule suivante peut être utilisée pour calculer la valeur du P 3.3.3 Limite puissance de freinage.

Voici les éléments de la formule :

- Pfr, moy est la puissance moyenne dissipée dans la résistance de freinage.

- Rfr est la valeur de la résistance de freinage.

- tfr est le temps de freinage actif sur une période de 120 s, Tfr.

- Ufr est la tension CC à laquelle la résistance de freinage est active.

Pour les unités T4, la tension CC est de 770 V, valeur qui peut être réduite au P 3.2.2 Réduction de la tension du hacheur de freinage.

**REMARQUE**

Si Rfr est inconnue ou si Tfr est différent de 120 s, l’approche pratique consiste à exécuter l’application de freinage, à lire le P 3.1.1 Énergie de freinage, puis à saisir cette valeur + 20 % au P 3.3.3 Limite puissance résistance freinage.

La sélection d’une valeur faible réduit les pertes d’énergie dans le moteur, mais elle peut également réduire la résistance aux changements soudains de charge. P 4.4.1.3 Caract. couple doit être réglé sur AEO.
