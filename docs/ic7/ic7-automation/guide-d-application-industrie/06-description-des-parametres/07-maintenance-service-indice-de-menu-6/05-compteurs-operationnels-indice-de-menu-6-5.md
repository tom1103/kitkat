# 6.7.5 Compteurs opérationnels (indice de menu 6.5)

### P 6.5.1 Temps de fonctionnement de l’unité de contrôle

Indique la durée de fonctionnement totale de l’unité de contrôle.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 4294967295)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2000</td><td><strong>Unité :</strong></td><td>h</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UDINT</td><td><strong>Type d’accès :</strong></td><td>Lecture seule</td></tr>
</table>
</div>

### P 6.5.2 Temps de fonctionnement du module de puissance

Indique la durée totale de fonctionnement du module de puissance. Le compteur s’incrémente uniquement si le bus CC est alimenté.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 4294967295)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2001</td><td><strong>Unité :</strong></td><td>h</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UDINT</td><td><strong>Type d’accès :</strong></td><td>Lecture seule</td></tr>
</table>
</div>

### P 6.5.3 Consommation d’énergie

Indique l’énergie consommée.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 18446744073709600000)</td></tr>
</table>
</div>

<span id="page-277"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Numéro de paramètre :</strong></td><td>2002</td><td><strong>Unité :</strong></td><td>kWh</td></tr>
<tr><td><strong>Type de données :</strong></td><td>ULINT</td><td><strong>Type d’accès :</strong></td><td>Lecture seule</td></tr>
</table>
</div>

### P 6.5.4 Défauts de terre

Indique le nombre total de défauts de terre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 50000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2004</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture seule</td></tr>
</table>
</div>

### P 6.5.5 Défauts surtension

Indique le nombre total de défauts de surtension.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 50000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2005</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture seule</td></tr>
</table>
</div>

### P 6.5.6 Défauts de surcourant

Indique le nombre total de défauts de surcourant.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 50000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2006</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture seule</td></tr>
</table>
</div>

### P 6.5.7 Défauts court-circuit

Indique le nombre total de défauts de court-circuit.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 50000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2007</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture seule</td></tr>
</table>
</div>

### P 6.5.8 Nbr. de démarrages

Indique le nombre de démarrages du moteur.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 4294967295)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2008</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UDINT</td><td><strong>Type d’accès :</strong></td><td>Lecture seule</td></tr>
</table>
</div>

### P 6.5.9 Heures de fonctionnement actif

Indique le nombre total d’heures de fonctionnement actif du moteur.

<span id="page-278"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 4294967295)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2009</td><td><strong>Unité :</strong></td><td>h</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UDINT</td><td><strong>Type d’accès :</strong></td><td>Lecture seule</td></tr>
</table>
</div>

### P 6.5.10 Fonctionnement du moteur en dessous de 10°Hz

Indique le nombre d’heures de fonctionnement en dessous de la fréquence de sortie de 10 Hz. Un fonctionnement à faible vitesse à pleine charge risque de diminuer la durée de vie du moteur.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 4294967295)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2010</td><td><strong>Unité :</strong></td><td>h</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UDINT</td><td><strong>Type d’accès :</strong></td><td>Lecture seule</td></tr>
</table>
</div>
