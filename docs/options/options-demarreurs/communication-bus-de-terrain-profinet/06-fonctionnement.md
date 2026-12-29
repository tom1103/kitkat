# 6 Fonctionnement

Le dispositif a été conçu pour être utilisé dans un système conforme à la norme PROFINET. Pour un fonctionnement réussi, le contrôleur doit aussi prendre en charge toutes les fonctions et interfaces décrites dans ce manuel.

## 6.1 Classification du dispositif

Le module PROFINET est un dispositif E/S PROFINET géré par un contrôleur E/S sur Ethernet.

## 6.2 Configuration du maître

[Importer le dernier fichier GSDML dans l'outil de configuration du maître. Le fichier est disponible sur drives.danfoss.com/](http://drives.danfoss.com/services/pc-tools) [services/pc-tools.](http://drives.danfoss.com/services/pc-tools)

Si le maître utilise des icônes d'affichage, 2 fichiers graphiques bitmap sont disponibles sur le site Web. SSPM_N.bmp indique le mode normal. SSPM_D.bmp indique le mode de diagnostic.

## 6.3 Voyants

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td rowspan="12">Power 177HA627.10 Error<br>Status<br>1 Link 1<br>TX/RX 1<br>2 Link 2<br>TX/RX 2</td><td><strong>Nom du voyant</strong></td><td><strong>État du voyant</strong></td><td><strong>Description</strong></td></tr>
<tr><td rowspan="2">Power (alimentation)</td><td>Inactif</td><td>Le module n'est pas sous tension.</td></tr>
<tr><td>Allumé</td><td>Le module est alimenté.</td></tr>
<tr><td rowspan="3">Error (erreur)</td><td>Inactif</td><td>Pas d'erreur</td></tr>
<tr><td>Clignote</td><td>Pas d'échange de données.</td></tr>
<tr><td>Allumé</td><td>Liaison physique absente ou lente. Pas de conﬁguration.</td></tr>
<tr><td rowspan="2">Status (état)</td><td>Inactif</td><td>Pas d'erreur</td></tr>
<tr><td>Clignote</td><td>Service de signal DCP lancé par l'intermédiaire du bus.</td></tr>
<tr><td rowspan="2">Link x</td><td>Inactif</td><td>Pas de connexion réseau</td></tr>
<tr><td>Allumé</td><td>Connecté à un réseau</td></tr>
<tr><td rowspan="2">TX/RX x</td><td>Clignote</td><td>Contrôleur non valide.</td></tr>
<tr><td>Allumé</td><td>Transmission ou réception de données en cours</td></tr>
</table>
</div>

**Tableau 6.1 Voyants indicateurs**

<span id="page-16"></span>
