# 6.6.9.10 Statisme (indice de menu 5.8.9)

## P 5.8.9.1 Mode de statisme

Sélectionner le mode de statisme de la charge – Uniquement disponible en mode FVC+.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 (Statique)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>670</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Statique</td><td>Statisme simple et robuste, mais qui entraînera une erreur de vitesse en fonction de la charge.</td></tr>
<tr><td>1</td><td>Dynamique</td><td>Ce système fonctionne à la bonne vitesse indépendamment de<br>la charge, mais nécessite un démarrage et un arrêt synchronisés pour éviter les écarts de couple entre les variateurs.</td></tr>
<tr><td>2</td><td>Combiné</td><td>Cette option exécutera une combinaison de statisme statique<br>et dynamique à vitesse faible, sinon identique au statisme dynamique.</td></tr>
</table>
</div>

## P 5.8.9.2 Statisme en %

Configurer le statisme en % de la vitesse nominale du moteur dans des conditions de charge nominale.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 1000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>671</td><td><strong>Unité :</strong></td><td>%</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

## P 5.8.9.3 Cste temps filtre passe bas statisme

Configurer la constante de temps du filtre passe-bas du statisme.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>5.00</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.00 à 1000.00)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>672</td><td><strong>Unité :</strong></td><td>ms</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

## P 5.8.9.4 Cste temps filtre passe haut statisme

Configurer la constante de temps de filtrage passe-haut du statisme. Active uniquement en mode statisme dynamique.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1000.00</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.00 à 100000.00)</td></tr>
</table>
</div>

<span id="page-211"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Numéro de paramètre :</strong></td><td>673</td><td><strong>Unité :</strong></td><td>ms</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

## P 5.8.9.5 Mode de suppression du statisme

Sélectionner le mode de suppression du statisme.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 (Statisme constant)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>4581</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Statisme constant</td><td>Si l’option Statisme constant est sélectionnée, le mode suppression du statisme est désactivée. Il est même possible de réduire la vitesse en sens inverse.</td></tr>
<tr><td>1</td><td>En dessous de la vitesse de suppression</td><td>Le gain de statisme est réduit de la vitesse de suppression à zéro. Ce mode protège contre le fonctionnement en sens inverse de la vitesse.</td></tr>
<tr><td>2</td><td>Linéaire en dessous de la vitesse nominale</td><td>Le gain de statisme est réduit de façon linéaire, de la fréquence nominale du moteur à zéro.</td></tr>
</table>
</div>

## P 5.8.9.6 Vitesse de suppression du statisme

Configurer la vitesse de transition de suppression du statisme.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.001 à 1000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>4582</td><td><strong>Unité :</strong></td><td>Hz</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

## P 5.8.9.15 Facteur statique amélioré

Configurer le pourcentage de chute statique à des vitesses inférieures à la valeur définie dans « 5.8.9.16 Vitesse basse de transition améliorée ». 0 % correspond à chute dynamique uniquement et 100 % à chute statique.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1,5</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 100)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>675</td><td><strong>Unité :</strong></td><td>%</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

## P 5.8.9.16 Vitesse basse de transition améliorée

Configurer la vitesse à laquelle commence la transition entre le statisme combiné statique et dynamique et le statisme dynamique uniquement.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>589.999</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à \*)</td></tr>
</table>
</div>

<span id="page-212"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Numéro de paramètre :</strong></td><td>676</td><td><strong>Unité :</strong></td><td>Hz</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

## P 5.8.9.17 Vitesse haute de transition améliorée

Configurer la vitesse à laquelle la transition entre le statisme combiné statique et dynamique et le statisme dynamique uniquement est terminée.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>590</td><td><strong>Type de paramètre :</strong></td><td>Plage (\* à \*)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>677</td><td><strong>Unité :</strong></td><td>Hz</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>
