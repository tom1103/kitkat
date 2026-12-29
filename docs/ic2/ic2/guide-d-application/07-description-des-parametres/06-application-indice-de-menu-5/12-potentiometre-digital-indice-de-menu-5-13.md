# 7.6.12 Potentiomètre digital (indice de menu 5.13)

## 7.6.12.1 État du potentiomètre digital (indice de menu 5.13.1)

Le potentiomètre digital permet d’augmenter ou de diminuer la référence réelle en ajustant la programmation des entrées digitales à l’aide des fonctions Augmenter, Diminuer ou Effacer. Pour activer cette fonction, au moins une entrée digitale doit être programmée comme Augmenter ou Diminuer.

![](../../_img/p0184-06.png){width=682px}

*Illustration 80: Augmenter la référence réelle*

*Illustration 81: Augmenter/diminuer la référence réelle*

### P 5.13.1.1 Référence pot. digital

Ce paramètre affiche la contribution du potentiomètre digital à la référence réelle.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0,00</td><td><strong>Type de paramètre :</strong></td><td>Plage (-200,00-200,00)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1653</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>int16</td><td><strong>Type d’accès :</strong></td><td>Lecture</td></tr>
</table>
</div>

## 7.6.12.2 Commande du potentiomètre digital (indice de menu 5.13.2)

### P 5.13.2.1 Dimension de pas

Saisir la taille d’incrément nécessaire pour augmenter/diminuer, sous forme de % de la vitesse de moteur synchrone ns. Si la fonction augmenter/diminuer est activée, la référence résultante augmente/diminue selon la quantité définie dans ce paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0,10</td><td><strong>Type de paramètre :</strong></td><td>Plage (0,01–200,00)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>390</td><td><strong>Unité :</strong></td><td>%</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

![](../../_img/p0184-14.png){width=701px}

<span id="page-185"></span>

### P 5.13.2.2 Restauration de puissance

Réinitialiser ou restaurer la référence du potentiomètre digital.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 [Inactif]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>392</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre :

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Off</td><td>Réinitialise la référence du potentiomètre à 0 % après la mise sous tension.</td></tr>
<tr><td>1</td><td>On</td><td>Restaure la référence du potentiomètre la plus récente lors de la mise sous tension.</td></tr>
</table>
</div>

### P 5.13.2.3 Limite maximale

Définir la valeur maximale autorisée pour la référence résultante. Cela est recommandé si le potentiomètre digital est destiné à ajuster précisément la référence résultante.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>100</td><td><strong>Type de paramètre :</strong></td><td>Plage (-200-200)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>393</td><td><strong>Unité :</strong></td><td>%</td></tr>
<tr><td><strong>Type de données :</strong></td><td>int16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.13.2.4 limite minimale

Définir la valeur minimale autorisée pour la référence résultante. Cela est recommandé si le potentiomètre digital est destiné à ajuster précisément la référence résultante.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>-100</td><td><strong>Type de paramètre :</strong></td><td>Plage (-200-200)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>394</td><td><strong>Unité :</strong></td><td>%</td></tr>
<tr><td><strong>Type de données :</strong></td><td>int16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.13.2.5 Retard de rampe

Saisir le retard requis à partir de l’activation de la fonction du potentiomètre digital jusqu’à ce que le variateur commence à accélérer jusqu’à la référence. Avec un retard de 0 ms, la réf. commence à monter dès que Augmenter/Diminuer est activé.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1000</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–3600000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>395</td><td><strong>Unité :</strong></td><td>ms</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint32</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

<span id="page-186"></span>
