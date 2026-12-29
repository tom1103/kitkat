# 6.13 Groupe de paramètres 11- LonWorks

## 6.13.1 11-0* ID LonWorks

#### 11-00 ID Neuron

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 0</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>OctStr[6]</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Afficher l’ID Neuron unique du composant Neuron.

## 6.13.2 11-1* Fonctions LON

#### 11-10 Profil variateur

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Profil VSD</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre permet de choisir parmi les profils fonctionnels LONMARK.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Profil VSD</td><td>Le profil et l’objet nœud sont communs à tous les profils.</td></tr>
</table>
</div>

#### 11-15 Mot avertis. LON

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 65535</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre contient les avert. spécifiques LON.

**Tableau 37: Mot avertis. LON**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>État</strong></th></tr>
<tr><td>0</td><td>Erreur interne</td></tr>
<tr><td>1</td><td>Erreur interne</td></tr>
<tr><td>2</td><td>Erreur interne</td></tr>
<tr><td>3</td><td>Erreur interne</td></tr>
<tr><td>4</td><td>Erreur interne</td></tr>
<tr><td>5</td><td>Réservé</td></tr>
<tr><td>6</td><td>Réservé</td></tr>
<tr><td>7</td><td>Réservé</td></tr>
</table>
</div>

<span id="page-273"></span>

**Tableau 37: Mot avertis. LON -** (suite)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>État</strong></th></tr>
<tr><td>8</td><td>Réservé</td></tr>
<tr><td>9</td><td>Types modifiables</td></tr>
<tr><td>10</td><td>Erreur initialisation</td></tr>
<tr><td>11</td><td>Erreur communication interne</td></tr>
<tr><td>12</td><td>Incompatibilité de version logicielle</td></tr>
<tr><td>13</td><td>Bus inactif</td></tr>
<tr><td>14</td><td>Option non présente</td></tr>
<tr><td>15</td><td>L’entrée LON (nvi/nci) dépasse les limites</td></tr>
</table>
</div>

#### 11-17 Révision XIF

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 5</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>VisStr[5]</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre contient la version du fichier d’interface externe du composant Neuron C de l’option LON.

#### 11-18 Révision LonWorks

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 5</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>VisStr[5]</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre contient la version logicielle du programme de l’application du composant Neuron C de l’option LON.

## 6.13.3 11-2* Accès param. LON

#### 11-21 Stock.val.données

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Inactif</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Utiliser ce paramètre pour activer le stockage de données dans la mémoire volatile.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Inactif</td><td>La fonction de stockage n’est pas activée.</td></tr>
<tr><td>[2]</td><td>Stock.tous les proc.</td><td>Tous les process sont stockés dans la mémoire volatile.</td></tr>
</table>
</div>

<span id="page-274"></span>
