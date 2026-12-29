# 7.6.7 Commande de vitesse (indice de menu 5.8)

### P 5.8.1 Sens de rotation

Utiliser ce paramètre pour sélectionner les sens de vitesse du moteur souhaités. Utiliser ce paramètre pour éviter une inversion non souhaitée.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>2 [Les deux sens]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>410</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Clockwise</td><td>Seul un fonctionnement en sens horaire est autorisé.</td></tr>
<tr><td>2</td><td>Les deux sens</td><td>Le fonctionnement en sens horaire et antihoraire est permis.</td></tr>
</table>
</div>

### P 5.8.2 Vitesse moteur limite haute [Hz]

Utiliser ce paramètre pour saisir la limite maximale pour la vitesse du moteur. Le paramètre peut être réglé pour correspondre à la vitesse du moteur maximale préconisée par le constructeur. La valeur de Vitesse moteur limite haute doit dépasser la valeur de P 5.8.3 Vitesse moteur limite basse [Hz]. La fréq. sortie ne doit pas dépasser 1/10e de la fréq. de commutation.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>65,0</td><td><strong>Type de paramètre :</strong></td><td>Plage (dépend de la taille)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>414</td><td><strong>Unité :</strong></td><td>Hz</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.8.3 Vitesse moteur limite basse [Hz]

Utiliser ce paramètre pour saisir la limite minimale pour la vitesse du moteur. Peut être réglée pour correspondre à la fréquence de sortie minimale de l’arbre moteur. La vitesse moteur limite basse ne doit pas dépasser le P 5.8.2 Vitesse moteur limite haute.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0,0</td><td><strong>Type de paramètre :</strong></td><td>Plage (dépend de la taille)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>412</td><td><strong>Unité :</strong></td><td>Hz</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.8.4 Mode Limite Directionnelle

Sélectionner si les limites directionnelles sont activées. Lorsque les limites directionnelles sont activées, il est possible de spécifier différentes limites de vitesse pour les sens de rotation horaire et antihoraire.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 [Désactivé]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
</table>
</div>

<span id="page-172"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Numéro de paramètre :</strong></td><td>490</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre :

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th></tr>
<tr><td>0</td><td>Désactivé</td></tr>
<tr><td>1</td><td>du frein</td></tr>
</table>
</div>

### P 5.8.5 Vitesse limite positive [Hz]

Saisir la limite de vitesse du moteur lorsque le sens de rotation est dans le sens horaire.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>50,0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0,0-500,0)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>492</td><td><strong>Unité :</strong></td><td>Hz</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.8.6 Vitesse limite négative [Hz]

Saisir la limite de vitesse du moteur lorsque le sens de rotation est dans le sens antihoraire.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>50,0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0,0-500,0)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>494</td><td><strong>Unité :</strong></td><td>Hz</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.8.8 Comm.vitesse mode limite couple

Utiliser ce paramètre pour sélectionner une entrée analogique pour la mise à l’échelle des réglages des paramètres P 5.10.1 Mode moteur limite couple et P 5.10.2 Mode générateur limite couple de 0 à 100 % (ou vice versa). Les niveaux de signal correspondant à 0 % et 100 % sont définis dans la mise à l’échelle de l’entrée analogique. Ce paramètre n’est actif que lorsque le P 5.4.2 Mode Config. est en mode vitesse.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 [Pas de fonction]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>420</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th></tr>
<tr><td>0</td><td>Pas de fonction</td></tr>
<tr><td>2</td><td>Entrée ANA 33</td></tr>
<tr><td>4</td><td>Entrée ANA 33 inv</td></tr>
<tr><td>6</td><td>Entrée ANA 34</td></tr>
<tr><td>8</td><td>Entrée ANA 34 inv</td></tr>
</table>
</div>

<span id="page-173"></span>

### P 5.8.11 Bande, limite haute

Certains systèmes imposent de ne pas utiliser certaines fréquences de sortie afin d’éviter des problèmes de résonance dans le système. Des fréquences moteur spécifiques peuvent être contournées pendant le fonctionnement. Utiliser ce paramètre, un tableau [4], pour saisir les limites supérieures des fréquences à éviter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0,0</td><td><strong>Type de paramètre :</strong></td><td>Plage (dépend de la taille)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>463</td><td><strong>Unité :</strong></td><td>Hz</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.8.12 Bande, limite basse

Certains systèmes imposent de ne pas utiliser certaines fréquences de sortie afin d’éviter des problèmes de résonance dans le système. Des fréquences moteur spécifiques peuvent être contournées pendant le fonctionnement. Utiliser ce paramètre, un tableau [4], pour saisir les limites inférieures des fréquences à éviter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0,0</td><td><strong>Type de paramètre :</strong></td><td>Plage (dépend de la taille)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>461</td><td><strong>Unité :</strong></td><td>Hz</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>
