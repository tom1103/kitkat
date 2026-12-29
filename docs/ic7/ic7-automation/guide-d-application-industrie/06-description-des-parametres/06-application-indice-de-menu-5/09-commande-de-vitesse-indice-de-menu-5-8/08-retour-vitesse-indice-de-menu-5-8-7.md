# 6.6.9.8 Retour vitesse (indice de menu 5.8.7)

## P 5.8.7.1 Cste temps filtre retour vitesse

Configurer la constante de temps du filtre de retour vitesse (lorsque la vitesse est contrôlée par le capteur de vitesse).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>5.00</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.00 à 1000.00)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>4544</td><td><strong>Unité :</strong></td><td>ms</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

## P 5.8.7.2 Cste temps filtre vitesse estimée

Configurer la constante de temps de filtrage pour la vitesse estimée (lorsque la vitesse est contrôlée sans capteur de vitesse).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>10,00</td><td><strong>Type de paramètre :</strong></td><td>Plage (5.00 à 100000.00)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>4545</td><td><strong>Unité :</strong></td><td>ms</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

## P 5.8.7.3 Décalage de l’angle de retour

Configurer le décalage entre l’angle de l’aimant permanent (axe direct) et la valeur absolue de l’angle de retour du modèle électrique. La valeur du décalage est additionnée à l’angle de retour pour atteindre l’angle de l’aimant permanent utilisé dans la commande. Il est important de régler correctement cette valeur lorsque le FVC+ fonctionne avec des moteurs synchrones en boucle fermée.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 360)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>9017</td><td><strong>Unité :</strong></td><td>°</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>
