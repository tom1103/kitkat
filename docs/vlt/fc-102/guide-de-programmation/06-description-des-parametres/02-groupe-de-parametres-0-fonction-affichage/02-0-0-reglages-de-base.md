# 6.2.2 0-0* Réglages de base

### 0-01 Langue

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Anglais</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Définit la langue qui sera utilisée pour l’affichage. Le variateur est fourni avec 4 ensembles de langues différents. L’anglais et l’allemand sont inclus d’office. Il est impossible d’effacer ou de manipuler l’anglais.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Anglais</td><td>Inclus dans les ensembles de langues 1 à 4.</td></tr>
<tr><td>[1]</td><td>Allemand</td><td>Inclus dans les ensembles de langues 1 à 4.</td></tr>
<tr><td>[2]</td><td>Français</td><td>Inclus dans l’ensemble de langues 1.</td></tr>
<tr><td>[3]</td><td>Danois</td><td>Inclus dans l’ensemble de langues 1.</td></tr>
<tr><td>[4]</td><td>Espagnol</td><td>Inclus dans l’ensemble de langues 1.</td></tr>
<tr><td>[5]</td><td>Italien</td><td>Inclus dans l’ensemble de langues 1.</td></tr>
<tr><td>[6]</td><td>Suédois</td><td>Inclus dans l’ensemble de langues 1.</td></tr>
<tr><td>[7]</td><td>Néerlandais</td><td>Inclus dans l’ensemble de langues 1.</td></tr>
<tr><td>[10]</td><td>Chinois</td><td>Inclus dans l’ensemble de langues 2.</td></tr>
<tr><td>[20]</td><td>Suomi</td><td>Inclus dans l’ensemble de langues 1.</td></tr>
<tr><td>[22]</td><td>Anglais américain</td><td>Inclus dans l’ensemble de langues 4.</td></tr>
<tr><td>[27]</td><td>Grec</td><td>Inclus dans l’ensemble de langues 4.</td></tr>
</table>
</div>

![](../../_img/p0049-15.png){width=720px}

<span id="page-50"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[28]</td><td>Portugais (Brésil)</td><td>Inclus dans l’ensemble de langues 4.</td></tr>
<tr><td>[36]</td><td>Slovène</td><td>Inclus dans l’ensemble de langues 3.</td></tr>
<tr><td>[39]</td><td>Coréen</td><td>Inclus dans l’ensemble de langues 2.</td></tr>
<tr><td>[40]</td><td>Japonais</td><td>Inclus dans l’ensemble de langues 2.</td></tr>
<tr><td>[41]</td><td>Turc</td><td>Inclus dans l’ensemble de langues 4.</td></tr>
<tr><td>[42]</td><td>Chinois traditionnel</td><td>Inclus dans l’ensemble de langues 2.</td></tr>
<tr><td>[43]</td><td>Bulgare</td><td>Inclus dans l’ensemble de langues 3.</td></tr>
<tr><td>[44]</td><td>Serbe</td><td>Inclus dans l’ensemble de langues 3.</td></tr>
<tr><td>[45]</td><td>Roumain</td><td>Inclus dans l’ensemble de langues 3.</td></tr>
<tr><td>[46]</td><td>Hongrois</td><td>Inclus dans l’ensemble de langues 3.</td></tr>
<tr><td>[47]</td><td>Tchèque</td><td>Inclus dans l’ensemble de langues 3.</td></tr>
<tr><td>[48]</td><td>Polonais</td><td>Inclus dans l’ensemble de langues 4.</td></tr>
<tr><td>[49]</td><td>Russe</td><td>Inclus dans l’ensemble de langues 3.</td></tr>
<tr><td>[50]</td><td>Thaï</td><td>Inclus dans l’ensemble de langues 2.</td></tr>
<tr><td>[51]</td><td>Indonésien</td><td>Inclus dans l’ensemble de langues 2.</td></tr>
<tr><td>[52]</td><td>Croate</td><td></td></tr>
<tr><td>[53]</td><td>Arabe</td><td></td></tr>
<tr><td>0-02 Unité vit.mot.</td><td></td><td></td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[1] Hz</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

**REMARQUE**

Ce paramètre ne peut pas être réglé lorsque le moteur est en marche.

**REMARQUE**

Le fait de modifier l’unité de vitesse du moteur réinitialise certains paramètres à leur valeur initiale. Sélectionner en premier l’unité de vitesse du moteur, avant de modifier les autres paramètres.

Les informations affichées à l’écran dépendent des réglages du paramètre 0-02 Unité vit. mot. et du paramètre 0-03 Réglages régionaux. Les réglages par défaut du paramètre 0-02 Unité vit. mot. et du paramètre 0-03 Réglages régionaux dépendent de la région du monde où le variateur est livré.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>tr/min</td><td>Sélectionner pour afficher les variables de vitesse du moteur et les paramètres utilisant la vitesse du moteur (tr/min).</td></tr>
<tr><td>[1]*</td><td>Hz</td><td>Sélectionner pour afficher les variables de vitesse du moteur et les paramètres utilisant la fréquence de sortie (Hz).</td></tr>
</table>
</div>

![](../../_img/p0050-09.png){width=701px}

<span id="page-51"></span>

## 0-03 Réglages régionaux

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>–</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

**REMARQUE**

Ce paramètre ne peut pas être réglé lorsque le moteur est en marche.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>International</td><td>Activer le paramètre 1-20 Puissance moteur [kW] pour définir<br>la puissance du moteur en kW et régler la valeur par défaut du paramètre 1-23 Fréq. moteur sur 50 Hz.</td></tr>
<tr><td>[1]</td><td>Amérique Nord</td><td>Activer le paramètre 1-20 Puissance moteur [kW] pour définir<br>la puissance du moteur en kW et régler la valeur par défaut du paramètre 1-23 Fréq. moteur sur 60 Hz.</td></tr>
</table>
</div>

## 0-04 État exploi. à mise ss tension (manuel)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Redém auto</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner le mode d’exploitation lors de la reconnexion du variateur à la tension réseau après une mise hors tension en mode Hand on.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Redém auto</td><td>Redémarre le variateur avec les mêmes conditions de démarrage/arrêt (appliquées par [Hand On/Off]) qu’avant la mise hors tension du variateur.</td></tr>
<tr><td>[1]</td><td>Arr.forcé, réf.mémor</td><td>Redémarrer le variateur avec une référence locale enregistrée, après rétablissement de la tension réseau et après avoir appuyé sur [Hand On].</td></tr>
</table>
</div>

## 0-05 Unité mode local

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Comme unité vit.mot.</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Ce paramètre définit si l’unité de référence locale doit être affichée comme la vitesse d’arbre moteur (tr/min ou Hz) ou sous la forme d’un pourcentage.

<span id="page-52"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Comme unité vit. mot.</td><td></td></tr>
<tr><td>[1]</td><td>%</td><td></td></tr>
</table>
</div>
