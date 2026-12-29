# 6.3.3 1-1* Sélection Moteur

### 1-10 Construction moteur

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Asynchrone</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Sélectionner le type de construction moteur.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Asynchrone</td><td>À utiliser pour les moteurs ASM/IM.</td></tr>
<tr><td>[1]</td><td>PM, SPM non saillant</td><td>À utiliser pour les moteurs SPM, avec aimant monté en surface. Les moteurs PM sont divisés en 2 groupes : avec aimants montés en surface/non saillants (SPM) ou internes/saillants (IPM).</td></tr>
<tr><td>[2]</td><td>PM, IPM saillant</td><td>À utiliser pour les moteurs IPM, avec aimant interne. Les moteurs PM sont divisés en 2 groupes : avec aimants montés en surface/non saillants (SPM) ou internes/saillants (IPM).</td></tr>
</table>
</div>

<span id="page-87"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[5]</td><td>SynRM</td><td>À utiliser pour les moteurs à réluctance synchrone SynRM.<br><strong>REMARQUE</strong><br>Cette option présente les limitations suivantes en fonction<br>de la version du micrologiciel :<br>• Version 4.2x ou inférieure – ne pas utiliser cette option.<br>Le variateur risque d’être endommagé.<br>• Version 4.3x et ultérieure – utiliser cette option uniquement lorsque le démarrage à la volée est activé<br>au paramètre 1-73 Démarr. volée.</td></tr>
<tr><td>[6]</td><td>PMaSynRM</td><td>À utiliser pour PMaSynRM, moteurs à réluctance synchrone à magnétisation permanente.</td></tr>
</table>
</div>
