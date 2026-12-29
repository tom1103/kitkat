# 6.6.12 Marche par à-coups (indice de menu 5.11)

### P 5.11.1 Mode marche par à-coups

Sélectionner le mode marche par à-coups. La marche par à-coups est utilisée pour faire fonctionner le moteur pendant des périodes avec une référence de marche par à-coups spécifique.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1 (Mode Jogging)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1081</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Mode ralentissement</td><td>Réduire la vitesse à la vitesse de marche par à-coups. En cas d’activation de la marche par à-coups dans ce mode, la vitesse du moteur est limitée à la référence correspondante dans la même direction que la référence.</td></tr>
<tr><td>1</td><td>Mode Jogging</td><td>Le jogging démarrera le variateur et fonctionnera à la vitesse de marche par à-coups définie. Le jogging sera ignoré si le variateur est déjà en marche ou si l’arrêt ou la marche en roue libre sont activés.</td></tr>
<tr><td>2</td><td>Mode Ignorer</td><td>Le mode Ignorer permet de remplacer la référence par la référence définie comme vitesse de marche par à-coups.</td></tr>
</table>
</div>

### P 5.11.2 Activer l’entrée de marche par à-coups

Sélectionner une borne pour activer la marche par à-coups.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1080</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.11.3 Temps de rampe marche par à-coups

Configurer le temps de rampe pour la marche par à-coups.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>10</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.01 à 3600)</td></tr>
</table>
</div>

<span id="page-241"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Numéro de paramètre :</strong></td><td>1083</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.11.4 Référence de marche par à-coups 1

Configurer la référence 1 pour la marche par à-coups.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>15</td><td><strong>Type de paramètre :</strong></td><td>Plage (-1000 à 1000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1082</td><td><strong>Unité :</strong></td><td>Hz</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.11.5 Entrée activation marche par à-coups 1

Sélectionner la borne à utiliser pour la marche par à-coups avec la référence 1. L’entrée Activer la marche par à-coups doit être active.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1084</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.11.6 Référence de marche par à-coups 2

Configurer la référence 2 pour la marche par à-coups.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>-15</td><td><strong>Type de paramètre :</strong></td><td>Plage (-1000 à 1000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1085</td><td><strong>Unité :</strong></td><td>Hz</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.11.7 Entrée activation marche par à-coups 2

Sélectionner la borne à utiliser pour la marche par à-coups avec la référence 2. L’entrée Activer la marche par à-coups doit être active.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1086</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.11.8 Sortie marche par à-coups active

Sélectionner la borne de sortie ou le bit d’état indiquant que la marche par à-coups est active.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1087</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

<span id="page-242"></span>
