# 6.2.9 0-7* Régl. horloge

Régler l’heure et la date de l’horloge interne. L’horloge interne peut être utilisée pour des fonctions telles que :

- Actions tempo

- Journal énergétique

- Analyse des tendances

- Horodatage des alarmes

- Données enregistrées

- Maintenance préventive

Il est possible de programmer l’horloge pour l’heure d’été, les jours ouvrables/chômés hebdomadaires, incluant 20 exceptions, comme les vacances. Même si les réglages de l’horloge peuvent être définis via le LCP, il est également possible de les définir avec des actions temporisées et des fonctions de maintenance préventive à l’aide du VLT Motion Control Tool MCT 10.

**REMARQUE**

Le variateur ne comporte pas de sauvegarde de la fonction horloge, et le réglage de la date et de l’heure est réinitialisé à la valeur par défaut (2007-01-01 00:00) après une mise hors tension, sauf si un module d’horloge temps réel avec sauvegarde est installé. Si aucun module doté d’une sauvegarde n’est installé, utiliser la fonction horloge uniquement si le variateur est intégré au BMS à l’aide de la communication série, le BMS assurant la synchronisation des heures d’horloge des équipements de contrôle. Le paramètre 0-79 Déf.horloge permet de programmer un avertissement au cas où l’horloge n’aurait pas été correctement réglée, par exemple après une mise hors tension.

**REMARQUE**

En cas de montage du VLT® Analog I/O Option MCB 109, une batterie de secours pour la date et l’heure est incluse.

<span id="page-76"></span>

#### 0-70 Régler date&heure

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à 0</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>TimeOfDay</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Règle la date et l’heure de l’horloge interne. Le format à utiliser est défini au paramètre 0-71 Format date et au paramètre 0-72 Format heure. Lors de l’utilisation de l’option VLT® Real-time Clock MCB 117, l’heure est synchronisée tous les jours à 15h00.

#### 0-71 Format date

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>–</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner le format de date à utiliser sur le LCP.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>AAAA-MM-JJ</td><td></td></tr>
<tr><td>[1]</td><td>JJ-MM-AAAA</td><td></td></tr>
<tr><td>[2]</td><td>MM/JJ/AAAA</td><td></td></tr>
</table>
</div>

#### 0-72 Format heure

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>–</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner le format de l’heure à utiliser sur le LCP.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>24 h</td><td></td></tr>
<tr><td>[1]</td><td>12 h</td><td></td></tr>
</table>
</div>

#### 0-73 Écart fuseau hor.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 min</td><td>Type de paramètre :</td><td>Plage, -780 à 780 min</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>70</td></tr>
<tr><td>Type de données :</td><td>Int16</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Régler le décalage horaire à UTC. Ce paramètre est nécessaire pour régler automatiquement l’heure d’été.

#### 0-74 Heure d’été

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Inactif</td><td>Type de paramètre :</td><td>Option</td></tr>
</table>
</div>

<span id="page-77"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Choisir le mode de gestion de l’heure d’été. Pour le réglage manuel de l’heure d’été, saisir la date de début et la date de fin au paramètre 0-76 Début heure d’été et au paramètre 0-77 Fin heure d’été.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Inactif</td><td></td></tr>
<tr><td>[2]</td><td>Manuel</td><td></td></tr>
</table>
</div>

#### 0-75 Last Power Off Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à 0, tableau [5]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>TimeOfDay</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre enregistre les 5 derniers horodatages de mise hors tension du variateur. L’indice [0] est le dernier temps de mise hors tension et l’indice [4] est le plus ancien.

#### 0-76 Début heure d’été

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à 0</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>TimeOfDay</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Règle la date et l’heure de début de l’heure d’été. La date est programmée au format sélectionné au paramètre 0-71 Format date.

#### 0-77 Fin heure d’été

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à 0</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Type de données :</td><td>TimeOfDay</td></tr>
<tr><td>Changement pendant l’exploitation :</td><td>Vrai</td><td></td><td></td></tr>
</table>
</div>

Règle la date et l’heure de fin de l’heure d’été. La date est programmée au format sélectionné au paramètre 0-71 Format date.

#### 0-79 Déf.horloge

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>–</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>-1</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Active/désactive l’avertissement d’horloge, quand l’horloge n’est pas réglée ou a été réinitialisée après une mise hors tension et qu’aucune alimentation de secours n’est installée. Si le VLT® Analog I/O Option MCB 109 est installé, [1] Activé est la valeur par défaut.

<span id="page-78"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Désactivé</td><td></td></tr>
<tr><td>[1]</td><td>Activé</td><td></td></tr>
<tr><td>0-81 Jours de fct</td><td></td><td></td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>En fonction de l’élément de tableau sélectionné.</td><td>Type de paramètre :</td><td>Option, tableau [7]</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Tableau comportant 7 éléments, [0]-[6], affichés sous le numéro de paramètre de l’affichage. Appuyer sur [OK] et passer d’un élément à un autre à l’aide des touches [▲] et [▼]. Définir pour chaque jour de la semaine s’il s’agit d’un jour ouvrable ou chômé. Le premier élément du tableau correspond à lundi. Les jours ouvrables sont utilisés pour les actions temporisées.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Non</td><td></td></tr>
<tr><td>[1]</td><td>Oui</td><td></td></tr>
</table>
</div>

#### 0-82 Jours de fct supp.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à 0, tableau [5]</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>TimeOfDay</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Tableau comportant 5 éléments, [0]-[4], affichés sous le numéro de paramètre de l’affichage. Appuyer sur [OK] et passer d’un élément à un autre à l’aide des touches [▲] et [▼]. Définit les dates de jours de fct supp. qui devraient être des jours sans fct selon le paramètre 0-81 Jours de fct.

#### 0-83 Jours d’arrêt supp.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à 0, tableau [15]</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>TimeOfDay</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Tableau comportant 15 éléments, [0]-[14], affichés sous le numéro de paramètre de l’affichage. Appuyer sur [OK] et passer d’un élément à un autre à l’aide des touches [▲] et [▼]. Définit les dates de jours de fct supp. qui devraient être des jours sans fct selon le paramètre 0-81 Jours de fct.

#### 0-84 Time for Fieldbus

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 4294967295, tableau [2]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
</table>
</div>

<span id="page-79"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Affiche l’heure du bus de terrain.

#### 0-85 Summer Time Start for Fieldbus

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 4294967295, tableau [2]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de paramètre :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Affiche le début de l’heure d’été du bus de terrain.

#### 0-86 Summer Time End for Fieldbus

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 4294967295, tableau [2]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Affiche la fin de l’heure d’été du bus de terrain.

#### 0-88 Clock Restore at Powerup

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Désactivé</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Désactivé</td><td>La restauration de l’heure à la mise sous tension est désactivée.</td></tr>
<tr><td>[1]</td><td>Activé</td><td>La restauration de l’heure à la mise sous tension est activée.<br>La date et l’heure seront enregistrées à la mise hors tension.<br>Lors de la mise sous tension du variateur, l’heure précédente<br>est utilisée. Étant donné que l’heure précédente est incorrecte, l’avertissement 98, Déf.horloge est émis et reste actif jusqu’à ce que la date et l’heure soient à nouveau réglées.</td></tr>
</table>
</div>

#### 0-89 Lecture date et heure

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 25</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>VisStr[25]</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

<span id="page-80"></span>

Indique la date et l’heure actuelles. La date et l’heure sont mises à jour en permanence. L’horloge ne commence à compter que lorsque le réglage par défaut a été modifié au paramètre 0-70 Régler date&heure.
