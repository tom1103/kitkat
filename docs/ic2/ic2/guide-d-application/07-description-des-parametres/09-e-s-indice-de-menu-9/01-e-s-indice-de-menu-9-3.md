# 7.9 E/S (indice de menu 9)

## 7.9.1 E/S (indice de menu 9.3)

### 7.9.1.1 État des E/S (indice de menu 9.3)

#### P 9.3.1 État des entrées digitales

Afficher l’état réel des entrées digitales. La valeur doit être analysée à l’aide du type binaire. 0=aucun signal, 1=signal connecté. Du côté droit vers la gauche, les bits 0, 2, 3, 4, 5 représentent respectivement DI 18, 17, 15, 14, 13.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0-4095)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1660</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture</td></tr>
</table>
</div>

![](../../_img/p0215-08.png){width=720px}

<span id="page-216"></span>

Voici les descriptions des bits.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de bit</strong></th><th><strong>Description des bits</strong></th></tr>
<tr><td>bit 0</td><td>Borne d’entrée digitale 18</td></tr>
<tr><td>bit 2</td><td>Borne d’entrée digitale 17</td></tr>
<tr><td>Bit 3</td><td>Borne d’entrée digitale 15</td></tr>
<tr><td>Bit 4</td><td>Borne d’entrée digitale 14</td></tr>
<tr><td>Bit 5</td><td>Borne d’entrée digitale 13</td></tr>
</table>
</div>

#### P 9.3.2 État des sorties digitales

Afficher la valeur binaire de toutes les sorties digitales. (0=sortie basse, 1=sortie haute, « _ »=pas de configuration de sortie digitale). Du côté droit vers la gauche, le bit 3 représente DO 15.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0-63)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1666</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture</td></tr>
</table>
</div>

Voici les descriptions des bits.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de bit</strong></th><th><strong>Description des bits</strong></th></tr>
<tr><td>Bit 3</td><td>Borne de sortie digitale 15</td></tr>
</table>
</div>

#### P 9.3.3 Sortie ANA T31 [mA]

Afficher la valeur réelle en mA sur la sortie 31. La valeur affichée dépend de la sélection effectuée aux paramètres P 9.5.1.1 Mode T31 et P

### 9.5.1.2 Sortie ANA T31.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0,00</td><td><strong>Type de paramètre :</strong></td><td>Plage (0,00-20,00)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1665</td><td><strong>Unité :</strong></td><td>mA</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture</td></tr>
</table>
</div>

#### P 9.3.4 Réglage T33

Afficher le réglage de la borne d’entrée 33 (courant ou tension).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1 [Mode tension]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1661</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th></tr>
<tr><td>0</td><td>Mode courant</td></tr>
<tr><td>1</td><td>Mode tension</td></tr>
</table>
</div>

#### P 9.3.5 Sortie ANA T33

<span id="page-217"></span>

Afficher l’entrée réelle sur l’entrée analogique 33.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1,00</td><td><strong>Type de paramètre :</strong></td><td>Plage (0,00-20,00)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1662</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture</td></tr>
</table>
</div>

#### P 9.3.6 Réglage T34

Afficher le réglage de la borne d’entrée 34 (courant ou tension).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1 [Mode tension]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1663</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th></tr>
<tr><td>0</td><td>Mode courant</td></tr>
<tr><td>1</td><td>Mode tension</td></tr>
</table>
</div>

#### P 9.3.7 Entrée ANA T34

Afficher l’entrée réelle sur l’entrée analogique 34 (courant ou tension).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1,00</td><td><strong>Type de paramètre :</strong></td><td>Plage (0,00-20,00)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1664</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture</td></tr>
</table>
</div>

#### P 9.3.8 Entrée impulsions T18 [Hz]

Afficher la valeur réelle de la fréquence appliquée sur la borne 18 comme entrée impulsionnelle.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0-130000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1668</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>int32</td><td><strong>Type d’accès :</strong></td><td>Lecture</td></tr>
</table>
</div>

#### P 9.3.9 Sortie impulsions T15 [Hz]

Afficher la valeur réelle des impulsions appliquées à la borne 15 en mode sortie digitale.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0-40000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1669</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>int32</td><td><strong>Type d’accès :</strong></td><td>Lecture</td></tr>
</table>
</div>

#### P 9.3.10 Sortie relais

<span id="page-218"></span>

Afficher l’état des sorties relais. La valeur doit être analysée à l’aide du type binaire. (0=OFF, 1=ON) De la droite à la gauche, le bit 4 correspond à la sortie relais 1.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0-31)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1671</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture</td></tr>
</table>
</div>
