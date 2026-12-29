# 6.6.9.4 Limites de vitesse et surveillance (indice de menu 5.8.3)

## P 5.8.3.1 Vitesse limite positive

<span id="page-191"></span>

Configurer la vitesse limite pour le sens positif.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>50</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à \*)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1729</td><td><strong>Unité :</strong></td><td>Hz</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

## P 5.8.3.2 Vitesse limite négative

Configurer la vitesse limite pour le sens négatif.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>-50</td><td><strong>Type de paramètre :</strong></td><td>Plage (\* à 0)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1728</td><td><strong>Unité :</strong></td><td>Hz</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

## P 5.8.3.3 Vitesse limite minimale

Configurer la vitesse minimale pour le sens positif et négatif.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Plage (\* à \*)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1722</td><td><strong>Unité :</strong></td><td>Hz</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

## P 5.8.3.4 Avertissement vitesse élevée

Configurer la valeur de vitesse qui déclenche l’avertissement de vitesse élevée. Activation au bout d’1 s.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1100</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 1100)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1200</td><td><strong>Unité :</strong></td><td>Hz</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

## P 5.8.3.5 Défaut vitesse élevée

Configurer la valeur de la vitesse qui déclenche le défaut vitesse élevée après une temporisation.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1100</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 1100)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1201</td><td><strong>Unité :</strong></td><td>Hz</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

## P 5.8.3.6 Temporisation défaut vitesse élevée

Configurer la temporisation à respecter pour émettre un défaut est émis si la vitesse définie pour le défaut de vitesse élevée est dépassée.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>10</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 360)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1202</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UDINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

<span id="page-192"></span>

## P 5.8.3.7 Défaut vitesse de démarrage

Configurer la vitesse à atteindre dans la temporisation après le démarrage. Dans le cas contraire, un défaut est émis.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 1100)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1203</td><td><strong>Unité :</strong></td><td>Hz</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

## P 5.8.3.8 Temporisation défaut vitesse de démarrage

Configurer le temps au bout duquel un défaut est généré si la valeur par défaut de la vitesse de démarrage n’est pas atteinte.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>20</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 360)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1204</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UDINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

## P 5.8.3.9 Défaut vitesse faible

Configurer la valeur de vitesse qui déclenche le défaut vitesse faible après une temporisation.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 10000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1205</td><td><strong>Unité :</strong></td><td>Hz</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

## P 5.8.3.10 Temporisation défaut vitesse faible

Configurer la temporisation à respecter avant d’émettre un défaut si la vitesse descend en dessous du niveau défini pour le défaut vitesse faible.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>20</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 360)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1206</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UDINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>
