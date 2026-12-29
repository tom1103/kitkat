# 7.6.9 Commande de couple (indice de menu 5.10)

### P 5.10.1 Limite couple moteur

Utiliser ce paramètre pour saisir la limite de couple maximale pour le fonctionnement du moteur. Cette fonction limite le couple sur l’arbre afin de protéger l’installation mécanique.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (dépend de la taille)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>416</td><td><strong>Unité :</strong></td><td>%</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.10.2 Limite couple régénérateur

Utiliser ce paramètre pour saisir la limite de couple maximale pour le fonctionnement en mode générateur. Cette fonction limite le couple sur l’arbre afin de protéger l’installation mécanique.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>100</td><td><strong>Type de paramètre :</strong></td><td>Plage (dépend de la taille)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>417</td><td><strong>Unité :</strong></td><td>%</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.10.3 Com.couple mode limite vit.

Utiliser ce paramètre pour sélectionner une entrée analogique pour la mise à l’échelle des réglages du P 2.3.14 Fréquence de sortie max. de 0 à 100 % (ou vice versa). Les niveaux de signal correspondant à 0 % et 100 % sont définis dans la mise à l’échelle de l’entrée analogique. Ce paramètre n’est actif que lorsque le P 5.4.2 Mod. exploitation est en mode couple.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 [Pas de fonction]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>421</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre :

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

<span id="page-175"></span>

### P 5.10.4 Gain proportionnel PID couple

Utiliser ce paramètre pour saisir la valeur de gain proportionnel du contrôleur de couple. Si une valeur élevée est sélectionnée, le contrôleur réagit plus rapidement. Un réglage trop élevé entraîne une instabilité du contrôleur.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>100</td><td><strong>Type de paramètre :</strong></td><td>Plage (0-500)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>712</td><td><strong>Unité :</strong></td><td>%</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.10.5 Tps intégr. PI couple

Utiliser ce paramètre pour saisir le temps d’intégration du contrôleur de couple. L’attribution d’une valeur plus basse accélère sa réaction mais une valeur trop faible conduit à une instabilité du contrôleur.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0,020</td><td><strong>Type de paramètre :</strong></td><td>Plage (0,002-2,000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>713</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.10.6 Délais Al./C.limit

Utiliser ce paramètre pour déterminer la temporisation d’arrêt de l’avertissement de couple. Un avertissement est déclenché lorsque le couple de sortie atteint la limite de couple. Si cet avertissement de limite de couple est présent en permanence sur la période spécifiée dans ce paramètre, le variateur de fréquence s’arrête. Pour désactiver la fonction, saisir la valeur de 60 s.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>60</td><td><strong>Type de paramètre :</strong></td><td>Plage (0-60)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1425</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint8</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>
