# 6.2 Comment contrôler le variateur

## 6.2.1 Présentation

Cette section décrit les codes pouvant être utilisés dans les champs de fonction et de données d’un télégramme du Modbus RTU.

## 6.2.2 Codes de fonction pris en charge par le Modbus RTU

Le Modbus RTU prend en charge l’utilisation des codes de fonction suivants dans le champ de fonction d’un télégramme :

**Tableau 56: Codes de fonction**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Fonction</strong></th><th><strong>Code de fonction (Hex)</strong></th></tr>
<tr><td>Lecture Coils</td><td>1</td></tr>
<tr><td>Lecture registres de maintien</td><td>3</td></tr>
<tr><td>Écriture Coil unique</td><td>5</td></tr>
<tr><td>Écriture registre unique</td><td>6</td></tr>
<tr><td>Écriture Coils multiples</td><td>F</td></tr>
<tr><td>Écriture registres multiples</td><td>10</td></tr>
<tr><td>Obtention compteur événement comm.</td><td>B</td></tr>
<tr><td>Rapporter l’ID suiveur</td><td>11</td></tr>
<tr><td>Lecture/écriture registres multiples</td><td>17</td></tr>
</table>
</div>

<span id="page-102"></span>

**Tableau 57: Codes de fonction**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Fonction</strong></th><th><strong>Code de fonction</strong></th><th><strong>Code de sous-fonction</strong></th><th><strong>Sous-fonction</strong></th></tr>
<tr><td rowspan="7">Diagnostics</td><td rowspan="7">8</td><td>1</td><td>Redémarrer communication</td></tr>
<tr><td>2</td><td>Renvoyer registre de diagnostic</td></tr>
<tr><td>10</td><td>Nettoyer compteurs et registre de diagnostic</td></tr>
<tr><td>11</td><td>Renvoyer comptage message bus</td></tr>
<tr><td>12</td><td>Renvoyer comptage erreurs communication bus</td></tr>
<tr><td>13</td><td>Renvoyer comptage erreurs sui-veur.</td></tr>
<tr><td>14</td><td>Renvoyer comptage messages suiveur.</td></tr>
</table>
</div>

## 6.2.3 Codes d’exceptions Modbus

Pour plus d’informations sur la structure d’une réponse d’exception, se reporter au point <u>6.1.7.4.5 Champ de fonction.</u>

**Tableau 58: Codes d’exceptions Modbus**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Code</strong></th><th><strong>Nom</strong></th><th><strong>Signification</strong></th></tr>
<tr><td>1</td><td>Fonction non au-torisée</td><td>Le code de fonction reçu dans la requête ne correspond pas une action autorisée pour le serveur (ou suiveur). Cela peut venir du fait que le code de fonction n’est applicable qu’à des dispositifs plus récents et n’a pas été implémenté dans l’unité sélectionnée. Cela peut également signifier que le serveur (ou suiveur) est dans un état incorrect pour traiter une demande de ce type, par exemple parce qu’il n’est pas configuré pour renvoyer les valeurs du registre.</td></tr>
<tr><td>2</td><td>Adresse de don-nées illégale</td><td>L’adresse de données reçue dans la requête n’est pas une adresse autorisée pour le serveur (ou suiveur). Plus spécifiquement, la combinaison du numéro de référence et de la longueur du transfert n’est pas valide. Pour un contrôleur avec 100 registres, une requête avec offset de 96 et longueur de 4 réussit, tandis qu’une requête avec offset de 96 et longueur de 5 génère l’exception 02.</td></tr>
<tr><td>3</td><td>Valeur de données illégale</td><td>Une valeur contenue dans le champ de données de la requête n’est pas autorisée pour le serveur (ou suiveur). Cela signale une erreur dans la structure du reste d’une requête complexe, p. ex. la longueur impliquée est incorrecte. Cela NE signifie PAS qu’un élément de données envoyé pour stockage dans un registre présente une valeur en dehors de l’attente du programme d’application, puisque le proto-cole Modbus n’a pas connaissance de la signification d’une valeur particulière dans un registre particu-lier.</td></tr>
<tr><td>4</td><td>Échec du dispositif suiveur</td><td>Une erreur irréparable s’est produite alors que le serveur (ou suiveur) tentait d’effectuer l’action deman-dée.</td></tr>
</table>
</div>

<span id="page-103"></span>
