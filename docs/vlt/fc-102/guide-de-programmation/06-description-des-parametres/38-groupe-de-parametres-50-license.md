# 6.38 Groupe de paramètres 50- License

#### 50-00 License Installed

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 40, tableau [3]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>VisStr[40]</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Affiche toutes les licences activées dans le variateur.

#### 50-01 License Code

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à 19</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>VisStr[19]</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir le code de licence fourni par le représentant commercial de pour activer les fonctions sous licence dans le variateur. Le code de licence comporte 16 caractères alphanumériques au format (XXXX-XXXX-XXXX-XXXX). Lorsque la licence est acceptée par le variateur, le paramètre s’affiche comme 0000-0000-0000-0000.

**REMARQUE**

Redémarrer le variateur après avoir saisi le nouveau code de licence. Les paramètres pertinents pour la configuration de la ou des nouvelles fonctions sont maintenant affichés dans le variateur. Le nouveau code de type est reflété dans le paramètre 15-45 Code composé var. Le code de type d’origine du variateur peut être consulté au paramètre 15-44 Compo.code cde. La licence activée est indiquée au paramètre 50-00 License Installed.

<span id="page-711"></span>

Le code de licence peut également être défini en usine.
