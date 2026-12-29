# 6.2.7 0-5* Copie/Sauvegarde

Copier les paramètres depuis et vers le LCP. Utiliser ces paramètres pour enregistrer et copier les process d’un variateur à un autre.

### 0-50 Copie LCP

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Pas de copie</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

**REMARQUE**

Ce paramètre ne peut pas être réglé lorsque le moteur est en marche.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Pas de copie</td><td></td></tr>
<tr><td>[1]</td><td>Lect.PAR.LCP</td><td>Copie tous les paramètres de tous les process de la mémoire du variateur vers celle du LCP.</td></tr>
</table>
</div>

![](../../_img/p0071-15.png){width=720px}

<span id="page-72"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[2]</td><td>Ecrit.PAR. LCP</td><td>Copie tous les paramètres de tous les process de la mémoire du LCP vers celle du variateur.</td></tr>
<tr><td>[3]</td><td>Ecrit.LCP sans puis.</td><td>Copier uniquement les paramètres qui sont indépendants de<br>la taille du moteur. Cette sélection peut servir à programmer plusieurs variateurs avec la même fonction sans altérer les données du moteur.</td></tr>
<tr><td>[10]</td><td>Delete LCP copy data</td><td>Sert à supprimer la copie une fois le transfert terminé.</td></tr>
<tr><td>0-51 Copie process</td><td></td><td></td></tr>
<tr><td>Valeur par défaut :</td><td>[0] Pas de copie</td><td>Type de paramètre : Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion : –</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant Faux<br>l’exploitation :</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Pas de copie</td><td>Pas de fonction.</td></tr>
<tr><td>[1]</td><td>Copie dans process 1</td><td>Copie tous les paramètres actuels de programmation process (défini au paramètre 0-11 Programmer process) vers le process 1.</td></tr>
<tr><td>[2]</td><td>Copie dans process 2</td><td>Copie tous les paramètres actuels de programmation process (défini au paramètre 0-11 Programmer process) vers le process 2.</td></tr>
<tr><td>[3]</td><td>Copie dans process 3</td><td>Copie tous les paramètres actuels de programmation process (défini au paramètre 0-11 Programmer process) vers le process 3.</td></tr>
<tr><td>[4]</td><td>Copie dans process 4</td><td>Copie tous les paramètres actuels de programmation process (défini au paramètre 0-11 Programmer process) vers le process 4.</td></tr>
<tr><td>[9]</td><td>Copie vers tous</td><td>Copie les paramètres du process actuel vers chacun des process 1 à 4.</td></tr>
</table>
</div>
